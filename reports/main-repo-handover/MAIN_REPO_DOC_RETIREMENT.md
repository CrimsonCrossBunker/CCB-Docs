# Main Repository `doc/` Retirement & Migration Mapping

- **Authoritative source snapshot**: `Cataclysm-Cleanwater-Bomb` commit `3f9787e8f742d65abf6a85a51a6e99ac7bec5f31`
- **Total tracked files under `doc/`**: **187** (excluding build caches; `obj-lua/` is strictly forbidden)
- **Target policy**: No new prose under `doc/`. Preserve only Unix manpages and the PR changelog specification; retire dead EOC, obsolete pre-`CMakePresets.json` build guides, and pre-refactor root-`src/` C++ prose, and route all developer/modding documentation to `CCB-Docs` (`docs/llms.txt` & `docs/ai/docs-chunks.jsonl` by `doc_id`).

---

## 1. Summary Accounting (All 187 Files)

| Directory / Group | File Count | Primary Action | Destination / Notes |
| --- | ---: | --- | --- |
| `doc/` root (preserved manpages + changelog spec) | 3 | **PRESERVE** | Keep `cataclysm.6`, `cataclysm-tiles.6`, `CHANGELOG_GUIDELINES.md` in repo |
| `doc/` root (retired Markdown guides & `.txt` templates) | 25 | **RETIRE / REMOVE** | Replace/redirect to `CCB-Docs` `doc_id`s (23 `.md`, 2 `.txt`) |
| `doc/JSON/` (dead EOC & NPC/dialogue EOC docs) | 2 | **DELETE_DEAD / ARCHIVE_STUB** | `EFFECT_ON_CONDITION.md`, `NPCs.md` -> `api.lua.platform-v1.overview` / cookbooks |
| `doc/JSON/` & `JSON_Mapping_Guides/` (legacy JSON specs) | 44 | **RETIRE_BODY / STUB** | Route to `json.overview`, `json.inheritance-copy-from`, `json.validation`, `reference.json-object-types`, or `api.lua.platform-v1.cookbook.*` |
| `doc/c++/` root (old build & pre-refactor C++ prose) | 15 | **DELETE_DEAD / STUB** | Route to `build.overview`, `platforms.*`, `contributing.core-dev-guide`, `validation.*`, `architecture.*` |
| `doc/c++/performance-results/` (Oct 2026 `.json` runs) | 44 | **ARCHIVE_EVIDENCE** | Move to release/benchmark archive or prune after `ai/refactor/perf-baseline.json` consolidation |
| `doc/design-balance-lore/` (18 `.md` + 2 `.ods`) | 20 | **RETIRE / ARCHIVE** | Historical CDDA/CCB design & lore archive (outside `CCB-Docs` AI index) |
| `doc/user-guides/` (`COLOR.md`, `FONT_OPTIONS.md`) | 2 | **RETIRE_BODY / STUB** | `platforms.ui`, `resources.fonts` |
| `doc/img/` (11 Devcontainer PNG + 5 Translating PNG + 3 SVG) | 19 | **DELETE_OBSOLETE / MIGRATE_ASSETS** | Delete 11 dead Devcontainer screenshots; migrate/keep 8 tileset/translation assets only if referenced by `CCB-Docs` |
| `doc/firearm_stats/` (`.sh`, `.sql`, `.in`) | 5 | **ARCHIVE / DELETE** | Legacy firearm balance data-massaging helper scripts |
| `doc/migration/` (inventory/report artifacts) | 8 | **RETIRE_AFTER_CLEANUP** | Retire together with `generate_markdown_inventory.py` after `doc/` removal completes |
| **Total** | **187** | — | **3 preserved, 184 retired / archived / removed** |

> **Pre-deletion CI/Tooling Warning**: At commit `3f9787e8f742d65abf6a85a51a6e99ac7bec5f31`, `.github/workflows/agent-context.yml`, `tools/agent/check_project_metadata.py`, `tools/agent/generate_markdown_inventory.py`, `tools/agent/generate_documentation_registry.py`, `tools/json_api/generate_contracts.py`, and `.github/workflows/greet-first-time-comment.yml` still inspect `doc/` or `doc/migration/`. See [`HANDOVER_CHECKLIST.md`](HANDOVER_CHECKLIST.md) for updating those hooks before deleting tracked files, or keep lightweight 6-line moved-stubs where `GOVERNANCE.md` URL stability is desired.

