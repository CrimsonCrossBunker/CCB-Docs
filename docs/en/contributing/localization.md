---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: contributing.localization
title: Localization & Crowdin Translation Guide
language: en
status: active
doc_type: how-to
audiences:
- new-contributor
- mod-author
- experienced-contributor
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- .github/workflows/build-translations.yml
- .github/workflows/detect-translation-file-changes.yml
- lang/update_pot.sh
- lang/validate_pot.py
- lang/split_pot.py
- tools/lua_api/extract_translations.py
source_symbols:
- CCB-Translations
- Translation file changes are intended
source_queries:
- crowdin
- ccb.services.translate
source_fingerprint: c92fbe1dd3ba2d58c55a18a717ff11434abf42891669736069f32d80e532a171
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4f91c4862ca71268007964c0e175be5fda78d38dc8dba56a5b54dc446182abe4
prerequisites:
- getting-started.overview
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: localization
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/contributing/localization/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/contributing/localization/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/contributing/localization/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/contributing/localization/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: .github/workflows/build-translations.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/build-translations.yml
- path: .github/workflows/detect-translation-file-changes.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/detect-translation-file-changes.yml
- path: lang/update_pot.sh
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/lang/update_pot.sh
- path: lang/validate_pot.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/lang/validate_pot.py
- path: lang/split_pot.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/lang/split_pot.py
- path: tools/lua_api/extract_translations.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/extract_translations.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28contributing.localization%29%3A+&body=Document+ID%3A+contributing.localization%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Localization & Crowdin Translation Guide

CCB's localization workflow runs on **Crowdin + the modular `CCB-Translations` repository**. **Legacy Transifex (`.tx/config`) is completely retired**—do not translate on Transifex or run `tx pull`/`tx push`.

