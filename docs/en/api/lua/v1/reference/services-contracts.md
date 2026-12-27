---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services-contracts
title: Return Values & Pitfalls
language: en
status: active
doc_type: reference
audiences:
- mod-author
- api-user
- experienced-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 60
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/types/ccb_platform_v1.d.lua
- data/lua/reference/ccb_platform_api_v1_coverage.schema.json
- tools/lua_api/platform_api_reflection.py
- tools/lua_api/check_luals_declarations.py
- tests/lua_platform_luals_reflection_test.cpp
- src/scripting/lua_platform/npcs/npcs_dialogue_ui.cpp
- src/scripting/lua_platform/creatures/creatures_combat.cpp
- src/scripting/lua_platform/creatures/creatures_queries.cpp
- src/scripting/lua_platform/lua_platform_variables.cpp
- src/scripting/lua_platform/lua_platform_dialogue.cpp
source_symbols:
- monster_configured
- open_dialogue
- knockback
source_queries:
- CcbCreatureSnapshot
- CcbCreatureNearbyOptions
source_fingerprint: d74cb1de9a82eb87d428d10660a65d5ac1e30965e0d7f5f754409caad26b82a9
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: b430da18e2db4c7f93170c0d49f1c1cae03e1e4ade9ee85d4cf5dfc1a6d140f0
prerequisites:
- api.lua.platform-v1.overview
- api.lua.v1.reference.services
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-contracts/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-contracts/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-contracts/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-contracts/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/lua/reference/ccb_platform_api_v1_coverage.schema.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1_coverage.schema.json
- path: tools/lua_api/platform_api_reflection.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/platform_api_reflection.py
- path: tools/lua_api/check_luals_declarations.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/check_luals_declarations.py
- path: tests/lua_platform_luals_reflection_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/lua_platform_luals_reflection_test.cpp
- path: src/scripting/lua_platform/npcs/npcs_dialogue_ui.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/npcs/npcs_dialogue_ui.cpp
- path: src/scripting/lua_platform/creatures/creatures_combat.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/creatures/creatures_combat.cpp
- path: src/scripting/lua_platform/creatures/creatures_queries.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/creatures/creatures_queries.cpp
- path: src/scripting/lua_platform/lua_platform_variables.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_variables.cpp
- path: src/scripting/lua_platform/lua_platform_dialogue.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_dialogue.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services-contracts%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services-contracts%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Return Values & Pitfalls

Every call across the 68 submodules under `ccb.services.*` enforces **fail-closed validation** and **detached value copies**: Lua scripts never hold raw C++ pointers and never mutate the wrong object after an entity dies, moves across pockets, or unloads from the reality bubble.

To balance strict safety with fast spatial queries, `ccb.services` uses three return conventions, three bounded pagination cursor styles, generation-checked handles and domain tokens, and explicit coordinate frames. Mastering these shared contracts keeps your service calls bug-free across the entire API surface.

[Services Overview](services.md) · [Characters & Stats](services-characters.md) · [Combat, Monsters & Spells](services-combat.md) · [Items, Inventory & Trade](services-items.md) · [World, Map & Vehicles](services-world.md) · [NPCs, Factions & Missions](services-npcs.md) · [Time, UI & Utilities](services-utility.md)

---

## Three Return Contracts

The single most common mistake when learning `ccb.services.*` is assuming every function wraps its return value in `{ ok = true, value = ... }`. Services follow three distinct patterns based on what they touch:

### Standard Result Envelope

Functions that **mutate game state** or **inspect live entities via handles or tokens** return a `CcbResult` table: `{ ok = true, value = ... }` on success, or `{ ok = false, error = { code = string, message = string } }` when rejected.