---

## 2. Preserved Files in Main Repository (3 Files)

| Path | Reason Preserved | Action |
| --- | --- | --- |
| `doc/cataclysm.6` | Unix manual page (`man` packaging & distribution) | **PRESERVE** (update CLI flags if `--verify-only`/`ccb_headless` diverge) |
| `doc/cataclysm-tiles.6` | Unix manual page for SDL3 graphical build (`cataclysm-tiles`) | **PRESERVE** |
| `doc/CHANGELOG_GUIDELINES.md` | Authoritative changelog categories linked by `.github/pull_request_template.md` | **PRESERVE** |

---

## 3. Dead EOC, Obsolete Build, and Pre-Refactor C++ Docs (Immediate Removal / Moved-Stub Replacement)

### 3.1 Dead EOC & Obsolete Dialogue/EOC Docs (2 Files)

| Main-Repo Path | Why Dead | `CCB-Docs` Replacement `doc_id` | Recommended Action |
| --- | --- | --- | --- |
| `doc/JSON/EFFECT_ON_CONDITION.md` | EOC (`effect_on_condition`) 100% removed from engine; existing stub points to retired `reference/eoc/` | `api.lua.platform-v1.overview`, `api.lua.platform-v1.cookbook.cdda-eoc-migration`, `api.lua.platform-v1.cookbook.active-items-buffs-and-tasks` | **DELETE** (or replace with 6-line moved-stub pointing to `api/lua/v1/overview/`) |
| `doc/JSON/NPCs.md` | Existing stub points to retired `reference/eoc/npcs-and-dialogue/` | `api.lua.platform-v1.cookbook.dialogue-and-missions`, `cpp.creatures` | **DELETE** (or update stub to `api/lua/v1/cookbook/dialogue-and-missions/` & `cpp/creatures/`) |

### 3.2 Obsolete Pre-`CMakePresets.json` Build Docs & Devcontainer Screenshots (9 `.md` + 11 `.png`)

| Main-Repo Path | Why Obsolete | `CCB-Docs` Replacement `doc_id` | Recommended Action |
| --- | --- | --- | --- |
| `doc/c++/COMPILING.md` | References legacy `Makefile`, SDL2, and `CURSES` | `build.overview`, `contributing.core-dev-guide` | **DELETE** (update `Makefile` error hint) |
| `doc/c++/COMPILING-CMAKE.md` | Pre-`CMakePresets.json` manual CMake flags (`CURSES`/`SDL2`) | `build.overview`, `contributing.core-dev-guide` | **DELETE** (update `CMakeLists.txt` status text) |
| `doc/c++/COMPILING-CMAKE-VCPKG.md` | Superseded by `CMakePresets.json` `*-vcpkg` presets | `platforms.msvc`, `build.overview` | **DELETE** |
| `doc/c++/COMPILING-VS-VCPKG.md` | Pre-preset Visual Studio / SDL2 instructions | `platforms.msvc`, `platforms.windows` | **DELETE** |
| `doc/c++/COMPILING-MSYS.md` | Pre-preset MSYS2 / SDL2 instructions | `platforms.msys2`, `platforms.windows` | **DELETE** |
| `doc/c++/COMPILING-DEVCONTAINER.md` | Outdated QT5/Makefile devcontainer walkthrough | `platforms.linux`, `build.overview` | **DELETE** |
| `doc/c++/COMPILING-CYGWIN.md` | Unsupported Cygwin build instructions | `platforms.msys2`, `build.overview` | **DELETE** |
| `doc/c++/COMPILING-FLATPAK.md` | Outdated Flatpak recipe | `build.overview`, `operations.packaging` | **DELETE** |
| `doc/c++/COMPILER_SUPPORT.md` | Old compiler matrix (pre-C++17 / pre-SDL3) | `platforms.matrix` | **DELETE** |
| `doc/img/Devcontainer-*.png` (11 files) | Screenshots for removed `COMPILING-DEVCONTAINER.md` (QT5/Makefile) | — | **DELETE** |

