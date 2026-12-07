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
source_fingerprint: 07e1f91c9cf25750629d6e98d12c78fe2bb790a9f47fb92c9c6dee0455fc9012
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4af9735d09737ef7d4473fc8cf5e1477fffaee6e4cd65664b120675e4de8e719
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/systems/translations.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/translations.h
- path: src/domains/systems/translations.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/translations.cpp
- path: src/domains/systems/translation_plural_evaluator.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/translation_plural_evaluator.cpp
- path: tools/lua_api/extract_translations.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/lua_api/extract_translations.py
- path: tests/translations_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/translations_test.cpp
- path: tests/translation_system_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/translation_system_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.localization%29%3A+&body=Document+ID%3A+cpp.localization%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Localization runtime

## Responsibilities

The localization runtime (`src/domains/systems/translations.{h,cpp}`) handles language selection, gettext `.mo` catalog loading, singular/plural/contextual lookups, generation-invalidated translation caches, type-safe formatting helpers, and deferred translation of static/Lua `LocalizedText` (`ccb.content.text` / `ccb.content.plural_text`).

## Entry points

- Core runtime & plural rules: `src/domains/systems/translations.h`, `src/domains/systems/translations.cpp`, `src/domains/systems/translation.h`, `src/domains/systems/translation_plural_evaluator.cpp`
- Language switching: `void set_language( const std::string &lang );`, `set_language_from_options()`
- Lua Platform v1 API & extractor: `src/scripting/lua_platform/` (`ccb.services.translate`, `ccb.services.translate_plural`, `ccb.content.text`, `ccb.content.plural_text`) and `tools/lua_api/extract_translations.py`

## Data ownership

The translation manager owns active gettext catalogs and lookup caches; C++ sources, passive JSON, and Lua mods own source English message IDs and contexts; callers own formatted output strings. Lookup caches bind to a language generation counter to prevent stale translations after switching languages.

## Dependencies

Depends on gettext catalogs, locale discovery, POT/PO/MO tooling, `fmt` checks, font fallbacks, options, and `WorldRuntime`'s `RuntimeTransientState::secondary_lang`, with zero L3 layout coupling.

## Lifecycle

Strings extract to POT -> translate to PO and compile to MO (via CMake `LOCALIZE=ON`) -> load on startup or `set_language` increment -> evaluate lazily during UI rendering or `ccb.services.translate`.

## Invariants

- Message IDs, contexts, and plural keys remain stable; format placeholders match source types.
- `translate_marker` strings pass through real translation before user display.
- `ccb.content.text` and `ccb.content.plural_text` retain immutable `LocalizedText` metadata without eagerly binding load-time locale.

## Extension points

Use `_`, contextual/plural helpers, or Lua `ccb.content.text` / `ccb.services.translate` for all user-facing strings; never concatenate translated fragments manually.

## Serialization

Persist stable IDs or source-language tokens rather than translated display strings; user language choice persists in options while lookup caches rebuild on startup.

## Validation

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[translations]" --rng-seed 20261207
```

## Performance

UI rendering calls translation lookups heavily; keep generation-invalidated per-call caches hot and avoid per-frame catalog reloads.

## CCB differences

CCB moved translation sources to `src/domains/systems/`, placed `secondary_lang` on `WorldRuntime`, and supports Lua Platform v1 runtime/static translation with `extract_translations.py`; see [Translation Workflow](../resources/translation.md).
