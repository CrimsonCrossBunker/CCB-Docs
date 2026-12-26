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
translation_source_fingerprint: cba8c0001c36e3ccf40f5dfd1552a1cd1b63161337d33826010ccc7f04434311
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

## State Modifiers (UV Pixel Offsetting)

> Provenance & attribution: Ported from Cataclysm-BN PR [#7929](https://github.com/cataclysmbn/Cataclysm-BN/pull/7929) by **AzmodiusX (Jarreth Weiler)** (commit range `9fbc54523b6318cf485cee9123a7f319cae4801c..3fb764cee73080a1ddde054400d3eaa69856532c`, license `CC-BY-SA-3.0`), adapted to CCB's SDL3 renderer and decoupled `character_state_snapshot`.

State modifiers let tilesets and `mod_tileset` packs dynamically adjust character and overlay sprites at runtime based on character state (crouching, downed, lying down, activity, body size) using **UV mapping images**, avoiding separate artwork for every pose.

### UV Mapping Modes

Each modifier sprite encodes horizontal sampling (X) in its red channel (R) and vertical sampling (Y) in its green channel (G). Blue (B) is ignored, and `alpha = 0` renders transparent:

- **Offset mode (`"use_offset": true`, default)**: `(127, 127)` is neutral (no displacement), `0` shifts `-127` pixels, and `255` shifts `+128` pixels. Multiple modifiers stack additively. Good for small local regions without rounding artifacts.
- **Normalized mode (`"use_offset": false`)**: R/G encode normalized absolute coordinates inside the modifier sprite's own bounds (`(0, 0)` bottom-left, `(255, 255)` top-right). Rotating or scaling the UV image directly rotates or scales the sprite, and multiple modifiers chain by resampling through each other.

### `tiles-new` JSON Structure

Add a `state-modifiers` array alongside `tiles` inside a `tiles-new` entry in `tile_config.json` or `mod_tileset.json` (with optional `global-warp-whitelist` / `global-warp-blacklist` defaults):

```json
{
  "type": "mod_tileset",
  "compatibility": [ "UNDEAD_PEOPLE_BASE", "UNDEAD_PEOPLE", "MSX++DEAD_PEOPLE" ],
  "tiles-new": [
    {
      "file": "uv-tiles-ex.png",
      "sprite_width": 64,
      "sprite_height": 96,
      "sprite_offset_x": -16,
      "sprite_offset_y": -48,
      "tiles": [],
      "state-modifiers": [
        {
          "id": "movement_mode",
          "override": false,
          "use_offset": false,
          "blacklist": [ "wielded_" ],
          "tiles": [
            { "id": "walk", "fg": null },
            { "id": "crouch", "fg": 2 },
            { "id": "run", "fg": null }
          ]
        }
      ]
    }
  ]
}
```

#### Modifier Group Fields

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Modifier group identifier; must match one of the supported groups below. |
| `override` | bool | If `true` and the active state resolves to a non-null `fg` sprite, lower-priority groups are skipped. Default: `false`. |
| `use_offset` | bool | `true` for offset mode, `false` for normalized UV mode. Default: `true`. |
| `tiles` | array | Required list of state-to-sprite mappings. |
| `whitelist` | array | Optional. Only apply to overlays matching these prefixes. |
| `blacklist` | array | Optional. Exclude overlays matching these prefixes. |

#### `tiles` Entry Fields

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | State identifier within the group. |
| `fg` | int / null | Local sprite index within the current atlas sheet; `null` or omitted means identity (no change). |
| `offset_x` | int | Optional per-tile override for `sprite_offset_x` (for oversized modifier sprites). |
| `offset_y` | int | Optional per-tile override for `sprite_offset_y` (for oversized modifier sprites). |

#### Global `tiles-new` Filter Fields

| Field | Type | Description |
| --- | --- | --- |
| `global-warp-whitelist` | array | Default whitelist prefixes when a group defines neither `whitelist` nor `blacklist`. |
| `global-warp-blacklist` | array | Default blacklist prefixes when a group defines neither `whitelist` nor `blacklist`. |

### Supported Modifier Groups

| Group ID | States | Description |
| --- | --- | --- |
| `movement_mode` | `walk`, `run`, `crouch`, `prone` | Character movement stance (CCB models prone as the `prone` move mode) |
| `downed` | `normal`, `downed` | Whether character has the `downed` effect |
| `lying_down` | `normal`, `lying` | Whether character has the `lying_down` effect (e.g., sleeping) |
| `activity` | `none`, activity IDs | Current activity (e.g., `ACT_CRAFT`, `ACT_READ`) |
| `body_size` | `tiny`, `small`, `medium`, `large`, `huge` | Character body size (affected by mutations) |

### Priority, Overrides, and Overlay Filtering

- Groups are evaluated in array order (index `0` = highest priority). When `"override": true` triggers on a non-null `fg` modifier, all lower-priority groups are skipped.
- A `mod_tileset` group replaces an existing group when `(id, whitelist, blacklist)` matches after sorting and deduplicating filter lists.
- Filters match overlay ID prefixes (e.g., `"wielded_"` matches `"wielded_katana"`; common prefixes include `worn_`, `mutation_`, `effect_`, and `bionic_`). Specifying either filter on a group overrides the global filter lists.
- **Base sprite behavior**: The base character sprite (skin, eyes, hair) is not an overlay and has no prefix. Groups with a `whitelist` never apply to the base sprite; groups with only a `blacklist` (or no filters) apply normally. Keep filters for duplicate group IDs mutually exclusive (e.g., one `blacklist: ["wielded_"]` and one `whitelist: ["wielded_"]`).

### Dedicated Per-State Sprite Override (`<id>_<state>`)

When `STATE_MODIFIERS` is enabled, the renderer checks exact tile IDs for dedicated replacement sprites in priority order before falling back to UV warping. When a matching sprite exists, **that sprite is drawn directly with UV warp skipped** for that layer. This works in any tileset or `mod_tileset`, with or without `Dynamic_Character`:

1. `_downed` (`downed` effect)
2. `_lying` (`lying_down` effect)
3. `_<movement_mode>` (when not `walk`, e.g., `_prone`, `_crouch`, `_run`)
4. `_<activity>` (when not `none`, e.g., `_ACT_CRAFT`, `_ACT_READ`)
5. `_<body_size>` (when not `medium`, e.g., `_tiny`, `_small`, `_large`, `_huge`)

Examples: `player_male_prone`, `player_female_prone`, `npc_male_prone`, `worn_jeans_prone`, `wielded_katana_prone`. Floating status icons (`effect_*` and movement-mode badges such as `crouch`, `run`, `prone`) are excluded from both state-sprite override and UV warping.

### Authoring Normalized UV Sprites (`use_offset = false`)

1. Start from the identity UV map:

![UV identity map](img/uv_identity.png){ width="128" height="128" }

2. Translate, rotate, or scale pixels in that UV map to produce the desired deformation on the character sprite:

<details markdown="1"><summary>Standing</summary>

Unedited identity UV map:

![UV identity map](img/uv_identity.png){ width="256" height="256" }
![Standing result](img/uv_identity_result.png){ width="256" height="256" }

</details>

<details markdown="1"><summary>Crouching</summary>

Most UVs are shifted downward with the topmost pixels dropped:

![UV crouch map](img/uv_crouch.png){ width="256" height="256" }
![Crouching result](img/uv_crouch_result.png){ width="256" height="256" }

</details>

<details markdown="1"><summary>Lying Down</summary>

The whole UV image is rotated and shifted slightly downward:

![UV lying down map](img/uv_lying_down.png){ width="256" height="256" }
![Lying down result](img/uv_lying_down_result.png){ width="256" height="256" }

</details>

### Bounds, Limitations, and Performance

- Modifiers only affect the rectangle covered by `sprite_width × sprite_height` at `(sprite_offset_x, sprite_offset_y)`; source pixels outside those bounds pass through unchanged. The bundled example mod `data/mods/Dynamic_Character/` uses `64×96` at `(-16, -48)` to cover oversized overlays such as wielded weapons.
- Because tiles draw row by row from top to bottom, warped pixels extending **downward** into the next row can be overwritten by that row's terrain. Extensions upward, left, or right render normally.
- Toggle the feature at runtime via graphics option `STATE_MODIFIERS` (*Character state modifiers*, default `true`, requires `USE_TILES`). CCB retains CPU surfaces only for sprite indices actually referenced by `state-modifiers` and caches warped GPU textures by `(source sprite, composite hash, sprite_offset)`.
- The bundled example mod lives at `data/mods/Dynamic_Character/` (using Lua-first `mod.lua` + `main.lua` + `tileset.lua`, with `id = "sample-uv-mod"`, `category = "graphical"`, `dependencies = { "ccb" }`, declaring `state_modifiers` through `ccb.services.tileset.register`).
- In Lua-first `ccb.services.tileset.register`, atlas tables also accept `state_modifiers`, `global_warp_whitelist`, and `global_warp_blacklist` (snake_case fields, `fg` as `integer | nil`; modifier-only atlases with `tiles = {}` are accepted).
