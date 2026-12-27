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
translation_source_fingerprint: 84756a1ef3d11cccae556ae151eff9900dcb51f0a7aa46dea877e90ee0896566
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

You don't need to code or install Git—just open **Crowdin** in your browser to help translate *Cataclysm: Cleanwater Bomb* (CCB).

- **Crowdin project**: [crowdin.com/project/cataclysm-cleanwater-bomb](https://crowdin.com/project/cataclysm-cleanwater-bomb)
- **Live translation progress**: [CCB-Translations/PROGRESS.md](https://github.com/CrimsonCrossBunker/CCB-Translations/blob/main/PROGRESS.md)
- **Translation sync repo**: [CrimsonCrossBunker/CCB-Translations](https://github.com/CrimsonCrossBunker/CCB-Translations)
- **Main game repo**: [CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb)

> Transifex (`.tx/config`) is retired. Do not submit translations there or look for `tx pull`/`tx push`.

---

## 1. Start Translating in 3 Minutes

Four quick steps:

1. Open the [Crowdin project page](https://crowdin.com/project/cataclysm-cleanwater-bomb) and sign in.
2. Pick your language (**25** locales supported, including `zh_CN`, `zh_TW`, `ja`, and more).
3. **Start with `core/engine_ui.pot`**: it holds main menus, buttons, popups, and system prompts—the first words players see. Then tackle the rest of `core/` and any built-in Mods you enjoy.
4. Enter a natural translation and save—automation syncs it back into the game.

### One golden rule: leave placeholders and tags intact

The game splices variables and color tags straight into sentences. Removing or translating them breaks display:

```text
Source: You pick up %s.
Right:  你捡起了%s。
Wrong:  你捡起了这个物品。   (missing %s—game loses the item name)

Source: <color_red>Warning:</color> Low battery
Right:  <color_red>警告：</color> 电量不足
Wrong:  <红色>警告：</红色> 电量不足   (do not translate tag names)
```

Three quick tips:

- Keep `%s`, `%d`, `%1$s`, `<color_red>`, line breaks, and plural forms **verbatim**;
- Glance at `msgctxt` context notes when shown so you tell menu vs combat meanings apart;
- **Never** edit `sources/` or `translations/` directly inside `CCB-Translations` on GitHub—all translations live on Crowdin.

---

## 2. How Automation Syncs Translations into the Game

```mermaid
flowchart LR
    Main["Cataclysm-Cleanwater-Bomb<br/>(Main game repo)"] -->|"1. Extract twice daily<br/>sync-sources-to-crowdin.yml"| Trans["CCB-Translations<br/>(21 split .pot templates)"]
    Trans -->|"Crowdin CLI --cache"| Crowdin["Crowdin<br/>(Translators work online)"]
    Crowdin -->|"2. Pull every 6h + msgfmt -c<br/>sync-translations-from-crowdin.yml"| TransPO["CCB-Translations<br/>(25-locale .po files)"]
    TransPO -->|"3. Secret-free shallow clone<br/>build-translations.yml"| Build[".mo files & src/lang_stats.inc"]
```

1. **Main repo → `CCB-Translations` → Crowdin**: `sync-sources-to-crowdin.yml` (UTC `04:00` and `16:00`, changes to `sources/`/`crowdin.yml`, or manual run) checks out the public game repo, runs `./lang/update_pot.sh` → `validate_pot.py` (blocks truncated templates) → `split_pot.py split --strip-line-numbers`, commits `sources/` only when changed, and uploads incrementally to Crowdin.
2. **Crowdin → `CCB-Translations`**: `sync-translations-from-crowdin.yml` (every 6 hours or manual run) downloads all 25 locales, checks every file with `scripts/validate_translations.py` (`msgfmt -c`), then updates `translations/` and `PROGRESS.md`.
3. **`CCB-Translations` → Main repo build**: `.github/workflows/build-translations.yml` runs **with zero secrets**, shallow-clones `CCB-Translations`, merges with `python3 lang/split_pot.py merge ccb-translations --output-po-dir lang/po --min-locales 20`, runs `./lang/discard_invalid_po.sh`, `./lang/update_stats.sh`, and `./lang/compile_mo.sh all`, and uploads the `translations` artifact (`lang/po`, `lang/mo`, `src/lang_stats.inc`).

All Crowdin credentials stay solely in `CCB-Translations` repository settings; the main game repo stores zero translation secrets.

### Why 21 split files?

A single giant `.pot`/`.po` file makes editors lag and hides real changes. `lang/split_pot.py` splits the master template (**115,152** entries in `sources/manifest.json`) into **21 small files** and strips noisy source line numbers:

#### `sources/core/` — Core game (6 files, 84,500 entries)

| File | Scope | Entries |
| --- | --- | ---: |
| `core/engine_ui.pot` | C++ engine UI, `data/json/ui/`, `data/core/` (**translate first**) | 14,950 |
| `core/items.pot` | Items, books, gear, and tools | 23,345 |
| `core/world_and_creatures.pot` | Terrain, furniture, monsters, maps, and vehicles | 8,338 |
| `core/character_and_gameplay.pot` | Professions, mutations, skills, recipes, gameplay | 16,082 |
| `core/npcs_and_dialogue.pot` | NPCs and dialogue | 12,499 |
| `core/snippets_and_lore.pot` | Snippets, newspapers, notes, and lore | 9,286 |

#### `sources/mods/` — Built-in Mods (14 files + `other_mods.pot` fallback, 30,652 entries)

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

Translations live at `translations/<locale>/{core,mods}/*.po` (untranslated stubs skipped) across 25 locales:
`ar`, `cs`, `da`, `de`, `el`, `es_AR`, `es_ES`, `fr`, `hu`, `id`, `is`, `it_IT`, `ja`, `ko`, `nb`, `nl`, `pl`, `pt`, `pt_BR`, `ru`, `sr`, `tr`, `uk_UA`, `zh_CN`, `zh_TW`.

---

## 3. For Developers: Marking Translatable Text

### 3.1 C++ and Lua helpers

- **C++**: use `_()`, `_fmt()`, `pgettext()`, `n_gettext()`, `npgettext()`, `translate_marker()`, `to_translation()`, `pl_translation()`.
- **Lua**: `tools/lua_api/extract_translations.py` statically scans literal arguments (**without executing your Lua**):
  - `ccb.content.text(...)` / `ccb.content.plural_text(...)`
  - `ccb.services.translate(...)` / `ccb.services.translate_plural(...)`
  - Short aliases `content.text`, `content.plural_text`, `services.translate`, and `services.translate_plural` are also recognized.

### 3.2 Do not hand-edit `.po`/`.pot` in feature PRs

Change only the English source text in C++/Lua. Once merged, automation pushes new strings to Crowdin and syncs completed translations back.

- `.github/workflows/detect-translation-file-changes.yml` watches `lang/po/*.po` and `lang/po/*.pot` and **blocks accidental edits by default**.
- If you intentionally changed templates (fixing the extractor, urgent text fix, or maintainer request), add this exact line to your **PR body**:
  ```text
  Translation file changes are intended
  ```
  Explain why, attach local validation output, preserve translator credit, and never commit secrets.

### 3.3 Local extraction & check commands

```sh
# Extract full template (C++, Lua, JSON) and run msgfmt -c + Unicode checks
./lang/update_pot.sh

# Inspect strings extracted from a single Lua file
python3 tools/lua_api/extract_translations.py data/mods/Lua_First_Example/main.lua --output /tmp/lua-check.pot

# Check template completeness and split_pot unit tests
python3 lang/validate_pot.py lang/po/cataclysm-dda.pot
python3 -m unittest lang/test_split_pot.py lang/test_validate_pot.py

# Syntax-check a single .po file
msgfmt -c --statistics -o /dev/null /path/to/zh_CN.po
```

> For build-time packaging details, see [Translation Build Reference](../resources/translation.md).
