---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: resources.tiles
title: Tilesets
language: en
status: active
doc_type: reference
audiences:
- new-contributor
- experienced-contributor
- maintainer
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: Pending human review
source_paths:
- doc/TILESET.md
- gfx/tile_config_template.json
- src/sdltiles.h
- .github/workflows/compose-tilesets.yml
source_symbols:
- void load_tileset()
source_queries:
- TILESETS
source_fingerprint: adba921f888965b61f7bca7ba55c952001bc463bf0d695c2acb80c6f9630b049
authority: source-and-tests
verified_commit: d32b9cc880a85480840d82cfa05d256c78a16615
verified_at: '2026-08-02'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 8ef227d6eb88eb4e40cfcf30236e4bfbf018727632f65ef1806ea592309dfe41
prerequisites:
- platforms.ui
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- json-load
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: resources-tiles
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/resources/tiles/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/resources/tiles/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/resources/tiles/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/resources/tiles/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/d32b9cc880a85480840d82cfa05d256c78a16615
source_urls:
- path: doc/TILESET.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/d32b9cc880a85480840d82cfa05d256c78a16615/doc/TILESET.md
- path: gfx/tile_config_template.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/d32b9cc880a85480840d82cfa05d256c78a16615/gfx/tile_config_template.json
- path: src/sdltiles.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/d32b9cc880a85480840d82cfa05d256c78a16615/src/sdltiles.h
- path: .github/workflows/compose-tilesets.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/d32b9cc880a85480840d82cfa05d256c78a16615/.github/workflows/compose-tilesets.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28resources.tiles%29%3A+&body=Document+ID%3A+resources.tiles%0ALanguage%3A+en%0AVerified+commit%3A+d32b9cc880a85480840d82cfa05d256c78a16615%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Tilesets

Tilesets map game IDs and variants to sprites and tilesheets. Runtime loading, composition,
package metadata, ID fallback, rotations, multitile/connect rules, overlays, and licensing are
all part of the contract.

## Authoritative paths

- `doc/TILESET.md` describes the supported tile JSON concepts and composition model.
- `gfx/` contains bundled tileset metadata and assets; `gfx/tile_config_template.json` is a
  starting shape, not a substitute for a real load.
- `src/sdltiles.*` and the tile loader define runtime behavior.
- `.github/workflows/compose-tilesets.yml` defines checked composition and distributable assets.

## Ownership and IDs

Game JSON owns entity IDs. A tile entry references those IDs and may add variants, rotations,
multitile pieces, seasonal/gender forms, overlays, or fallback. Renaming a game ID without
coordinating tiles can silently degrade to fallback art even when JSON still loads.

## Contributor workflow

Keep source sprites, tile entry JSON, tilesheet metadata, and license/attribution together.
Compose with the workflow/tool used by the repository, review its warnings, then launch the
result in a tiles build. Do not edit a generated tilesheet when the compositing source is the
maintained input.

## Validation

Validate JSON/composition, missing and duplicate IDs, sprite bounds, fallback behavior,
rotations/connections, overlays, zoom/scaling, both map and overmap views, and a clean packaged
load. Sample changed IDs in game; composition success alone cannot prove visual correctness.

## Performance and packaging

Atlas dimensions, texture count, fallback chains, and repeated variant lookup affect startup,
memory, and redraw. Keep generated sheets and source art roles explicit. Large composed output
can be a release/CI artifact when the repository workflow treats it as generated.

## Licensing

Every imported sprite needs compatible licensing and attribution. “From an upstream tileset”
is not sufficient provenance: record source repository/path, author where available, license,
and transformation.

## Sub-tile Vehicles (1/8-Grid) & Z-Ordering

Vehicles with `"grid_scale": 8` place parts in `1/8`-tile local units and render with continuous rotation and sub-tile pivot offsets:

- **Lookup priority**: Checks `vp_subtile_<id>_<variant>` -> right-to-left truncation -> `vp_subtile_<id>`, then standard `vp_<id>*`, then repeats along `looks_like`. Parts flagged `VEHICLE_SHELL` skip generic `looks_like: roof` fallbacks and only render when an explicit `vp_subtile_<id>` or `vp_<id>` entry exists.
- **Canonical orientation & scaling**: Base/index `0` sprites must face **North (`0°` / Up)** (`[N, E, S, W]` or `[N/S, E/W]`); both `fg` and `bg` rotate with the chassis. Set `"subtile_scale": false` on pre-proportioned `1/8`-grid sprites; otherwise legacy `1x1` sprites auto-scale from `vehicle::effective_sub_size`.
- **Semantic layers (`vehicle_z_order`)**: Parts sort by `(vehicle_z_order, screen_y)` (stock defaults: frames `50`, wheels `60`, seats/cargo `70`, hoods/frunks `71`, obstacle doors `72`, quarterpanels/walls/windows `73`, lights `74`). Open/broken panels resolve via `additional_tiles`.

## Color Grading Masks (`color_grading_mask`) & Frozen Zombies

Items, monsters, terrain, and furniture accept an optional `color_grading_mask` object (`{ "color": "#64A0EB", "intensity": 0.35, "opacity": 0.8 }`; `opacity` must be omitted or `1` on terrain/furniture) applied before scene lighting, night vision, and map-memory shaders in both 2D and experimental 3D renderers.

- With `copy-from`, omitting inherits, `{}` sets an identity mask, and `null` clears inheritance. In Lua (`ccb.content.Item`/`Monster`/`Terrain`/`Furniture`), supply `color_grading_mask` as a table; query/mutate runtime overrides on live items and creatures via `ccb.services.items` and `ccb.services.creatures` `get_color_grading_mask` / `set_color_grading_mask`.
- Weather-frozen flesh zombies request the `frozen` variant (`mon_zombie_var_frozen`, or `rid_<monster_id>_var_frozen` when mounted); when absent, the renderer automatically tints the regular sprite with `#64A0EB` at `0.35` intensity.
