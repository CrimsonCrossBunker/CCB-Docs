# Post-Phase-7 Main-Repo Handover Checklist

Execute these steps **after** the Phase 7 refactor merges into `Cataclysm-Cleanwater-Bomb` (`master`).
Paths below assume sibling checkouts:

```sh
CCB_REPO="/home/zhgpicg/GAME_DEV/Cataclysm-Cleanwater-Bomb"
DOCS_REPO="/home/zhgpicg/GAME_DEV/CCB-Docs"
```

> **Safety invariants**: Never scan, read, index, stage, or modify `obj-lua/` or `tests/obj-lua/`. Run `uv` / Python validation commands serially.

---

## Step 0: Verify Preconditions

```sh
git -C "$CCB_REPO" status -sb
MERGED_SHA="$(git -C "$CCB_REPO" rev-parse HEAD)"
echo "Merged CCB commit: $MERGED_SHA"
git -C "$DOCS_REPO" status -sb
```

Confirm `"$CCB_REPO"` is on clean merged `master` (`HEAD == $MERGED_SHA`) and `"$DOCS_REPO"` contains the finalized `feat/ccb-docs-v1-modern-overhaul` changes (`reports/main-repo-handover/` and `scripts/sync_from_ccb_source.py`).

---

## Step 1: Deploy the 5 Drop-In `AGENTS.md` Files

```sh
cp "$DOCS_REPO/reports/main-repo-handover/AGENTS.md"               "$CCB_REPO/AGENTS.md"
cp "$DOCS_REPO/reports/main-repo-handover/src/AGENTS.md"           "$CCB_REPO/src/AGENTS.md"
cp "$DOCS_REPO/reports/main-repo-handover/tests/AGENTS.md"         "$CCB_REPO/tests/AGENTS.md"
cp "$DOCS_REPO/reports/main-repo-handover/tools/AGENTS.md"         "$CCB_REPO/tools/AGENTS.md"
cp "$DOCS_REPO/reports/main-repo-handover/build-scripts/AGENTS.md" "$CCB_REPO/build-scripts/AGENTS.md"

wc -l \
  "$CCB_REPO/AGENTS.md" \
  "$CCB_REPO/src/AGENTS.md" \
  "$CCB_REPO/tests/AGENTS.md" \
  "$CCB_REPO/tools/AGENTS.md" \
  "$CCB_REPO/build-scripts/AGENTS.md"
```

Verify every file is strictly `40–80` lines and check `git -C "$CCB_REPO" diff -- AGENTS.md '*/AGENTS.md'`.

---

## Step 2: Retire Main-Repo `doc/` & Clean Broken EOC/Legacy References

Follow [`MAIN_REPO_DOC_RETIREMENT.md`](MAIN_REPO_DOC_RETIREMENT.md). Preserve **only** `doc/cataclysm.6`, `doc/cataclysm-tiles.6`, and `doc/CHANGELOG_GUIDELINES.md`.

### 2.1 Remove Dead EOC, Obsolete Build, Pre-Refactor C++, and Design-Archive Files

```sh
git -C "$CCB_REPO" rm -f \
  doc/JSON/EFFECT_ON_CONDITION.md \
  doc/JSON/NPCs.md \
  doc/c++/COMPILING.md \
  doc/c++/COMPILING-CMAKE.md \
  doc/c++/COMPILING-CMAKE-VCPKG.md \
  doc/c++/COMPILING-VS-VCPKG.md \
  doc/c++/COMPILING-MSYS.md \
  doc/c++/COMPILING-DEVCONTAINER.md \
  doc/c++/COMPILING-CYGWIN.md \
  doc/c++/COMPILING-FLATPAK.md \
  doc/c++/COMPILER_SUPPORT.md \
  doc/c++/CODE_STYLE.md \
  doc/c++/DEVELOPER_TOOLING.md \
  doc/c++/JSON_INTERFACE.md \
  doc/c++/PERFORMANCE.md \
  doc/c++/POINTS_COORDINATES.md \
  doc/c++/TESTING.md \
  doc/PLAYER_ACTIVITY.md \
  doc/TESTING_YOUR_CHANGES.md \
  doc/development_process.md \
  doc/HOW_YOU_CAN_HELP.md \
  doc/DEVELOPER_FAQ.md \
  doc/reviewing_PR_guide.md \
  doc/RELEASE_DIFF.md \
  doc/RELEASE_PROCESS.md \
  doc/img/Devcontainer-*.png
```