List of the 11 obsolete `doc/img/Devcontainer-*.png` files:
- `doc/img/Devcontainer-Add-User-To-Docker-Group.png`
- `doc/img/Devcontainer-Dockerfile-Changed-Prompt-Click-Rebuild.png`
- `doc/img/Devcontainer-Find-Commented-QT5-Commands-In-Dockerfile.png`
- `doc/img/Devcontainer-Find-Commented-Windows-Commands-In-Dockerfile.png`
- `doc/img/Devcontainer-Make-File-Configs.png`
- `doc/img/Devcontainer-Makefile-Settings-Crosscompile-Windows.png`
- `doc/img/Devcontainer-Re-Open-In-Container.png`
- `doc/img/Devcontainer-Running-Cataclysm-Devcontainer.png`
- `doc/img/Devcontainer-Uncomment-QT5-Part-In-Dockerfile.png`
- `doc/img/Devcontainer-Uncomment-Windows-Part-In-Dockerfile.png`
- `doc/img/Devcontainer-User-Does-Not-Have-Access-Add-To-Group-First.png`

### 3.3 Obsolete Pre-Refactor Root-`src/` C++ & Process Docs (14 `.md`)

| Main-Repo Path | Why Obsolete | `CCB-Docs` Replacement `doc_id` | Recommended Action |
| --- | --- | --- | --- |
| `doc/c++/CODE_STYLE.md` | Superseded by `src/AGENTS.md` + AStyle 3.1 CI gate | `contributing.core-dev-guide` | **DELETE** |
| `doc/c++/DEVELOPER_TOOLING.md` | Pre-refactor IDE/tooling prose (update `linter.yml` link too) | `contributing.core-dev-guide`, `contributing.ai-assisted-development` | **DELETE** |
| `doc/c++/JSON_INTERFACE.md` | Describes old monolithic deserialization instead of `component_codec` / `ContentDatabase` | `cpp.save`, `json.overview`, `architecture.design-principles` | **DELETE** |
| `doc/c++/PERFORMANCE.md` | Pre-refactor profiling prose (update `CMakeLists.txt` `TRACY` comment) | `operations.performance-profiling` | **DELETE** |
| `doc/c++/POINTS_COORDINATES.md` | Pre-refactor root `coordinates.h` prose | `cpp.map`, `architecture.subsystems-deep-dive` | **DELETE** |
| `doc/c++/TESTING.md` | Describes old `cata_test`-only workflow without `tests/standalone/` or `ccb_headless` | `validation.testing`, `contributing.core-dev-guide` | **DELETE** |
| `doc/PLAYER_ACTIVITY.md` | Pre-`src/activities/` & pre-`ChoiceSpec` activity guide | `cpp.activities` | **DELETE** |
| `doc/TESTING_YOUR_CHANGES.md` | Superseded by 3-tier test pyramid | `validation.testing`, `validation.quickstart` | **DELETE** |
| `doc/development_process.md` | Upstream CDDA process (update `greet-first-time-comment.yml` link) | `getting-started.first-contribution`, `contributing.core-dev-guide` | **DELETE** |
| `doc/HOW_YOU_CAN_HELP.md` | Outdated newcomer guide | `getting-started.first-contribution` | **DELETE** |
| `doc/DEVELOPER_FAQ.md` | Outdated `avatar` / `g->` / `make` FAQ | `getting-started.common-tasks` | **DELETE** |
| `doc/reviewing_PR_guide.md` | Pre-`Responsible human` review guide | `contributing.responsible-human`, `contributing.ai-assisted-development` | **DELETE** |
| `doc/RELEASE_DIFF.md` & `doc/RELEASE_PROCESS.md` | Pre-automation release instructions | `maintenance.releases`, `operations.releases` | **DELETE** |

---

## 4. Legacy JSON Content & Mapgen Docs (`doc/JSON/`, Remaining 44 Files)

All 44 remaining files in `doc/JSON/` already carry `CCB-DOC-MOVED-START` banners (`2026-08-02`) and have been superseded by **Lua Platform v1** for executable behaviour plus `CCB-Docs` `json.*` / `reference.json-object-types` for passive JSON contracts. Remove the legacy bodies (or delete the files once `tools/json_api/generate_contracts.py` stops scanning `doc/JSON/`).