```lua
local ccb = require("ccb")
-- Grab a generation-bound GameHandle for the active player avatar
local avatar = ccb.services.handles.avatar()

-- Live entity inspections return a CcbResult envelope: always check res.ok before touching res.value
local res = ccb.services.characters.snapshot(avatar)
if not res.ok then
    -- res.value is nil on stale/invalid handles; inspect res.error.code for machine-readable diagnostics
    ccb.services.messages.add("Snapshot failed [" .. res.error.code .. "]: " .. res.error.message, "warning")
    return
end
-- Safe to read detached copy fields once res.ok is true
local actor_name = res.value.name
```

- **`res.ok` (`boolean`)**: True only when the operation succeeded and `res.value` is populated; false when `res.error` is present.
- **`res.error.code` (`string`)**: Stable machine-readable code suitable for branching, paired with human-readable `res.error.message`. Common error codes include:
    - **Runtime / world generation invalidation**: `"stale_runtime"` (after hot reload or runtime shutdown), `"stale_world"` (after world reload or session switch).
    - **Entity identity expiration**: `"stale_identity"`, `"stale_avatar_identity"`, `"stale_monster_identity"`, `"stale_item"`, `"stale_vehicle"`, `"stale_vehicle_part"`, `"stale_camp"` (the referenced entity died, changed holders, was replaced, or left the loaded bubble).
    - **Handle kind or subtype mismatch**: `"wrong_kind"` (e.g., passing an item handle to a creature service), `"wrong_subtype"` (e.g., passing a monster handle to a Character-only API or an NPC handle to an avatar-only API), `"wrong_vehicle"`.
    - **Domain rejection**: `"invalid_item"`, `"invalid_camp"`, `"unsupported_vehicle_mutation"` (mutating a read-only vehicle zone), `"unsupported_transfer"` (partially splitting a non-empty container stack).
- **Mutating service families returning `CcbResult`**:
    - `services.activities`: `clear_backlog`, `dismount`, `drop_nonfavorite_items`, `read`, `resume`, `socialize`, `start_training`, `suspend`, `target_practice`, `wait_for_npc`.
    - `services.npcs`: `stop_temporary_following`, `make_neutral`, `start_fleeing`, `start_mugging`, `join_player`, `leave_player`, `set_guarding`, `become_hostile`, `warn_player_departure`, `clear_stolen_item_claim`, `destinations`, `plan_travel`, `set_goal`, `lead_to`, `set_guard_position`, `companion_state`, `set_companion_role`, `open_companion_missions`, `offer_item`, `open_control_menu`, `take_control`.
    - `services.overmap`: `closest(origin, options?)`, `closest_city(origin, known?)`, `random(origin, options?)` (when nothing matches, `res.ok == true` and `res.value == nil`).
    - `services.gameplay.environment.clear_saved_dimension(dimension)`.

### Direct Spatial and Mission Pages

Exactly **five handle-taking query calls** return their data table directly on success (`page.ok` is `nil`!) and return `{ ok = false, error = ... }` **only** when the observer/owner handle or map is invalid.

**Never write `if page.ok then` or `if not page.ok then` on these five calls—always test `if page.ok == false then`:**

```lua
local ccb = require("ccb")

-- Scan visible hostile monsters within 12 map squares, capped at 32 results (max limit is 256)
local page = ccb.services.creatures.nearby(avatar, {
    radius = 12,
    kind = "monster",
    attitude = "hostile",
    visible_only = true,
    limit = 32,
})
-- page.ok is nil on success, so check page.ok == false explicitly to catch stale observer handles
if page.ok == false then
    return
end
for _, entry in ipairs(page.items) do
    -- entry.handle is a live GameHandle; entry.snapshot is a detached CcbCreatureSnapshot
end
```

