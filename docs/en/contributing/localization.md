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
translation_source_fingerprint: 1efdd2a68e48b847e5a08f4962203a048ebef30301735bff1cd5528de65fefe9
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

You don't need to code or touch Git to translate **Cataclysm: Cleanwater Bomb (CCB)**—just open **Crowdin** in your browser and start translating.

- **Translate online on Crowdin**: [crowdin.com/project/cataclysm-cleanwater-bomb](https://crowdin.com/project/cataclysm-cleanwater-bomb)
- **Live translation progress**: [CCB-Translations/PROGRESS.md](https://github.com/CrimsonCrossBunker/CCB-Translations/blob/main/PROGRESS.md)
- **Translation sync repo**: [CrimsonCrossBunker/CCB-Translations](https://github.com/CrimsonCrossBunker/CCB-Translations)
- **Main game repo**: [CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb)

> Old Transifex (`.tx/config`) is completely retired—please don't submit translations there or look for `tx pull`/`tx push`.

---

## 1. Help Translate in 3 Minutes

Four quick steps and you're contributing:

1. Open the [Crowdin project page](https://crowdin.com/project/cataclysm-cleanwater-bomb) and sign in.
2. Pick your language (**25** game languages are supported).
3. **Start with `core/engine_ui.pot`**: this holds menus, buttons, popups, and prompts—the text players see first. Move on to the rest of `core/`, then any bundled Mods you enjoy.
4. Type a natural translation and click Save. Automation handles syncing it back into the game.

### The One Rule to Watch: Leave Placeholders and Tags Alone

The game drops item names and colors right into these markers. Changing or removing them breaks the message on screen:

```text
Source: You pick up %s.
Good:   你捡起了%s。
Bad:    你捡起了这个物品。   (missing %s—the game can't show the item name)

Source: <color_red>Warning:</color> Low battery
Good:   <color_red>警告：</color> 电量不足
Bad:    <红色>警告：</红色> 电量不足   (don't translate tag names)
```

Three quick reminders:

- Keep `%s`, `%d`, `%1$s`, `<color_red>`, line breaks, and plural forms **exactly as they appear**;
- Glance at any `msgctxt` context note next to the string so you know how the word is used in-game;
- **Never** edit `sources/` or `translations/` directly in `CCB-Translations` on GitHub—all translations happen on Crowdin.

---

## 2. Going Deeper: How Translations Sync Into the Game

Curious how a line you save on Crowdin ends up inside the game? Here's the automated flow:

```mermaid
flowchart LR
    Main["Cataclysm-Cleanwater-Bomb<br/>(main game repo)"] -->|"1. Extract 2x daily<br/>sync-sources-to-crowdin.yml"| Trans["CCB-Translations<br/>(21 split .pot files)"]
    Trans -->|"Crowdin CLI --cache"| Crowdin["Crowdin<br/>(translators work here)"]
    Crowdin -->|"2. Pull every 6h + msgfmt -c<br/>sync-translations-from-crowdin.yml"| TransPO["CCB-Translations<br/>(25-locale .po files)"]
    TransPO -->|"3. Zero-secret shallow clone<br/>build-translations.yml"| Build[".mo files & src/lang_stats.inc"]
```

1. **Main repo → `CCB-Translations` → Crowdin**: `sync-sources-to-crowdin.yml` (`04:00` and `16:00` UTC, pushes to `sources/` or `crowdin.yml`, or manual runs) checks out the public game repo, runs `./lang/update_pot.sh` → `validate_pot.py` (blocks truncated templates) → `split_pot.py split --strip-line-numbers`, commits `sources/` only when changed, and uploads incrementally with Crowdin CLI `--cache`.
2. **Crowdin → `CCB-Translations`**: `sync-translations-from-crowdin.yml` (every 6 hours + manual runs) downloads all 25 locales, checks every file with `msgfmt -c` via `scripts/validate_translations.py`, and updates `translations/` and `PROGRESS.md`.
3. **`CCB-Translations` → Main repo build**: `.github/workflows/build-translations.yml` needs **zero secrets**—it shallow-clones `CCB-Translations`, runs `python3 lang/split_pot.py merge ccb-translations --output-po-dir lang/po --min-locales 20`, `./lang/discard_invalid_po.sh`, `./lang/update_stats.sh`, and `./lang/compile_mo.sh all`, then uploads the `translations` artifact (`lang/po`, `lang/mo`, and `src/lang_stats.inc`).

All Crowdin tokens stay solely inside `CCB-Translations` repository settings; the main game repo stores no translation secrets or deploy keys.

### Why 21 Split Files?

One giant `.pot`/`.po` file is slow to open and painful to diff. `lang/split_pot.py` splits the master template (**115,152** entries in `sources/manifest.json`) into **21 smaller files** and strips noisy line numbers:

#### `sources/core/` — Core Game (6 files, 84,500 entries)

| File | Scope | Entries |
| --- | --- | ---: |
| `core/engine_ui.pot` | C++ engine UI, `data/json/ui/`, `data/core/` (**translate first**) | 14,950 |
| `core/items.pot` | Items, books, gear, and tools | 23,345 |
| `core/world_and_creatures.pot` | Terrain, furniture, monsters, mapgen, and vehicles | 8,338 |
| `core/character_and_gameplay.pot` | Professions, mutations, skills, recipes, and gameplay | 16,082 |
| `core/npcs_and_dialogue.pot` | NPCs and dialogue | 12,499 |
| `core/snippets_and_lore.pot` | Snippets, flyers, notes, and lore | 9,286 |

#### `sources/mods/` — Bundled Mods (14 dedicated files + `other_mods.pot`, 30,652 entries)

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

Translated files live at `translations/<locale>/{core,mods}/*.po` (empty stubs omitted) across 25 locales:
`ar`, `cs`, `da`, `de`, `el`, `es_AR`, `es_ES`, `fr`, `hu`, `id`, `is`, `it_IT`, `ja`, `ko`, `nb`, `nl`, `pl`, `pt`, `pt_BR`, `ru`, `sr`, `tr`, `uk_UA`, `zh_CN`, `zh_TW`.

---

## 3. Going Deeper: Marking Translatable Text (Developers)

### 3.1 Wrapping Strings in C++ and Lua

- **C++**: use `_()`, `_fmt()`, `pgettext()`, `n_gettext()`, `npgettext()`, `translate_marker()`, `to_translation()`, or `pl_translation()`.
- **Lua**: use the translatable text helpers. `tools/lua_api/extract_translations.py` reads literal strings statically (**without executing your Lua code**):
  - `ccb.content.text(...)` / `ccb.content.plural_text(...)`
  - `ccb.services.translate(...)` / `ccb.services.translate_plural(...)`
  - plus short forms `content.text`, `content.plural_text`, `services.translate`, and `services.translate_plural`.

### 3.2 Don't Hand-Edit `.po`/`.pot` in Routine PRs

In normal feature PRs, only change the English source strings in C++ or Lua. Once merged, the pipeline pushes new strings to Crowdin and pulls finished translations back automatically.

- `.github/workflows/detect-translation-file-changes.yml` watches `lang/po/*.po` and `lang/po/*.pot`.
- Normal PRs that touch those files **fail CI by default**.
- If you really are fixing extraction scripts, patching an urgent string, or syncing templates with a maintainer, add this **exact line to your PR description**:
  ```text
  Translation file changes are intended
  ```
  Explain why, include validation output, preserve translator credits, and never commit secrets.

### 3.3 Local Extraction & Checks

When editing extraction rules, Lua strings, or `split_pot.py`, you can test locally:

```sh
# Extract master template (C++, Lua, JSON) with msgfmt -c and Unicode checks
./lang/update_pot.sh

# Test Lua literal string extraction only
python3 tools/lua_api/extract_translations.py data/mods/Lua_First_Example/main.lua --output /tmp/lua-check.pot

# Check template integrity and modular split unit tests
python3 lang/validate_pot.py lang/po/cataclysm-dda.pot
python3 -m unittest lang/test_split_pot.py lang/test_validate_pot.py

# Check syntax of a single .po file
msgfmt -c --statistics -o /dev/null /path/to/zh_CN.po
```

> For build-pipeline packaging details, see [Translation Build Reference](../resources/translation.md).