| Group / Files | Count | `CCB-Docs` Replacement `doc_id` | Action |
| --- | ---: | --- | --- |
| **Core JSON System & Tooling**: `JSON_INFO.md`, `JSON_INHERITANCE.md`, `JSON_LOADING_ORDER.md`, `JSON_FLAGS.md`, `JSON_STYLE.md`, `JSON_TOOLS.md`, `OBSOLETION_AND_MIGRATION.md`, `OPTIONS.md`, `HELP_MENU.md` | 9 | `json.overview`, `json.inheritance-copy-from`, `json.validation`, `reference.json-object-types` | **DELETE / STUB** |
| **Items, Crafting & Gear**: `ITEM.md`, `ITEM_CRAFT_AND_DISASSEMBLY.md`, `ITEM_SPAWN.md`, `ARTIFACTS.md`, `GUIDE_COMESTIBLES.md`, `PRACTICE_RECIPES.md`, `PROFICIENCY.md`, `PROFICIENCY_LIST.md`, `VITAMIN.md` | 9 | `api.lua.platform-v1.cookbook.items-and-recipes`, `json.overview`, `reference.json-object-types` | **DELETE / STUB** |
| **Character, Combat, Effects & Magic**: `EFFECTS_JSON.md`, `EXAMINE.md`, `MAGIC.md`, `MARTIALART_JSON.md`, `MUTATIONS.md`, `MOVE_MODE.md`, `CLIMBING.md`, `WOUNDS.md` | 8 | `api.lua.platform-v1.cookbook.active-items-buffs-and-tasks`, `cpp.mutations`, `cpp.effects`, `reference.json-object-types` | **DELETE / STUB** |
| **Monsters, Factions & Missions**: `MONSTERS.md`, `MONSTER_SPECIAL_ATTACKS.md`, `FACTIONS.md`, `FACTION_MISSIONS.md`, `MISSIONS_JSON.md`, `BASECAMP.md` | 6 | `api.lua.platform-v1.cookbook.monsters-and-mapgen`, `api.lua.platform-v1.cookbook.dialogue-and-missions`, `reference.json-object-types` | **DELETE / STUB** |
| **Mapgen, Overmap, Regions & Vehicles**: `MAPGEN.md`, `MAP_SMASHING.md`, `OVERMAP.md`, `REGION_LAYOUT.md`, `REGION_SETTINGS.md`, `TER_FURN_TRANSFORM.md`, `VEHICLES_JSON.md`, `WEATHER_TYPE.md`, `DIMENSIONS.md`, `JSON_Mapping_Guides/Guide_for_beginning_mapgen.md`, `JSON_Mapping_Guides/Guide_for_intermediate_mapgen.md`, `JSON_Mapping_Guides/JSON_ROOF_MAPGEN.md` | 12 | `api.lua.platform-v1.cookbook.monsters-and-mapgen`, `cpp.mapgen`, `cpp.overmap`, `cpp.vehicles`, `reference.json-object-types` | **DELETE / STUB** |

---

## 5. Remaining Root `doc/`, Modding, Assets, UI & Design/Lore (39 Files)

### 5.1 Root Modding, Asset, Localization & Style Markdown (15 `.md` + 2 `.txt`)

| Main-Repo Path | `CCB-Docs` Replacement `doc_id` | Action |
| --- | --- | --- |
| `doc/MODDING.md`, `doc/IN_REPO_MODS.md` | `api.lua.platform-v1.overview`, `compatibility.mods` | **DELETE / STUB** |
| `doc/MOD_COMPATIBILITY.md` | `compatibility.mods` | **DELETE / STUB** |
| `doc/TILESET.md` | `resources.tiles` | **DELETE / STUB** |
| `doc/SOUNDPACKS.md` | `resources.sound` | **DELETE / STUB** |
| `doc/TRANSLATING.md`, `doc/TRANSLATING_MOD.md` | `resources.translation`, `cpp.localization` | **DELETE / STUB** |
| `doc/WIDGETS.md`, `doc/USER_INTERFACE_AND_ACCESSIBILITY.md` | `platforms.ui`, `resources.fonts` | **DELETE / STUB** |
| `doc/ASCII_ART.md`, `doc/GUN_NAMING_AND_INCLUSION.md`, `doc/MANUAL_OF_STYLE.md` | `json.overview` (content guidelines / `CCB-Docs` content rules) | **DELETE / STUB** |
| `doc/ISSUE_TRIAGE.md`, `doc/FREQUENTLY_MADE_SUGGESTIONS.md`, `doc/HOWTO_MASSAGE_MA_GUN_DATA.md` | `getting-started.first-contribution` / historical archive | **DELETE / ARCHIVE** |
| `doc/Blank_Building_Template.txt`, `doc/unicode_chars_palette.txt` | Optional static mapgen/tileset author helper (`resources.tiles` / `api.lua.platform-v1.cookbook.monsters-and-mapgen`) | **DELETE or MOVE to `tools/`** |