| Direct-Table Call | Success Return Table | Failure Return |
| --- | --- | --- |
| `services.creatures.nearby(observer, options?)` | `CcbCreatureNearbyPage` (`items`, `total`, `returned`, `offset`, `radius`, `limit`, `kind`, `attitude`, `origin`, `visible_only`, `include_avatar`, `include_hallucinations`, `has_more`, `truncated`) | `{ ok = false, error }` |
| `services.characters.nearby(observer, options?)` | `CcbCharacterNearbyPage` (same pagination and filter fields, restricted to characters/NPCs/avatars) | `{ ok = false, error }` |
| `services.creatures.visible_monsters(observer, direction)` | `CcbVisibleMonsterSummary` (`direction`, `count`, `type_count`, `present`, `dangerous`) | `{ ok = false, error }` |
| `services.missions.active(owner, options?)` | `CcbMissionActivePage` (`items`, `total`, `offset`, `limit`, `returned`, `has_more`, `owner`) | `{ ok = false, error }` |
| `services.missions.list(owner, options?)` | `CcbMissionPage` (same pagination fields plus echoed `status` filter) | `{ ok = false, error }` |

### Read-Only Catalogs and Helpers

Definition catalogs, engine limits, active Mod checks, and pure value/coordinate constructors return plain tables, arrays, or scalars with **no `.ok` field at all**:

```lua
local ccb = require("ccb")

-- Read-only catalogs, engine limits, and active-Mod checks return plain tables or booleans with no .ok field
local limits = ccb.services.recipes.limits()
-- Definition lookups require a typed GameId<spell> rather than a raw string
local spell_id = ccb.services.types.id("spell", "my_spell")
local def = ccb.services.spells.definition(spell_id)
local active = ccb.services.mods.is_active("dda")
```

| Category | Plain-Return Calls |
| --- | --- |
| **Content catalogs** | `npcs.{classes, class}`, `vehicles.{definitions, definition}`, `achievements.{definitions, definition}`, `addictions.{definitions, definition}`, `bionics.{definitions, definition}`, `martial_arts.{definitions, definition, technique_definitions}`, `mutations.{definitions, definition}`, `proficiencies.{definitions, definition, categories, category}`, `skills.{definitions, definition}`, `spells.{definitions, definition}`, `statistics.{definitions, definition, transformations, event_types}`, `vitamins.{definitions, definition}`, `spawns.group_members` |
| **Limits & environment** | `recipes.limits()`, `requirements.limits()`, `overmap.limits()`, `time.{snapshot, calendar, limits}`, `constants.snapshot()`, `safety.snapshot()`, `messages.recent(limit?)`, `mods.{active, is_active}`, `options.get(name)` |
| **World & overmap reads** | `world.{bounds, dimension, has_line_of_sight, tile_has_flag, light_level, field_strength, region, items_nearby, vehicles}`, `overmap.{search, matches, is_camp, is_camp_start, is_in_city}` |
| **Values & registries** | `coords.*`, `enums.*`, `serde.*`, `units.*`, `random.real`, `registry.{kinds, get, list, revision, monster_default_faction}`, `registry.definitions.{kinds, describe, exists, get, list, revision}`, `sound.{play, play_ambient, channels}`, `targeting.*` |

---

## Pagination and Cursors

To prevent unbounded memory spikes or frame stalls, every collection query in CCB is bounded and uses one of three pagination styles depending on the underlying store.

### Offset and Limit Pages

Most flat list queries (`creatures.nearby`, `missions.active`, `zones.list`, `factions.list`, `hordes.*`, `vehicles.definitions`) accept `offset` and `limit` inside `options` and return `has_more` (or `truncated`) on the page table:

```lua
local ccb = require("ccb")

local offset = 0
local limit = 50 -- Page limit typically ranges from 1..256; offset defaults to 0
while true do
    -- zones.list wraps its page in CcbResult (for bare-page calls like missions.active, test page.ok == false)
    local res = ccb.services.zones.list({ offset = offset, limit = limit })
    if not res.ok then break end
    local page = res.value
    for _, z in ipairs(page.items) do
        -- Inspect z.token (ZoneToken), z.name, and z.kind on each detached zone snapshot
    end
    -- Stop once has_more is false on the final page
    if not page.has_more then break end
    offset = offset + page.returned
end
```