- **Crowdin project**: [crowdin.com/project/cataclysm-cleanwater-bomb](https://crowdin.com/project/cataclysm-cleanwater-bomb)
- **Modular template & translation sync repo**: [CrimsonCrossBunker/CCB-Translations](https://github.com/CrimsonCrossBunker/CCB-Translations)
- **Main game repo**: [CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb)
- **Live translation progress**: [CCB-Translations/PROGRESS.md](https://github.com/CrimsonCrossBunker/CCB-Translations/blob/main/PROGRESS.md)

---

## 1. How to Contribute Translations

1. Open the [Crowdin project](https://crowdin.com/project/cataclysm-cleanwater-bomb) and pick one of the **25** engine-supported locales.
2. **Recommended priority**: start with `core/engine_ui.pot` (C++ UI, `data/json/ui/`, and `data/core/`), then the remaining `core/` files, then featured Mods.
3. **Formatting rules**:
   - Preserve printf placeholders (`%s`, `%d`, `%1$s`), markup tags (e.g. `<color_red>`), newlines, and plural forms verbatim;
   - Respect `msgctxt` context notes that disambiguate English strings;
   - **Never** hand-edit `sources/` or `translations/` in `CCB-Translations`—contribute all translations on Crowdin.

---

## 2. Modular 21-File Split Layout (`CCB-Translations`)

To avoid massive monolithic `.pot`/`.po` diffs, `lang/split_pot.py` deterministically partitions the master template (**115,152** entries in `sources/manifest.json`) into **21 modular files** with source line numbers stripped:

### `sources/core/` — Core Game (6 files, 84,500 entries)

| File | Scope | Entries |
| --- | --- | ---: |
| `core/engine_ui.pot` | C++ engine UI, `data/json/ui/`, `data/core/` (**highest priority**) | 14,950 |
| `core/items.pot` | Items, books, gear, and tools | 23,345 |
| `core/world_and_creatures.pot` | Terrain, furniture, monsters, mapgen, and vehicles | 8,338 |
| `core/character_and_gameplay.pot` | Professions, mutations, skills, recipes, and gameplay | 16,082 |
| `core/npcs_and_dialogue.pot` | NPCs and dialogue | 12,499 |
| `core/snippets_and_lore.pot` | Snippets, flyers, notes, and lore | 9,286 |

### `sources/mods/` — Bundled Mods (14 dedicated files + `other_mods.pot`, 30,652 entries)

| File | Entries | File | Entries |
| --- | ---: | --- | ---: |
| `mods/Xedra_Evolved.pot` | 7,396 | `mods/BombasticPerks.pot` | 535 |
| `mods/Magiclysm.pot` | 5,095 | `mods/innawood.pot` | 501 |
| `mods/aftershock_exoplanet.pot` | 3,730 | `mods/FuturismCataclysmLegacy.pot` | 390 |
| `mods/MindOverMatter.pot` | 3,632 | `mods/Isolation-Protocol.pot` | 357 |
| `mods/other_mods.pot` | 3,495 | `mods/alt_map_key.pot` | 60 |
| `mods/DinoMod.pot` | 2,223 | `mods/Sky_Island.pot` | 1,100 |
| `mods/hunvre.pot` | 985 | `mods/XedraWood.pot` | 583 |
| `mods/Sorcerer.pot` | 570 | — | — |

Translated files live at `translations/<locale>/{core,mods}/*.po` (untranslated stubs omitted) across 25 locales:
`ar`, `cs`, `da`, `de`, `el`, `es_AR`, `es_ES`, `fr`, `hu`, `id`, `is`, `it_IT`, `ja`, `ko`, `nb`, `nl`, `pl`, `pt`, `pt_BR`, `ru`, `sr`, `tr`, `uk_UA`, `zh_CN`, `zh_TW`.

---

## 3. 3-Stage Zero-Secret Automated Sync Flow

```mermaid
flowchart LR
    Main["Cataclysm-Cleanwater-Bomb"] -->|"1. sync-sources-to-crowdin.yml<br/>(2x daily / manual)"| Trans["CCB-Translations<br/>(sources/ 21 .pot)"]
    Trans -->|"Crowdin CLI --cache"| Crowdin["Crowdin"]
    Crowdin -->|"2. sync-translations-from-crowdin.yml<br/>(every 6h + msgfmt -c)"| TransPO["CCB-Translations<br/>(translations/ 25 locales)"]
    TransPO -->|"3. build-translations.yml<br/>(zero-secret shallow clone)"| Build[".mo files & src/lang_stats.inc"]
```

1. **Main repo → `CCB-Translations` → Crowdin**: `sync-sources-to-crowdin.yml` (`04:00` and `16:00` UTC, `sources/` or `crowdin.yml` pushes, or manual dispatch) checks out the public main repo, runs `./lang/update_pot.sh` → `validate_pot.py` (blocks truncated templates) → `split_pot.py split --strip-line-numbers`, commits `sources/` only when changed, and uploads incrementally via Crowdin CLI `--cache`.
2. **Crowdin → `CCB-Translations`**: `sync-translations-from-crowdin.yml` (every 6 hours + manual dispatch) downloads all 25 locales, validates every file with `msgfmt -c` via `scripts/validate_translations.py`, and updates `translations/` and `PROGRESS.md`.
3. **`CCB-Translations` → Main repo build**: `.github/workflows/build-translations.yml` requires **zero secrets**—it shallow-clones `CCB-Translations`, runs `python3 lang/split_pot.py merge ccb-translations --output-po-dir lang/po --min-locales 20`, `./lang/discard_invalid_po.sh`, `./lang/update_stats.sh`, and `./lang/compile_mo.sh all`, then uploads the `translations` artifact (`lang/po`, `lang/mo`, and `src/lang_stats.inc`).

All Crowdin credentials live strictly in `CCB-Translations` repository settings; the main game repository holds zero translation secrets or deploy keys.

---

## 4. Developer Guide: Marking Strings & PR Translation Policy

### 4.1 Marking Translatable Strings

- **C++**: use `_()`, `_fmt()`, `pgettext()`, `n_gettext()`, `npgettext()`, `translate_marker()`, `to_translation()`, or `pl_translation()`.
- **Lua Platform v1**: `tools/lua_api/extract_translations.py` extracts literal calls statically (**without executing Lua**):
  - `ccb.content.text(...)` / `ccb.content.plural_text(...)`
  - `ccb.services.translate(...)` / `ccb.services.translate_plural(...)`
  - plus short aliases `content.text`, `content.plural_text`, `services.translate`, and `services.translate_plural`.

### 4.2 Translations Accompanying a PR (CI Policy)

**Routine feature PRs must NOT hand-edit `lang/po/*.po` or `lang/po/*.pot`**:

- `.github/workflows/detect-translation-file-changes.yml` watches `lang/po/*.po` and `lang/po/*.pot`.
- By default it **fails CI** and reminds contributors that translations are synced via `CrimsonCrossBunker/CCB-Translations` and Crowdin.
- Normal workflow: change only C++/Lua source strings in your PR → after merge, `sync-sources-to-crowdin.yml` automatically extracts and publishes them to Crowdin → translators translate on Crowdin and updates flow back automatically.
- **Exception (intentional `.po`/`.pot` updates in a PR)**: only when maintaining extraction tooling, fixing urgent strings, or coordinating with maintainers should a PR include `.po`/`.pot` edits—and the PR body **must contain the exact skip phrase**:
  ```text
  Translation file changes are intended
  ```
  Explain why, include validation output, preserve translator credits, and never commit tokens.

### 4.3 Local Extraction & Validation

```sh
# Extract master template (C++, Lua, JSON) with msgfmt -c and Unicode checks
./lang/update_pot.sh

# Test Lua literal string extraction only
python3 tools/lua_api/extract_translations.py data/mods/Lua_First_Example/main.lua --output /tmp/lua-check.pot

# Validate template integrity and modular split/validate unit tests
python3 lang/validate_pot.py lang/po/cataclysm-dda.pot
python3 -m unittest lang/test_split_pot.py lang/test_validate_pot.py

# Check syntax of an individual .po file
msgfmt -c --statistics -o /dev/null /path/to/zh_CN.po
```

> For build-pipeline internals and artifact generation, see [Translation Build Reference](../resources/translation.md).
