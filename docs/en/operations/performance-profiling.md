---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: operations.performance-profiling
title: Performance profiling
language: en
status: active
doc_type: how-to
audiences:
- experienced-contributor
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: Pending human review
source_paths:
- src/domains/systems/profiling.h
- CMakeLists.txt
- tests/cata_catch.h
source_symbols:
- CATA_PROFILE_SCOPE()
source_queries:
- option(TRACY
source_fingerprint: 9e59c103f8886419dab2299252a510089aef8d406ef067d8a177a145c4badd31
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ce8fda6b260e4a1f265b16e6f3937a1c87388294201ee94e54de01ddd5b463db
prerequisites:
- validation.testing
- validation.debugging
depends_on: []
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
risk_group: performance
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/operations/performance-profiling/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/operations/performance-profiling/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/operations/performance-profiling/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/operations/performance-profiling/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/systems/profiling.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/profiling.h
- path: CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakeLists.txt
- path: tests/cata_catch.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/cata_catch.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28operations.performance-profiling%29%3A+&body=Document+ID%3A+operations.performance-profiling%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Performance profiling

Good performance work starts with a **reproducible scenario** and a **user-visible metric** (turn time, frame time, or memory usage). Do not optimize from guesswork or compare measurements captured from different commits or build configs.

## Profile `RelWithDebInfo`, not `Debug`

`Debug` builds disable compiler optimizations and keep extra runtime checks enabled. Function inlining and loop optimizations do not run, so profiles get drowned in tiny helpers and container bounds checks—producing hotspots that bear little resemblance to what players run.

Always profile with `RelWithDebInfo`: it runs with release-like optimizations while retaining symbols so profilers map samples back to real function names and source lines.

## Adding Tracy scopes in C++

`src/domains/systems/profiling.h` defines the `CATA_PROFILE_*` wrappers. When `TRACY` is off they compile to no-ops with zero runtime cost; never call raw Tracy macros directly in game code. Minimal usage:

```cpp
#include "domains/systems/profiling.h"

void expensive_step() {
    CATA_PROFILE_SCOPE();
    // Hot-path work to measure
}
```

You can also use `CATA_PROFILE_SCOPE_NAMED("name")`, `CATA_PROFILE_FRAME()`, and `CATA_PROFILE_PLOT("name", value)`.

## Building with Tracy and running microbenchmarks

With the Tracy client library installed, configure an optimized build with `-DTRACY=ON` (`CMakeLists.txt` locates `TracyClient` and defines `TRACY_ENABLE`):

```sh
# validation: cmake-configure
cmake -S . -B build-tracy -G Ninja -DCMAKE_BUILD_TYPE=RelWithDebInfo -DTRACY=ON
cmake --build build-tracy -j
```

For isolated algorithm comparisons, use `BENCHMARK_TEST_CASE` from `tests/cata_catch.h`. Those benchmarks are tagged `[.][benchmark]` so they stay hidden during default test runs; invoke them explicitly:

```sh
# validation: cpp-tests
cmake --preset dev-tests && cmake --build --preset dev-tests
./out/build/dev-tests/cata_test-tiles "[benchmark]" --rng-seed 20261207
```

(Note: the legacy `doc/c++/PERFORMANCE.md` file is no longer present in the CCB source tree; rely on `src/domains/systems/profiling.h` and `CMakeLists.txt`.)

## Choosing the right measurement

- **Isolated algorithms**: Catch2 `BENCHMARK_TEST_CASE` microbenchmarks.
- **End-to-end play**: stable wall, turn, or frame timings.
- **Hotspots and frame timelines**: `CATA_PROFILE_*` with Tracy.
- **Allocations, I/O, GPU, or Android specifics**: platform-native profilers.

## Recording comparisons and hot-path rules

- Record commit SHA, compiler, optimization/LTO flags, sanitizer state, frontend, SDL3 version, hardware, power mode, world/save/mods, RNG seed, scenario, warmup, sample count, statistic, and raw results. Compare before/after under identical conditions and pass correctness tests first.
- Before adding a cache, name its owner and invalidation boundary. Check algorithmic complexity, allocations, string/translation churn, registry lookups, map/inventory scans, renderer stalls, and cross-language calls. Never trade determinism, save compatibility, or bounded Lua handles for speed.
- Do not commit captures, compiler time traces, flame graphs, `compile_commands.json`, Doxygen output, ctags, clangd indexes, or large symbol databases. Report before/after numbers, variance, correctness checks, platform, and any memory/startup/size regressions; if results are inconclusive, say so plainly.