- **Request bounds**: `offset` defaults to `0` (typically capped at `1,000,000`); `limit` is typically `1..256` (`world.points_nearby` allows up to `1024`).
- **Response fields**: `items` (dense 1-based array), `total` (total matching items before paging), `offset`, `limit`, `returned` (entries in `items`), and `has_more` (`boolean`).

### Lexicographic Key Cursors

When enumerating saved keys in `ccb.state.world.keys` or `ccb.state.character.keys`, advance using the exclusive bytewise cursor `after_key` and response field `next_after`:

```lua
local ccb = require("ccb")

-- Pass nil to start from the first lexicographic key; reset cursor to nil if keys are added/deleted mid-scan
local cursor = nil
repeat
    -- Request up to 50 keys per page (valid range 1..200; defaults to 20 when omitted)
    local page = ccb.state.world.keys(cursor, 50)
    for _, key in ipairs(page.items) do
        local val = ccb.state.world.get(key)
    end
    -- next_after is an exclusive bytewise cursor and becomes nil on the final page
    cursor = page.next_after
until cursor == nil
```

- **Cursor semantics**: `after_key` does not need to match an existing key; `requested_limit` ranges from `1` to `200` (default `20`). `page.next_after` is `nil` on the final page. Restart pagination from `nil` if keys are inserted or deleted between pages.

### Single-Use Item Continuations

Because pockets and nested containers form trees of arbitrary depth, `ccb.services.items.page(holder, options?, continuation?)` issues an opaque **single-use continuation token** (`CcbItemPageContinuation`, exposed on both `page.continuation` and alias `page.next`):

```lua
local ccb = require("ccb")

-- Root CcbItemHolder scanning the player's inventory recursively up to depth 8 (max_depth cap 64, page_size cap 256)
local holder = { kind = "character", character = avatar, slot = "inventory" }
local opts = { page_size = 64, max_depth = 8, recursive = true }
local cursor = nil

repeat
    -- Keep holder and opts identical across pages and do not mutate items inside holder mid-traversal
    local res = ccb.services.items.page(holder, opts, cursor)
    if not res.ok then break end
    local page = res.value
    for _, entry in ipairs(page.items) do
        -- entry.handle is a live Item GameHandle; entry.depth and entry.holder describe its exact pocket location
    end
    -- continuation is a single-use opaque cursor; becomes nil on completion or stale_cursor stop
    cursor = page.continuation
until cursor == nil
```

- **`holder` (`CcbItemHolder`) root**: Accepts `'character'` (`character` + `slot = 'inventory'|'worn'|'wielded'`), `'map_tile'` (`tile = MapTileToken`), `'container_pocket'` (`container` item handle + 0-based `pocket_index`), or `'vehicle_cargo'` (`vehicle` + stable `part` handle).
- **`options` defaults**: `page_size` defaults to `64` (max `256`); `max_depth` defaults to `8` (max `64`); `recursive` defaults to `true`.
- **Single-use rule**: Never construct `continuation` manually or reuse a consumed cursor twice. If `holder`, `options`, or any item inside the holder changes before the next call, traversal stops safely with `stop_reason == "stale_cursor"`. Natural completion sets `page.complete == true` and `page.continuation == nil`.

---

## Handles and Generation Tokens

### GameHandle Validity Lifecycle

A `GameHandle` is a generation-bound capability reference to a live world object—never a permanent database primary key:

```lua
local function inspect_handle(h)
    -- Verify runtime, world, and entity identity generations first via :is_valid()
    if not h or not h:is_valid() then
        -- Call :status() on an invalid handle to read the machine-readable error.code reason
        local st = h and h:status()
        return false, st and st.error and st.error.code or "nil_handle"
    end
    -- Read detached locator metadata (never cache live GameHandle userdata across turns or inside ccb.state)
    local loc = h:locator()
    return true, h.kind .. ":" .. h.subtype .. "#" .. tostring(loc.stable_id)
end
```

