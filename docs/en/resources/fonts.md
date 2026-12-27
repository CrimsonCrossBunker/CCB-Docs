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
- doc/user-guides/FONT_OPTIONS.md
- src/font_loader.cpp
- src/sdl_font.h
source_symbols:
- class Font
source_queries:
- gui_typeface
source_fingerprint: 79981d08415e94a2469b032cd78f03d8ad9b3e66810ecd39e5524ea2d329f1c1
authority: source-and-tests
verified_commit: d32b9cc880a85480840d82cfa05d256c78a16615
verified_at: '2026-08-02'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: c18db8fdc5eb45476448f63cc406b33e8c880761c6c63150875237d84711e8ef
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/d32b9cc880a85480840d82cfa05d256c78a16615
source_urls:
- path: doc/user-guides/FONT_OPTIONS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/d32b9cc880a85480840d82cfa05d256c78a16615/doc/user-guides/FONT_OPTIONS.md
- path: src/font_loader.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/d32b9cc880a85480840d82cfa05d256c78a16615/src/font_loader.cpp
- path: src/sdl_font.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/d32b9cc880a85480840d82cfa05d256c78a16615/src/sdl_font.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28resources.fonts%29%3A+&body=Document+ID%3A+resources.fonts%0ALanguage%3A+en%0AVerified+commit%3A+d32b9cc880a85480840d82cfa05d256c78a16615%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Fonts

Fonts cover four distinct presentation roles—terminal/native typeface, ImGui GUI, map, and
overmap—with ordered fallback, glyph coverage, metrics, hinting, antialiasing, and GPU-resource
recovery.

## Authoritative paths

`doc/user-guides/FONT_OPTIONS.md` explains user configuration. `src/font_loader.cpp` defines the
accepted string/object/array forms, hinting values, migration, and mandatory Unifont fallback.
`src/sdl_font.*` owns runtime font instances and glyph/texture caches. Bundled files live under
`data/font/`.

## Configuration contract

`typeface`, `gui_typeface`, `map_typeface`, and `overmap_typeface` may be one path or an ordered
fallback list. Object entries can declare `path`, `hinting`, and `antialiasing`. Preserve the
fallback that supplies missing Unicode glyphs; a Latin-only visual check is insufficient.

## Contributor workflow

Confirm the font's redistribution and embedding license before adding a binary. Record source,
version, author/foundry, license, subset/transformation, and expected role. Do not replace a
font file under the same name without reviewing metrics, coverage, package size, and attribution.

## Validation

Test Latin, Simplified/Traditional Chinese, combining marks, wide characters, symbols, fallback,
line drawing, narrow UI, map/overmap alignment, DPI/scaling, hinting modes, and renderer reset.
Verify texture lifecycle changes on **SDL3** (`SDL2` has been removed).

## Performance and ownership

Font objects own cached glyph textures; renderer recovery releases/rebuilds or lazily repopulates
them. Unbounded glyph/color caches can consume GPU memory. Font paths and metadata persist in
user configuration; GPU resources never do.

## Generated data

Do not commit local font caches or atlases. A deliberately generated subset may be tracked only
with its reproducible generator, source license, Unicode coverage input, and validation.