### 5.2 User Guides (`doc/user-guides/`, 2 Files)

| Main-Repo Path | `CCB-Docs` Replacement `doc_id` | Action |
| --- | --- | --- |
| `doc/user-guides/COLOR.md` | `platforms.ui` | **DELETE / STUB** |
| `doc/user-guides/FONT_OPTIONS.md` | `resources.fonts` | **DELETE / STUB** |

### 5.3 Design, Balance & Lore Archive (`doc/design-balance-lore/`, 20 Files)

All 18 `.md` files (`ARMOR_BALANCE_AND_DESIGN.md`, `CONSTRUCTION_BALANCE.md`, `GAME_BALANCE.md`, `LORE_FAQ.md`, `PORTAL_STORM_BALANCE_AND_DESIGN.md`, `POSTAPOC_PRICE_GUIDE.md`, `STEEL_CRAFTING.md`, `VARIANTS.md`, `batteries_and_electricity.md`, `design-balance.md`, `design-doc.md`, `design-gameplay.md`, `design-user-experience.md`, `lore-background.md`, `lore-factions.md`, `lore.md`, `melee_weapons/MELEE_BALANCE_SPREADSHEET.md`, `technology.md`) plus 2 `.ods` spreadsheets (`Ranged Ballistic Damage Modifier Calculator.ods`, `melee_weapons/Melee Weapon Evaluation.ods`):
- **Action**: **DELETE / ARCHIVE** out of main-repo active `doc/` (historical upstream design/lore; keep out of `CCB-Docs` AI index; rely on Git history at `3f9787e8` if ever needed).

---

## 6. Historical Evidence, Media Assets, Utility Scripts & Migration Tracker (65 Files)

| Group | Files | Count | Action |
| --- | --- | ---: | --- |
| `doc/c++/performance-results/*.json` | `2026-10-05-*.json` through `2026-10-17-*.json` | 44 | **ARCHIVE / PRUNE**: Historical Oct 2026 refactoring baselines; superseded by `ai/refactor/perf-baseline.json` (retain in Git history or archive outside `doc/`). |
| `doc/img/` (non-Devcontainer assets) | `autotile_edge_rotation.svg`, `autotile_full_rotation.svg`, `autotile_ortho_template.svg`, `translating-editor.png`, `translating-join.png`, `translating-list.png`, `translating-resource.png`, `translating-start.png` | 8 | **MIGRATE_TO_CCB_DOCS_OR_DELETE**: Copy any image still referenced by `CCB-Docs` (`resources/tiles.md` / `resources/translation.md`) into `CCB-Docs`, then delete from main-repo `doc/img/`. |
| `doc/firearm_stats/` | `data_massager.sh`, `fix_serial_numbers.sql`, `make_renames.in`, `make_updates.sql`, `remove_empty_entries.sql` | 5 | **ARCHIVE / DELETE**: Legacy upstream firearm SQL/awk scripts. |
| `doc/migration/` | `classification-report.md`, `contributor-anomalies.{schema.json,yml}`, `history-assessment.md`, `markdown-inventory.{schema.json,yml}`, `migration-batches.{schema.json,yml}` | 8 | **RETIRE_LAST**: Keep until `generate_markdown_inventory.py` / `check_project_metadata.py` / `.github/workflows/agent-context.yml` are retired in the same cleanup PR, then delete (note `CCB-Docs/scripts/generate_legacy_migration.py` reads historical commit `d32b9cc8`, so deleting `doc/migration/` post-Phase 7 will not break `CCB-Docs`). |