- **Fields and methods**:
    - `h.kind`: Broad storage kind—`'creature'|'item'|'vehicle'|'vehicle_part'|'camp'|'computer'|'none'` (`'computer'` represents interactive terminal furniture).
    - `h.subtype`: Diagnostic subtype—`'avatar'|'character'|'npc'|'monster'|'creature'|'item'|'vehicle'|'vehicle_part'|'camp'|'computer'`. Domain APIs still re-verify the exact live subtype on every call.
    - `h.identity_generation`: Increments whenever the entity dies, transfers between holders/pockets, upgrades in place, or unloads from the reality bubble.
    - `h:is_valid()`: Fast boolean check across runtime, world, and entity identity generations.
    - `h:status()`: Returns a `CcbResult` whose `error.code` diagnoses why an invalid handle was rejected.
    - `h:locator()`: Detached identity table `{ scope, stable_id, owner_generation, position = { x, y, z }, path }`.
- **Persistence rule**: Never stash `GameHandle` values in module-level globals across turns or put them inside `ccb.state` tables. Pass live actors through `ccb.tasks.after(..., actor, participants)` or `require("ccb_hooks").schedule(..., { actor = ..., target = ... })`.

### Domain Token Types

Specialized subsystems issue generation-bound tokens tailored to their domain concurrency rules (each providing `:is_valid()`):

| Token Type | Issued By | Bound Identity & Invalidation Rules |
| --- | --- | --- |
| `MapTileToken` | `services.map.tile(abs_ms)` | Bound to an `abs_ms` tile inside the loaded reality bubble; `map.edit` and `map.trap_set` also require compare-and-swap against `snapshot.revision` |
| `OvermapTileToken` | `services.overmap.tile(abs_omt)` | Bound to an `abs_omt` coordinate and runtime/world/owner generations; supports `==` equality |
| `ZoneToken` | `services.zones.{list, at, create}` | Exposes `kind` (`'global'\|'personal'\|'vehicle'`) and read-only booleans `personal` and `vehicle`; personal zone `set_position` requires `relative_start` / `relative_end`; vehicle zones are read-only |
| `MissionToken` | `services.missions.*` | Binds mission `uid` + `identity_generation` + runtime/world generations; raw integer `uid` alone cannot resume a replaced mission |
| `HordeEntityToken` | `services.hordes.*` | Binds `abs_ms` position, `GameId<monster>`, and 4 generations for tracked overmap horde entities |
| `LegacyHordeToken` | `services.hordes.*` | Binds `abs_sm` submap position and `GameId<monster_group>` for legacy monster groups |
| `TradeQuoteToken` | `services.trade.quote(...)` | Single-turn trade quote bound to seller, buyer, pricing, faction, debt, opinion, `holder_mutation_generation`, and `expires_turn`; **any item mutation anywhere invalidates all active quotes** |

*(Note: `CampBlueprintToken` is a static recipe `:camp_blueprint` capability entry `{ id, amount? }`, not a live runtime token.)*

---

## Coordinate Spaces and Projections

CCB rejects ambiguous `{ x = 10, y = 20, z = 0 }` tables on map and overmap services, requiring typed `PointCoord` (2D) and `TripointCoord` (3D) values tagged with `origin` and `scale`.

### Coordinate Frames Explained

| Frame Tag | Constructors | Scale & Where to Use It |
| --- | --- | --- |
| `abs_ms` | `coords.tripoint_abs_ms(x, y, z)` / `point_abs_ms` | **Global absolute map-square** (`1` tile = `1` square). Never shifts when the reality bubble moves; required by `services.map.tile`, `services.world.*`, `items.on_map`, saved tripoint variables, and tasks |
| `bub_ms` | `coords.tripoint_bub_ms(x, y, z)` / `point_bub_ms` | **Reality-bubble local map-square**. Shifts whenever submaps load as the player walks; never persist `bub_ms` coordinates in saves |
| `abs_sm` / `bub_sm` | `coords.tripoint_abs_sm` / `tripoint_bub_sm` | **Submap coordinates** (`1 sm = 12 × 12 ms`), used by `LegacyHordeToken` and submap-level APIs |
| `abs_omt` / `om_omt` | `coords.tripoint_abs_omt` / `tripoint_om_omt` | **Overmap terrain tile** (`1 omt = 2 × 2 sm = 24 × 24 ms`), required by `services.overmap.*` and overmap entry/exit callbacks |
| `abs_om` / `abs_seg` | `coords.tripoint_abs_om` / `tripoint_abs_seg` | Full overmap (`180 × 180 omt`) and overmap segment coordinates |
| `rel_ms` / `rel_omt` | `coords.tripoint_rel_ms` / `tripoint_rel_omt` | **Relative offset vectors**, required when updating personal `ZoneToken` bounds via `zones.set_position` |

