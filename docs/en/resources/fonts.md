---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: resources.fonts
title: Fonts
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
review_interval_days: 120
last_human_reviewer: Pending human review
source_paths:
- src/legacy_frontends/sdl/font_loader.cpp
- src/legacy_frontends/sdl/sdl_font.h
source_symbols:
- class Font
source_queries:
- gui_typeface
source_fingerprint: ef4daa0fad716deaea8cab7b7e468a9816bfc1e7bba269f0a3174f698b0127cf
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 615b8ffc5a4106732ba4287e408f8e6db45027fccad4ddd0540b3d97dd19ce01
prerequisites:
- platforms.ui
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
risk_group: resources-fonts
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/resources/fonts/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/resources/fonts/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/resources/fonts/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/resources/fonts/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/legacy_frontends/sdl/font_loader.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/sdl/font_loader.cpp
- path: src/legacy_frontends/sdl/sdl_font.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/sdl/sdl_font.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28resources.fonts%29%3A+&body=Document+ID%3A+resources.fonts%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Fonts

Font configuration covers four display roles—native/terminal text (`typeface`), ImGui widgets (`gui_typeface`), map glyphs (`map_typeface`), and overmap glyphs (`overmap_typeface`)—along with ordered fallbacks, Unicode coverage, hinting, antialiasing, and GPU texture recovery.

## Fixing missing Chinese/Unicode boxes with a fallback chain

When characters show up as blank boxes, the primary font usually lacks those Unicode glyphs and has no fallback behind it. Configure an ordered array in `config/fonts.json` (template at `data/fontdata.json`):

```json
{
  "typeface": [
    { "path": "data/font/Terminus.ttf", "hinting": "Bitmap" },
    "data/font/unifont.ttf"
  ],
  "gui_typeface": [
    { "path": "data/font/Roboto-Medium.ttf", "hinting": "Light" },
    "data/font/unifont.ttf"
  ]
}
```

- Each key accepts a single path string, an object, or an ordered fallback array searched from first to last.
- Object entries require `path`; optional `hinting` accepts `"Auto"`, `"NoAuto"`, `"Light"`, `"None"`, `"Bitmap"`, or `"Default"`; setting `antialiasing` to `false` switches to monochrome bitmap rendering.
- **Forced fallback**: `src/legacy_frontends/sdl/font_loader.cpp` always appends `data/font/unifont.ttf` to each list so missing characters never leave users completely blind. Put your preferred CJK font ahead of `unifont.ttf`.

## Authoritative paths

- Default template: `data/fontdata.json`; bundled font files live under `data/font/` (`Terminus.ttf`, `Roboto-Medium.ttf`, `VecTerminus12Medium.otf`, `unifont.ttf`, and others).
- Loading and migration: `src/legacy_frontends/sdl/font_loader.cpp` reads `config/fonts.json` and migrates legacy files automatically.
- Runtime cache: `src/legacy_frontends/sdl/sdl_font.h` owns font instances and glyph texture caches. (Note: the legacy `doc/user-guides/FONT_OPTIONS.md` file is no longer present in the CCB source tree.)

## Contributing font assets

- Verify the font's redistribution and embedding license before adding a binary. Record source, version, author/foundry, license, any subsetting or edits, and intended role.
- Do not replace an existing font under the same filename without reviewing metrics, Unicode coverage, package size, and attribution.
- Do not commit local font caches or atlases. A generated subset may be tracked only alongside its reproducible generator, source license, Unicode coverage input, and verification evidence.

## Validation

Run the font unit tests (verify texture lifecycle changes on **SDL3**; `SDL2` has been removed):

```sh
# validation: cpp-tests
cmake --preset dev-tests && cmake --build --preset dev-tests
./out/build/dev-tests/cata_test-tiles "[sdl_font]" --rng-seed 20261207
```

During manual checks, test beyond Latin: include Simplified/Traditional Chinese, combining marks, wide characters, symbols, box-drawing characters, fallback transitions, narrow UI panels, map/overmap alignment, DPI scaling, hinting modes, and renderer reset.

## Performance and ownership

Font objects own cached glyph textures, rebuilding or repopulating them after renderer recovery. Unbounded glyph or color caches waste GPU memory. Only font paths and settings belong in user config; GPU resources are never persisted.
