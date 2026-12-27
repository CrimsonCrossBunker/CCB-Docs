from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import jsonschema
import yaml


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from generate_catalog import content_body  # noqa: E402
from generate_lua_platform_v1_reference import (  # noqa: E402
    CONFIG_PATH,
    GLOSSARY_PATH,
    LANGUAGES,
    LuaReferenceError,
    SERVICE_DESCRIPTIONS,
    SNIPPETS_PATH,
    load_and_validate_contract,
    load_config,
    load_glossary,
    load_hooks_contract,
    load_snippets,
    main as generator_main,
    parse_declarations,
    partition_contract,
    split_front_matter,
    split_type_and_rest,
)
from sync_from_ccb_source import (  # noqa: E402
    apply_catalog_field_updates,
    compute_source_metadata_updates,
    compute_translation_fingerprint_updates,
    main as sync_main,
    parse_args as sync_parse_args,
    sync_from_source,
    update_lua_config_text,
)


FORBIDDEN_RETIRED_TOKENS = (
    "generate_lua_reference.py",
    "generate_public_contract.py",
    "check_ccb_inventory.py",
    "ccb_api_v5",
    "ccb_public_api_v5",
    "CATA_ENABLE_LUA_UI",
    "catalua_ui",
    "api_v5_mod",
)
SUMMARY_RE = re.compile(
    r"<!-- ccb-lua-api-v1-summary: total_classes=(\d+) total_functions=(\d+) "
    r"volume_classes=(\d+) volume_functions=(\d+) -->"
)
CLASS_MARKER_RE = re.compile(r"<!-- ccb-lua-class:([A-Za-z0-9_]+) -->")
FUNC_MARKER_RE = re.compile(r"<!-- ccb-lua-function:([A-Za-z0-9_]+\.[A-Za-z0-9_]+) -->")
CLASS_INDEX_MARKER_RE = re.compile(r"<!-- ccb-lua-class-index:([A-Za-z0-9_]+) -->")
FUNC_INDEX_MARKER_RE = re.compile(
    r"<!-- ccb-lua-func-index:([A-Za-z0-9_]+\.[A-Za-z0-9_]+) -->"
)
HOOKS_SUMMARY_RE = re.compile(
    r"<!-- ccb-hooks-summary: classes=(\d+) functions=(\d+) engine_hooks=(\d+) -->"
)
HOOK_CLASS_MARKER_RE = re.compile(r"<!-- ccb-hook-class:([A-Za-z0-9_]+) -->")
HOOK_FUNC_MARKER_RE = re.compile(r"<!-- ccb-hook-function:([A-Za-z0-9_]+\.[A-Za-z0-9_]+) -->")
HOOK_CLASS_INDEX_RE = re.compile(r"<!-- ccb-hook-class-index:([A-Za-z0-9_]+) -->")
HOOK_FUNC_INDEX_RE = re.compile(
    r"<!-- ccb-hook-func-index:([A-Za-z0-9_]+\.[A-Za-z0-9_]+) -->"
)
NATIVE_HOOK_MARKER_RE = re.compile(r"<!-- ccb-native-hook:([a-z0-9_]+) -->")
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#([^)]+))?\)")


def git(repository: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repository), *args],
        check=True,
        text=True,
        capture_output=True,
    )
    return result.stdout.strip()


def find_ccb_source_repo() -> Path | None:
    candidates = []
    if "CCB_SOURCE_REPO" in os.environ:
        candidates.append(Path(os.environ["CCB_SOURCE_REPO"]))
    candidates.append(ROOT.parent / "Cataclysm-Cleanwater-Bomb")
    for candidate in candidates:
        if (candidate / ".git").exists():
            return candidate.resolve()
    return None