### Building and Projecting Coords

Coordinates in the **same frame** support `+`, `-`, `*`, and `:game_distance`; use `:project_to`, `project_remain`, and `project_combine` to convert across scales:

```lua
local coords = require("ccb").services.coords

-- Build a global absolute map-square coordinate (1 tile = 1 square; never shifts with the reality bubble)
local pos_ms = coords.tripoint_abs_ms(125, -40, 0)
local pos_omt = pos_ms:project_to("omt")           -- Coarse abs_omt coordinate (1 omt = 24 × 24 ms)
local rem_ms = coords.project_remain(pos_ms, "omt") -- Local map-square remainder inside that OMT
local rebuilt = coords.project_combine(pos_omt, rem_ms) -- Recombine coarse OMT + remainder back into abs_ms

local flat_2d = pos_ms:xy()                        -- Drop z into a 2D PointCoord (:xy() exists only on 3D TripointCoord)
-- Trace a bounded line in the same coordinate frame (32 caps the maximum returned points)
local line_pts = coords.line(pos_ms, pos_ms + coords.tripoint_abs_ms(4, 0, 0), 32)
```

- **No mixed-frame arithmetic**: Adding `abs_ms` to `bub_ms` or `rel_ms` throws an error immediately.
- **No `.xy` on 2D `PointCoord`**: Only 3D `TripointCoord` defines `:xy()` to drop `z` into a matching 2D `PointCoord`.
- **Rehydrating copied hook tables**: Certain synchronous hooks (such as `on_monster_upgraded` and trap `on_trigger`) pass copied plain tables `{ coordinate_space = "abs_ms", x = ..., y = ..., z = ... }`; pass `coords.tripoint_abs_ms(p.x, p.y, p.z)` when forwarding them to world services.

---

## Tricky Signatures and Pitfalls

1. **`services.npcs.open_dialogue(target, speaker, topic?)`**
    - `target` accepts an NPC handle, a talkable monster handle, or a computer terminal (`GameHandle` or participant table).
    - `topic` is optional and defaults to the target's `chat_topics`. Returns a `CcbResult`—check `.ok`.
2. **`services.npcs.open_control_menu(avatar?)`**
    - `avatar` is optional (useful in succession callbacks after avatar death, falling back to the active player); passing a non-avatar handle fails with `error.code == "wrong_subtype"`.
3. **`services.characters.knockback(creature, options?)`**
    - Accepts any live `Creature` handle (both `Character` and `monster`), with `options` `{ force?, stun?, dam_mult?, target?, direction? }`.
4. **Two-level unwrap on `services.variables.*` reads**
    - `get`, `get_string`, `get_number`, `get_tripoint`, `set`, `remove`, `copy`, `resolve`, and `set_resolved` accept either a `GameHandle` or a computer participant table.
    - On a successful read (`res.ok == true`), `res.value` is `{ exists = boolean, value = ... }`—check `res.value.exists` before using `res.value.value`.
5. **`PlatformDialogueContext:set_interlocutor_variable_string(key, value)`**
    - Permitted only inside writable `on_action` callbacks across NPCs, monsters, and computer terminals. When `ctx:has_interlocutor() == false`, reading interlocutor variables safely returns `nil`.
