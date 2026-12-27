---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: operations.packaging
title: Packaging
language: en
status: active
doc_type: how-to
audiences:
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- .github/workflows/release.yml
- .github/workflows/release-android-bundle.yaml
- build-scripts/windist.ps1
- Makefile
source_symbols: []
source_queries:
- Experimental Release
source_fingerprint: 933c3ed0155a9c157a56a2eb8afee68a6bae92736736b8e0efccf03dcbe611e4
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 184a4bb443aa91bb98e7fd12180097c85120765c18b46b4fbdf1412f4eca19e4
prerequisites:
- platforms.matrix
- validation.testing
depends_on:
- resources.translation
- resources.tiles
- resources.fonts
- resources.sound
- resources.shaders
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/operations/packaging/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/operations/packaging/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/operations/packaging/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/operations/packaging/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: .github/workflows/release.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/release.yml
- path: .github/workflows/release-android-bundle.yaml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/release-android-bundle.yaml
- path: build-scripts/windist.ps1
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/build-scripts/windist.ps1
- path: Makefile
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/Makefile
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28operations.packaging%29%3A+&body=Document+ID%3A+operations.packaging%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Packaging

Packaging is more than compiling code: it bundles the executable together with the exact data, tilesets, translations, shaders, shared libraries, licenses, launcher files, and platform metadata needed to run outside a developer checkout. **A green compile does not mean the package works.**

## Authoritative entry points

- Release workflows: `.github/workflows/release.yml` and `.github/workflows/release-android-bundle.yaml` own final artifact names, dependencies, and uploads.
- Windows staging: `build-scripts/windist.ps1` assembles `bindist/` and writes `Cataclysm-Cleanwater-Bomb.zip`.
- Linux/macOS targets: `Makefile` `bindist` and `install` targets; Android APK/AAB packages are built by Gradle under `android/`.

## Reproducible inputs

Never grab ad-hoc files from a dirty working tree. Record the source commit/tag, compiler and dependency versions, feature flags (tiles or headless; legacy `CURSES` is retired; SDL3, sound, localization, Lua), architecture/ABI, build type, translation artifact, shader artifact, and tileset source.

## Per-platform checklist

- **Windows (`build-scripts/windist.ps1`)**:
  - Verify `cataclysm-tiles.exe`, `zzip.exe`, and `ccb_bevy_ecs_coop.dll` are staged (missing the coop DLL aborts packaging).
  - Verify the `mpg123` family DLLs (`libmpg123` / `out123` / `syn123`) and `LICENSE-mpg123.txt` are included so MP3 playback works and LGPL notice requirements are met.
  - Verify `lang/mo`, `data`, `doc`, `gfx`, `LICENSE.txt`, `LICENSE-OFL-Terminus-Font.txt`, `README.md`, and `VERSION.txt` are copied, and prune non-runtime directories (`data/cache`, `data/mods/TEST_DATA`, `data/lua/reference`, `data/lua/types`, `data/reference`, `data/screenshots`).
  - Test on a machine without developer `PATH` entries; confirm DLL/PDB pairing plus path casing and encoding.
- **Linux**:
  - Check shared-library dependencies (or expected static set), data path lookup, executable bits, desktop/icon metadata, and archive layout.
  - Confirm compiled shaders (`.spv` / `.dxil` / `.msl`) and `.mo` translations are present and non-empty (`release.yml` enforces this before packaging).
- **macOS**:
  - Check universal binary (`x64` and `arm64`) slices, bundled data/shader/translation paths, executable permissions, and signing/notarization state.
- **Android**:
  - Check build variant and ABI, manifest, assets and native libraries, version code/name, signing state, clean install vs upgrade, and device launch.

## Clean-location smoke test

Extract or install the package into a fresh directory, then verify: launch -> create/load a world -> JSON and mod loading -> expected Lua API availability -> translations, fonts, tiles, sound, and shaders -> save write path -> clean exit. Explicitly note any feature omitted on purpose.

## Security, licensing, and artifact policy

- Keep signing keys, passwords, service tokens, and local certificates out of tracked files and logs.
- Ship required licenses, attribution, and source-commit references. Scan the **final package**—not only the source tree—for accidental credentials or local absolute paths.
- Unless generated-file policy says otherwise, do not commit packages, build directories, symbols, or generated shader/translation outputs. Upload packages and matching symbols as CI/release artifacts with documented retention and restoration.
