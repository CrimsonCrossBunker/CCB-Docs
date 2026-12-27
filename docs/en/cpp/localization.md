---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.localization
title: Localization runtime
language: en
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/systems/translations.h
- src/domains/systems/translations.cpp
- src/domains/systems/translation_plural_evaluator.cpp
- tools/lua_api/extract_translations.py
- tests/translations_test.cpp
- tests/translation_system_test.cpp
source_symbols:
- void set_language( const std::string &lang );
source_queries: []
source_fingerprint: 34aa81ae81de31adebc1385db154e9d9de14bccb8413986e0a4399ab80b6f7ab
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: a74f73f0849918bd881d25307078ac5f364c9b0366f6ac0de77e696322581785
prerequisites:
- architecture.overview
depends_on:
- resources.translation
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: localization
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/localization/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/localization/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/localization/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/localization/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/systems/translations.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/translations.h
- path: src/domains/systems/translations.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/translations.cpp
- path: src/domains/systems/translation_plural_evaluator.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/translation_plural_evaluator.cpp
- path: tools/lua_api/extract_translations.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/extract_translations.py
- path: tests/translations_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/translations_test.cpp
- path: tests/translation_system_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/translation_system_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.localization%29%3A+&body=Document+ID%3A+cpp.localization%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Localization runtime

## What it does (in 3 sentences)

The Localization runtime works like the game's "live lookup dictionary": it loads gettext `.mo` catalogs on startup or language switch, then resolves strings using the source text, context, and plural rules for the active language.
If you simply want to translate game text, start with the beginner-friendly [translation contributing guide](../contributing/localization.md); if you want the `.pot`/`.po`/`.mo` build pipeline, see [Translation Workflow](../resources/translation.md).
This page is for contributors maintaining the C++ translation cache, plural rule evaluator, or the Lua static string extractor.

## Common tasks and source entry points

- **Inspect C++ translation helpers and language switching**: `src/domains/systems/translations.h`, `translations.cpp`, `translation.h`, and `translation_manager.{h,cpp}` (switch languages via `void set_language( const std::string &lang );` or `set_language_from_options()`).
- **Edit plural rule evaluation or lookup caches**: plural evaluation lives in `src/domains/systems/translation_plural_evaluator.cpp`, and generation-scoped caching lives in `src/domains/systems/translation_cache.h`.
- **Extract translatable strings from Lua mods**: `tools/lua_api/extract_translations.py` (with `extract_translations_rules.py`) runs GNU `xgettext` statically on literal strings and **never executes mod Lua code**. It recognizes two families:
  - Deferred static text: `ccb.content.text(...)` and `ccb.content.plural_text(...)` (stores source text and context, evaluating lazily in the active language)
  - Runtime translation: `ccb.services.translate(...)` and `ccb.services.translate_plural(...)`

## Key rules and pitfalls

- **`translate_marker` does not translate at runtime**: it only marks a literal string for extraction and returns the original English text. Always pass display strings through `_`, `pgettext`, `ngettext`, or the Lua translation APIs.
- **Never persist translated display text as keys**: savegames store stable IDs or source-language tokens so switching languages never breaks lookups or saved choices.
- **Keep placeholder types aligned and avoid manual concatenation**: word order and plural forms vary by language, so concatenating translated fragments breaks grammar or format checks.
- **Bind caches to the language generation counter**: `set_language` increments the generation so cached strings from the previous language are immediately invalidated.

## Engineering details (persistence / performance / verification)

### Ownership, dependencies, and build flag

- **Ownership**: the translation manager owns loaded `.mo` catalogs and caches; C++ sources, static JSON, and Lua mods own source message IDs and contexts; callers own formatted output strings.
- **Dependencies**: gettext catalogs, locale discovery, extraction/compilation scripts, `fmt` checks, font fallbacks, and `WorldRuntime`'s `RuntimeTransientState::secondary_lang` (`src/sim/world/world_runtime_services.h`). Zero L3 UI layout coupling.
- **Lifecycle**: extract `.pot` templates from source and mods -> translate to `.po` and compile `.mo` (controlled by CMake `LOCALIZE=ON`) -> load on startup or language switch -> look up lazily during rendering or `ccb.services.translate`.

### Performance

UI rendering and logs query translations constantly; keep generation-invalidated local caches hot instead of re-parsing catalogs every frame.

### Verification

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[translations]" --rng-seed 20261207
```

<details>
<summary>CCB differences from upstream</summary>

CCB moved translation sources into `src/domains/systems/`, placed `secondary_lang` on `WorldRuntime`, and added Lua Platform v1 static/runtime translation plus `extract_translations.py` for built-in and third-party mods.

</details>