6. **Compare-and-swap on `services.map.edit(tile, expected_revision, changes)`**
    - Read `snap.value.revision` from `services.map.snapshot(tile)` first and pass it as `expected_revision`; `hit_player` inside `changes.field` is explicitly rejected.

---

## Calibrated Submodules Overview

All 10 added submodules and expanded snapshot schemas below are verified against both C++ registrations and `ccb_platform_v1.d.lua`:

| Submodule | Class | Core Methods & Constants |
| --- | --- | --- |
| `services.addictions` | `CcbAddictionsApi` | `definitions`, `definition`, `list`, `get`, `expose`, `remove`, `set`, `run_effect` |
| `services.constants` | `CcbConstantsApi` | `snapshot` |
| `services.enums` | `CcbEnumsApi` | `value`, `kinds`, `describe`, `values`, `has` |
| `services.followers` | `CcbFollowersApi` | `list`, `add`, `remove` |
| `services.mods` | `CcbModsApi` | `is_active`, `active` |
| `services.options` | `CcbOptionsApi` | `get` |
| `services.safety` | `CcbSafetyApi` | `snapshot` |
| `services.serde` | `CcbSerdeApi` | `encode`, `decode`, `types` + bound constants `format`, `version`, `max_bytes`, `max_depth`, `max_nodes`, `max_table_entries` |
| `services.statistics` | `CcbStatisticsApi` | `definitions`, `definition`, `values`, `value`, `transformations`, `transformation`, `event_types`, `event`, `scores`, `score` |
| `services.units` | `CcbUnitsApi` | `new`, `kinds`, `units` |

- **Expanded options and snapshots**:
    - `CcbCreatureNearbyOptions` / `CcbCharacterNearbyOptions`: `offset`, `limit` (`1..256`), `radius`, `visible_only`, `include_avatar`, `include_hallucinations`, `kind` (`'any'|'character'|'avatar'|'npc'|'monster'`), `attitude` (`'any'|'hostile'`), `origin` (`TripointCoord` `abs_ms`).
    - `CcbCreatureSnapshot`: `hallucination`, `hp_percent`, `moves`, `pain`, `speed`, `power_rating`, `speed_rating`, `ranged_target_size`, `underwater`, `on_ground`, `digging`, `warm`, `has_weapon`, `effect_count`, `type_id`, and more.
    - `CcbCharacterSnapshot` (senses, movement, NPC state, combat, environment, needs, carrying sub-tables), `CcbEffectSnapshot.removes_effects`, and `CcbVehicleSnapshot` (`power`, `owner?`, `old_owner?`, `unloaded_mass`, `friendly_passengers`, `hostile_passengers`).

---

## Reflection Verification

<details>
<summary>For engine contributors: automated C++ / LuaLS reflection verification pipeline</summary>

- **Dual-source static coverage gate**: `tools/lua_api/platform_api_reflection.py` (with `check_platform_coverage.py` and `ccb_platform_api_v1_coverage.schema.json`) enforces zero missing exports, zero ghost declarations, and zero unmapped `.set_function` bindings.
- **Single `return ccb` tail lock**: `tools/lua_api/check_luals_declarations.py` ensures `data/lua/types/ccb_platform_v1.d.lua` ends with a single `return ccb` and zero trailing declarations.
- **Live Lua VM reflection test**: `tests/lua_platform_luals_reflection_test.cpp` (`[lua][platform][luals][reflection]`) boots runtime and ordered-data VMs to verify live tables and usertype metatables (including `PlatformDialogueContext`, `PlatformCanvasContext`, and `ModDefinition`).
- **Regenerating reference volumes**: After updating `ccb_platform_native_inventory.json`, `ccb_platform_api_v1.json`, or coverage manifests, run `scripts/generate_lua_platform_v1_reference.py` to sync **1,494** classes, **2,098** functions, and **183** C++ export roots into `reference/*.md` and [Native Hooks & Events Dictionary](../hooks-reference.md).

</details>
