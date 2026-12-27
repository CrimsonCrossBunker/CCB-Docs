---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: operations.release-assets-sync
title: 'Draft: Android sound and translation release archive'
language: en
status: draft
doc_type: how-to
audiences:
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 60
last_human_reviewer: Pending human review
source_paths:
- .github/workflows/release.yml
- .github/workflows/matrix.yml
source_symbols: []
source_queries:
- publish-translations
- Android x64 New UI
- clang++-22
- g++-16
source_fingerprint: 654aa06af56cd828a6c7cbe22d369d4d481f5c289b43000be487cb4abd98de06
authority: build-config
verified_commit: 34200a2ffcdaaf925cf2381bf900d2c753cd1a6c
verified_at: '2026-11-14'
generated: false
generated_by: null
include_in_search: false
include_in_ai_index: false
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 622e271468071ce1e6e6efd8312f46f0eac40b8ab5530edf0241e3a714626f87
prerequisites:
- operations.releases
- platforms.android
depends_on:
- maintenance.releases
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: release
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/operations/release-assets-sync/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/operations/release-assets-sync/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/operations/release-assets-sync/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/operations/release-assets-sync/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/34200a2ffcdaaf925cf2381bf900d2c753cd1a6c
source_urls:
- path: .github/workflows/release.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/34200a2ffcdaaf925cf2381bf900d2c753cd1a6c/.github/workflows/release.yml
- path: .github/workflows/matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/34200a2ffcdaaf925cf2381bf900d2c753cd1a6c/.github/workflows/matrix.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28operations.release-assets-sync%29%3A+&body=Document+ID%3A+operations.release-assets-sync%0ALanguage%3A+en%0AVerified+commit%3A+34200a2ffcdaaf925cf2381bf900d2c753cd1a6c%0A%0ADescribe+the+documentation+problem%3A%0A
search:
  exclude: true
---

# Draft: Android sound and translation release archive

CCB #993 added a standalone translation archive upload step and updated Android soundpack settings. Local checks currently cover matrix parsing and archive commands; Android builds, on-device playback, and live Release uploads still require release acceptance.

## How the translation archive is published

After translations finish building, a separate job packages the `translations` artifact as `ccb-translations-<timestamp>.tar.gz` and uploads it to the actual `tag_name` emitted by release creation:

- **Experimental**: uses a timestamp tag.
- **Candidate and Stable**: retain their version tags.

This archive is an extra download and does not replace platform installers. Reruns do not overwrite an existing archive of the same name. If an asset already exists or upload fails, inspect the exact provenance, logs, and Release page state rather than silently substituting another translation build.

## Android soundpack changes

A follow-up Android packaging change removed bundled soundpack entries from `Android x64`, `Android x64 New UI`, and `Android x32` in Experimental Release. On-device audio playback and signing require separate acceptance checks.

## Regression tests and provenance

Five local regression tests cover newly extracted strings, cumulative macOS alias columns, real `tar` archive creation, and mocked uploads across all three release channels. Because mocked uploads only log commands, final acceptance must still verify the source SHA, workflow run, all installers, and actual Release assets.

These changes were adapted from CDDA #88516, #88789, #88791, and #88836; source commits preserve original authors and provenance. Responsible human: `LYHGLYTX`.

## CI matrix notes

The CI matrix uses Clang 14 as the baseline compiler and additionally checks Clang 22 and GCC 16 on Ubuntu 26.04, with explicit compiler packages. It preserves Lua, railroad, and advanced-inventory checks along with the single-job GCC memory limit. The recorded matrix verification covers configuration parsing.