### 2.2 Archive/Remove Remaining Retired `doc/` Trees

After migrating any needed images from `doc/img/autotile_*.svg` and `doc/img/translating-*.png` into `CCB-Docs`:

```sh
git -C "$CCB_REPO" rm -rf \
  doc/JSON \
  doc/design-balance-lore \
  doc/user-guides \
  doc/firearm_stats \
  doc/c++/performance-results \
  doc/img

git -C "$CCB_REPO" rm -f \
  doc/ASCII_ART.md \
  doc/Blank_Building_Template.txt \
  doc/FREQUENTLY_MADE_SUGGESTIONS.md \
  doc/GUN_NAMING_AND_INCLUSION.md \
  doc/HOWTO_MASSAGE_MA_GUN_DATA.md \
  doc/IN_REPO_MODS.md \
  doc/ISSUE_TRIAGE.md \
  doc/MANUAL_OF_STYLE.md \
  doc/MODDING.md \
  doc/MOD_COMPATIBILITY.md \
  doc/SOUNDPACKS.md \
  doc/TILESET.md \
  doc/TRANSLATING.md \
  doc/TRANSLATING_MOD.md \
  doc/USER_INTERFACE_AND_ACCESSIBILITY.md \
  doc/WIDGETS.md \
  doc/unicode_chars_palette.txt
```

> **Note on `GOVERNANCE.md` legacy-path policy**: If a maintainer elects to retain permanent 6-line moved-stubs for external backlinks instead of full deletion, strip the old pre-refactor bodies and point `doc/JSON/EFFECT_ON_CONDITION.md` -> `api/lua/v1/overview/` and `doc/JSON/NPCs.md` -> `api/lua/v1/cookbook/dialogue-and-missions/`.

### 2.3 Update Main-Repo Metadata, Tooling & Workflows Coupled to Retired `doc/` / EOC

Before committing `doc/` removal in `"$CCB_REPO"`, update these main-repo files so CI stays green:

1. **`doc/migration/` & `tools/agent/generate_markdown_inventory.py` / `check_project_metadata.py`**: Retire `doc/migration/` (`git -C "$CCB_REPO" rm -rf doc/migration`) together with removing `markdown-inventory` / `documentation-registry` / `migration-batches` checks from `ai/generated-files.yml`, `tools/agent/check_project_metadata.py`, and `.github/workflows/agent-context.yml`.
2. **`tools/json_api/generate_contracts.py` & `ai/docs-impact.yml` / `ai/task-router.yml`**: Remove retired `eoc` routes/watches (`eoc-public-contract`, `ccb_eoc_conditions.json`, `ccb_eoc_effects.json`, `doc/JSON/` scans) and point `build-contracts` / `cpp-bug` / `lua-api` to `CCB-Docs` `doc_id`s.
3. **`tools/migrate_lua_first.py` & `tools/test_migrate_lua_first.py`**: Archive/remove one-off migration tools per `tools/AGENTS.md` and remove the `test_migrate_lua_first` step from `.github/workflows/agent-context.yml`.
4. **Stale `doc/` links in build/CI**: Update `.github/workflows/greet-first-time-comment.yml` (`doc/development_process.md` -> `https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/first-contribution/`), `.github/workflows/linter.yml`, `CMakeLists.txt` (`doc/c++/COMPILING-CMAKE.md` / `PERFORMANCE.md` hints), and `Makefile` (`doc/c++/COMPILING.md` hint).

---

