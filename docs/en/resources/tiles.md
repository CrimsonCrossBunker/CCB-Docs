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
- gfx/tile_config_template.json
- src/legacy_frontends/sdl/sdltiles.h
- .github/workflows/compose-tilesets.yml
source_symbols:
- void load_tileset()
source_queries:
- tile_info
source_fingerprint: 59f77d2cbdaaf2a8a50b7280ed25fef84bd5ed952b61a08ea69f7ca23c10311e
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: afc5ff5351fe944167f76f1dc75ea5a26bacb38ebb2e4c39c58980f4e5b3ec34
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: gfx/tile_config_template.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/gfx/tile_config_template.json
- path: src/legacy_frontends/sdl/sdltiles.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/sdl/sdltiles.h
- path: .github/workflows/compose-tilesets.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/compose-tilesets.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28resources.tiles%29%3A+&body=Document+ID%3A+resources.tiles%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Tilesets

Tilesets map game IDs and variants to sprites and sprite sheets. Loading rules, atlas composition, fallback chains, rotations, multitile connections, overlays, and asset licensing are all part of the tileset contract.

## Binding a sprite to a new item

A minimal `tile_config.json` specifies the grid dimensions in `tile_info` and lists sprite sheets under `tiles-new`:

```json
{
  "tile_info": [{ "width": 32, "height": 32 }],
  "tiles-new": [{
    "file": "tiles.png",
    "tiles": [
      { "id": "my_charm", "fg": 0, "rotates": false }
    ]
  }]
}
```

- `width` / `height` (required, integer): tile cell size in pixels.
- `file` (required, string): path to the sheet PNG relative to the tileset directory.
- `id` (required, string or string array): game entity IDs bound to this entry.
- `fg` (integer or object): zero-based foreground sprite index; pair with `bg` for a background layer.
- `rotates` (optional, boolean): whether the sprite rotates with facing. Check `gfx/tile_config_template.json` for a starting shape of common IDs.

> Renaming a game ID without updating its tile entry can silently fall back to placeholder art even when JSON validation passes.

## Composition workflow and authoritative files

Bundled and release tilesets are assembled by `.github/workflows/compose-tilesets.yml` in two steps:

1. Build `json_formatter` and package it alongside `tools/gfx_tools`.
2. Run `python3 tools/gfx_tools/compose.py` against upstream tileset sources to generate `tile_config.json`, composed sheets, and `tileset.txt` (plus optional `fallback.png` and `layering.json`). Precomposed sets such as `MSX++UndeadPeopleEdition` are downloaded and copied straight into `gfx/`.

Authoritative inputs in CCB:

- `gfx/` holds bundled tileset metadata and assets; `gfx/tile_config_template.json` is a reference shape, not a substitute for loading the game.
- `src/legacy_frontends/sdl/sdltiles.h` and the tile loader own runtime behavior (the legacy `doc/TILESET.md` file is no longer present in the CCB source tree).
- Never hand-edit a generated sprite sheet when the compositing source is maintained separately. Keep source sprites, entry JSON, metadata, and license notices together.

## Validation

Run the repository JSON contract check first:

```sh
# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

Then launch a tiles build and sample changed IDs in game. Verify missing or duplicate IDs, sprite bounds, fallback art, rotations and multitile connections, overlays, zoom/scaling, map and overmap views, and loading from a clean package. Clean composition alone does not prove visual correctness.

## Performance, packaging, and licensing

Atlas dimensions, texture counts, fallback chains, and repeated variant lookups affect startup time, memory, and redraw cost. Keep large composed sheets as CI/release artifacts instead of committing generated blobs.

Every imported sprite needs a compatible license and explicit provenance. "From an upstream tileset" is not enough: record the source repository and path, author where available, license, and any edits.

## Sub-tile Vehicles (1/8-Grid) & Z-Ordering

Vehicles with `"grid_scale": 8` place parts in `1/8`-tile local units and render with continuous rotation and sub-tile pivot offsets:

- **Lookup priority**: Checks `vp_subtile_<id>_<variant>` -> right-to-left truncation -> `vp_subtile_<id>`, then standard `vp_<id>*`, then repeats along `looks_like`. Parts flagged `VEHICLE_SHELL` skip generic `looks_like: roof` fallbacks and only render when an explicit `vp_subtile_<id>` or `vp_<id>` entry exists.
- **Canonical orientation & scaling**: Base/index `0` sprites must face **North (`0°` / Up)** (`[N, E, S, W]` or `[N/S, E/W]`); both `fg` and `bg` rotate with the chassis. Set `"subtile_scale": false` on pre-proportioned `1/8`-grid sprites; otherwise legacy `1x1` sprites auto-scale from `vehicle::effective_sub_size`.
- **Semantic layers (`vehicle_z_order`)**: Parts sort by `(vehicle_z_order, screen_y)` (stock defaults: frames `50`, wheels `60`, seats/cargo `70`, hoods/frunks `71`, obstacle doors `72`, quarterpanels/walls/windows `73`, lights `74`). Open/broken panels resolve via `additional_tiles`.

## Color Grading Masks (`color_grading_mask`) & Frozen Zombies

Items, monsters, terrain, and furniture accept an optional `color_grading_mask` object (`{ "color": "#64A0EB", "intensity": 0.35, "opacity": 0.8 }`; `opacity` must be omitted or `1` on terrain/furniture) applied before scene lighting, night vision, and map-memory shaders in both 2D and experimental 3D renderers.

- With `copy-from`, omitting inherits, `{}` sets an identity mask, and `null` clears inheritance. In Lua (`ccb.content.Item`/`Monster`/`Terrain`/`Furniture`), supply `color_grading_mask` as a table; query or mutate runtime overrides on live items and creatures via `ccb.services.items` and `ccb.services.creatures` `get_color_grading_mask` / `set_color_grading_mask`.
- Weather-frozen flesh zombies request the `frozen` variant (`mon_zombie_var_frozen`, or `rid_<monster_id>_var_frozen` when mounted); when absent, the renderer automatically tints the regular sprite with `#64A0EB` at `0.35` intensity.
