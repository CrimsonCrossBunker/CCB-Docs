#!/usr/bin/env python3
"""One-way sync from the authoritative CCB source repository into CCB-Docs.

Updates the pinned commit in ``config/lua-platform-v1-reference.yml`` and
generated contract entries in ``docs-catalog.yml``, regenerates the Lua
Platform v1 and JSON object-type reference pages, rebuilds derived catalog
outputs via ``scripts/generate_catalog.py``, and runs ``--check``
verification across all generators.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import re
import subprocess
import sys
from datetime import date
from pathlib import Path
from typing import Any

import yaml

from check_catalog import (
    calculate_source_fingerprint,
    source_text_exists,
)
from generate_catalog import (
    CATALOG_PATH,
    CatalogError,
    content_body,
    load_catalog,
)
from generate_json_eoc_reference import GENERATOR_ID as JSON_GENERATOR_ID
from generate_lua_platform_v1_reference import (
    CONFIG_PATH as LUA_CONFIG_PATH,
    LuaReferenceError,
    load_config as load_lua_config,
    resolve_commit,
    run_git,
)


ROOT = Path(__file__).resolve().parents[1]
LUA_GENERATOR_ID = "scripts/generate_lua_platform_v1_reference.py"
SYNCED_GENERATORS = frozenset({LUA_GENERATOR_ID, JSON_GENERATOR_ID})
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
FIELD_LINE_RE = re.compile(r"^(\s*)([a-z_]+):(.*)$")


class SyncError(ValueError):
    """One-way source sync failed or detected stale artifacts."""


def update_lua_config_text(
    config_text: str,
    commit: str,
    verified_at: str,
) -> str:
    """Return updated config/lua-platform-v1-reference.yml text."""
    lines = config_text.splitlines(keepends=True)
    saw_commit = False
    saw_date = False
    updated: list[str] = []
    for line in lines:
        ending = "\r\n" if line.endswith("\r\n") else "\n" if line.endswith("\n") else ""
        stripped = line.rstrip("\r\n")
        if stripped.startswith("source_commit:"):
            updated.append(f"source_commit: {commit}{ending}")
            saw_commit = True
        elif stripped.startswith("verified_at:"):
            updated.append(f"verified_at: '{verified_at}'{ending}")
            saw_date = True
        else:
            updated.append(line)
    if not saw_commit or not saw_date:
        raise SyncError("lua-platform-v1-reference.yml is missing source_commit or verified_at")
    return "".join(updated)


def update_runtime_validation_config_text(config_text: str, commit: str) -> str:
    """Return updated config/runtime-example-validation.yml text."""
    lines = config_text.splitlines(keepends=True)
    saw_commit = False
    updated: list[str] = []
    for line in lines:
        ending = "\r\n" if line.endswith("\r\n") else "\n" if line.endswith("\n") else ""
        stripped = line.rstrip("\r\n")
        if stripped.startswith("source_commit:"):
            updated.append(f"source_commit: {commit}{ending}")
            saw_commit = True
        else:
            updated.append(line)
    if not saw_commit:
        raise SyncError("runtime-example-validation.yml is missing source_commit")
    return "".join(updated)


def _catalog_layout(
    text: str,
) -> tuple[
    list[str],
    list[dict[str, Any]],
    list[tuple[int, int]],
    dict[tuple[str, str], list[int]],
]:
    catalog = yaml.safe_load(text)
    document = yaml.compose(text)
    if not isinstance(catalog, dict) or not isinstance(catalog.get("pages"), list):
        raise SyncError("docs-catalog.yml must contain a pages sequence")
    if not isinstance(document, yaml.nodes.MappingNode):
        raise SyncError("docs-catalog.yml root must be a mapping")
    pages_node = next(
        (
            value
            for key, value in document.value
            if isinstance(key, yaml.nodes.ScalarNode) and key.value == "pages"
        ),
        None,
    )
    if not isinstance(pages_node, yaml.nodes.SequenceNode):
        raise SyncError("docs-catalog.yml pages must be a YAML sequence")
    pages = catalog["pages"]
    if len(pages) != len(pages_node.value):
        raise SyncError("catalog page count does not match YAML AST")
    starts = [node.start_mark.line for node in pages_node.value]
    ends = starts[1:] + ([pages_node.value[-1].end_mark.line] if pages_node.value else [])
    positions: dict[tuple[str, str], list[int]] = {}
    for index, page in enumerate(pages):
        key = (page["id"], page["language"])
        positions.setdefault(key, []).append(index)
    return text.splitlines(keepends=True), pages, list(zip(starts, ends)), positions


def apply_catalog_field_updates(
    catalog_path: Path,
    updates: dict[tuple[str, str], dict[str, str]],
) -> bool:
    """Apply scalar field updates in docs-catalog.yml while preserving anchors/comments."""
    if not updates:
        return False
    original_text = catalog_path.read_text(encoding="utf-8")
    lines, pages, spans, positions = _catalog_layout(original_text)
    parsed_updates: dict[tuple[str, str], dict[str, Any]] = {}
    for key, changes in updates.items():
        if len(positions.get(key, [])) != 1:
            raise SyncError(f"catalog entry missing or duplicated: {key[0]} ({key[1]})")
        parsed_updates[key] = {
            field: yaml.safe_load(rendered) for field, rendered in changes.items()
        }

    for key, changes in updates.items():
        start, end = spans[positions[key][0]]
        for line_index in range(start, end):
            match = FIELD_LINE_RE.match(lines[line_index].rstrip("\r\n"))
            if not match:
                continue
            indent, field, rest = match.groups()
            if field not in changes:
                continue
            if rest.strip().startswith("*"):
                continue
            ending = (
                "\r\n"
                if lines[line_index].endswith("\r\n")
                else "\n" if lines[line_index].endswith("\n") else ""
            )
            anchor_match = re.match(r"^\s*(&\S+)\s+", rest)
            anchor_prefix = f"{anchor_match.group(1)} " if anchor_match else ""
            lines[line_index] = f"{indent}{field}: {anchor_prefix}{changes[field]}{ending}"

    new_text = "".join(lines)
    if new_text == original_text:
        return False

    _, final_pages, _, final_positions = _catalog_layout(new_text)
    for key, expected_map in parsed_updates.items():
        final_page = final_pages[final_positions[key][0]]
        for field, expected_value in expected_map.items():
            if final_page.get(field) != expected_value:
                raise SyncError(
                    f"catalog update verification failed for {key[0]} ({key[1]}) {field}"
                )
    catalog_path.write_text(new_text, encoding="utf-8")
    return True


def synced_catalog_pages(catalog: dict[str, Any]) -> list[dict[str, Any]]:
    """Return catalog pages owned by the CCB source-synced generators."""
    return [
        page
        for page in catalog.get("pages", [])
        if page.get("generated") and page.get("generated_by") in SYNCED_GENERATORS
    ]


def compute_source_metadata_updates(
    pages: list[dict[str, Any]],
    source_repo: Path,
    commit: str,
    verified_at: str,
) -> dict[tuple[str, str], dict[str, str]]:
    """Compute verified_commit, verified_at, and source_fingerprint updates."""
    updates: dict[tuple[str, str], dict[str, str]] = {}
    fp_cache: dict[tuple[str, ...], str] = {}
    for page in pages:
        paths = page["source_paths"]
        cache_key = tuple(paths)
        if cache_key not in fp_cache:
            fingerprint = calculate_source_fingerprint(source_repo, commit, paths)
            if fingerprint is None:
                raise SyncError(
                    f"{page['id']}: missing source_paths at commit {commit}: {paths}"
                )
            for symbol in page.get("source_symbols", []):
                if not source_text_exists(source_repo, commit, paths, symbol):
                    raise SyncError(
                        f"{page['id']}: missing source symbol {symbol!r} at {commit}"
                    )
            for query in page.get("source_queries", []):
                if not source_text_exists(source_repo, commit, paths, query):
                    raise SyncError(
                        f"{page['id']}: missing source query {query!r} at {commit}"
                    )
            fp_cache[cache_key] = fingerprint

        page_updates: dict[str, str] = {}
        if page.get("verified_commit") != commit:
            page_updates["verified_commit"] = commit
        if page.get("verified_at") != verified_at:
            page_updates["verified_at"] = f"'{verified_at}'"
        if page.get("source_fingerprint") != fp_cache[cache_key]:
            page_updates["source_fingerprint"] = fp_cache[cache_key]
        if page_updates:
            updates[(page["id"], page["language"])] = page_updates
    return updates


def compute_translation_fingerprint_updates(
    pages: list[dict[str, Any]],
    root: Path = ROOT,
) -> dict[tuple[str, str], dict[str, str]]:
    """Compute translation_source_fingerprint updates from zh_CN page bodies."""
    zh_fingerprints: dict[str, str] = {}
    for page in pages:
        if page["language"] != "zh_CN":
            continue
        path = root / "docs" / page["language"] / page["path"]
        if not path.is_file():
            raise SyncError(f"missing generated zh_CN page: {path}")
        body = content_body(path.read_text(encoding="utf-8"))
        zh_fingerprints[page["id"]] = hashlib.sha256(body.encode("utf-8")).hexdigest()

    updates: dict[tuple[str, str], dict[str, str]] = {}
    for page in pages:
        expected = zh_fingerprints.get(page["id"])
        if expected and page.get("translation_source_fingerprint") != expected:
            updates[(page["id"], page["language"])] = {
                "translation_source_fingerprint": expected
            }
    return updates


def run_step(command: list[str], cwd: Path = ROOT) -> None:
    """Execute one serial generator/validation subprocess."""
    result = subprocess.run(command, cwd=cwd, check=False, text=True, capture_output=True)
    if result.stdout:
        print(result.stdout, end="")
    if result.stderr:
        print(result.stderr, end="", file=sys.stderr)
    if result.returncode != 0:
        raise SyncError(f"command failed ({result.returncode}): {' '.join(command)}")


def verify_sync_state(
    source_repo: Path,
    commit: str,
    root: Path = ROOT,
    config_path: Path = LUA_CONFIG_PATH,
    catalog_path: Path = CATALOG_PATH,
) -> int:
    """Run non-mutating check verifying config, catalog, and generated pages."""
    config = load_lua_config(config_path)
    errors: list[str] = []
    if config["source_commit"] != commit:
        try:
            rel_config = config_path.relative_to(root)
        except ValueError:
            rel_config = config_path
        errors.append(
            f"{rel_config}: source_commit is "
            f"{config['source_commit']}, expected {commit}"
        )

    runtime_config_path = root / "config/runtime-example-validation.yml"
    if runtime_config_path.is_file():
        runtime_config = yaml.safe_load(runtime_config_path.read_text(encoding="utf-8"))
        actual_runtime_commit = (
            runtime_config.get("source_commit") if isinstance(runtime_config, dict) else None
        )
        if actual_runtime_commit != commit:
            errors.append(
                f"config/runtime-example-validation.yml: source_commit is "
                f"{actual_runtime_commit}, expected {commit}"
            )

    catalog = load_catalog(catalog_path)
    pages = synced_catalog_pages(catalog)
    for page in pages:
        if page.get("verified_commit") != commit:
            errors.append(
                f"catalog {page['id']} ({page['language']}): verified_commit is "
                f"{page.get('verified_commit')}, expected {commit}"
            )
        actual_fp = calculate_source_fingerprint(source_repo, commit, page["source_paths"])
        if actual_fp != page.get("source_fingerprint"):
            errors.append(
                f"catalog {page['id']} ({page['language']}): source_fingerprint drift at {commit}"
            )

    if errors:
        for err in errors:
            print(err, file=sys.stderr)
        return 1

    python = sys.executable
    run_step(
        [
            python,
            str(root / "scripts/generate_lua_platform_v1_reference.py"),
            "--source-repo",
            str(source_repo),
            "--commit",
            commit,
            "--config",
            str(config_path),
            "--output-root",
            str(root),
            "--check",
        ],
        cwd=root,
    )
    run_step(
        [
            python,
            str(root / "scripts/generate_json_eoc_reference.py"),
            "--source-repo",
            str(source_repo),
            "--check",
        ],
        cwd=root,
    )
    run_step([python, str(root / "scripts/generate_catalog.py"), "--check"], cwd=root)
    run_step([python, str(root / "scripts/check_catalog.py")], cwd=root)
    print(f"one-way sync verified against {commit}")
    return 0


def sync_from_source(
    source_repo: Path,
    commit: str,
    verified_at: str,
    *,
    dry_run: bool = False,
    check: bool = False,
    root: Path = ROOT,
    config_path: Path = LUA_CONFIG_PATH,
    catalog_path: Path = CATALOG_PATH,
) -> int:
    """Execute one-way sync or check/dry-run against ``source_repo`` at ``commit``."""
    if check:
        return verify_sync_state(
            source_repo,
            commit,
            root=root,
            config_path=config_path,
            catalog_path=catalog_path,
        )

    config_text = config_path.read_text(encoding="utf-8")
    new_config_text = update_lua_config_text(config_text, commit, verified_at)
    runtime_config_path = root / "config/runtime-example-validation.yml"
    runtime_config_text = (
        runtime_config_path.read_text(encoding="utf-8")
        if runtime_config_path.is_file()
        else None
    )
    new_runtime_config_text = (
        update_runtime_validation_config_text(runtime_config_text, commit)
        if runtime_config_text is not None
        else None
    )
    catalog = yaml.safe_load(catalog_path.read_text(encoding="utf-8"))
    pages = synced_catalog_pages(catalog)
    metadata_updates = compute_source_metadata_updates(pages, source_repo, commit, verified_at)

    if dry_run:
        print(f"[dry-run] target commit: {commit} (verified_at: {verified_at})")
        print(f"[dry-run] config changed: {new_config_text != config_text}")
        print(
            "[dry-run] runtime validation config changed: "
            f"{new_runtime_config_text != runtime_config_text}"
        )
        print(f"[dry-run] catalog entries requiring source update: {len(metadata_updates)}")
        for key in sorted(metadata_updates):
            print(f"[dry-run]   would update {key[0]} ({key[1]}): {sorted(metadata_updates[key])}")
        return 0

    if new_config_text != config_text:
        config_path.write_text(new_config_text, encoding="utf-8")
    if (
        new_runtime_config_text is not None
        and new_runtime_config_text != runtime_config_text
    ):
        runtime_config_path.write_text(new_runtime_config_text, encoding="utf-8")
    apply_catalog_field_updates(catalog_path, metadata_updates)

    python = sys.executable
    run_step(
        [
            python,
            str(root / "scripts/generate_lua_platform_v1_reference.py"),
            "--source-repo",
            str(source_repo),
            "--commit",
            commit,
            "--config",
            str(config_path),
            "--output-root",
            str(root),
        ],
        cwd=root,
    )
    run_step(
        [
            python,
            str(root / "scripts/generate_json_eoc_reference.py"),
            "--source-repo",
            str(source_repo),
        ],
        cwd=root,
    )

    refreshed_catalog = yaml.safe_load(catalog_path.read_text(encoding="utf-8"))
    refreshed_pages = synced_catalog_pages(refreshed_catalog)
    fp_updates = compute_translation_fingerprint_updates(refreshed_pages, root=root)
    apply_catalog_field_updates(catalog_path, fp_updates)

    run_step([python, str(root / "scripts/generate_catalog.py")], cwd=root)
    return verify_sync_state(
        source_repo,
        commit,
        root=root,
        config_path=config_path,
        catalog_path=catalog_path,
    )


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments for one-way CCB source sync."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source-repo",
        type=Path,
        default=Path(os.environ["CCB_SOURCE_REPO"])
        if "CCB_SOURCE_REPO" in os.environ
        else None,
    )
    parser.add_argument("--commit", default=None)
    parser.add_argument("--verified-at", default=date.today().isoformat())
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--config", type=Path, default=LUA_CONFIG_PATH)
    parser.add_argument("--catalog", type=Path, default=CATALOG_PATH)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for one-way CCB source sync."""
    args = parse_args(argv)
    try:
        if not DATE_RE.match(args.verified_at):
            raise SyncError("--verified-at must use YYYY-MM-DD format")
        if args.source_repo is None:
            raise SyncError("--source-repo or CCB_SOURCE_REPO is required")
        repository = args.source_repo.resolve()
        config = load_lua_config(args.config)
        target_ref = args.commit or (config["source_commit"] if args.check else "HEAD")
        commit = resolve_commit(repository, config, target_ref)
        run_git(repository, "cat-file", "-e", f"{commit}^{{commit}}")
        return sync_from_source(
            repository,
            commit,
            args.verified_at,
            dry_run=args.dry_run,
            check=args.check,
            root=ROOT,
            config_path=args.config.resolve(),
            catalog_path=args.catalog.resolve(),
        )
    except (OSError, SyncError, CatalogError, LuaReferenceError, yaml.YAMLError) as error:
        print(error, file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
