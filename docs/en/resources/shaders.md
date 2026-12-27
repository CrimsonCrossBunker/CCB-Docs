---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: resources.shaders
title: SDL3 shaders
language: en
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- tools/build_shaders.py
- .github/actions/build-sdl3-shaders/action.yml
- src/legacy_frontends/sdl/cata_shader.cpp
- data/shaders/nightvision.frag
source_symbols:
- shader::load_fragment
source_queries:
- spv,dxil,msl
source_fingerprint: be86ebbf8d947f8f633a380630e5f40d3e60b9345e7c723c3ce92d60e05b5b79
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: aa756206d579931b560cf6d91dd0d956fba62ee6f76a1e48a089af5792eb2db9
prerequisites:
- platforms.ui
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: resources-shaders
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/resources/shaders/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/resources/shaders/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/resources/shaders/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/resources/shaders/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: tools/build_shaders.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/build_shaders.py
- path: .github/actions/build-sdl3-shaders/action.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/actions/build-sdl3-shaders/action.yml
- path: src/legacy_frontends/sdl/cata_shader.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/sdl/cata_shader.cpp
- path: data/shaders/nightvision.frag
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/shaders/nightvision.frag
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28resources.shaders%29%3A+&body=Document+ID%3A+resources.shaders%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# SDL3 shaders

SDL3 is CCB's sole desktop graphics and shader backend (`SDL2` has been removed). Before packaging, GLSL shader sources are compiled into per-backend artifacts; at runtime CCB picks SPIR-V (`.spv`) for Vulkan, DXIL (`.dxil`) for D3D12, or MSL (`.msl`) for Metal according to the formats reported by SDL.

## Edit and rebuild shaders in 3 steps

### Step 1: Edit the source

Change only `data/shaders/*.frag` or `*.vert` (for example `data/shaders/nightvision.frag`). Never hand-edit compiled `.spv`, `.dxil`, or `.msl` binaries.

### Step 2: Compile all target formats

With `glslangValidator` and `SDL_shadercross` (`shadercross`) installed, run from the repo root:

```sh
python3 tools/build_shaders.py --shader-dir data/shaders --formats spv,dxil,msl
```

Pass `--shader <path>` for a single file, or override tool locations via `GLSLANG` and `SDL_SHADERCROSS`. Requesting `dxil` or `msl` automatically generates `.spv` first as the intermediate format.

### Step 3: Check the CMake shader graph

Verify that build-graph wiring stays intact:

```sh
# validation: cpp-tests
python3 tools/agent/test_shader_cmake_graph.py
```

> A run that fails because `glslangValidator` or `shadercross` is missing (exit code `3`) does not count as shader validation.

## Authoritative pipeline and generated boundary

- Human-maintained sources: `data/shaders/*.frag` and `*.vert` (plus shared includes such as `nightvision_presets.glsl`).
- Generator script: `tools/build_shaders.py`, optionally touching a stamp file via `--stamp`.
- CI toolchain: `.github/actions/build-sdl3-shaders/action.yml` pins and builds `SDL_shadercross`, compiles all three formats, and uploads the artifact.
- Runtime owner: `src/legacy_frontends/sdl/cata_shader.cpp` selects and owns shader objects for the active GPU backend.

`.spv`, `.dxil`, `.msl`, and `build-*.stamp` files are generated artifacts. Keep them in CI/release artifacts unless the main repository's generated-file policy explicitly tracks them.

## Runtime invariants and verification

- Artifact basenames and stages must match the GLSL source, and uniform/sampler counts must match runtime creation.
- At least one shipped format must match the active GPU; missing or corrupt artifacts must emit useful logs; renderer recovery must safely release and recreate shaders and render state.
- Any change to uniforms, bindings, or backend preference requires all three formats, launch checks on representative Vulkan/D3D12/Metal backends, controlled screenshot comparisons, and fallback/error-path evidence.
- Avoid runtime shader compilation and avoid rebuilding render state per draw.