## Step 3: Upgrade `tools/agent/build_context_pack.py` to Read `../CCB-Docs/docs/ai/docs-chunks.jsonl`

Extend `tools/agent/build_context_pack.py` so Level 2 context packs automatically hydrate matching `doc_id` chunks from `../CCB-Docs/docs/ai/docs-chunks.jsonl` (without breaking CI when `../CCB-Docs` is absent, and preserving `token_limit` + `benchmark_context_pack.py --check` invariants).

### 3.1 Schema Update (`ai/context-pack.schema.json`)

Add `docs_chunks` as an optional property (do **not** add it to `required` if you want backwards compatibility with older consumers, or add `"docs_chunks"` to `required` and `properties` since `additionalProperties: false` is set):

```json
    "docs_chunks": {
      "type": "array",
      "items": {
        "type": "object",
        "required": [ "id", "language", "heading", "url", "content" ],
        "properties": {
          "id": { "type": "string" },
          "language": { "enum": [ "zh_CN", "en" ] },
          "heading": { "type": "string" },
          "url": { "type": "string" },
          "content": { "type": "string" },
          "truncated": { "type": "boolean" }
        },
        "additionalProperties": false
      }
    }
```

### 3.2 Patch Implementation (`tools/agent/build_context_pack.py`)

Apply these changes to `tools/agent/build_context_pack.py`:

```python
import os

DEFAULT_DOCS_CHUNKS = ROOT.parent / "CCB-Docs/docs/ai/docs-chunks.jsonl"


def resolve_docs_chunks_path(cli_path: Path | None) -> Path | None:
    """Locate sibling CCB-Docs docs-chunks.jsonl cleanly without failing offline CI."""
    if cli_path is not None:
        return cli_path
    env_path = os.environ.get("CCB_DOCS_CHUNKS")
    if env_path:
        return Path(env_path)
    return DEFAULT_DOCS_CHUNKS if DEFAULT_DOCS_CHUNKS.is_file() else None


def load_docs_chunks(
    chunks_path: Path | None,
    doc_ids: list[str],
    language: str = "en",
    max_chunks_per_doc: int = 3,
    max_chars_per_chunk: int = 600,
) -> list[dict]:
    """Read bounded CCB-Docs chunks matching selected documentation_ids."""
    if chunks_path is None or not chunks_path.is_file() or not doc_ids:
        return []
    wanted = set(doc_ids)
    per_doc: dict[str, list[dict]] = {doc_id: [] for doc_id in doc_ids}
    with chunks_path.open("r", encoding="utf-8") as handle:
        for raw in handle:
            line = raw.strip()
            if not line:
                continue
            rec = json.loads(line)
            doc_id = rec.get("id")
            if doc_id not in wanted or rec.get("language") != language:
                continue
            bucket = per_doc[doc_id]
            if len(bucket) >= max_chunks_per_doc:
                continue
            excerpt, was_cut = truncate_linewise(
                rec.get("content", ""), max_chars_per_chunk
            )
            bucket.append(
                {
                    "id": doc_id,
                    "language": rec["language"],
                    "heading": rec.get("heading", ""),
                    "url": rec.get("url", ""),
                    "content": excerpt,
                    "truncated": was_cut,
                }
            )
    selected: list[dict] = []
    for doc_id in doc_ids:
        selected.extend(per_doc[doc_id])
    return selected
```

Integrate into `fit_budget()`, `build_pack()`, `markdown()`, and `parse_args()`:

1. In `parse_args()`: add `--docs-chunks` (`type=Path, default=None`) and `--docs-lang` (`choices=("zh_CN", "en"), default="en"`).
2. In `build_pack(...)`: accept `docs_chunks_path: Path | None = None, docs_lang: str = "en"`, populate `pack["docs_chunks"] = load_docs_chunks(resolve_docs_chunks_path(docs_chunks_path), pack["documentation_ids"], language=docs_lang)`, and pass `pack` into `fit_budget()`.
3. In `fit_budget(...)`: prune `pack["docs_chunks"]` first (popping trailing chunks while `pack["estimated_tokens"] > token_limit and pack["docs_chunks"]`, setting `pack["truncated"] = True`) before pruning `source_paths` / `source_symbols` / `documentation_ids` or truncating `AGENTS.md`. That guarantees `test_small_pack_respects_token_limit` (`--token-limit 1000`) and `benchmark_context_pack.py --check` keep passing even when `../CCB-Docs/docs/ai/docs-chunks.jsonl` is present!
4. In `markdown(pack)`: render `## CCB-Docs Excerpts` with `- [{chunk['id']}] {chunk['heading']} ({chunk['url']})\n{chunk['content']}` when `pack["docs_chunks"]` is non-empty.
5. Add a unit test in `tools/agent/test_context_pack.py` writing a tiny temp `docs-chunks.jsonl` and asserting both `doc_id` filtering and `token_limit` pruning.

---

## Step 4: Run `CCB-Docs` One-Way Sync Against Merged Commit

Run all `CCB-Docs` commands **serially** (one `uv run` process at a time):

```sh
cd "$DOCS_REPO"

# 1. Dry-run preview against the merged CCB commit
uv run python scripts/sync_from_ccb_source.py \
  --source-repo "$CCB_REPO" \
  --commit "$MERGED_SHA" \
  --dry-run

# 2. Execute one-way sync (refreshes Lua Platform v1 + JSON object-type refs,
#    docs-catalog.yml hashes, front matter, llms*.txt, docs-chunks.jsonl)
uv run python scripts/sync_from_ccb_source.py \
  --source-repo "$CCB_REPO" \
  --commit "$MERGED_SHA" \
  --verified-at "$(date +%F)"

# 3. Verify all CCB-Docs gates cleanly
uv run python scripts/sync_from_ccb_source.py \
  --source-repo "$CCB_REPO" \
  --commit "$MERGED_SHA" \
  --check
uv run python scripts/generate_retired_lua_pages.py --check
uv run python scripts/generate_catalog.py --check
uv run python scripts/check_catalog.py --source-repo "$CCB_REPO"
uv run python scripts/check_examples.py
uv run python -m unittest discover -s tests -p 'test_*.py'
uv run python scripts/check_maintenance_workflows.py
uv run flake8 --max-line-length=100 scripts tests
uv run python scripts/build_site.py --strict --include-drafts --offline-archive artifacts/ccb-docs-offline.zip
uv run python scripts/check_links.py --site-dir site --critical
uv run python scripts/check_site_quality.py --site-dir site
uv run python scripts/check_search.py --site-dir site
```

> Note: If non-generated active pages (such as `contributing/*`, `architecture/*`, `build/*`, `validation/*`) changed in the merged Phase 7 PR beyond generated contracts, review their `source_paths` / `source_fingerprint` via `uv run python scripts/generate_maintenance_reports.py docs-coverage --source-repo "$CCB_REPO" --target-ref "$MERGED_SHA"`.

---

## Step 5: Final Main-Repo Post-Handover Verification

Inside `"$CCB_REPO"` (after deploying the 5 `AGENTS.md` files, retiring `doc/`, and patching `build_context_pack.py`):

```sh
cd "$CCB_REPO"
python3 tools/agent/check_arch_boundaries.py --check
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_include_hygiene.py --manifest-only
python3 tools/agent/check_refactor_completion.py --wp
python3 tools/agent/benchmark_context_pack.py --check
python3 tools/agent/build_context_pack.py --task-id repository-navigation --file AGENTS.md --token-limit 2000 --format markdown
python3 tools/agent/check_project_metadata.py
python3 -m unittest discover -s tools/agent -p 'test_*.py'
cmake -S tests/standalone -B out/standalone
cmake --build out/standalone --parallel
ctest --test-dir out/standalone --output-on-failure
```

After human review of both repository diffs by the named **Responsible human**, commit and push cleanly in each repository.
