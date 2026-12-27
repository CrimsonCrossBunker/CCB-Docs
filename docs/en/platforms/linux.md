---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: platforms.linux
title: Linux development
language: en
status: active
doc_type: how-to
audiences:
- new-contributor
- experienced-contributor
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- Makefile
- CMakePresets.json
- .github/workflows/matrix.yml
- doc/c++/COMPILING.md
- CMakeLists.txt
- .github/actions/setup-sdl3-stack/action.yml
source_symbols: []
source_queries:
- linux-x64
source_fingerprint: abe5b45a8d3024027e643dd8b0797a20967055098488185be3475fbcb377962e
authority: build-config
verified_commit: 27d8ba1776f0cda979048c562a2379d4393beb80
verified_at: '2026-11-14'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: d079243182538c5ba80e3da2f1468cedccb3bc50b093938b1434a9db3f563dae
prerequisites:
- platforms.matrix
- build.overview
depends_on:
- validation.testing
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cmake-configure
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: platforms-linux
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/linux/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/linux/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/linux/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/linux/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/27d8ba1776f0cda979048c562a2379d4393beb80
source_urls:
- path: Makefile
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/27d8ba1776f0cda979048c562a2379d4393beb80/Makefile
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/27d8ba1776f0cda979048c562a2379d4393beb80/CMakePresets.json
- path: .github/workflows/matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/27d8ba1776f0cda979048c562a2379d4393beb80/.github/workflows/matrix.yml
- path: doc/c++/COMPILING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/27d8ba1776f0cda979048c562a2379d4393beb80/doc/c++/COMPILING.md
- path: CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/27d8ba1776f0cda979048c562a2379d4393beb80/CMakeLists.txt
- path: .github/actions/setup-sdl3-stack/action.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/27d8ba1776f0cda979048c562a2379d4393beb80/.github/actions/setup-sdl3-stack/action.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28platforms.linux%29%3A+&body=Document+ID%3A+platforms.linux%0ALanguage%3A+en%0AVerified+commit%3A+27d8ba1776f0cda979048c562a2379d4393beb80%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Linux development

Linux is the broadest local and CI development lane, but a build result is meaningful only
with its compiler, frontend, SDL version, localization, sound, tests, sanitizer, and build type.

## Authoritative entry points

- `Makefile` defines the native Make feature switches and validation targets.
- `CMakePresets.json` defines daily presets `dev-fast`, `dev-headless`, and `dev-tests`, plus CI-aligned `linux-tiles-sounds-x64` and its vcpkg variant (legacy terminal `linux-x64` / `CURSES` is frozen/retired).
- `.github/workflows/matrix.yml` records the combinations exercised by current CI.
- `doc/c++/COMPILING.md` is useful background; when it conflicts with the files above, the
  build files win.

## Supported routes

Recommended daily CMake presets are `dev-fast` (SDL3 `cataclysm-tiles`), `dev-headless` (zero-UI `ccb_headless` + `tests/standalone`), and `dev-tests` (`cata_test-tiles`); use `linux-tiles-sounds-x64` for CI parity (`CURSES`/`ImTui` are frozen/retired and not recommended). Legacy Make remains only for existing `matrix.yml` CI jobs.

```sh
cmake --list-presets
cmake --preset dev-headless && cmake --build --preset dev-headless
cmake --preset dev-fast && cmake --build --preset dev-fast
```

For a focused native test route, follow the root AGENTS and test matrix rather than copying a
large release command:

```sh
make -j2 tests
./tests/cata_test "<focused filter>"
```

## Validation and artifacts

Report distribution, architecture, compiler/version, Make or CMake, preset/flags, tiles or
headless (`CURSES` retired), SDL3 SDK version, sound, localization, sanitizer, and the exact test filter. Build directories,
`compile_commands.json`, profiler captures, and symbol databases are local or CI artifacts, not
source files to commit.

## Boundaries and caveats

Do not infer Windows or Android acceptance from Linux. Every graphical build uses SDL3
and requires compiled shader artifacts. `TILES=1 SDL3=0` and `TILES=ON USE_SDL3=OFF`
are rejected; headless simulation builds (`dev-headless`) and localization-only targets do not query SDL. Package-manager
commands in legacy prose age quickly, so use configure output and the verified build configuration.