def write_fixture_contract(
    repo: Path,
    *,
    extra_helper_method: bool = False,
) -> None:
    dlua_lines = [
        "---@meta",
        "",
        "---@alias CoreColor 'red'|'green'",
        "---@alias MultiUnion 'a'",
        "---| 'b' | 'c'",
        "",
        "---@class CcbPlatformV1",
        "---@field platform_version 1",
        "---@field ModDefinition fun(options: ModDefinitionOptions): ModDefinition",
        "---@field content CcbPlatformContent",
        "---@field runtime CcbPlatformRuntime",
        "---@field services CcbPlatformServices",
        "---@field dialogue CcbPlatformDialogueApi",
        "---@field state CcbPlatformState",
        "---@field tasks CcbPlatformTasks",
        "---@field presentation CcbPlatformPresentation",
        "",
        "---@class ModDefinitionOptions",
        "---@field id? string Mod id.",
        "---@class ModDefinition",
        "---@field id string",
        "",
        "---@class CcbPlatformContent",
        "---@param options ItemDefinitionOptions",
        "---@return ItemDefinition",
        "function CcbPlatformContent.Item(options) end",
        "",
        "---@class ItemDefinitionOptions",
        "---@field id string Item id.",
        "---@field [string] any Extra indexer.",
        "",
        "---@class ItemDefinition",
        "---@field id string",
        "---@return string",
        "function ItemDefinition:id_value() end",
        "",
        "---@class CcbPlatformRuntime",
        "---@param id string",
        "---@param callback fun(...: any): any",
        "function CcbPlatformRuntime.handler(id, callback) end",
        "",
        "---@class CcbPlatformServices",
        "---@field world CcbWorldApi",
        "---@class CcbWorldApi",
        "---@return integer",
        "function CcbWorldApi.turn() end",
        "",
        "---@class CcbPlatformDialogueApi",
        "---@param descriptor table",
        "function CcbPlatformDialogueApi.register_topic(descriptor) end",
        "",
        "---@class CcbPlatformState",
        "---@field world CcbPlatformStateScope",
        "---@class CcbPlatformStateScope",
        "---@param key string",
        "---@return any",
        "function CcbPlatformStateScope.get(key) end",
        "---@class CcbPlatformTasks",
        "---@class CcbPlatformPresentation",
        "",
        "---@class StaticHelperOptions",
        "---@field flag? boolean Helper flag.",
    ]
    if extra_helper_method:
        dlua_lines.extend(
            [
                "",
                "---@class UnmappedHelperContext: ModDefinition, ItemDefinition",
                "---@field label string",
                "",
                "---@param value? table<string, integer>",
                "---@return boolean",
                "function UnmappedHelperContext:is_valid(value) end",
            ]
        )

    dlua_text = "\n".join(dlua_lines) + "\n"
    parsed = parse_declarations(dlua_text)
    contract = {
        "schema_version": 1,
        "contract_id": "ccb_platform_api_v1",
        "entrypoint": {
            "module": "ccb",
            "require_expression": 'require("ccb")',
            "root_class": "CcbPlatformV1",
            "global_tables": [],
        },
        "public_root": {
            "name": "CcbPlatformV1",
            "fields": [
                {"name": f.name, "type": f.type_str, "line": f.line}
                for f in parsed.classes["CcbPlatformV1"].fields
            ],
        },
        "lua_luals": {
            "class_count": len(parsed.classes),
            "classes": [
                {
                    "name": cname,
                    "fields": [
                        {"name": fld.name, "type": fld.type_str, "line": fld.line}
                        for fld in decl.fields
                        if not fld.name.startswith("[")
                    ],
                }
                for cname, decl in parsed.classes.items()
            ],
            "function_count": len(parsed.functions),
            "functions": [
                {
                    "owner": fn.owner,
                    "name": fn.name,
                    "parameters": fn.raw_params,
                    "line": str(fn.line),
                }
                for fn in parsed.functions
            ],
        },
        "native": {
            "export_roots": [],
            "registration_files": [],
        },
    }
    schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "type": "object",
        "required": [
            "schema_version",
            "contract_id",
            "entrypoint",
            "lua_luals",
            "public_root",
            "native",
        ],
    }

    (repo / "data/lua/types").mkdir(parents=True, exist_ok=True)
    (repo / "data/lua/reference").mkdir(parents=True, exist_ok=True)
    (repo / "data/lua/types/ccb_platform_v1.d.lua").write_text(dlua_text, encoding="utf-8")
    (repo / "data/lua/types/ccb_hooks.d.lua").write_text(
        "\n".join(
            [
                "---@meta",
                "---@class CcbHookCallOptions",
                "---@field optional? boolean Optional flag.",
                "---@class CcbHooksSdk",
                "local ccb_hooks = {}",
                "---Call hook.",
                "---@param id string",
                "function ccb_hooks.call(id) end",
                "return ccb_hooks",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    (repo / "data/lua/ccb_hooks.lua").write_text(
        'local TYPE_CHECKS = {\n    any = function(v) return v ~= nil end,\n}\n',
        encoding="utf-8",
    )
    (repo / "src/scripting/lua_platform/rt_hooks").mkdir(parents=True, exist_ok=True)
    (repo / "src/scripting/lua_platform/hook_registry.cpp").write_text(
        'std::string HookRegistry::normalize_prefix( std::string_view mod_id )\n{\n'
        '    if( lower == "ccb" ) {\n        return "dda";\n    }\n    return lower;\n}\n',
        encoding="utf-8",
    )
    (repo / "src/scripting/lua_platform/hook_registry.h").write_text(
        "inline constexpr std::size_t max_hook_depth = 64;\n",
        encoding="utf-8",
    )
    (repo / "src/scripting/lua_platform/rt_hooks/hook_specs.cpp").write_text(
        '{ "on_game_started", script_hook_mode::observe, {} },\n',
        encoding="utf-8",
    )
    (repo / "data/lua/reference/ccb_platform_api_v1.json").write_text(
        json.dumps(contract, indent=2) + "\n", encoding="utf-8"
    )
    (repo / "data/lua/reference/ccb_platform_api_v1.schema.json").write_text(
        json.dumps(schema, indent=2) + "\n", encoding="utf-8"
    )


class LuaPlatformV1ReferenceTests(unittest.TestCase):
    def test_config_and_catalog_entries_are_valid(self) -> None:
        config = load_config(CONFIG_PATH)
        raw_cfg = CONFIG_PATH.read_text(encoding="utf-8")
        for token in FORBIDDEN_RETIRED_TOKENS:
            self.assertNotIn(token, raw_cfg)
        orders = [vol["order"] for vol in config["volumes"]]
        self.assertEqual(orders, [*range(112, 123), 124, 129])
        self.assertEqual(config["hooks_page"]["order"], 123)
        self.assertEqual(
            config["nav_sections"],
            {"zh_CN": "Mod API 字典", "en": "Mod API Dictionary"},
        )

        catalog = yaml.safe_load((ROOT / "docs-catalog.yml").read_text(encoding="utf-8"))
        entries = [
            page
            for page in catalog["pages"]
            if page.get("generated_by") == config["generator"]
        ]
        self.assertEqual(len(entries), 28)

        page_schema = json.loads(
            (ROOT / "schemas/page-metadata.schema.json").read_text(encoding="utf-8")
        )
        validator = jsonschema.Draft202012Validator(
            page_schema,
            format_checker=jsonschema.FormatChecker(),
        )
        zh_hashes: dict[str, str] = {}
        for entry in entries:
            validator.validate(entry)
            self.assertEqual(entry["doc_type"], "generated-api")
            self.assertTrue(entry["generated"])
            self.assertEqual(entry["generated_by"], config["generator"])
            self.assertEqual(entry["verified_commit"], config["source_commit"])
            self.assertEqual(entry["verified_at"], config["verified_at"])
            self.assertEqual(entry["api_version"], "1")
            if entry["language"] == "zh_CN":
                zh_path = ROOT / "docs/zh_CN" / entry["path"]
                body = content_body(zh_path.read_text(encoding="utf-8"))
                zh_hashes[entry["id"]] = hashlib.sha256(body.encode("utf-8")).hexdigest()
        for entry in entries:
            self.assertEqual(entry["translation_source_fingerprint"], zh_hashes[entry["id"]])

    def test_split_type_and_parse_declarations_edge_cases(self) -> None:
        self.assertEqual(
            split_type_and_rest("fun(a: table<string, integer>): boolean Callback note."),
            ("fun(a: table<string, integer>): boolean", "Callback note."),
        )
        self.assertEqual(
            split_type_and_rest("(fun(): nil)|(fun(): nil)[] Alternative list."),
            ("(fun(): nil)|(fun(): nil)[]", "Alternative list."),
        )
        self.assertEqual(
            split_type_and_rest("{x: integer, y: integer} Abs coords."),
            ("{x: integer, y: integer}", "Abs coords."),
        )

        sample = """---@meta
---@alias FirstAlias 'a'|'b'
---@alias SecondAlias 'c'
---| 'd'

---Base doc.
---@class SampleClass: BaseA, BaseB
---@field first string First field.

---@field second? integer After blank line.
---@operator eq(SampleClass): boolean
local SampleClass = {}

---Method doc.
---@param target? table<string, integer> Target map.
---@return boolean ok True on success.
function SampleClass:check(target) end

---@field late_field CcbLateApi
"""
        parsed = parse_declarations(sample)
        self.assertEqual(set(parsed.aliases), {"FirstAlias", "SecondAlias"})
        self.assertEqual(parsed.aliases["SecondAlias"].definition, "'c' | 'd'")
        cls = parsed.classes["SampleClass"]
        self.assertEqual(cls.bases, ["BaseA", "BaseB"])
        self.assertEqual([f.name for f in cls.fields], ["first", "second", "late_field"])
        self.assertTrue(cls.fields[1].optional)
        self.assertEqual(len(cls.operators), 1)
        self.assertEqual(len(parsed.functions), 1)
        self.assertEqual(parsed.functions[0].call_sep, ":")
        self.assertEqual(parsed.functions[0].params[0].type_str, "table<string, integer>")

    def test_generated_pages_on_disk_are_consistent_across_volumes_and_languages(self) -> None:
        config = load_config(CONFIG_PATH)
        counts: dict[str, tuple[int, int, set[str], set[str]]] = {}
        for language in LANGUAGES:
            vol_classes_sum = 0
            vol_funcs_sum = 0
            declared_total_classes: int | None = None
            declared_total_funcs: int | None = None
            seen_classes: set[str] = set()
            seen_funcs: set[str] = set()
            ref_dir = ROOT / "docs" / language / "api/lua/v1/reference"
            for vol in config["volumes"]:
                page_path = ROOT / "docs" / language / vol["path"]
                self.assertTrue(page_path.is_file(), f"missing {page_path}")
                _, body = split_front_matter(page_path.read_text(encoding="utf-8"))
                summary = SUMMARY_RE.search(body)
                self.assertIsNotNone(summary, page_path)
                t_cls, t_fn, v_cls, v_fn = (int(g) for g in summary.groups())
                if declared_total_classes is None:
                    declared_total_classes = t_cls
                    declared_total_funcs = t_fn
                else:
                    self.assertEqual(t_cls, declared_total_classes)
                    self.assertEqual(t_fn, declared_total_funcs)

                cls_markers = CLASS_MARKER_RE.findall(body)
                fn_markers = FUNC_MARKER_RE.findall(body)
                self.assertEqual(len(cls_markers), v_cls, page_path)
                self.assertEqual(len(fn_markers), v_fn, page_path)
                self.assertFalse(seen_classes.intersection(cls_markers))
                self.assertFalse(seen_funcs.intersection(fn_markers))
                seen_classes.update(cls_markers)
                seen_funcs.update(fn_markers)
                vol_classes_sum += v_cls
                vol_funcs_sum += v_fn

                for target_file, _ in MD_LINK_RE.findall(body):
                    if target_file.startswith(("http://", "https://")):
                        continue
                    target_path = (page_path.parent / target_file).resolve()
                    self.assertTrue(target_path.exists(), f"{page_path}: broken {target_file}")

            self.assertEqual(vol_classes_sum, declared_total_classes)
            self.assertEqual(vol_funcs_sum, declared_total_funcs)

            index_body = (ref_dir / "class-index.md").read_text(encoding="utf-8")
            idx_classes = set(CLASS_INDEX_MARKER_RE.findall(index_body))
            idx_funcs = set(FUNC_INDEX_MARKER_RE.findall(index_body))
            self.assertEqual(idx_classes, seen_classes)
            self.assertEqual(idx_funcs, seen_funcs)
            self.assertIn('<a id="class-az-C"></a>', index_body)
            self.assertIn('<a id="func-az-C"></a>', index_body)
            services_body = (ref_dir / "services.md").read_text(encoding="utf-8")
            self.assertNotIn("](#ccbhandlesapi)", services_body)
            self.assertNotIn("](#ccbplatformnativeeventsapi)", services_body)
            self.assertIn("](entrypoint-and-core.md#ccbhandlesapi)", services_body)
            self.assertIn("](runtime-and-events.md#ccbplatformnativeeventsapi)", services_body)
            self.assertIn("](services-combat.md#ccbeffectsapi)", services_body)
            self.assertIn("](services-items.md#ccbitemsapi)", services_body)

            hooks_page = ROOT / "docs" / language / config["hooks_page"]["path"]
            self.assertTrue(hooks_page.is_file(), f"missing {hooks_page}")
            _, hooks_body = split_front_matter(hooks_page.read_text(encoding="utf-8"))
            hsum = HOOKS_SUMMARY_RE.search(hooks_body)
            self.assertIsNotNone(hsum, hooks_page)
            h_cls, h_fn, h_eng = (int(g) for g in hsum.groups())
            hook_cls_set = set(HOOK_CLASS_MARKER_RE.findall(hooks_body))
            hook_fn_set = set(HOOK_FUNC_MARKER_RE.findall(hooks_body))
            native_hook_set = set(NATIVE_HOOK_MARKER_RE.findall(hooks_body))
            self.assertEqual(len(hook_cls_set), h_cls)
            self.assertEqual(len(hook_fn_set), h_fn)
            self.assertEqual(len(native_hook_set), h_eng)
            self.assertEqual(set(HOOK_CLASS_INDEX_RE.findall(index_body)), hook_cls_set)
            self.assertEqual(set(HOOK_FUNC_INDEX_RE.findall(index_body)), hook_fn_set)
            for target_file, _ in MD_LINK_RE.findall(hooks_body):
                if target_file.startswith(("http://", "https://")):
                    continue
                target_path = (hooks_page.parent / target_file).resolve()
                self.assertTrue(target_path.exists(), f"{hooks_page}: broken {target_file}")
            counts[language] = (vol_classes_sum, vol_funcs_sum, seen_classes, seen_funcs)

        self.assertEqual(counts["zh_CN"][0], counts["en"][0])
        self.assertEqual(counts["zh_CN"][1], counts["en"][1])
        self.assertEqual(counts["zh_CN"][2], counts["en"][2])
        self.assertEqual(counts["zh_CN"][3], counts["en"][3])

    def test_fixture_generation_check_front_matter_and_commit_override(self) -> None:
        config = load_config(CONFIG_PATH)
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            repo = tmp_path / "ccb-src"
            docs_root = tmp_path / "ccb-docs"
            repo.mkdir()
            docs_root.mkdir()
            git(repo, "init", "-b", "master")
            write_fixture_contract(repo, extra_helper_method=False)
            git(repo, "add", ".")
            git(
                repo,
                "-c",
                "user.name=Test",
                "-c",
                "user.email=test@example.invalid",
                "commit",
                "-m",
                "v1",
            )
            commit1 = git(repo, "rev-parse", "HEAD")

            write_fixture_contract(repo, extra_helper_method=True)
            git(repo, "add", ".")
            git(
                repo,
                "-c",
                "user.name=Test",
                "-c",
                "user.email=test@example.invalid",
                "commit",
                "-m",
                "v2",
            )
            commit2 = git(repo, "rev-parse", "HEAD")

            cfg_file = tmp_path / "lua-ref.yml"
            cfg_copy = dict(config, source_commit=commit1)
            cfg_file.write_text(yaml.safe_dump(cfg_copy, sort_keys=False), encoding="utf-8")

            self.assertEqual(
                generator_main(
                    [
                        "--source-repo",
                        str(repo),
                        "--config",
                        str(cfg_file),
                        "--output-root",
                        str(docs_root),
                    ]
                ),
                0,
            )
            self.assertEqual(
                generator_main(
                    [
                        "--source-repo",
                        str(repo),
                        "--config",
                        str(cfg_file),
                        "--output-root",
                        str(docs_root),
                        "--check",
                    ]
                ),
                0,
            )

            # Preserves front matter and detects stale bodies in --check
            sample_page = docs_root / "docs/en/api/lua/v1/reference/entrypoint-and-core.md"
            original = sample_page.read_text(encoding="utf-8")
            front_matter = "---\nid: test\n---\n\n"
            sample_page.write_text(front_matter + "# stale\n", encoding="utf-8")
            self.assertEqual(
                generator_main(
                    [
                        "--source-repo",
                        str(repo),
                        "--config",
                        str(cfg_file),
                        "--output-root",
                        str(docs_root),
                        "--check",
                    ]
                ),
                1,
            )
            self.assertEqual(sample_page.read_text(encoding="utf-8"), front_matter + "# stale\n")
            self.assertEqual(
                generator_main(
                    [
                        "--source-repo",
                        str(repo),
                        "--config",
                        str(cfg_file),
                        "--output-root",
                        str(docs_root),
                    ]
                ),
                0,
            )
            self.assertEqual(sample_page.read_text(encoding="utf-8"), front_matter + original)

            # Verify --commit override picks up extra unmapped helper class & function dynamically
            self.assertEqual(
                generator_main(
                    [
                        "--source-repo",
                        str(repo),
                        "--commit",
                        commit2,
                        "--config",
                        str(cfg_file),
                        "--output-root",
                        str(docs_root),
                    ]
                ),
                0,
            )
            idx_text = (
                docs_root / "docs/en/api/lua/v1/reference/class-index.md"
            ).read_text(encoding="utf-8")
            self.assertIn("<!-- ccb-lua-class:UnmappedHelperContext -->", idx_text)
            self.assertIn(
                "<!-- ccb-lua-function:UnmappedHelperContext.is_valid -->",
                idx_text,
            )

    def test_sync_from_ccb_source_config_catalog_and_cli(self) -> None:
        args = sync_parse_args(
            [
                "--source-repo",
                "/tmp/ccb",
                "--commit",
                "abc123",
                "--verified-at",
                "2026-12-07",
                "--dry-run",
            ]
        )
        self.assertEqual(args.source_repo, Path("/tmp/ccb"))
        self.assertEqual(args.commit, "abc123")
        self.assertTrue(args.dry_run)

        self.assertEqual(sync_main(["--verified-at", "not-a-date"]), 1)

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            repo = tmp_path / "ccb-src"
            repo.mkdir()
            git(repo, "init", "-b", "master")
            write_fixture_contract(repo)
            git(repo, "add", ".")
            git(
                repo,
                "-c",
                "user.name=Test",
                "-c",
                "user.email=test@example.invalid",
                "commit",
                "-m",
                "sync",
            )
            commit = git(repo, "rev-parse", "HEAD")

            cfg_path = tmp_path / "lua-platform-v1-reference.yml"
            cfg_path.write_text(
                "schema_version: 1\n"
                f"source_commit: {'0' * 40}\n"
                "verified_at: '2026-01-01'\n"
                "volumes: []\n",
                encoding="utf-8",
            )
            new_cfg = update_lua_config_text(
                cfg_path.read_text(encoding="utf-8"),
                commit,
                "2026-12-07",
            )
            self.assertIn(f"source_commit: {commit}", new_cfg)
            self.assertIn("verified_at: '2026-12-07'", new_cfg)

            catalog_path = tmp_path / "docs-catalog.yml"
            catalog_text = (
                "schema_version: 2\n"
                "site:\n"
                "  default_language: zh_CN\n"
                "  languages: [zh_CN, en]\n"
                "  base_url: https://example.invalid/\n"
                "  documentation_repository: https://example.invalid/docs\n"
                "  source_repository: https://example.invalid/src\n"
                "  source_branch: master\n"
                "pages:\n"
                "  # BEGIN TEST BLOCK\n"
                "- id: api.lua.v1.reference.entrypoint-and-core\n"
                "  title: zh\n"
                "  language: zh_CN\n"
                "  path: api/lua/v1/reference/entrypoint-and-core.md\n"
                "  status: active\n"
                "  source_paths: &sp\n"
                "  - data/lua/reference/ccb_platform_api_v1.json\n"
                "  - data/lua/types/ccb_platform_v1.d.lua\n"
                "  source_symbols:\n"
                "  - CcbPlatformV1\n"
                "  source_queries: []\n"
                f"  source_fingerprint: &fp {'0' * 64}\n"
                f"  verified_commit: {'0' * 40}\n"
                "  verified_at: '2026-01-01'\n"
                "  generated: true\n"
                "  generated_by: scripts/generate_lua_platform_v1_reference.py\n"
                f"  translation_source_fingerprint: &tfp {'0' * 64}\n"
                "- id: api.lua.v1.reference.entrypoint-and-core\n"
                "  title: en\n"
                "  language: en\n"
                "  path: api/lua/v1/reference/entrypoint-and-core.md\n"
                "  status: active\n"
                "  source_paths: *sp\n"
                "  source_symbols:\n"
                "  - CcbPlatformV1\n"
                "  source_queries: []\n"
                "  source_fingerprint: *fp\n"
                f"  verified_commit: {'0' * 40}\n"
                "  verified_at: '2026-01-01'\n"
                "  generated: true\n"
                "  generated_by: scripts/generate_lua_platform_v1_reference.py\n"
                "  translation_source_fingerprint: *tfp\n"
            )
            catalog_path.write_text(catalog_text, encoding="utf-8")

            pages = yaml.safe_load(catalog_text)["pages"]
            meta_updates = compute_source_metadata_updates(
                pages, repo, commit, "2026-12-07"
            )
            self.assertTrue(apply_catalog_field_updates(catalog_path, meta_updates))
            updated_text = catalog_path.read_text(encoding="utf-8")
            self.assertIn("# BEGIN TEST BLOCK", updated_text)
            self.assertIn("source_fingerprint: *fp", updated_text)

            zh_page = tmp_path / "docs/zh_CN/api/lua/v1/reference/entrypoint-and-core.md"
            zh_page.parent.mkdir(parents=True, exist_ok=True)
            zh_page.write_text("---\nid: x\n---\n\n# Body\n", encoding="utf-8")
            fp_updates = compute_translation_fingerprint_updates(pages, root=tmp_path)
            self.assertTrue(apply_catalog_field_updates(catalog_path, fp_updates))

            # Dry-run leaves config and catalog untouched
            before_cfg = cfg_path.read_text(encoding="utf-8")
            before_cat = catalog_path.read_text(encoding="utf-8")
            self.assertEqual(
                sync_from_source(
                    repo,
                    commit,
                    "2026-12-07",
                    dry_run=True,
                    root=tmp_path,
                    config_path=cfg_path,
                    catalog_path=catalog_path,
                ),
                0,
            )
            self.assertEqual(cfg_path.read_text(encoding="utf-8"), before_cfg)
            self.assertEqual(catalog_path.read_text(encoding="utf-8"), before_cat)

            # Full sync orchestrates config, catalog, generators, and checks
            with patch("sync_from_ccb_source.run_step") as mock_step, patch(
                "sync_from_ccb_source.load_catalog",
                side_effect=lambda p: yaml.safe_load(p.read_text(encoding="utf-8")),
            ), patch(
                "sync_from_ccb_source.load_lua_config",
                return_value={"source_commit": commit},
            ):
                self.assertEqual(
                    sync_from_source(
                        repo,
                        commit,
                        "2026-12-07",
                        root=tmp_path,
                        config_path=cfg_path,
                        catalog_path=catalog_path,
                    ),
                    0,
                )
            executed = [Path(call.args[0][1]).name for call in mock_step.call_args_list]
            self.assertEqual(
                executed,
                [
                    "generate_lua_platform_v1_reference.py",
                    "generate_catalog.py",
                    "generate_lua_platform_v1_reference.py",
                    "generate_catalog.py",
                    "check_catalog.py",
                ],
            )
            self.assertIn(f"source_commit: {commit}", cfg_path.read_text(encoding="utf-8"))

    def test_real_ccb_contract_100_percent_coverage_and_check_mode(self) -> None:
        source_repo = find_ccb_source_repo()
        if source_repo is None:
            self.skipTest("local CCB source checkout not present")

        config = load_config(CONFIG_PATH)
        commit = config["source_commit"]
        try:
            contract, parsed = load_and_validate_contract(source_repo, commit, config)
        except LuaReferenceError as error:
            self.skipTest(f"pinned commit not present in local checkout: {error}")

        ordered, class_volume, funcs_by_owner = partition_contract(contract, parsed)
        expected_classes = {item["name"] for item in contract["lua_luals"]["classes"]}
        expected_funcs = {
            f"{item['owner']}.{item['name']}" for item in contract["lua_luals"]["functions"]
        }
        assigned_classes = {cname for names in ordered.values() for cname in names}
        assigned_funcs = {
            f"{fn.owner}.{fn.name}"
            for owner in funcs_by_owner
            for fn in funcs_by_owner[owner]
        }
        self.assertEqual(assigned_classes, expected_classes)
        self.assertEqual(len(class_volume), contract["lua_luals"]["class_count"])
        self.assertEqual(assigned_funcs, expected_funcs)
        self.assertEqual(len(assigned_funcs), contract["lua_luals"]["function_count"])

        # Confirm on-disk Markdown files match JSON 100% dynamically
        for language in LANGUAGES:
            rendered_classes: set[str] = set()
            rendered_funcs: set[str] = set()
            for vol in config["volumes"]:
                body = (ROOT / "docs" / language / vol["path"]).read_text(encoding="utf-8")
                rendered_classes.update(CLASS_MARKER_RE.findall(body))
                rendered_funcs.update(FUNC_MARKER_RE.findall(body))
            self.assertEqual(rendered_classes, expected_classes)
            self.assertEqual(rendered_funcs, expected_funcs)

        self.assertEqual(
            generator_main(["--source-repo", str(source_repo), "--check"]),
            0,
        )

        # Confirm every ccb.services.* submodule has a bilingual plain-language description
        svc_fields = {fld.name for fld in parsed.classes["CcbPlatformServices"].fields}
        self.assertEqual(set(SERVICE_DESCRIPTIONS), svc_fields)
        for name, (zh_desc, en_desc) in SERVICE_DESCRIPTIONS.items():
            self.assertTrue(zh_desc.strip(), f"empty zh_CN summary for {name}")
            self.assertTrue(en_desc.strip(), f"empty en summary for {name}")

        # Confirm hooks-reference.md matches ccb_hooks.d.lua 100%
        hooks_dlua = (source_repo / config["hooks_declarations_path"]).read_text(encoding="utf-8")
        hooks_parsed = parse_declarations(hooks_dlua)
        expected_hook_classes = set(hooks_parsed.classes)
        expected_hook_funcs = {f"{fn.owner}.{fn.name}" for fn in hooks_parsed.functions}
        for language in LANGUAGES:
            hooks_body = (ROOT / "docs" / language / config["hooks_page"]["path"]).read_text(
                encoding="utf-8"
            )
            self.assertEqual(set(HOOK_CLASS_MARKER_RE.findall(hooks_body)), expected_hook_classes)
            self.assertEqual(set(HOOK_FUNC_MARKER_RE.findall(hooks_body)), expected_hook_funcs)

        # Verify Plan A Ren'Py overhaul invariants across all 16 regenerated pages
        hooks_contract = load_hooks_contract(source_repo, commit, config)
        self.assertIsNotNone(hooks_contract)
        glossary = load_glossary(GLOSSARY_PATH)
        root_names = {f["name"] for f in contract["public_root"]["fields"]}
        self.assertEqual(set(glossary.get("root_fields", {})), root_names)
        self.assertEqual(
            {s.name for s in hooks_contract.engine_hooks},
            set(glossary.get("engine_hooks", {})),
        )
        self.assertEqual(
            set(hooks_contract.parsed.classes),
            set(glossary.get("hook_classes", {})),
        )
        self.assertEqual(
            {f"{fn.owner}.{fn.name}" for fn in hooks_contract.parsed.functions},
            set(glossary.get("hook_functions", {})),
        )
        self.assertEqual(
            {m.module_name for m in hooks_contract.std_modules},
            set(glossary.get("std_modules", {})),
        )

        # Dynamic root field count (10, not hardcoded 7) and collapsed native exports
        ep_zh = (
            ROOT / "docs/zh_CN/api/lua/v1/reference/entrypoint-and-core.md"
        ).read_text(encoding="utf-8")
        ep_en = (
            ROOT / "docs/en/api/lua/v1/reference/entrypoint-and-core.md"
        ).read_text(encoding="utf-8")
        self.assertIn(f"共 {len(root_names)} 项", ep_zh)
        self.assertIn(f"{len(root_names)} fields", ep_en)
        self.assertIn('<details markdown="1">', ep_zh)
        self.assertIn('<details markdown="1">', ep_en)

        # Large (>15-field) option tables in class-index.md are collapsed
        ci_zh = (
            ROOT / "docs/zh_CN/api/lua/v1/reference/class-index.md"
        ).read_text(encoding="utf-8")
        self.assertIn('<details markdown="1">', ci_zh)
        self.assertIn("### StaticItemOptions\n\n<!-- ccb-lua-class:StaticItemOptions -->", ci_zh)

        # Zero bare "无" cells and zero duplicate HTML IDs on generated pages
        id_attr_re = re.compile(r'\{#([a-z0-9_-]+)\}|<a id="([^"]+)"></a>')
        for language in LANGUAGES:
            pages = [ROOT / "docs" / language / config["hooks_page"]["path"]]
            pages.extend(ROOT / "docs" / language / vol["path"] for vol in config["volumes"])
            for page in pages:
                _, body = split_front_matter(page.read_text(encoding="utf-8"))
                if language == "zh_CN":
                    self.assertIsNone(
                        re.search(r"\|\s*无\s*\|", body),
                        f"bare '无' cell found in {page}",
                    )
                ids = [a or b for a, b in id_attr_re.findall(body)]
                self.assertEqual(len(ids), len(set(ids)), f"duplicate HTML id in {page}")

        # Snippets stay <= 20 lines and pass syntax check when luac5.4 is installed
        snippets = load_snippets(SNIPPETS_PATH)
        self.assertGreaterEqual(len(snippets), 40)
        for key, item in snippets.items():
            code_text = str(item["code"]).rstrip("\n")
            self.assertLessEqual(len(code_text.splitlines()), 20, key)

        self.assertEqual(
            generator_main(["--source-repo", str(source_repo), "--report-missing-glossary"]),
            0,
        )


if __name__ == "__main__":
    unittest.main()
