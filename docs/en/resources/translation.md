---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: resources.translation
title: Translation Build & Pipeline Reference
language: en
status: active
doc_type: how-to
audiences:
- new-contributor
- experienced-contributor
- maintainer
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- .github/workflows/build-translations.yml
- .github/workflows/detect-translation-file-changes.yml
- lang/Makefile
- lang/split_pot.py
- lang/validate_pot.py
- src/domains/systems/translations.h
source_symbols:
- void set_language( const std::string &lang );
source_queries:
- CCB-Translations
- Translation file changes are intended
source_fingerprint: a1e04d0b6c38fc81d07e9014f2bdc2d417eb7501c12908703d58bfcfafe5c349
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 7f23affd2dcaedbe2f2060ac29e9b147bc10584953a37bbb8178383506e9a9ee
prerequisites:
- cpp.localization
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/resources/translation/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/resources/translation/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/resources/translation/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/resources/translation/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: .github/workflows/build-translations.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/build-translations.yml
- path: .github/workflows/detect-translation-file-changes.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/detect-translation-file-changes.yml
- path: lang/Makefile
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/lang/Makefile
- path: lang/split_pot.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/lang/split_pot.py
- path: lang/validate_pot.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/lang/validate_pot.py
- path: src/domains/systems/translations.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/translations.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28resources.translation%29%3A+&body=Document+ID%3A+resources.translation%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Translation Build & Pipeline Reference

This page is for maintainers and build-script contributors who need to understand how CCB extracts, splits, merges, and compiles translation catalogs into `.mo` files. If you want to translate game text directly (Crowdin link, the 21-file `.pot` layout, and PR translation rules), go to the [Localization & Crowdin Guide](../contributing/localization.md).

> **Important**: Legacy Transifex (`.tx/config`) is retired. The sole translation platform is [Crowdin](https://crowdin.com/project/cataclysm-cleanwater-bomb), synced through [CrimsonCrossBunker/CCB-Translations](https://github.com/CrimsonCrossBunker/CCB-Translations).

## Source-to-Runtime Pipeline

1. **Mark translatable strings**: C++ code uses standard gettext helpers (`_()`, `pgettext()`, `n_gettext()`, `to_translation()`, etc.). Lua scripts use `ccb.content.text(...)` / `plural_text(...)` or `ccb.services.translate(...)` / `translate_plural(...)`, extracted statically by `tools/lua_api/extract_translations.py`.
2. **Upload source templates**: `CCB-Translations`'s `sync-sources-to-crowdin.yml` runs twice daily against the main repo: `./lang/update_pot.sh`, `lang/validate_pot.py`, and `lang/split_pot.py split --strip-line-numbers`, uploading the 21 `.pot` templates incrementally to Crowdin.
3. **Pull finished translations**: `CCB-Translations`'s `sync-translations-from-crowdin.yml` pulls 25 locales every 6 hours, validates every file with `msgfmt -c`, updates `translations/`, and regenerates `PROGRESS.md`.
4. **Merge and compile**: The main repo's `.github/workflows/build-translations.yml` needs **zero secrets**. It shallow-clones `CCB-Translations` and runs:
   - `python3 lang/split_pot.py merge ccb-translations --output-po-dir lang/po --min-locales 20`
   - `./lang/discard_invalid_po.sh`
   - `./lang/update_stats.sh`
   - `./lang/compile_mo.sh all`
   It then uploads the `translations` artifact containing `lang/po`, `lang/mo`, and `src/lang_stats.inc`.
5. **Package and load at runtime**: Platform builds consume that artifact, and the implementation declared in `src/domains/systems/translations.h` selects and caches the active locale at runtime.

## Local Checks

```sh
# Run split/validator unit tests and verify a generated template
python3 -m unittest lang/test_split_pot.py lang/test_validate_pot.py
python3 lang/validate_pot.py lang/po/cataclysm-dda.pot

# Compile local translation outputs (when lang/po is populated)
make -C lang -j2
```

> The main repo's `.github/workflows/detect-translation-file-changes.yml` rejects undeclared `lang/po/*.po` or `*.pot` edits; see the [Localization & Crowdin Guide](../contributing/localization.md).

## Attribution & Security

Preserve translator credits and provenance. All Crowdin credentials stay strictly inside `CCB-Translations` repository secrets; the main repo holds no translation secrets or deploy keys. Never mask an upstream sync failure by shipping empty or stale files.
