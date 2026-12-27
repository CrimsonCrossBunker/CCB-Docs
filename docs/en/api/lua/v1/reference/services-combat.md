---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services-combat
title: Combat, Monsters & Spells
language: en
status: active
doc_type: generated-api
audiences:
- mod-author
- api-user
- experienced-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 30
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/reference/ccb_platform_api_v1.json
- data/lua/types/ccb_platform_v1.d.lua
source_symbols:
- CcbPlatformV1
- ModDefinition
source_queries: []
source_fingerprint: 319bc9dc97be7e8e8782cebe3c1fbfb2a47a80571a14c49d66fe0f2ddc92a81f
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: true
generated_by: scripts/generate_lua_platform_v1_reference.py
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: f9ec28c4d9e7fbff7be5f53e7db454a6dc7e4f0e3bfc12378c8f4674e2c1b8ed
prerequisites:
- api.lua.v1.index
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: Generated from CCB Lua Platform v1 contracts; CCB contributors retain source attribution.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-combat/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-combat/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-combat/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-combat/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services-combat%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services-combat%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Combat, Monsters & Spells

Nearby creatures, monsters, damage, status effects, spells, martial arts, spawns, and hordes.

[Mod API Overview](../index.md) · [Quick Cheatsheet](../cheatsheet.md) · [Game Events & Hooks](../hooks-reference.md) · [A–Z Class & Function Index](class-index.md) · Tutorials: [Spells, Enchantments & Martial Arts](../../../../mods/spells-and-martial-arts.md) · [Monsters, Loot Tables & Hordes](../../../../mods/monsters-loot-and-hordes.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=75 volume_functions=122 -->

> **Quick tip:** Most action calls return a `CcbResult` with `ok = true/false`. Queries like `nearby` / `visible_monsters` return a plain list on success, and `{ ok = false, error = ... }` only on error. See [Return Values & Pitfalls](services-contracts.md).

**Apply a 30-turn status effect to the player**

```lua
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    -- Build a 30-turn duration and apply the 'stim' status effect
    ccb.services.effects.add(avatar, "stim", ccb.services.time.turns(30))
end
```

## Modules in this Page

| Sub-module | What it does | Functions |
| --- | --- | --- |
| [<code>ccb.services.creatures</code>](#ccbcreaturesapi) | Find nearby creatures, check flags, and heal or hurt them | 17 |
| [<code>ccb.services.monsters</code>](#ccbmonstersapi) | Find nearby monsters, change HP, cast spells, or set attitude | 13 |
| [<code>ccb.services.effects</code>](#ccbeffectsapi) | Add, query, adjust, and remove buffs and status effects | 9 |
| [<code>ccb.services.spells</code>](#ccbspellsapi) | Browse, learn, level up, and cast spells | 31 |
| [<code>ccb.services.martial_arts</code>](#ccbplatformmartialartsapi) | Browse, switch, and trigger martial arts and techniques | 15 |
| [<code>ccb.services.targeting</code>](#ccbtargetingapi) | Ask the player to pick a tile, direction, or area on the map | 10 |
| [<code>ccb.services.spawns</code>](#ccbspawnsapi) | Spawn monsters, hallucinations, or NPCs from groups | 9 |
| [<code>ccb.services.hordes</code>](#ccbhordesapi) | Query, spawn, and alert overmap hordes | 17 |

## Modules & Functions

### `ccb.services.creatures` {#ccbcreaturesapi}

<!-- ccb-lua-class:CcbCreaturesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20542</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20542)

Data structure for ccb creatures api.

**Functions & Methods (17):**

<!-- ccb-lua-function:CcbCreaturesApi.at -->
#### `ccb.services.creatures.at(position, allow_hallucination)` {#ccbcreaturesapi-at}

Perform the at operation on `CcbCreaturesApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square position.
    - `allow_hallucination` (<code>boolean</code>, optional) — Include hallucinations. Defaults to true.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the live creature handle at the given position.

<!-- ccb-lua-function:CcbCreaturesApi.avatar -->
#### `ccb.services.creatures.avatar()` {#ccbcreaturesapi-avatar}

Perform the avatar operation on `CcbCreaturesApi`.

- **Parameters**
    - None
- **Returns**
    - [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) — Exact handle for the active avatar.

<!-- ccb-lua-function:CcbCreaturesApi.can_see -->
#### `ccb.services.creatures.can_see(observer, target)` {#ccbcreaturesapi-can_see}

Perform the can see operation on `CcbCreaturesApi`.

- **Parameters**
    - `observer` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature observer handle.
    - `target` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature target handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean, using Creature::sees.

<!-- ccb-lua-function:CcbCreaturesApi.damage -->
#### `ccb.services.creatures.damage(target, damage_type, amount, options)` {#ccbcreaturesapi-damage}

Perform the damage operation on `CcbCreaturesApi`.

- **Parameters**
    - `target` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar, NPC or monster.
    - `damage_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;damage_type&gt;
    - `amount` (<code>number</code>) — Finite -1000000..1000000.
    - `options` ([<code>CcbCreatureDamageOptions</code>](#ccbcreaturedamageoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbDamageResult</code>](#ccbdamageresult) — result Uses native damage and virtual HP; monsters have aggregate HP.

<!-- ccb-lua-function:CcbCreaturesApi.get_color_grading_mask -->
#### `ccb.services.creatures.get_color_grading_mask(handle)` {#ccbcreaturesapi-get_color_grading_mask}

Perform the get color grading mask operation on `CcbCreaturesApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar, NPC or monster.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the effective CcbColorGradingMask or nil.

<!-- ccb-lua-function:CcbCreaturesApi.has_body_type -->
#### `ccb.services.creatures.has_body_type(creature, body_type)` {#ccbcreaturesapi-has_body_type}

Perform the has body type operation on `CcbCreaturesApi`.

- **Parameters**
    - `creature` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature handle.
    - `body_type` (<code>string</code>) — Native body type, such as human or blob.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the native body type match.

<!-- ccb-lua-function:CcbCreaturesApi.has_flag -->
#### `ccb.services.creatures.has_flag(creature, flag)` {#ccbcreaturesapi-has_flag}

Perform the has flag operation on `CcbCreaturesApi`.

- **Parameters**
    - `creature` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature handle.
    - `flag` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;json_flag&#124;monster_flag&gt;. Monster flags apply to monsters only.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the native flag membership.

<!-- ccb-lua-function:CcbCreaturesApi.has_flag_text -->
#### `ccb.services.creatures.has_flag_text(creature, flag)` {#ccbcreaturesapi-has_flag_text}

Query the native flag text without requiring a definition in one flag registry. Character and Monster virtual flag routing, including Monster effect flags and unknown ids, is preserved.

- **Parameters**
    - `creature` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature handle.
    - `flag` (<code>string</code>) — Raw native flag id.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is the native flag membership.

<!-- ccb-lua-function:CcbCreaturesApi.has_line_of_sight -->
#### `ccb.services.creatures.has_line_of_sight(observer, target)` {#ccbcreaturesapi-has_line_of_sight}

Perform the has line of sight operation on `CcbCreaturesApi`.

- **Parameters**
    - `observer` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature observer handle.
    - `target` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature target handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean from coordinate-only map::sees at MAX_VIEW_DISTANCE.

<!-- ccb-lua-function:CcbCreaturesApi.has_species -->
#### `ccb.services.creatures.has_species(creature, species)` {#ccbcreaturesapi-has_species}

Perform the has species operation on `CcbCreaturesApi`.

- **Parameters**
    - `creature` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature handle.
    - `species` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;species&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the native species membership.

<!-- ccb-lua-function:CcbCreaturesApi.heal -->
#### `ccb.services.creatures.heal(target, body_part, amount)` {#ccbcreaturesapi-heal}

Perform the heal operation on `CcbCreaturesApi`.

- **Parameters**
    - `target` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar, NPC or monster.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;body_part&gt; present on the target.
    - `amount` (<code>integer</code>) — 1..10000.
- **Returns**
    - [<code>CcbHealingResult</code>](services-characters.md#ccbhealingresult) — result Uses native healing; monster healing affects aggregate HP.

<!-- ccb-lua-function:CcbCreaturesApi.nearby -->
#### `ccb.services.creatures.nearby(observer, options)` {#ccbcreaturesapi-nearby}

Perform the nearby operation on `CcbCreaturesApi`.

- **Parameters**
    - `observer` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character observer handle.
    - `options` ([<code>CcbCreatureNearbyOptions</code>](#ccbcreaturenearbyoptions), optional) — Query limits and filters; results contain generation-safe handles and detached values.
- **Returns**
    - <code>CcbCreatureNearbyPage|CcbResult</code> — page Returns a bare CcbCreatureNearbyPage on valid handle, or a CcbResult error envelope (`ok = false`) on invalid handle or unavailable map.
- **Example** (Find nearby monsters within 12 tiles)

  ```lua
  local ccb = require("ccb")
  local avatar = ccb.services.handles.avatar()
  if not avatar:is_valid() then return end
  -- nearby returns a page table directly on success (page.ok == false on error)
  local page = ccb.services.creatures.nearby(avatar, { radius = 12, kind = "monster" })
  if page.ok == false then return end
  for _, entry in ipairs(page.items) do
      -- entry.handle holds the monster's live GameHandle
  end
  ```

<!-- ccb-lua-function:CcbCreaturesApi.player_can_see -->
#### `ccb.services.creatures.player_can_see(target)` {#ccbcreaturesapi-player_can_see}

Perform the player can see operation on `CcbCreaturesApi`.

- **Parameters**
    - `target` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature target handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean from the active player view; this can differ from an avatar Creature's own vision.

<!-- ccb-lua-function:CcbCreaturesApi.set_color_grading_mask -->
#### `ccb.services.creatures.set_color_grading_mask(handle, mask)` {#ccbcreaturesapi-set_color_grading_mask}

Perform the set color grading mask operation on `CcbCreaturesApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar, NPC or monster.
    - `mask` ([<code>CcbColorGradingMask</code>](services-world.md#ccbcolorgradingmask), optional) — Nil restores the type default; an empty table installs an identity override.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the effective CcbColorGradingMask or nil after the saved instance update.

<!-- ccb-lua-function:CcbCreaturesApi.snapshot -->
#### `ccb.services.creatures.snapshot(handle)` {#ccbcreaturesapi-snapshot}

Perform the snapshot operation on `CcbCreaturesApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached CcbCreatureSnapshot; stale or dead handles fail closed.

<!-- ccb-lua-function:CcbCreaturesApi.visible_monsters -->
#### `ccb.services.creatures.visible_monsters(observer, direction)` {#ccbcreaturesapi-visible_monsters}

Perform the visible monsters operation on `CcbCreaturesApi`.

- **Parameters**
    - `observer` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar handle; NPC/monster/other Character handles fail closed.
    - `direction` (<code>string</code>) — One of N/NE/E/SE/S/SW/W/NW/L.
- **Returns**
    - <code>CcbVisibleMonsterSummary|CcbResult</code> — summary Returns a bare CcbVisibleMonsterSummary on valid avatar handle, or a CcbResult error envelope (`ok = false`) on invalid/non-avatar handle.

<!-- ccb-lua-function:CcbCreaturesApi.volume_ml -->
#### `ccb.services.creatures.volume_ml(creature)` {#ccbcreaturesapi-volume_ml}

Use total volume, including carried and wielded items for Characters.

- **Parameters**
    - `creature` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is native volume in milliliters.

### `ccb.services.monsters` {#ccbmonstersapi}

<!-- ccb-lua-class:CcbMonstersApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20997</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20997)

Data structure for ccb monsters api.

**Functions & Methods (13):**

<!-- ccb-lua-function:CcbMonstersApi.cast_spell -->
#### `ccb.services.monsters.cast_spell(monster, spell, options)` {#ccbmonstersapi-cast_spell}

Cast a native fake spell from a live monster. With no target, use the caster's tile.

- **Parameters**
    - `monster` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Monster.
    - `spell` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;spell&gt;.
    - `options` ([<code>CcbCharacterCastSpellOptions</code>](services-characters.md#ccbcharactercastspelloptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbMonstersApi.count_groups_nearby -->
#### `ccb.services.monsters.count_groups_nearby(origin, groups, options)` {#ccbmonstersapi-count_groups_nearby}

Perform the count groups nearby operation on `CcbMonstersApi`.

- **Parameters**
    - `origin` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square center.
    - `groups` (<code>GameId|GameId[]</code>) — Single GameId&lt;monster_group&gt; or dense array of monster group IDs.
    - `options` ([<code>CcbNearbyMonsterCountOptions</code>](#ccbnearbymonstercountoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the matching monster count.

<!-- ccb-lua-function:CcbMonstersApi.count_nearby -->
#### `ccb.services.monsters.count_nearby(origin, ids, options)` {#ccbmonstersapi-count_nearby}

Count the complete native creature selection without pagination. Nil/empty IDs match every monster type.

- **Parameters**
    - `origin` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square center.
    - `ids` (<code>GameId[]</code>, optional) — Dense array of at most 256 registered GameId&lt;monster&gt; values.
    - `options` ([<code>CcbNearbyMonsterCountOptions</code>](#ccbnearbymonstercountoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is the native selected count.

<!-- ccb-lua-function:CcbMonstersApi.count_species_nearby -->
#### `ccb.services.monsters.count_species_nearby(origin, species, options)` {#ccbmonstersapi-count_species_nearby}

Perform the count species nearby operation on `CcbMonstersApi`.

- **Parameters**
    - `origin` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square center.
    - `species` (<code>GameId|GameId[]</code>) — Single GameId&lt;species&gt; or dense array of species IDs.
    - `options` ([<code>CcbNearbyMonsterCountOptions</code>](#ccbnearbymonstercountoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the matching monster count.

<!-- ccb-lua-function:CcbMonstersApi.die -->
#### `ccb.services.monsters.die(monster, options)` {#ccbmonstersapi-die}

Enter native Monster death, including its native death callbacks and events. Storage is retained until the detached result is produced, even if a death callback removes it from the scene.

- **Parameters**
    - `monster` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Monster belonging to the active native scene.
    - `options` ([<code>CcbMonsterDeathOptions</code>](#ccbmonsterdeathoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value contains dead, changed and the explicitly requested flags; no removed Monster handle is fabricated.

<!-- ccb-lua-function:CcbMonstersApi.modify_disposition -->
#### `ccb.services.monsters.modify_disposition(monster, deltas)` {#ccbmonstersapi-modify_disposition}

Perform the modify disposition operation on `CcbMonstersApi`.

- **Parameters**
    - `monster` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live monster.
    - `deltas` ([<code>CcbMonsterDispositionOptions</code>](#ccbmonsterdispositionoptions)) — Signed anger, morale, and friendly deltas.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbMonstersApi.nearby -->
#### `ccb.services.monsters.nearby(origin, radius, ids)` {#ccbmonstersapi-nearby}

Return live monsters on the origin's z-level in native tracker order.

- **Parameters**
    - `origin` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square center.
    - `radius` (<code>integer</code>) — Native game distance in 0..1000.
    - `ids` (<code>GameId[]</code>, optional) — Dense array of at most 256 registered GameId&lt;monster&gt; values. Nil or empty matches all.
- **Returns**
    - [<code>CcbNearbyMonstersResult</code>](#ccbnearbymonstersresult) — result

<!-- ccb-lua-function:CcbMonstersApi.seeing_position -->
#### `ccb.services.monsters.seeing_position(position, radius)` {#ccbmonstersapi-seeing_position}

Return same-z monsters that can see the tile, in native creature iteration order.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square position.
    - `radius` (<code>integer</code>) — Native distance, 0 through 1000.
- **Returns**
    - <code>GameHandle[]</code> — monsters

<!-- ccb-lua-function:CcbMonstersApi.set_disposition -->
#### `ccb.services.monsters.set_disposition(monster, values)` {#ccbmonstersapi-set_disposition}

Perform the set disposition operation on `CcbMonstersApi`.

- **Parameters**
    - `monster` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live monster.
    - `values` ([<code>CcbMonsterDispositionOptions</code>](#ccbmonsterdispositionoptions)) — Value for values.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbMonstersApi.set_friendly -->
#### `ccb.services.monsters.set_friendly(monster, friendly)` {#ccbmonstersapi-set_friendly}

Perform the set friendly operation on `CcbMonstersApi`.

- **Parameters**
    - `monster` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live monster.
    - `friendly` (<code>boolean</code>) — True sets permanent friendliness (-1); false sets 0.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result

<!-- ccb-lua-function:CcbMonstersApi.set_hp -->
#### `ccb.services.monsters.set_hp(monster, hp)` {#ccbmonstersapi-set_hp}

Assign raw aggregate monster HP through the native setter, without clamping or running healing effects.

- **Parameters**
    - `monster` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Monster.
    - `hp` (<code>integer</code>) — Native signed integer.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result The assigned HP.

<!-- ccb-lua-function:CcbMonstersApi.set_summon -->
#### `ccb.services.monsters.set_summon(monster, lifespan, summoner, temporary_drop_items)` {#ccbmonstersapi-set_summon}

Perform the set summon operation on `CcbMonstersApi`.

- **Parameters**
    - `monster` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live monster.
    - `lifespan` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Summon lifespan duration.
    - `summoner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle), optional) — Optional summoner Creature handle.
    - `temporary_drop_items` (<code>boolean</code>, optional) — Whether the temporary summon drops items/corpse on death.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbMonstersApi.type_has_flag -->
#### `ccb.services.monsters.type_has_flag(monster_type, flag)` {#ccbmonstersapi-type_has_flag}

Read a flag from the registered monster type, including after the individual monster's death.

- **Parameters**
    - `monster_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;monster&gt;.
    - `flag` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;monster_flag&gt;.
- **Returns**
    - <code>boolean</code>

### `ccb.services.effects` {#ccbeffectsapi}

<!-- ccb-lua-class:CcbEffectsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19345</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19345)

Data structure for ccb effects api.

**Functions & Methods (9):**

<!-- ccb-lua-function:CcbEffectsApi.add -->
#### `ccb.services.effects.add(creature, effect, duration, options)` {#ccbeffectsapi-add}

Apply an effect through native Creature rules. Nonpositive duration is preserved; it still applies immediately and expires when native effect processing runs. (-2147483648 through 2147483647); effect definition applies its own maximum duration.

- **Parameters**
    - `creature` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature handle; Character or monster.
    - `effect` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — Value for effect.
    - `duration` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Native signed int turn range
    - `options` ([<code>CcbEffectAddOptions</code>](#ccbeffectaddoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)
- **Example** (Add a 30-turn status effect to the avatar)

  ```lua
  local ccb = require("ccb")
  local avatar = ccb.services.handles.avatar()
  if not avatar:is_valid() then return end
  -- Build a typed effect ID and a 30-turn duration, then apply at intensity 1
  local eff = ccb.services.types.id("effect_type", "my_boost")
  local dur = ccb.services.time.duration_from_turns(30)
  ccb.services.effects.add(avatar, eff, dur, { intensity = 1 })
  ```

<!-- ccb-lua-function:CcbEffectsApi.adjust_intensity -->
#### `ccb.services.effects.adjust_intensity(creature, effect, delta, body_part)` {#ccbeffectsapi-adjust_intensity}

Perform the adjust intensity operation on `CcbEffectsApi`.

- **Parameters**
    - `creature` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature handle; Character or monster.
    - `effect` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;effect&gt;.
    - `delta` (<code>integer</code>) — Signed intensity delta.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid), optional) — Optional GameId&lt;body_part&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbEffectsApi.exact_intensity -->
#### `ccb.services.effects.exact_intensity(creature, effect, body_part)` {#ccbeffectsapi-exact_intensity}

Inspect the effect for one exact body part. Omit the part for whole-body effects.

- **Parameters**
    - `creature` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature handle.
    - `effect` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;effect&gt;. Unknown effect IDs count as absent.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid), optional) — GameId&lt;body_part&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is native intensity or nil if absent.

<!-- ccb-lua-function:CcbEffectsApi.get -->
#### `ccb.services.effects.get(creature, effect, body_part)` {#ccbeffectsapi-get}

Read a detached effect snapshot. Absence returns not_found; other failures must not be treated as absence.

- **Parameters**
    - `creature` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature handle; Character or monster.
    - `effect` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;effect&gt;.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid), optional) — Registered part ID; current anatomy membership is not required. Omit for native unqualified lookup.
- **Returns**
    - [<code>CcbEffectSnapshotResult</code>](#ccbeffectsnapshotresult)

<!-- ccb-lua-function:CcbEffectsApi.has -->
#### `ccb.services.effects.has(creature, effect, body_part, intensity)` {#ccbeffectsapi-has}

Inspect one effect on the explicit Creature; compose any-of queries with Lua `or`.

- **Parameters**
    - `creature` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature handle; Character or monster.
    - `effect` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — Value for effect.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid), optional) — Registered part ID; current anatomy membership is not required. Omit to use native bp_null lookup, which matches effects on any body part.
    - `intensity` (<code>number</code>, optional) — Finite minimum intensity from -1000000 through 1000000.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean.

<!-- ccb-lua-function:CcbEffectsApi.list -->
#### `ccb.services.effects.list(creature, limit)` {#ccbeffectsapi-list}

Perform the list operation on `CcbEffectsApi`.

- **Parameters**
    - `creature` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature handle; Character or monster.
    - `limit` (<code>integer</code>, optional) — Maximum number of active effect snapshots returned.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a bounded page of detached CcbEffectSnapshot entries.

<!-- ccb-lua-function:CcbEffectsApi.remove -->
#### `ccb.services.effects.remove(creature, effect, body_part)` {#ccbeffectsapi-remove}

Remove an effect by native body-part semantics; bp_null removes all instances.

- **Parameters**
    - `creature` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature handle; Character or monster.
    - `effect` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — Value for effect.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid), optional) — Registered part ID; need not match current anatomy. Omit to use native bp_null, which removes all instances.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is whether any instance was removed.

<!-- ccb-lua-function:CcbEffectsApi.remove_with_pain_delta -->
#### `ccb.services.effects.remove_with_pain_delta(character, effect, delta, options)` {#ccbeffectsapi-remove_with_pain_delta}

Remove an effect and apply a coupled pain delta inside one pain reaction scope.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `effect` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;effect&gt;.
    - `delta` (<code>integer</code>) — Signed pain delta to apply.
    - `options` ([<code>CcbEffectRemovePainDeltaOptions</code>](#ccbeffectremovepaindeltaoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean.

<!-- ccb-lua-function:CcbEffectsApi.update -->
#### `ccb.services.effects.update(creature, effect, options)` {#ccbeffectsapi-update}

Perform the update operation on `CcbEffectsApi`.

- **Parameters**
    - `creature` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature handle; Character or monster.
    - `effect` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;effect&gt;.
    - `options` ([<code>CcbEffectUpdateOptions</code>](#ccbeffectupdateoptions)) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

### `ccb.services.spells` {#ccbspellsapi}

<!-- ccb-lua-class:CcbSpellsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15137</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15137)

Data structure for ccb spells api.

**Functions & Methods (31):**

<!-- ccb-lua-function:CcbSpellsApi.adjust_casting -->
#### `ccb.services.spells.adjust_casting(character, property, amount, options)` {#ccbspellsapi-adjust_casting}

Add a temporary adjustment to matching known spells.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `property` (<code>&#x27;caster_level&#x27;|&#x27;casting_time&#x27;|&#x27;damage&#x27;|&#x27;cost&#x27;|&#x27;aoe&#x27;|&#x27;range&#x27;|&#x27;duration&#x27;|&#x27;difficulty&#x27;|&#x27;somatic_difficulty&#x27;|&#x27;sound&#x27;|&#x27;concentration&#x27;</code>) — Value for property.
    - `amount` (<code>number</code>) — Finite native adjustment.
    - `options` ([<code>CcbSpellCastingAdjustmentOptions</code>](#ccbspellcastingadjustmentoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbSpellsApi.adjust_school_levels -->
#### `ccb.services.spells.adjust_school_levels(character, school, amount)` {#ccbspellsapi-adjust_school_levels}

Set each known spell of the school to its current effective level plus the signed amount. Native limits still apply. A negative resulting level forgets the spell.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `school` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mutation&gt; of the spell school.
    - `amount` (<code>integer</code>) — Signed native integer offset.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is the number of spells whose native setter was invoked.

<!-- ccb-lua-function:CcbSpellsApi.can_learn -->
#### `ccb.services.spells.can_learn(character, id)` {#ccbspellsapi-can_learn}

Perform the can learn operation on `CcbSpellsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;spell&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean.

<!-- ccb-lua-function:CcbSpellsApi.count -->
#### `ccb.services.spells.count(character, school)` {#ccbspellsapi-count}

Count matching entries in the native spellbook, including known level-zero spells.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `school` ([<code>GameId</code>](entrypoint-and-core.md#gameid), optional) — GameId&lt;mutation&gt; of the spell school. Omit to count all schools.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is the number of matching known spells.

<!-- ccb-lua-function:CcbSpellsApi.definition -->
#### `ccb.services.spells.definition(id)` {#ccbspellsapi-definition}

Perform the definition operation on `CcbSpellsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;spell&gt;.
- **Returns**
    - <code>table</code> — Detached spell definition snapshot.

<!-- ccb-lua-function:CcbSpellsApi.definitions -->
#### `ccb.services.spells.definitions(options)` {#ccbspellsapi-definitions}

Perform the definitions operation on `CcbSpellsApi`.

- **Parameters**
    - `options` ([<code>CcbSpellQueryOptions</code>](#ccbspellqueryoptions), optional) — Value for options.
- **Returns**
    - <code>table</code> — Detached bounded page of registered spell definitions.

<!-- ccb-lua-function:CcbSpellsApi.difficulty -->
#### `ccb.services.spells.difficulty(character, spell, baseline)` {#ccbspellsapi-difficulty}

Perform the difficulty operation on `CcbSpellsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `spell` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;spell&gt;.
    - `baseline` (<code>boolean</code>, optional) — Use definition difficulty even for a known spell. Defaults to false.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is the native numeric spell difficulty.

<!-- ccb-lua-function:CcbSpellsApi.effective_level -->
#### `ccb.services.spells.effective_level(character, raw_spell_id)` {#ccbspellsapi-effective_level}

Read the Native math spell_level() result for an exact Character. The Native null id selects the highest known level; unknown ids return -1.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle; no avatar fallback.
    - `raw_spell_id` (<code>string</code>) — Raw Native spell id text.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the Native effective level.

<!-- ccb-lua-function:CcbSpellsApi.experience_for_level -->
#### `ccb.services.spells.experience_for_level(spell, level)` {#ccbspellsapi-experience_for_level}

Calculate the native spell-specific experience threshold at the supplied level.

- **Parameters**
    - `spell` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;spell&gt;.
    - `level` (<code>integer</code>) — Native signed-int spell level.
- **Returns**
    - <code>integer</code> — Native experience threshold saturated to the signed-int range.

<!-- ccb-lua-function:CcbSpellsApi.forget -->
#### `ccb.services.spells.forget(character, spell)` {#ccbspellsapi-forget}

Forget a known spell through native level removal.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `spell` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;spell&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains the forgotten snapshot and whether the spell is still known. Unknown spells return not_known.

<!-- ccb-lua-function:CcbSpellsApi.gain_experience -->
#### `ccb.services.spells.gain_experience(character, id, amount)` {#ccbspellsapi-gain_experience}

Perform the gain experience operation on `CcbSpellsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;spell&gt;.
    - `amount` (<code>integer</code>) — Experience points to add.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbSpellsApi.gain_levels -->
#### `ccb.services.spells.gain_levels(character, id, amount)` {#ccbspellsapi-gain_levels}

Perform the gain levels operation on `CcbSpellsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;spell&gt;.
    - `amount` (<code>integer</code>) — Spell levels to add.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbSpellsApi.get -->
#### `ccb.services.spells.get(character, spell)` {#ccbspellsapi-get}

Perform the get operation on `CcbSpellsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `spell` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;spell&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value contains a detached spell snapshot including experience, or not_known if absent.

<!-- ccb-lua-function:CcbSpellsApi.knows -->
#### `ccb.services.spells.knows(character, id)` {#ccbspellsapi-knows}

Perform the knows operation on `CcbSpellsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;spell&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean.

<!-- ccb-lua-function:CcbSpellsApi.learn -->
#### `ccb.services.spells.learn(character, id, options)` {#ccbspellsapi-learn}

Perform the learn operation on `CcbSpellsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;spell&gt;.
    - `options` ([<code>CcbSpellLearnOptions</code>](#ccbspelllearnoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbSpellsApi.level_adjustment -->
#### `ccb.services.spells.level_adjustment(character, spell_id)` {#ccbspellsapi-level_adjustment}

Perform the level adjustment operation on `CcbSpellsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `spell_id` ([<code>GameId</code>](entrypoint-and-core.md#gameid), optional) — Optional GameId&lt;spell&gt;; omitted reads the global spell level adjustment.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the numeric level adjustment.

<!-- ccb-lua-function:CcbSpellsApi.level_sum -->
#### `ccb.services.spells.level_sum(character, school, minimum_level)` {#ccbspellsapi-level_sum}

Sum effective levels of known spells at or above the minimum level.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `school` ([<code>GameId</code>](entrypoint-and-core.md#gameid), optional) — GameId&lt;mutation&gt; of the spell school. Omit to include all schools.
    - `minimum_level` (<code>integer</code>, optional) — Minimum effective level, from 0 through 10000. Defaults to zero.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is the sum of the matching effective levels.

<!-- ccb-lua-function:CcbSpellsApi.list -->
#### `ccb.services.spells.list(character, options)` {#ccbspellsapi-list}

Perform the list operation on `CcbSpellsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `options` ([<code>CcbSpellQueryOptions</code>](#ccbspellqueryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a bounded page of known spell snapshots.

<!-- ccb-lua-function:CcbSpellsApi.mana -->
#### `ccb.services.spells.mana(character)` {#ccbspellsapi-mana}

Read the native current and maximum mana.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value includes current and maximum as integers.

<!-- ccb-lua-function:CcbSpellsApi.modify_mana -->
#### `ccb.services.spells.modify_mana(character, amount)` {#ccbspellsapi-modify_mana}

Perform the modify mana operation on `CcbSpellsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `amount` (<code>integer</code>) — Signed mana delta.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbSpellsApi.queue_cast -->
#### `ccb.services.spells.queue_cast(character, id, target)` {#ccbspellsapi-queue_cast}

Perform the queue cast operation on `CcbSpellsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;spell&gt;.
    - `target` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square target position.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbSpellsApi.school_level -->
#### `ccb.services.spells.school_level(character, school)` {#ccbspellsapi-school_level}

Read the highest effective level among the Character's known spells of the supplied school.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `school` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mutation&gt; of the spell school.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is the highest effective level, or -1 when no matching spell is known.

<!-- ccb-lua-function:CcbSpellsApi.school_level_adjustment -->
#### `ccb.services.spells.school_level_adjustment(character, school)` {#ccbspellsapi-school_level_adjustment}

Perform the school level adjustment operation on `CcbSpellsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `school` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mutation&gt; spell school trait id.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the school level adjustment.

<!-- ccb-lua-function:CcbSpellsApi.set_casting_ignore -->
#### `ccb.services.spells.set_casting_ignore(character, enabled)` {#ccbspellsapi-set_casting_ignore}

Perform the set casting ignore operation on `CcbSpellsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `enabled` (<code>boolean</code>) — Whether casting restriction ignore is enabled.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbSpellsApi.set_experience -->
#### `ccb.services.spells.set_experience(character, spell, experience, native_assignment)` {#ccbspellsapi-set_experience}

Set experience. The default requires a known spell and accepts 0..1000000000.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `spell` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;spell&gt;.
    - `experience` (<code>integer</code>) — Value for experience.
    - `native_assignment` (<code>boolean</code>, optional) — True uses native signed-int assignment. Nonnegative experience can learn an unknown spell and negative experience forgets a known spell.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result Before and after snapshots are absent when the spell is unknown at that point.

<!-- ccb-lua-function:CcbSpellsApi.set_favorite -->
#### `ccb.services.spells.set_favorite(character, id, favorite)` {#ccbspellsapi-set_favorite}

Perform the set favorite operation on `CcbSpellsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;spell&gt;.
    - `favorite` (<code>boolean</code>) — Value for favorite.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbSpellsApi.set_level -->
#### `ccb.services.spells.set_level(character, spell, level)` {#ccbspellsapi-set_level}

Assign a native spell level without granting its spell-school trait. Nonnegative levels can learn an unknown spell; negative levels forget it.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `spell` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;spell&gt;.
    - `level` (<code>integer</code>) — Native signed-int level, retained without an additional Platform cap.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value contains before and after snapshots, each absent when the spell is not known at that point.

<!-- ccb-lua-function:CcbSpellsApi.set_level_adjustment -->
#### `ccb.services.spells.set_level_adjustment(character, amount, spell_id)` {#ccbspellsapi-set_level_adjustment}

Perform the set level adjustment operation on `CcbSpellsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `amount` (<code>number</code>) — Target spell level adjustment.
    - `spell_id` ([<code>GameId</code>](entrypoint-and-core.md#gameid), optional) — Optional GameId&lt;spell&gt;; omitted updates the global adjustment.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbSpellsApi.set_mana -->
#### `ccb.services.spells.set_mana(character, amount)` {#ccbspellsapi-set_mana}

Perform the set mana operation on `CcbSpellsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `amount` (<code>integer</code>) — Target mana pool amount.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbSpellsApi.set_mana_raw -->
#### `ccb.services.spells.set_mana_raw(character, amount)` {#ccbspellsapi-set_mana_raw}

Set native mana directly, preserving signed and over-maximum mana values.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `amount` (<code>integer</code>) — Native signed-int mana value.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value contains before and after mana snapshots.

<!-- ccb-lua-function:CcbSpellsApi.set_school_level_adjustment -->
#### `ccb.services.spells.set_school_level_adjustment(character, school, amount)` {#ccbspellsapi-set_school_level_adjustment}

Perform the set school level adjustment operation on `CcbSpellsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `school` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mutation&gt; spell school trait id.
    - `amount` (<code>number</code>) — Target school level adjustment.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

### `ccb.services.martial_arts` {#ccbplatformmartialartsapi}

<!-- ccb-lua-class:CcbPlatformMartialArtsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19973</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19973) · **Inherits:** [<code>CcbMartialArtsApi</code>](#ccbmartialartsapi)

Data structure for ccb platform martial arts api.

**Functions & Methods (15):**

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.definition -->
#### `ccb.services.martial_arts.definition(id)` {#ccbplatformmartialartsapi-definition}

Perform the definition operation on `CcbPlatformMartialArtsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;martial_art&gt;.
- **Returns**
    - <code>table</code> — Detached martial-art definition snapshot.

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.definitions -->
#### `ccb.services.martial_arts.definitions(options)` {#ccbplatformmartialartsapi-definitions}

Perform the definitions operation on `CcbPlatformMartialArtsApi`.

- **Parameters**
    - `options` ([<code>CcbMartialArtQueryOptions</code>](#ccbmartialartqueryoptions), optional) — Value for options.
- **Returns**
    - <code>table</code> — Detached bounded page of registered martial-art definitions.

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.forget -->
#### `ccb.services.martial_arts.forget(character, id)` {#ccbplatformmartialartsapi-forget}

Forget one martial-art style through the character's native style collection. Uses the native effect's typed-id matching semantics; registry presence is not checked.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;martial_art&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value.changed` reports whether known state changed; `value.known` is the resulting state.

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.get -->
#### `ccb.services.martial_arts.get(character, id)` {#ccbplatformmartialartsapi-get}

Perform the get operation on `CcbPlatformMartialArtsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;martial_art&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached martial-art state snapshot.

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.learn -->
#### `ccb.services.martial_arts.learn(character, id)` {#ccbplatformmartialartsapi-learn}

Learn one martial-art style without coupling the mutation to presentation. Uses the native effect's typed-id storage semantics; registry presence is not checked.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;martial_art&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value.changed` reports whether known state changed; `value.known` is the resulting state.

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.list -->
#### `ccb.services.martial_arts.list(character, options)` {#ccbplatformmartialartsapi-list}

Perform the list operation on `CcbPlatformMartialArtsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `options` ([<code>CcbMartialArtStateQueryOptions</code>](#ccbmartialartstatequeryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a bounded page of known martial-art state snapshots.

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.remove -->
#### `ccb.services.martial_arts.remove(character, id)` {#ccbplatformmartialartsapi-remove}

Perform the remove operation on `CcbPlatformMartialArtsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;martial_art&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.select -->
#### `ccb.services.martial_arts.select(character, id)` {#ccbplatformmartialartsapi-select}

Perform the select operation on `CcbPlatformMartialArtsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;martial_art&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.set_hands_free -->
#### `ccb.services.martial_arts.set_hands_free(character, keep_hands_free)` {#ccbplatformmartialartsapi-set_hands_free}

Perform the set hands free operation on `CcbPlatformMartialArtsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `keep_hands_free` (<code>boolean</code>) — Whether to keep hands free for unarmed styles.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_definition -->
#### `ccb.services.martial_arts.technique_definition(id)` {#ccbplatformmartialartsapi-technique_definition}

Read a detached native technique definition, including short and complete descriptions.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;martial_art_technique&gt;.
- **Returns**
    - [<code>CcbTechniqueDefinitionSnapshot</code>](#ccbtechniquedefinitionsnapshot)

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_definitions -->
#### `ccb.services.martial_arts.technique_definitions(options)` {#ccbplatformmartialartsapi-technique_definitions}

Perform the technique definitions operation on `CcbPlatformMartialArtsApi`.

- **Parameters**
    - `options` ([<code>CcbMartialArtQueryOptions</code>](#ccbmartialartqueryoptions), optional) — Value for options.
- **Returns**
    - <code>table</code> — Detached bounded page of registered martial-art technique definitions.

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_description -->
#### `ccb.services.martial_arts.technique_description(id)` {#ccbplatformmartialartsapi-technique_description}

Read the native authored short description, translated at each call. Unknown IDs retain the native factory diagnostic and fallback definition.

- **Parameters**
    - `id` (<code>string</code>) — Raw technique ID; empty, NUL-containing and long IDs are not prevalidated.
- **Returns**
    - <code>string</code> — description Localized authored short text, without generated rule text.

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_name -->
#### `ccb.services.martial_arts.technique_name(id)` {#ccbplatformmartialartsapi-technique_name}

Read the native technique name, translated at each call. Unknown IDs retain the native factory diagnostic and fallback definition.

- **Parameters**
    - `id` (<code>string</code>) — Raw technique ID; empty, NUL-containing and long IDs are not prevalidated.
- **Returns**
    - <code>string</code> — name Localized authored name.

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_state -->
#### `ccb.services.martial_arts.technique_state(character, id)` {#ccbplatformmartialartsapi-technique_state}

Read detached character-specific availability without invoking a cooldown-duration handler.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for character.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;martial_art_technique&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is CcbTechniqueState.

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.trigger -->
#### `ccb.services.martial_arts.trigger(character, trigger)` {#ccbplatformmartialartsapi-trigger}

Perform the trigger operation on `CcbPlatformMartialArtsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `trigger` (<code>string</code>) — Native martial-art trigger name (e.g. 'onmove', 'onpause', 'onhit').
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

### `ccb.services.targeting` {#ccbtargetingapi}

<!-- ccb-lua-class:CcbTargetingApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13400</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13400)

Data structure for ccb targeting api.

**Functions & Methods (10):**

<!-- ccb-lua-function:CcbTargetingApi.choose_adjacent -->
#### `ccb.services.targeting.choose_adjacent(message, allow_vertical)` {#ccbtargetingapi-choose_adjacent}

Perform the choose adjacent operation on `CcbTargetingApi`.

- **Parameters**
    - `message` (<code>string</code>) — Prompt text, at most 1024 UTF-8 bytes; may be empty.
    - `allow_vertical` (<code>boolean</code>, optional) — Whether the picker may change z-level; defaults to false.
- **Returns**
    - <code>TripointCoord|nil</code> — selected Absolute adjacent map-square selection, or nil when cancelled.

<!-- ccb-lua-function:CcbTargetingApi.choose_adjacent_for_action -->
#### `ccb.services.targeting.choose_adjacent_for_action(message, failure_message, action, allow_vertical, allow_autoselect)` {#ccbtargetingapi-choose_adjacent_for_action}

Perform the choose adjacent for action operation on `CcbTargetingApi`.

- **Parameters**
    - `message` (<code>string</code>) — Prompt text, at most 1024 UTF-8 bytes; may be empty.
    - `failure_message` (<code>string</code>) — Failure text shown when no adjacent tile matches the action.
    - `action` (<code>string</code>) — Native adjacent action selector.
    - `allow_vertical` (<code>boolean</code>, optional) — Defaults to false.
    - `allow_autoselect` (<code>boolean</code>, optional) — Defaults to true.
- **Returns**
    - <code>TripointCoord|nil</code> — selected Absolute map-square selection, or nil on failure/cancel.

<!-- ccb-lua-function:CcbTargetingApi.choose_adjacent_where -->
#### `ccb.services.targeting.choose_adjacent_where(message, failure_message, candidates, allow_vertical, allow_autoselect)` {#ccbtargetingapi-choose_adjacent_where}

Perform the choose adjacent where operation on `CcbTargetingApi`.

- **Parameters**
    - `message` (<code>string</code>) — Prompt text, at most 1024 UTF-8 bytes; may be empty.
    - `failure_message` (<code>string</code>) — Failure text shown when no candidate tile is adjacent.
    - `candidates` (<code>TripointCoord[]</code>) — Dense candidate absolute map-square positions.
    - `allow_vertical` (<code>boolean</code>, optional) — Defaults to false.
    - `allow_autoselect` (<code>boolean</code>, optional) — Defaults to true.
- **Returns**
    - <code>TripointCoord|nil</code> — selected Absolute map-square selection, or nil on failure/cancel.

<!-- ccb-lua-function:CcbTargetingApi.choose_adjacent_where_at -->
#### `ccb.services.targeting.choose_adjacent_where_at(center, message, failure_message, candidates, allow_vertical, allow_autoselect)` {#ccbtargetingapi-choose_adjacent_where_at}

Perform the choose adjacent where at operation on `CcbTargetingApi`.

- **Parameters**
    - `center` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square center inside the active map.
    - `message` (<code>string</code>) — Prompt text, at most 1024 UTF-8 bytes; may be empty.
    - `failure_message` (<code>string</code>) — Failure text, at most 1024 UTF-8 bytes; may be empty.
    - `candidates` (<code>TripointCoord[]</code>, optional) — Dense candidate positions, each within one map square of center. Omit to allow all squares in the native adjacent selection area.
    - `allow_vertical` (<code>boolean</code>, optional) — Whether the picker may change z-level; defaults to false.
    - `allow_autoselect` (<code>boolean</code>, optional) — Whether to auto-select one valid candidate; defaults to true.
- **Returns**
    - <code>TripointCoord|nil</code> — selected Absolute map-square selection, or nil on failure/cancel.

<!-- ccb-lua-function:CcbTargetingApi.choose_area -->
#### `ccb.services.targeting.choose_area(message, start, allow_vertical)` {#ccbtargetingapi-choose_area}

Perform the choose area operation on `CcbTargetingApi`.

- **Parameters**
    - `message` (<code>string</code>) — Prompt text, at most 1024 UTF-8 bytes; may be empty.
    - `start` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord), optional) — Optional absolute map-square starting corner.
    - `allow_vertical` (<code>boolean</code>, optional) — Whether the area picker may change z-level; defaults to false.
- **Returns**
    - <code>table|nil</code> — area Detached `{ first: TripointCoord, second: TripointCoord }` selection, or nil when cancelled.

<!-- ccb-lua-function:CcbTargetingApi.choose_direction -->
#### `ccb.services.targeting.choose_direction(message, allow_vertical)` {#ccbtargetingapi-choose_direction}

Perform the choose direction operation on `CcbTargetingApi`.

- **Parameters**
    - `message` (<code>string</code>) — Prompt text, at most 1024 UTF-8 bytes; may be empty.
    - `allow_vertical` (<code>boolean</code>, optional) — Whether the picker may change z-level; defaults to false.
- **Returns**
    - <code>TripointCoord|nil</code> — offset Relative direction offset (`rel_ms`), or nil when cancelled.

<!-- ccb-lua-function:CcbTargetingApi.choose_map_square -->
#### `ccb.services.targeting.choose_map_square(message, center, allow_vertical)` {#ccbtargetingapi-choose_map_square}

Perform the choose map square operation on `CcbTargetingApi`.

- **Parameters**
    - `message` (<code>string</code>) — Prompt text, at most 1024 UTF-8 bytes; may be empty.
    - `center` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord), optional) — Optional absolute map-square center inside the active map.
    - `allow_vertical` (<code>boolean</code>, optional) — Whether the map picker may change z-level; defaults to false.
- **Returns**
    - <code>TripointCoord|nil</code> — selected Absolute map-square selection, or nil when cancelled.

<!-- ccb-lua-function:CcbTargetingApi.choose_overmap_point -->
#### `ccb.services.targeting.choose_overmap_point(message, center, distance)` {#ccbtargetingapi-choose_overmap_point}

Perform the choose overmap point operation on `CcbTargetingApi`.

- **Parameters**
    - `message` (<code>string</code>) — Prompt text, at most 1024 UTF-8 bytes; may be empty.
    - `center` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord), optional) — Optional absolute overmap-terrain (`abs_omt`) starting center.
    - `distance` (<code>integer</code>, optional) — Optional maximum selection distance.
- **Returns**
    - <code>TripointCoord|nil</code> — selected Absolute overmap-terrain (`abs_omt`) selection, or nil when cancelled.

<!-- ccb-lua-function:CcbTargetingApi.choose_visible_map_square -->
#### `ccb.services.targeting.choose_visible_map_square(message, range)` {#ccbtargetingapi-choose_visible_map_square}

Perform the choose visible map square operation on `CcbTargetingApi`.

- **Parameters**
    - `message` (<code>string</code>) — Prompt text, at most 1024 UTF-8 bytes; may be empty.
    - `range` (<code>integer</code>) — Targeting range from 0 through 1000.
- **Returns**
    - <code>TripointCoord|nil</code> — selected Absolute map-square selection, or nil when cancelled.

<!-- ccb-lua-function:CcbTargetingApi.look_around -->
#### `ccb.services.targeting.look_around()` {#ccbtargetingapi-look_around}

Perform the look around operation on `CcbTargetingApi`.

- **Parameters**
    - None
- **Returns**
    - <code>TripointCoord|nil</code> — selected Absolute map-square inspected by look-around, or nil when cancelled.

### `ccb.services.spawns` {#ccbspawnsapi}

<!-- ccb-lua-class:CcbSpawnsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20914</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20914)

Data structure for ccb spawns api.

**Functions & Methods (9):**

<!-- ccb-lua-function:CcbSpawnsApi.choose_monster_from_group -->
#### `ccb.services.spawns.choose_monster_from_group(group)` {#ccbspawnsapi-choose_monster_from_group}

Select one monster using the native group weights and RNG.

- **Parameters**
    - `group` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;monster_group&gt;.
- **Returns**
    - [<code>GameId</code>](entrypoint-and-core.md#gameid) — monster GameId&lt;monster&gt;.

<!-- ccb-lua-function:CcbSpawnsApi.group_members -->
#### `ccb.services.spawns.group_members(monster_group)` {#ccbspawnsapi-group_members}

Return detached candidate members of a registered monster group.

- **Parameters**
    - `monster_group` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;monster_group&gt;.
- **Returns**
    - <code>table[]</code>

<!-- ccb-lua-function:CcbSpawnsApi.hallucination -->
#### `ccb.services.spawns.hallucination(position, options)` {#ccbspawnsapi-hallucination}

Perform the hallucination operation on `CcbSpawnsApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Loaded absolute map-square center.
    - `options` ([<code>CcbHallucinationSpawnOptions</code>](#ccbhallucinationspawnoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result Value contains spawned, handle, kind, and position.

<!-- ccb-lua-function:CcbSpawnsApi.hostile_hallucination -->
#### `ccb.services.spawns.hostile_hallucination(position, target_range, lifespan)` {#ccbspawnsapi-hostile_hallucination}

Choose a loaded hostile monster near the avatar and place a hallucination of its type near position. One candidate uses no selection draw. Placement uses native randomized searches 1..10 tiles from position.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Loaded absolute map-square center.
    - `target_range` (<code>integer</code>) — Maximum native distance from the avatar when selecting candidates.
    - `lifespan` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Native lifetime within 0 turns..10000 days; zero uses native defaults.
- **Returns**
    - <code>boolean</code> — spawned True when a hallucination was placed.

<!-- ccb-lua-function:CcbSpawnsApi.monster -->
#### `ccb.services.spawns.monster(monster_type, position, radius, upgrade)` {#ccbspawnsapi-monster}

Perform the monster operation on `CcbSpawnsApi`.

- **Parameters**
    - `monster_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — Monster definition ID.
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Loaded absolute map-square coordinate.
    - `radius` (<code>integer</code>, optional) — Search radius 0..60, default 0; center first, then nearest available ring.
    - `upgrade` (<code>boolean</code>, optional) — Apply native monster upgrade after placement; defaults to true.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result Value contains handle, monster, position and hallucination; blocked when no position exists.

<!-- ccb-lua-function:CcbSpawnsApi.monster_configured -->
#### `ccb.services.spawns.monster_configured(monster_type, position, options)` {#ccbspawnsapi-monster_configured}

Perform the monster configured operation on `CcbSpawnsApi`.

- **Parameters**
    - `monster_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;monster&gt;.
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Loaded absolute map-square center.
    - `options` ([<code>CcbMonsterSpawnOptions</code>](#ccbmonsterspawnoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result Value contains handle, monster, position and hallucination.

<!-- ccb-lua-function:CcbSpawnsApi.monster_from_group -->
#### `ccb.services.spawns.monster_from_group(monster_group, position, options)` {#ccbspawnsapi-monster_from_group}

Perform the monster from group operation on `CcbSpawnsApi`.

- **Parameters**
    - `monster_group` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;monster_group&gt;.
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Loaded absolute map-square center.
    - `options` ([<code>CcbMonsterSpawnOptions</code>](#ccbmonsterspawnoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result Value contains handle, monster, position and hallucination.

<!-- ccb-lua-function:CcbSpawnsApi.npc -->
#### `ccb.services.spawns.npc(template, position, options)` {#ccbspawnsapi-npc}

Spawn one native NPC from its template. Compose loops in Lua to create groups.

- **Parameters**
    - `template` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;npc_template&gt;.
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Loaded absolute map-square placement center.
    - `options` ([<code>CcbNpcSpawnOptions</code>](services-npcs.md#ccbnpcspawnoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result Value contains handle, template, id, unique_id, position and hallucination. tracked/visible follow the native default creature tracker and active Avatar vision. Expected placement failures use blocked, spawn_rejected or spawn_unavailable.

<!-- ccb-lua-function:CcbSpawnsApi.population -->
#### `ccb.services.spawns.population(monster_type, position, options)` {#ccbspawnsapi-population}

Place a population through native randomized nearby-position searches. The native Monster prototype is prepared before the attempts; no additional upgrade pass runs. Counts/visibility follow the native loaded creature tracker, including hallucination tracking behavior. Blocked attempts are not errors and do not draw a lifespan.

- **Parameters**
    - `monster_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;monster&gt; for one prototype, or GameId&lt;monster_group&gt; to draw and prepare a new member before each placement attempt.
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Loaded absolute map-square center.
    - `options` ([<code>CcbMonsterPopulationOptions</code>](#ccbmonsterpopulationoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value contains native tracked spawned and visible counts.

### `ccb.services.hordes` {#ccbhordesapi}

<!-- ccb-lua-class:CcbHordesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16134</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16134)

Data structure for ccb hordes api.

**Functions & Methods (17):**

<!-- ccb-lua-function:CcbHordesApi.alert_entity -->
#### `ccb.services.hordes.alert_entity(token, destination, intensity)` {#ccbhordesapi-alert_entity}

Perform the alert entity operation on `CcbHordesApi`.

- **Parameters**
    - `token` ([<code>HordeEntityToken</code>](#hordeentitytoken)) — Exact generation-bound entity token.
    - `destination` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square destination.
    - `intensity` (<code>integer</code>) — Tracking intensity from 0 through CcbHordeLimits.maximum_tracking_intensity.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbHordeAlertResult; the token remains valid after commit.

<!-- ccb-lua-function:CcbHordesApi.broadcast_signal -->
#### `ccb.services.hordes.broadcast_signal(center, signal_power)` {#ccbhordesapi-broadcast_signal}

Perform the broadcast signal operation on `CcbHordesApi`.

- **Parameters**
    - `center` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square signal source; native behavior normalizes through absolute submap coordinates.
    - `signal_power` (<code>integer</code>) — Signal power from 0 through CcbHordeLimits.maximum_signal_power.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbHordeSignalResult.

<!-- ccb-lua-function:CcbHordesApi.contains -->
#### `ccb.services.hordes.contains(group, monster)` {#ccbhordesapi-contains}

Perform the contains operation on `CcbHordesApi`.

- **Parameters**
    - `group` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;monster_group&gt; Horde definition identity.
    - `monster` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;monster&gt; Monster identity.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbHordesApi.definition -->
#### `ccb.services.hordes.definition(id, options)` {#ccbhordesapi-definition}

Perform the definition operation on `CcbHordesApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;monster_group&gt; Horde definition identity.
    - `options` ([<code>CcbHordePageOptions</code>](#ccbhordepageoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbHordeDefinition</code>](#ccbhordedefinition)

<!-- ccb-lua-function:CcbHordesApi.definitions -->
#### `ccb.services.hordes.definitions(options)` {#ccbhordesapi-definitions}

Perform the definitions operation on `CcbHordesApi`.

- **Parameters**
    - `options` ([<code>CcbHordePageOptions</code>](#ccbhordepageoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbHordeDefinitionPage</code>](#ccbhordedefinitionpage)

<!-- ccb-lua-function:CcbHordesApi.entities -->
#### `ccb.services.hordes.entities(center, options)` {#ccbhordesapi-entities}

Perform the entities operation on `CcbHordesApi`.

- **Parameters**
    - `center` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute OMT query center.
    - `options` ([<code>CcbHordeEntityQueryOptions</code>](#ccbhordeentityqueryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbHordeEntityPage</code>](#ccbhordeentitypage)

<!-- ccb-lua-function:CcbHordesApi.entity -->
#### `ccb.services.hordes.entity(token)` {#ccbhordesapi-entity}

Perform the entity operation on `CcbHordesApi`.

- **Parameters**
    - `token` ([<code>HordeEntityToken</code>](#hordeentitytoken)) — Exact generation-bound entity token.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbHordeEntitySnapshot.

<!-- ccb-lua-function:CcbHordesApi.legacy_group -->
#### `ccb.services.hordes.legacy_group(token)` {#ccbhordesapi-legacy_group}

Perform the legacy group operation on `CcbHordesApi`.

- **Parameters**
    - `token` ([<code>LegacyHordeToken</code>](#legacyhordetoken)) — Exact generation-bound legacy-group token.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbHordeLegacyGroupSnapshot.

<!-- ccb-lua-function:CcbHordesApi.legacy_groups -->
#### `ccb.services.hordes.legacy_groups(center, options)` {#ccbhordesapi-legacy_groups}

Perform the legacy groups operation on `CcbHordesApi`.

- **Parameters**
    - `center` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute OMT query center.
    - `options` ([<code>CcbHordeLegacyQueryOptions</code>](#ccbhordelegacyqueryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbHordeLegacyGroupPage</code>](#ccbhordelegacygrouppage)

<!-- ccb-lua-function:CcbHordesApi.limits -->
#### `ccb.services.hordes.limits()` {#ccbhordesapi-limits}

Perform the limits operation on `CcbHordesApi`.

- **Parameters**
    - None
- **Returns**
    - [<code>CcbHordeLimits</code>](#ccbhordelimits)

<!-- ccb-lua-function:CcbHordesApi.monsters -->
#### `ccb.services.hordes.monsters(id, recursive, options)` {#ccbhordesapi-monsters}

Perform the monsters operation on `CcbHordesApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;monster_group&gt; Horde definition identity.
    - `recursive` (<code>boolean</code>, optional) — Include recursively referenced groups.
    - `options` ([<code>CcbHordeMonsterQuery</code>](#ccbhordemonsterquery), optional) — Value for options.
- **Returns**
    - [<code>CcbHordeMonsterPage</code>](#ccbhordemonsterpage)

<!-- ccb-lua-function:CcbHordesApi.remove_entity -->
#### `ccb.services.hordes.remove_entity(token)` {#ccbhordesapi-remove_entity}

Perform the remove entity operation on `CcbHordesApi`.

- **Parameters**
    - `token` ([<code>HordeEntityToken</code>](#hordeentitytoken)) — Exact generation-bound entity token.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbHordeEntityRemoveResult; the token is stale after commit.

<!-- ccb-lua-function:CcbHordesApi.remove_legacy_group -->
#### `ccb.services.hordes.remove_legacy_group(token)` {#ccbhordesapi-remove_legacy_group}

Perform the remove legacy group operation on `CcbHordesApi`.

- **Parameters**
    - `token` ([<code>LegacyHordeToken</code>](#legacyhordetoken)) — Exact generation-bound legacy-group token.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbHordeLegacyGroupRemoveResult; the token is stale after commit.

<!-- ccb-lua-function:CcbHordesApi.spawn_entity -->
#### `ccb.services.hordes.spawn_entity(position, monster)` {#ccbhordesapi-spawn_entity}

Perform the spawn entity operation on `CcbHordesApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square insertion position.
    - `monster` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;monster&gt; to create.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbHordeEntityCreateResult; the returned token is valid.

<!-- ccb-lua-function:CcbHordesApi.spawn_legacy_group -->
#### `ccb.services.hordes.spawn_legacy_group(options)` {#ccbhordesapi-spawn_legacy_group}

Perform the spawn legacy group operation on `CcbHordesApi`.

- **Parameters**
    - `options` ([<code>CcbHordeLegacyGroupOptions</code>](#ccbhordelegacygroupoptions)) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbHordeLegacyGroupCreateResult; the returned token is valid.

<!-- ccb-lua-function:CcbHordesApi.summary -->
#### `ccb.services.hordes.summary(position)` {#ccbhordesapi-summary}

Perform the summary operation on `CcbHordesApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute OMT query center.
- **Returns**
    - [<code>CcbHordeSummary</code>](#ccbhordesummary)

<!-- ccb-lua-function:CcbHordesApi.update_legacy_group -->
#### `ccb.services.hordes.update_legacy_group(token, options)` {#ccbhordesapi-update_legacy_group}

Perform the update legacy group operation on `CcbHordesApi`.

- **Parameters**
    - `token` ([<code>LegacyHordeToken</code>](#legacyhordetoken)) — Exact generation-bound legacy-group token.
    - `options` ([<code>CcbHordeLegacyGroupUpdateOptions</code>](#ccbhordelegacygroupupdateoptions)) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbHordeLegacyGroupUpdateResult; the token remains valid after commit.

### `CcbMartialArtsApi` {#ccbmartialartsapi}

<!-- ccb-lua-class:CcbMartialArtsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19955</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19955)

Data structure for ccb martial arts api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbMartialArtsApi.current -->
#### `CcbMartialArtsApi.current(character)` {#ccbmartialartsapi-current}

Read the selected native style, including the force-unarmed rule used by weapon predicates.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value.force_unarmed` is the selected style's native value.

## Option & Snapshot Tables (66)

#### `CcbCreatureDamageOptions` {#ccbcreaturedamageoptions}

<!-- ccb-lua-class:CcbCreatureDamageOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14666</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14666) · **Inherits:** [<code>CcbCharacterDamageOptions</code>](services-characters.md#ccbcharacterdamageoptions)

Data structure for ccb creature damage options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>source?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact Creature source; omitted means no source. |

#### `CcbCreatureNearbyOptions` {#ccbcreaturenearbyoptions}

<!-- ccb-lua-class:CcbCreatureNearbyOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:489</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L489)

Data structure for ccb creature nearby options.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset; defaults to 0. |
| <code>limit?</code> | <code>integer</code> | Maximum entries returned (1..256). |
| <code>radius?</code> | <code>integer</code> | Search radius in map squares. |
| <code>visible_only?</code> | <code>boolean</code> | Restrict to creatures visible to the observer. |
| <code>include_avatar?</code> | <code>boolean</code> | Include the avatar in results. |
| <code>include_hallucinations?</code> | <code>boolean</code> | Include hallucination creatures. |
| <code>kind?</code> | <code>&#x27;any&#x27;&#124;&#x27;character&#x27;&#124;&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;</code> | Creature kind filter. |
| <code>attitude?</code> | <code>&#x27;any&#x27;&#124;&#x27;hostile&#x27;</code> | Attitude filter relative to observer. |
| <code>origin?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Explicit absolute map-square search origin; defaults to observer position. |

#### `CcbCreatureNearbyPage` {#ccbcreaturenearbypage}

<!-- ccb-lua-class:CcbCreatureNearbyPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20526</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20526)

Data structure for ccb creature nearby page.

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>table[]</code> | Dense bounded array of nearby creature entries (`handle`, `snapshot`, etc.). |
| <code>total</code> | <code>integer</code> | Total matching creatures before pagination. |
| <code>returned</code> | <code>integer</code> | Number of entries returned in `items`. |
| <code>offset</code> | <code>integer</code> | Requested pagination offset. |
| <code>radius</code> | <code>integer</code> | Effective search radius. |
| <code>limit</code> | <code>integer</code> | Effective page size limit. |
| <code>kind</code> | <code>string</code> | Applied creature kind filter. |
| <code>attitude</code> | <code>string</code> | Applied attitude filter. |
| <code>origin</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute map-square search origin. |
| <code>visible_only</code> | <code>boolean</code> | Whether results were filtered by observer vision. |
| <code>include_avatar</code> | <code>boolean</code> | Whether the avatar was eligible. |
| <code>include_hallucinations</code> | <code>boolean</code> | Whether hallucinations were eligible. |
| <code>has_more</code> | <code>boolean</code> | Whether more matches remain beyond this page. |
| <code>truncated</code> | <code>boolean</code> | Whether the full match set exceeded this page. |

#### `CcbCreatureSnapshot` {#ccbcreaturesnapshot}

<!-- ccb-lua-class:CcbCreatureSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20487</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20487)

Data structure for ccb creature snapshot.

**Fields (37):**

| Field | Type | Description |
| --- | --- | --- |
| <code>color_grading_mask?</code> | [<code>CcbColorGradingMask</code>](services-world.md#ccbcolorgradingmask) | Detached effective type or instance mask. |
| <code>kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | Configuration field for kind. |
| <code>size</code> | <code>&#x27;tiny&#x27;&#124;&#x27;small&#x27;&#124;&#x27;medium&#x27;&#124;&#x27;large&#x27;&#124;&#x27;huge&#x27;&#124;&#x27;unknown&#x27;</code> | Configuration field for size. |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>display_name</code> | <code>string</code> | String or ID for display name. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 3D map coordinate for position. |
| <code>outside</code> | <code>boolean</code> | Native is_creature_outside result, including its surface-z check. |
| <code>visible?</code> | <code>boolean</code> | Present only when a separate observer was supplied. |
| <code>distance?</code> | <code>integer</code> | Present only when a separate observer was supplied. |
| <code>attitude?</code> | <code>string</code> | Present only when a separate observer was supplied. |
| <code>dead</code> | <code>boolean</code> | Boolean flag for dead. |
| <code>hallucination</code> | <code>boolean</code> | Boolean flag for hallucination. |
| <code>hp</code> | <code>integer</code> | Integer value for hp. |
| <code>hp_max</code> | <code>integer</code> | Integer value for hp max. |
| <code>hp_percent</code> | <code>integer</code> | Integer value for hp percent. |
| <code>moves</code> | <code>integer</code> | Integer value for moves. |
| <code>pain</code> | <code>integer</code> | Integer value for pain. |
| <code>perceived_pain</code> | <code>integer</code> | Native perceived pain after applicable pain relief. |
| <code>speed</code> | <code>integer</code> | Integer value for speed. |
| <code>power_rating</code> | <code>number</code> | Numeric value for power rating. |
| <code>speed_rating</code> | <code>number</code> | Numeric value for speed rating. |
| <code>ranged_target_size</code> | <code>number</code> | Numeric value for ranged target size. |
| <code>underwater</code> | <code>boolean</code> | Boolean flag for underwater. |
| <code>on_ground</code> | <code>boolean</code> | Boolean flag for on ground. |
| <code>digging</code> | <code>boolean</code> | Boolean flag for digging. |
| <code>warm</code> | <code>boolean</code> | Boolean flag for warm. |
| <code>has_weapon</code> | <code>boolean</code> | Boolean flag for has weapon. |
| <code>effect_count</code> | <code>integer</code> | Integer value for effect count. |
| <code>type_id</code> | <code>string</code> | Monster type id for monsters; empty string for characters. |
| <code>friendly?</code> | <code>boolean</code> | Whether the creature is friendly (monsters and non-hostile characters). |
| <code>friendly_value?</code> | <code>integer</code> | Raw monster friendliness counter; present for monsters. |
| <code>anger?</code> | <code>integer</code> | Raw monster anger value; present for monsters. |
| <code>morale?</code> | <code>integer</code> | Raw monster morale value; present for monsters. |
| <code>difficulty?</code> | <code>number</code> | Monster difficulty rating; present for monsters. |
| <code>grab_strength?</code> | <code>integer</code> | Monster grab strength; present for monsters. |
| <code>size_index?</code> | <code>integer</code> | Numeric monster size index; present for monsters. |
| <code>vision_range?</code> | <code>integer</code> | Monster sight range; present for monsters. |

#### `CcbCreatureTeleportResult` {#ccbcreatureteleportresult}

<!-- ccb-lua-class:CcbCreatureTeleportResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15411</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15411) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb creature teleport result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbCreatureTeleportValue</code>](#ccbcreatureteleportvalue) | Configuration field for value. |
| <code>error?</code> | [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror) | Configuration field for error. |

#### `CcbCreatureTeleportValue` {#ccbcreatureteleportvalue}

<!-- ccb-lua-class:CcbCreatureTeleportValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15403</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15403)

Data structure for ccb creature teleport value.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | Native teleport result. |
| <code>changed</code> | <code>boolean</code> | Whether the operation was accepted or changed position or boarding. |
| <code>scope</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | Configuration field for scope. |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact Creature handle after the attempt. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Current absolute map-square position after the attempt. |
| <code>overmap_terrain</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute overmap terrain derived from the new position. |

#### `CcbDamageResult` {#ccbdamageresult}

<!-- ccb-lua-class:CcbDamageResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14680</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14680) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb damage result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbDamageValue</code>](#ccbdamagevalue) | Configuration field for value. |

#### `CcbDamageValue` {#ccbdamagevalue}

<!-- ccb-lua-class:CcbDamageValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14669</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14669)

Data structure for ccb damage value.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>damage_type</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;damage_type&gt; |
| <code>body_part</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;body_part&gt; |
| <code>requested</code> | <code>number</code> | Numeric value for requested. |
| <code>before</code> | <code>integer</code> | Integer value for before. |
| <code>after</code> | <code>integer</code> | Integer value for after. |
| <code>dealt</code> | <code>integer</code> | Integer value for dealt. |
| <code>total_dealt</code> | <code>integer</code> | Integer value for total dealt. |
| <code>changed</code> | <code>boolean</code> | Boolean flag for changed. |
| <code>source?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Present only for an explicit creatures.damage source. |

#### `CcbEffectAddOptions` {#ccbeffectaddoptions}

<!-- ccb-lua-class:CcbEffectAddOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18921</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18921)

Data structure for ccb effect add options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>body_part?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | Registered GameId&lt;body_part&gt;; native effects may refer to parts outside the current anatomy. |
| <code>permanent?</code> | <code>boolean</code> | Defaults to false. |
| <code>intensity?</code> | <code>integer</code> | Native signed int range (-2147483648 through |
| <code>force?</code> | <code>boolean</code> | 2147483647); defaults to zero. Nonpositive values use native default/stacking rules, not a signed delta. Bypass native immunity checks; defaults to false. |

#### `CcbEffectRelatedIdPage` {#ccbeffectrelatedidpage}

<!-- ccb-lua-class:CcbEffectRelatedIdPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19300</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19300)

Data structure for ccb effect related id page.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | Detached related IDs. |
| <code>total</code> | <code>integer</code> | Integer value for total. |
| <code>returned</code> | <code>integer</code> | Integer value for returned. |
| <code>truncated</code> | <code>boolean</code> | Boolean flag for truncated. |

#### `CcbEffectRemovePainDeltaOptions` {#ccbeffectremovepaindeltaoptions}

<!-- ccb-lua-class:CcbEffectRemovePainDeltaOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19405</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19405)

Data structure for ccb effect remove pain delta options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>body_part?</code> | <code>GameId&#124;string</code> | Optional GameId&lt;body_part&gt; or `"ALL"`. |
| <code>exact_base?</code> | <code>boolean</code> | When true, adjust base pain directly instead of perceived pain delta. |

#### `CcbEffectResistanceIds` {#ccbeffectresistanceids}

<!-- ccb-lua-class:CcbEffectResistanceIds -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19306</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19306)

Data structure for ccb effect resistance ids.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>mutations</code> | [<code>CcbEffectRelatedIdPage</code>](#ccbeffectrelatedidpage) | Configuration field for mutations. |
| <code>effects</code> | [<code>CcbEffectRelatedIdPage</code>](#ccbeffectrelatedidpage) | Configuration field for effects. |

#### `CcbEffectSnapshot` {#ccbeffectsnapshot}

<!-- ccb-lua-class:CcbEffectSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19310</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19310)

Data structure for ccb effect snapshot.

**Fields (23):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;effect&gt;. |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>description</code> | <code>string</code> | String or ID for description. |
| <code>short_description</code> | <code>string</code> | String or ID for short description. |
| <code>mod_source</code> | <code>string</code> | String or ID for mod source. |
| <code>uses_body_part_description</code> | <code>boolean</code> | Boolean flag for uses body part description. |
| <code>duration</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Configuration field for duration. |
| <code>maximum_duration</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Configuration field for maximum duration. |
| <code>start_time</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | Configuration field for start time. |
| <code>intensity</code> | <code>integer</code> | Integer value for intensity. |
| <code>maximum_intensity</code> | <code>integer</code> | Integer value for maximum intensity. |
| <code>maximum_effective_intensity</code> | <code>integer</code> | Integer value for maximum effective intensity. |
| <code>effective_intensity</code> | <code>integer</code> | Integer value for effective intensity. |
| <code>permanent</code> | <code>boolean</code> | Boolean flag for permanent. |
| <code>impairs_movement</code> | <code>boolean</code> | Boolean flag for impairs movement. |
| <code>harmful_cough</code> | <code>boolean</code> | Boolean flag for harmful cough. |
| <code>duration_add_percent</code> | <code>integer</code> | Integer value for duration add percent. |
| <code>intensity_add</code> | <code>integer</code> | Integer value for intensity add. |
| <code>intensity_duration</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Configuration field for intensity duration. |
| <code>body_part?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;body_part&gt;; absent for an unqualified effect. |
| <code>resisted_by</code> | [<code>CcbEffectResistanceIds</code>](#ccbeffectresistanceids) | Configuration field for resisted by. |
| <code>blocks_effects</code> | [<code>CcbEffectRelatedIdPage</code>](#ccbeffectrelatedidpage) | Configuration field for blocks effects. |
| <code>removes_effects</code> | [<code>CcbEffectRelatedIdPage</code>](#ccbeffectrelatedidpage) | Configuration field for removes effects. |

#### `CcbEffectSnapshotResult` {#ccbeffectsnapshotresult}

<!-- ccb-lua-class:CcbEffectSnapshotResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19342</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19342) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb effect snapshot result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbEffectSnapshot</code>](#ccbeffectsnapshot) | Configuration field for value. |

#### `CcbEffectUpdateOptions` {#ccbeffectupdateoptions}

<!-- ccb-lua-class:CcbEffectUpdateOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19335</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19335)

Data structure for ccb effect update options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>body_part?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | Optional GameId&lt;body_part&gt;. |
| <code>duration?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Target or updated duration. |
| <code>intensity?</code> | <code>integer</code> | Target intensity. |
| <code>permanent?</code> | <code>boolean</code> | Whether the effect is permanent. |
| <code>force?</code> | <code>boolean</code> | Apply even when resisted. |

#### `CcbFakeSpellOptions` {#ccbfakespelloptions}

<!-- ccb-lua-class:CcbFakeSpellOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7350</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7350)

Data structure for ccb fake spell options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id?</code> | <code>string</code> | String or ID for id. |
| <code>spell?</code> | <code>string</code> | String or ID for spell. |
| <code>trigger_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for trigger message. |
| <code>npc_trigger_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for npc trigger message. |
| <code>[string]</code> | <code>any</code> | Additional extension key/value entries. |

#### `CcbHallucinationSpawnOptions` {#ccbhallucinationspawnoptions}

<!-- ccb-lua-class:CcbHallucinationSpawnOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20905</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20905)

Data structure for ccb hallucination spawn options.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>monster?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | Optional explicit GameId&lt;monster&gt; to hallucinate. |
| <code>min_radius?</code> | <code>integer</code> | Minimum placement radius (0..60). |
| <code>max_radius?</code> | <code>integer</code> | Maximum placement radius (0..60). |
| <code>outdoor_only?</code> | <code>boolean</code> | Restrict placement to outdoor tiles. |
| <code>indoor_only?</code> | <code>boolean</code> | Restrict placement to indoor tiles. |
| <code>open_air_allowed?</code> | <code>boolean</code> | Permit open-air placement. |
| <code>lifespan?</code> | <code>TimeDuration&#124;{minimum:TimeDuration,maximum:TimeDuration}</code> | Optional hallucination lifespan. |

#### `CcbHordeAlertResult` {#ccbhordealertresult}

<!-- ccb-lua-class:CcbHordeAlertResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16041</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16041)

Data structure for ccb horde alert result.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | Status of the single-entity commit. |
| <code>before</code> | [<code>CcbHordeEntitySnapshot</code>](#ccbhordeentitysnapshot) | Detached pre-commit snapshot. |
| <code>after</code> | [<code>CcbHordeEntitySnapshot</code>](#ccbhordeentitysnapshot) | Detached post-commit snapshot; the token remains valid. |

#### `CcbHordeDefinition` {#ccbhordedefinition}

<!-- ccb-lua-class:CcbHordeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16113</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16113)

Data structure for ccb horde definition.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;monster_group&gt; Horde definition identity. |
| <code>default_monster</code> | <code>GameId&#124;nil</code> | GameId&lt;monster&gt;, if any. |
| <code>is_animal</code> | <code>boolean</code> | Whether the definition is for animals. |
| <code>replace_monster_group</code> | <code>boolean</code> | Whether the definition replaces another group. |
| <code>new_monster_group</code> | <code>GameId&#124;nil</code> | Replacement monster-group identity, if any. |
| <code>replacement_time</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Replacement time. |
| <code>safe</code> | <code>boolean</code> | Whether the definition is safe. |
| <code>frequency_total</code> | <code>integer</code> | Total entry frequency. |
| <code>entries</code> | [<code>CcbHordeDefinitionEntryPage</code>](#ccbhordedefinitionentrypage) | Definition entries page. |

#### `CcbHordeDefinitionEntry` {#ccbhordedefinitionentry}

<!-- ccb-lua-class:CcbHordeDefinitionEntry -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16084</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16084)

Data structure for ccb horde definition entry.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&quot;group&quot;&#124;&quot;monster&quot;</code> | Entry kind. |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | Monster or monster-group identity. |
| <code>frequency</code> | <code>integer</code> | Entry frequency. |
| <code>cost_multiplier</code> | <code>number</code> | Entry cost multiplier. |
| <code>pack_minimum</code> | <code>integer</code> | Minimum pack size. |
| <code>pack_maximum</code> | <code>integer</code> | Maximum pack size. |
| <code>starts</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Entry start delay. |
| <code>ends</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Entry end delay. |
| <code>lasts_forever</code> | <code>boolean</code> | Whether the entry lasts forever. |
| <code>event</code> | <code>string</code> | Holiday event name. |
| <code>conditions</code> | [<code>CcbHordeStringPage</code>](#ccbhordestringpage) | Entry conditions. |

#### `CcbHordeDefinitionEntryPage` {#ccbhordedefinitionentrypage}

<!-- ccb-lua-class:CcbHordeDefinitionEntryPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16097</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16097)

Data structure for ccb horde definition entry page.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeDefinitionEntry[]</code> | Detached horde definition entries. |
| <code>total</code> | <code>integer</code> | Integer value for total. |
| <code>offset</code> | <code>integer</code> | Integer value for offset. |
| <code>limit</code> | <code>integer</code> | Integer value for limit. |
| <code>returned</code> | <code>integer</code> | Integer value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |

#### `CcbHordeDefinitionPage` {#ccbhordedefinitionpage}

<!-- ccb-lua-class:CcbHordeDefinitionPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16105</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16105)

Data structure for ccb horde definition page.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeDefinitionSummary[]</code> | Detached horde definitions. |
| <code>offset</code> | <code>integer</code> | Integer value for offset. |
| <code>limit</code> | <code>integer</code> | Integer value for limit. |
| <code>total</code> | <code>integer</code> | Integer value for total. |
| <code>returned</code> | <code>integer</code> | Integer value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |

#### `CcbHordeDefinitionSummary` {#ccbhordedefinitionsummary}

<!-- ccb-lua-class:CcbHordeDefinitionSummary -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16070</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16070)

Data structure for ccb horde definition summary.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;monster_group&gt; Horde definition identity. |
| <code>default_monster</code> | <code>GameId&#124;nil</code> | GameId&lt;monster&gt;, if any. |
| <code>entries</code> | <code>integer</code> | Number of entries in the definition. |
| <code>is_animal</code> | <code>boolean</code> | Whether the definition is for animals. |
| <code>safe</code> | <code>boolean</code> | Whether the definition is safe. |

#### `CcbHordeEntityCreateResult` {#ccbhordeentitycreateresult}

<!-- ccb-lua-class:CcbHordeEntityCreateResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16046</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16046) · **Inherits:** [<code>CcbHordeEntitySnapshot</code>](#ccbhordeentitysnapshot)

Data structure for ccb horde entity create result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | Status of the single-entity creation commit. |

#### `CcbHordeEntityPage` {#ccbhordeentitypage}

<!-- ccb-lua-class:CcbHordeEntityPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15972</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15972)

Data structure for ccb horde entity page.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeEntitySnapshot[]</code> | Detached entity snapshots. |
| <code>total</code> | <code>integer</code> | Integer value for total. |
| <code>offset</code> | <code>integer</code> | Integer value for offset. |
| <code>limit</code> | <code>integer</code> | Integer value for limit. |
| <code>returned</code> | <code>integer</code> | Integer value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |
| <code>radius</code> | <code>integer</code> | Effective query radius. |
| <code>radius_z</code> | <code>integer</code> | Effective vertical query radius. |
| <code>existing_overmaps</code> | <code>integer</code> | Number of existing overmaps inspected. |
| <code>existing_only</code> | <code>boolean</code> | Always true for this bounded API. |
| <code>flavors</code> | <code>integer</code> | Effective native flavor mask. |

#### `CcbHordeEntityQueryOptions` {#ccbhordeentityqueryoptions}

<!-- ccb-lua-class:CcbHordeEntityQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15927</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15927) · **Inherits:** [<code>CcbHordePageOptions</code>](#ccbhordepageoptions)

Data structure for ccb horde entity query options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | Absolute OMT query radius from 0 through CcbHordeLimits.maximum_radius. |
| <code>radius_z?</code> | <code>integer</code> | Absolute vertical query radius from 0 through CcbHordeLimits.maximum_radius_z. |
| <code>flavors?</code> | <code>string[]</code> | Dense one-based flavor names. |
| <code>monster?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;monster&gt; filter. |

#### `CcbHordeEntityRemoveResult` {#ccbhordeentityremoveresult}

<!-- ccb-lua-class:CcbHordeEntityRemoveResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16057</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16057) · **Inherits:** [<code>CcbHordeEntitySnapshot</code>](#ccbhordeentitysnapshot)

Data structure for ccb horde entity remove result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | Status of the single removal commit. |
| <code>removed</code> | <code>boolean</code> | Always true when returned as a successful value; the token is stale afterward. |

#### `CcbHordeEntitySnapshot` {#ccbhordeentitysnapshot}

<!-- ccb-lua-class:CcbHordeEntitySnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15958</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15958)

Data structure for ccb horde entity snapshot.

**Fields (12):**

| Field | Type | Description |
| --- | --- | --- |
| <code>token</code> | [<code>HordeEntityToken</code>](#hordeentitytoken) | Generation-bound identity token. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute map-square position. |
| <code>overmap_position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute OMT position. |
| <code>monster</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;monster&gt; identity. |
| <code>name</code> | <code>string</code> | Detached monster name. |
| <code>flavor</code> | <code>&quot;active&quot;&#124;&quot;idle&quot;&#124;&quot;dormant&quot;&#124;&quot;immobile&quot;</code> | Native horde-map flavor. |
| <code>active</code> | <code>boolean</code> | Whether tracking is active. |
| <code>heavy</code> | <code>boolean</code> | Whether detailed monster state is retained. |
| <code>destination</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute map-square destination. |
| <code>tracking_intensity</code> | <code>integer</code> | Native tracking intensity. |
| <code>moves</code> | <code>integer</code> | Native movement counter. |
| <code>last_processed</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | Native last-processed turn. |

#### `CcbHordeLegacyGroupCreateResult` {#ccbhordelegacygroupcreateresult}

<!-- ccb-lua-class:CcbHordeLegacyGroupCreateResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16054</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16054) · **Inherits:** [<code>CcbHordeLegacyGroupSnapshot</code>](#ccbhordelegacygroupsnapshot)

Data structure for ccb horde legacy group create result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | Status of the single-group creation commit. |

#### `CcbHordeLegacyGroupOptions` {#ccbhordelegacygroupoptions}

<!-- ccb-lua-class:CcbHordeLegacyGroupOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15938</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15938)

Data structure for ccb horde legacy group options.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>group</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;monster_group&gt; to instantiate. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute submap insertion position. |
| <code>population?</code> | <code>integer</code> | Population from 0 through CcbHordeLimits.maximum_legacy_population. |
| <code>interest?</code> | <code>integer</code> | Interest from 15 through 100. |
| <code>dying?</code> | <code>boolean</code> | Whether native decay is enabled. |
| <code>horde?</code> | <code>boolean</code> | Whether this is a horde group. |
| <code>behavior?</code> | <code>&quot;none&quot;&#124;&quot;city&quot;&#124;&quot;roam&quot;&#124;&quot;nemesis&quot;</code> | Native horde behavior. |
| <code>target?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute submap target on the group's z-level. |
| <code>nemesis_target?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute submap nemesis target on the group's z-level. |

#### `CcbHordeLegacyGroupPage` {#ccbhordelegacygrouppage}

<!-- ccb-lua-class:CcbHordeLegacyGroupPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16015</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16015)

Data structure for ccb horde legacy group page.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeLegacyGroupSnapshot[]</code> | Detached legacy-group snapshots. |
| <code>offset</code> | <code>integer</code> | Integer value for offset. |
| <code>limit</code> | <code>integer</code> | Integer value for limit. |
| <code>total</code> | <code>integer</code> | Integer value for total. |
| <code>returned</code> | <code>integer</code> | Integer value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |
| <code>radius</code> | <code>integer</code> | Effective query radius. |
| <code>radius_z</code> | <code>integer</code> | Effective vertical query radius. |
| <code>horde_only</code> | <code>boolean</code> | Effective horde-only filter. |
| <code>existing_overmaps</code> | <code>integer</code> | Number of existing overmaps inspected. |
| <code>existing_only</code> | <code>boolean</code> | Always true for this bounded API. |

#### `CcbHordeLegacyGroupRemoveResult` {#ccbhordelegacygroupremoveresult}

<!-- ccb-lua-class:CcbHordeLegacyGroupRemoveResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16066</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16066) · **Inherits:** [<code>CcbHordeLegacyGroupSnapshot</code>](#ccbhordelegacygroupsnapshot)

Data structure for ccb horde legacy group remove result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | Status of the single removal commit. |
| <code>removed</code> | <code>boolean</code> | Always true when returned as a successful value; the token is stale afterward. |

#### `CcbHordeLegacyGroupSnapshot` {#ccbhordelegacygroupsnapshot}

<!-- ccb-lua-class:CcbHordeLegacyGroupSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15997</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15997)

Data structure for ccb horde legacy group snapshot.

**Fields (16):**

| Field | Type | Description |
| --- | --- | --- |
| <code>token</code> | [<code>LegacyHordeToken</code>](#legacyhordetoken) | Generation-bound identity token. |
| <code>group</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;monster_group&gt; identity. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute submap position. |
| <code>overmap_position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute OMT position. |
| <code>target</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute submap target. |
| <code>nemesis_target</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute submap target. |
| <code>population</code> | <code>integer</code> | Native population when no individual monsters are tracked. |
| <code>tracked_monsters</code> | <code>integer</code> | Number of individually tracked monsters. |
| <code>interest</code> | <code>integer</code> | Native interest. |
| <code>dying</code> | <code>boolean</code> | Native decay flag. |
| <code>horde</code> | <code>boolean</code> | Native horde flag. |
| <code>behavior</code> | <code>&quot;none&quot;&#124;&quot;city&quot;&#124;&quot;roam&quot;&#124;&quot;nemesis&quot;</code> | Native behavior. |
| <code>empty</code> | <code>boolean</code> | Whether the group is empty. |
| <code>safe</code> | <code>boolean</code> | Native safety classification. |
| <code>average_speed</code> | <code>number</code> | Native average speed. |
| <code>monsters</code> | [<code>CcbHordeLegacyMonsterPage</code>](#ccbhordelegacymonsterpage) | Bounded tracked-monster page. |

#### `CcbHordeLegacyGroupUpdateOptions` {#ccbhordelegacygroupupdateoptions}

<!-- ccb-lua-class:CcbHordeLegacyGroupUpdateOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15949</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15949)

Data structure for ccb horde legacy group update options.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>population?</code> | <code>integer</code> | Population from 0 through CcbHordeLimits.maximum_legacy_population. |
| <code>interest?</code> | <code>integer</code> | Interest from 15 through 100. |
| <code>dying?</code> | <code>boolean</code> | Whether native decay is enabled. |
| <code>horde?</code> | <code>boolean</code> | Whether this is a horde group. |
| <code>behavior?</code> | <code>&quot;none&quot;&#124;&quot;city&quot;&#124;&quot;roam&quot;&#124;&quot;nemesis&quot;</code> | Native horde behavior. |
| <code>target?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute submap target on the group's z-level. |
| <code>nemesis_target?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute submap target on the group's z-level. |

#### `CcbHordeLegacyGroupUpdateResult` {#ccbhordelegacygroupupdateresult}

<!-- ccb-lua-class:CcbHordeLegacyGroupUpdateResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16049</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16049)

Data structure for ccb horde legacy group update result.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | Status of the single-group commit. |
| <code>before</code> | [<code>CcbHordeLegacyGroupSnapshot</code>](#ccbhordelegacygroupsnapshot) | Detached pre-commit snapshot. |
| <code>after</code> | [<code>CcbHordeLegacyGroupSnapshot</code>](#ccbhordelegacygroupsnapshot) | Detached post-commit snapshot; the token remains valid. |

#### `CcbHordeLegacyMonsterPage` {#ccbhordelegacymonsterpage}

<!-- ccb-lua-class:CcbHordeLegacyMonsterPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15990</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15990)

Data structure for ccb horde legacy monster page.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeLegacyMonsterSnapshot[]</code> | Detached tracked-monster snapshots. |
| <code>total</code> | <code>integer</code> | Total tracked monsters. |
| <code>limit</code> | <code>integer</code> | Fixed native safety limit. |
| <code>returned</code> | <code>integer</code> | Integer value for returned. |
| <code>truncated</code> | <code>boolean</code> | True when the tracked-monster list exceeded the limit. |

#### `CcbHordeLegacyMonsterSnapshot` {#ccbhordelegacymonstersnapshot}

<!-- ccb-lua-class:CcbHordeLegacyMonsterSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15985</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15985)

Data structure for ccb horde legacy monster snapshot.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;monster&gt; identity. |
| <code>name</code> | <code>string</code> | Detached monster name. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute map-square position. |

#### `CcbHordeLegacyQueryOptions` {#ccbhordelegacyqueryoptions}

<!-- ccb-lua-class:CcbHordeLegacyQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15933</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15933) · **Inherits:** [<code>CcbHordePageOptions</code>](#ccbhordepageoptions)

Data structure for ccb horde legacy query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | Absolute OMT query radius from 0 through CcbHordeLimits.maximum_radius. |
| <code>radius_z?</code> | <code>integer</code> | Absolute vertical query radius from 0 through CcbHordeLimits.maximum_radius_z. |
| <code>horde_only?</code> | <code>boolean</code> | Restrict results to legacy groups marked as hordes. |

#### `CcbHordeLimits` {#ccbhordelimits}

<!-- ccb-lua-class:CcbHordeLimits -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15890</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15890)

Data structure for ccb horde limits.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>maximum_radius</code> | <code>integer</code> | Maximum supported horde query radius. |
| <code>maximum_radius_z</code> | <code>integer</code> | Maximum supported vertical horde query radius. |
| <code>maximum_limit</code> | <code>integer</code> | Maximum number of horde results per query. |
| <code>maximum_offset</code> | <code>integer</code> | Maximum horde query offset. |
| <code>maximum_tracking_intensity</code> | <code>integer</code> | Maximum supported horde tracking intensity. |
| <code>maximum_signal_power</code> | <code>integer</code> | Maximum supported broadcast signal power. |
| <code>maximum_legacy_population</code> | <code>integer</code> | Maximum supported legacy horde population. |
| <code>flavors</code> | <code>string[]</code> | Supported horde flavors. |
| <code>existing_only</code> | <code>boolean</code> | Whether live horde entities/groups are restricted to existing overmaps. |

#### `CcbHordeMonsterPage` {#ccbhordemonsterpage}

<!-- ccb-lua-class:CcbHordeMonsterPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16124</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16124)

Data structure for ccb horde monster page.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | GameId&lt;monster&gt; identities. |
| <code>group</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;monster_group&gt; Horde definition identity. |
| <code>recursive</code> | <code>boolean</code> | Whether recursively referenced groups were included. |
| <code>offset</code> | <code>integer</code> | Integer value for offset. |
| <code>limit</code> | <code>integer</code> | Integer value for limit. |
| <code>total</code> | <code>integer</code> | Integer value for total. |
| <code>returned</code> | <code>integer</code> | Integer value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |

#### `CcbHordeMonsterQuery` {#ccbhordemonsterquery}

<!-- ccb-lua-class:CcbHordeMonsterQuery -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16149</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16149) · **Inherits:** [<code>CcbHordePageOptions</code>](#ccbhordepageoptions)

Data structure for ccb horde monster query.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | Default id sorts and deduplicates; native retains original order and duplicate occurrences. |

#### `CcbHordePageOptions` {#ccbhordepageoptions}

<!-- ccb-lua-class:CcbHordePageOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15923</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15923)

Data structure for ccb horde page options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative bounded page offset. |
| <code>limit?</code> | <code>integer</code> | Page size, capped by CcbHordeLimits.maximum_limit. |

#### `CcbHordeSignalResult` {#ccbhordesignalresult}

<!-- ccb-lua-class:CcbHordeSignalResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16061</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16061)

Data structure for ccb horde signal result.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;broadcast&quot;</code> | Status of the completed signal broadcast. |
| <code>center</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute map-square origin after native submap normalization. |
| <code>signal_power</code> | <code>integer</code> | Broadcast signal power. |

#### `CcbHordeStringPage` {#ccbhordestringpage}

<!-- ccb-lua-class:CcbHordeStringPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16077</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16077)

Data structure for ccb horde string page.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>string[]</code> | Detached strings. |
| <code>total</code> | <code>integer</code> | Integer value for total. |
| <code>limit</code> | <code>integer</code> | Integer value for limit. |
| <code>returned</code> | <code>integer</code> | Integer value for returned. |
| <code>truncated</code> | <code>boolean</code> | Boolean flag for truncated. |

#### `CcbHordeSummary` {#ccbhordesummary}

<!-- ccb-lua-class:CcbHordeSummary -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16028</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16028)

Data structure for ccb horde summary.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute OMT query center. |
| <code>entities</code> | <code>integer</code> | Number of horde entities. |
| <code>active</code> | <code>integer</code> | Active entity count. |
| <code>idle</code> | <code>integer</code> | Idle entity count. |
| <code>dormant</code> | <code>integer</code> | Dormant entity count. |
| <code>immobile</code> | <code>integer</code> | Immobile entity count. |
| <code>legacy_hordes</code> | <code>integer</code> | Number of legacy horde groups. |
| <code>legacy_population</code> | <code>integer</code> | Estimated legacy population. |
| <code>estimated_size</code> | <code>integer</code> | Combined bounded estimate. |
| <code>has_horde</code> | <code>boolean</code> | Whether any matching horde exists. |
| <code>existing_only</code> | <code>boolean</code> | Always true for this bounded API. |

#### `CcbMartialArtQueryOptions` {#ccbmartialartqueryoptions}

<!-- ccb-lua-class:CcbMartialArtQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19963</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19963)

Data structure for ccb martial art query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

#### `CcbMartialArtStateQueryOptions` {#ccbmartialartstatequeryoptions}

<!-- ccb-lua-class:CcbMartialArtStateQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19968</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19968)

Data structure for ccb martial art state query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>teachable_only?</code> | <code>boolean</code> | Restrict to teachable styles. |

#### `CcbMonsterDeathOptions` {#ccbmonsterdeathoptions}

<!-- ccb-lua-class:CcbMonsterDeathOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:21040</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21040)

Data structure for ccb monster death options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>remove_corpse?</code> | <code>boolean</code> | Native death_drops policy; true disables native death drops. Omission preserves the Monster's existing policy. |
| <code>suppress_message?</code> | <code>boolean</code> | Native quiet_death policy. Omission preserves the existing policy. |

#### `CcbMonsterDispositionOptions` {#ccbmonsterdispositionoptions}

<!-- ccb-lua-class:CcbMonsterDispositionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:21061</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21061)

Data structure for ccb monster disposition options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>anger?</code> | <code>integer</code> | Native anger value. |
| <code>morale?</code> | <code>integer</code> | Native morale value. |
| <code>friendly?</code> | <code>integer</code> | Native friendliness counter; zero is unfriendly, negative is permanent. |

#### `CcbMonsterPopulationOptions` {#ccbmonsterpopulationoptions}

<!-- ccb-lua-class:CcbMonsterPopulationOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20951</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20951)

Data structure for ccb monster population options.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>count?</code> | <code>integer&#124;fun():integer</code> | Real-monster attempts, 0..2147483647; defaults to one. A synchronous provider runs once after native prototype construction, before placement, and is never retained. |
| <code>hallucinations?</code> | <code>integer</code> | Hallucination attempts, 0..2147483647; defaults to zero. These run before real-monster attempts. |
| <code>min_radius?</code> | <code>integer</code> | Native placement radius, 0..60; defaults to one. |
| <code>max_radius?</code> | <code>integer</code> | Native placement radius, 0..60; defaults to ten and cannot be below min_radius. |
| <code>outdoor_only?</code> | <code>boolean</code> | Restrict native placement to outdoor tiles. |
| <code>indoor_only?</code> | <code>boolean</code> | Restrict native placement to indoor tiles; mutually exclusive with outdoor_only. |
| <code>open_air_allowed?</code> | <code>boolean</code> | Permit native open-air placement. |
| <code>friendly?</code> | <code>boolean</code> | Set permanent friendliness on successful spawns. |
| <code>temporary_drop_items?</code> | <code>boolean</code> | Allow temporary real monsters to leave native items/corpses; defaults to false. |
| <code>lifespan?</code> | <code>TimeDuration&#124;{minimum:TimeDuration,maximum:TimeDuration}</code> | A constant or inclusive native integer range within 0 turns..10000 days. A range draws after each accepted placement, before hallucination creation or after real-monster creation; equal endpoints still draw. Zero uses the native non-temporary/default-hallucination policy. Positive real-monster lifetimes set native summon time and drop policy. |

#### `CcbMonsterSpawnOptions` {#ccbmonsterspawnoptions}

<!-- ccb-lua-class:CcbMonsterSpawnOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20889</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20889)

Data structure for ccb monster spawn options.

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | Minimum placement radius (0..60). |
| <code>max_radius?</code> | <code>integer</code> | Maximum placement radius (0..60). |
| <code>outdoor_only?</code> | <code>boolean</code> | Restrict placement to outdoor tiles. |
| <code>indoor_only?</code> | <code>boolean</code> | Restrict placement to indoor tiles. |
| <code>open_air_allowed?</code> | <code>boolean</code> | Permit open-air placement. |
| <code>upgrade?</code> | <code>boolean</code> | Apply native monster upgrade after placement. |
| <code>friendly?</code> | <code>boolean</code> | Set permanent friendliness on spawn. |
| <code>pet?</code> | <code>boolean</code> | Mark the spawned monster as a player pet. |
| <code>pacified?</code> | <code>boolean</code> | Mark the spawned monster as pacified. |
| <code>hallucination?</code> | <code>boolean</code> | Spawn as a hallucination. |
| <code>temporary_drop_items?</code> | <code>boolean</code> | Allow temporary spawned monsters to drop items/corpses. |
| <code>name?</code> | <code>string</code> | Optional custom name for the monster. |
| <code>summoner?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Optional summoner Creature handle. |
| <code>lifespan?</code> | <code>TimeDuration&#124;{minimum:TimeDuration,maximum:TimeDuration}</code> | Optional summon/hallucination lifespan. |

#### `CcbNearbyMonsterCountOptions` {#ccbnearbymonstercountoptions}

<!-- ccb-lua-class:CcbNearbyMonsterCountOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:21029</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21029)

Data structure for ccb nearby monster count options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | Native game distance in 0..1000; defaults to 1000. |
| <code>attitude?</code> | <code>&#x27;hostile&#x27;&#124;&#x27;friendly&#x27;&#124;&#x27;both&#x27;</code> | Native monster attitude relative to the active player; defaults to hostile. |

#### `CcbNearbyMonstersResult` {#ccbnearbymonstersresult}

<!-- ccb-lua-class:CcbNearbyMonstersResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:21000</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21000) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb nearby monsters result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>GameHandle[]</code> | Array list for value. |

#### `CcbSpellCastingAdjustmentOptions` {#ccbspellcastingadjustmentoptions}

<!-- ccb-lua-class:CcbSpellCastingAdjustmentOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:21119</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21119)

Data structure for ccb spell casting adjustment options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>spell?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | Match a single GameId&lt;spell&gt;. |
| <code>school?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | Match a GameId&lt;mutation&gt; spell class. |
| <code>mod?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | Match a GameId&lt;mod&gt;. |
| <code>flag_whitelist?</code> | <code>string</code> | Restrict matches to spells with this flag. |
| <code>flag_blacklist?</code> | <code>string</code> | Exclude matches with this flag. |

#### `CcbSpellLearnOptions` {#ccbspelllearnoptions}

<!-- ccb-lua-class:CcbSpellLearnOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15132</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15132)

Data structure for ccb spell learn options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | Learn even when prerequisites are unmet. |
| <code>level?</code> | <code>integer</code> | Initial spell level. |
| <code>experience?</code> | <code>integer</code> | Initial spell experience. |

#### `CcbSpellQueryOptions` {#ccbspellqueryoptions}

<!-- ccb-lua-class:CcbSpellQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15127</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15127)

Data structure for ccb spell query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

#### `CcbTechniqueChoice` {#ccbtechniquechoice}

<!-- ccb-lua-class:CcbTechniqueChoice -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14590</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14590)

Data structure for ccb technique choice.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>found</code> | <code>boolean</code> | Whether native selection produced a technique other than its tec_none fallback. |
| <code>accepted</code> | <code>boolean</code> | Same selection outcome as found. |
| <code>technique</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;martial_art_technique&gt;; inspect found before applying it. |
| <code>attack_vector</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;attack_vector&gt;. |
| <code>contact_area</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;sub_body_part&gt;. |
| <code>attacker</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact selecting Character. |
| <code>target</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact target Creature. |

#### `CcbTechniqueChoiceOptions` {#ccbtechniquechoiceoptions}

<!-- ccb-lua-class:CcbTechniqueChoiceOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14584</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14584)

Data structure for ccb technique choice options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>critical?</code> | <code>boolean</code> | Defaults to false. |
| <code>dodge_counter?</code> | <code>boolean</code> | Defaults to false. |
| <code>block_counter?</code> | <code>boolean</code> | Defaults to false. |
| <code>blacklist?</code> | <code>(string&#124;GameId)[]</code> | Raw technique IDs, including empty, unknown, NUL-containing and long text; typed entries use martial_art_technique kind. Order and duplicates are preserved. |

#### `CcbTechniqueChoiceResult` {#ccbtechniquechoiceresult}

<!-- ccb-lua-class:CcbTechniqueChoiceResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14599</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14599) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb technique choice result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value</code> | <code>CcbTechniqueChoice&#124;nil</code> | Present on success. |

#### `CcbTechniqueDefinitionSnapshot` {#ccbtechniquedefinitionsnapshot}

<!-- ccb-lua-class:CcbTechniqueDefinitionSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19909</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19909)

Data structure for ccb technique definition snapshot.

**Fields (45):**

| Field | Type | Description |
| --- | --- | --- |
| <code>cooldown_seconds</code> | <code>number</code> | Base manual-activation cooldown in game seconds. |
| <code>dynamic_cooldown</code> | <code>boolean</code> | Whether a cooldown-duration handler is attached. |
| <code>target_mode</code> | <code>&#x27;creature&#x27;&#124;&#x27;position&#x27;</code> | Native targeting mode. |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;martial_art_technique&gt;. |
| <code>name</code> | <code>string</code> | Localized technique name. |
| <code>description</code> | <code>string</code> | Complete native rule description. |
| <code>flavor_description</code> | <code>string</code> | Localized authored short description, without generated rule text. |
| <code>goal</code> | <code>string</code> | String or ID for goal. |
| <code>avatar_message</code> | <code>string</code> | String or ID for avatar message. |
| <code>npc_message</code> | <code>string</code> | String or ID for npc message. |
| <code>defensive</code> | <code>boolean</code> | Boolean flag for defensive. |
| <code>side_switch</code> | <code>boolean</code> | Boolean flag for side switch. |
| <code>dummy</code> | <code>boolean</code> | Boolean flag for dummy. |
| <code>critical_only</code> | <code>boolean</code> | Boolean flag for critical only. |
| <code>critical_compatible</code> | <code>boolean</code> | Boolean flag for critical compatible. |
| <code>reach_only</code> | <code>boolean</code> | Boolean flag for reach only. |
| <code>reach_compatible</code> | <code>boolean</code> | Boolean flag for reach compatible. |
| <code>dodge_counter</code> | <code>boolean</code> | Boolean flag for dodge counter. |
| <code>block_counter</code> | <code>boolean</code> | Boolean flag for block counter. |
| <code>miss_recovery</code> | <code>boolean</code> | Boolean flag for miss recovery. |
| <code>grab_break</code> | <code>boolean</code> | Boolean flag for grab break. |
| <code>disarms</code> | <code>boolean</code> | Boolean flag for disarms. |
| <code>take_weapon</code> | <code>boolean</code> | Boolean flag for take weapon. |
| <code>needs_ammo</code> | <code>boolean</code> | Boolean flag for needs ammo. |
| <code>wall_adjacent</code> | <code>boolean</code> | Boolean flag for wall adjacent. |
| <code>weight</code> | <code>integer</code> | Integer value for weight. |
| <code>repeat_min</code> | <code>integer</code> | Integer value for repeat min. |
| <code>repeat_max</code> | <code>integer</code> | Integer value for repeat max. |
| <code>down_duration</code> | <code>integer</code> | Integer value for down duration. |
| <code>stun_duration</code> | <code>integer</code> | Integer value for stun duration. |
| <code>knockback_distance</code> | <code>integer</code> | Integer value for knockback distance. |
| <code>knockback_spread</code> | <code>number</code> | Numeric value for knockback spread. |
| <code>knockback_follow</code> | <code>boolean</code> | Boolean flag for knockback follow. |
| <code>area</code> | <code>string</code> | String or ID for area. |
| <code>flags</code> | [<code>CcbTechniqueFlagPage</code>](#ccbtechniqueflagpage) | Configuration field for flags. |
| <code>attack_vectors</code> | [<code>CcbTechniqueIdPage</code>](#ccbtechniqueidpage) | GameId&lt;attack_vector&gt; entries. |
| <code>eocs</code> | [<code>CcbTechniqueIdPage</code>](#ccbtechniqueidpage) | Native attached condition identifiers; not a Lua authoring interface. |
| <code>manual_activation</code> | <code>boolean</code> | Whether the player may select the technique as an active attack. |
| <code>cooldown_turns</code> | <code>integer</code> | Configured per-technique cooldown in game turns. |
| <code>conditional_activation</code> | <code>boolean</code> | Whether a Lua activation policy is attached. |
| <code>grapple_action</code> | <code>string</code> | Empty for non-grappling techniques; otherwise hold, drag or throw. |
| <code>grapple_power</code> | <code>integer</code> | Configured leverage percentage. |
| <code>grapple_stamina</code> | <code>integer</code> | Configured base stamina requirement. |
| <code>grapple_cooldown_turns</code> | <code>integer</code> | Shared action cooldown in game turns. |
| <code>scripted_grapple</code> | <code>boolean</code> | Whether a Lua grapple plan is attached. |

#### `CcbTechniqueFlagPage` {#ccbtechniqueflagpage}

<!-- ccb-lua-class:CcbTechniqueFlagPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19903</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19903)

Data structure for ccb technique flag page.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>string[]</code> | Array list for items. |
| <code>total</code> | <code>integer</code> | Integer value for total. |
| <code>returned</code> | <code>integer</code> | Integer value for returned. |
| <code>truncated</code> | <code>boolean</code> | Boolean flag for truncated. |

#### `CcbTechniqueIdPage` {#ccbtechniqueidpage}

<!-- ccb-lua-class:CcbTechniqueIdPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19897</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19897)

Data structure for ccb technique id page.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | Array list for items. |
| <code>total</code> | <code>integer</code> | Integer value for total. |
| <code>returned</code> | <code>integer</code> | Integer value for returned. |
| <code>truncated</code> | <code>boolean</code> | Boolean flag for truncated. |

#### `CcbTechniqueState` {#ccbtechniquestate}

<!-- ccb-lua-class:CcbTechniqueState -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20025</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20025)

Data structure for ccb technique state.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;martial_art_technique&gt;. |
| <code>available</code> | <code>boolean</code> | Whether native and Lua activation requirements permit starting now; target checks are separate. |
| <code>reason</code> | <code>string</code> | Localized unavailability reason, empty when available. |
| <code>base_cooldown_seconds</code> | <code>number</code> | Numeric value for base cooldown seconds. |
| <code>remaining_seconds</code> | <code>number</code> | Read-only remaining cooldown, derived from native calendar time. |

#### `CcbVisibleMonsterSummary` {#ccbvisiblemonstersummary}

<!-- ccb-lua-class:CcbVisibleMonsterSummary -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20611</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20611)

Data structure for ccb visible monster summary.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>direction</code> | <code>string</code> | Native cardinal direction id. |
| <code>count</code> | <code>integer</code> | Total visible monsters counted in the direction. |
| <code>type_count</code> | <code>integer</code> | Number of distinct visible monster types in the direction. |
| <code>present</code> | <code>boolean</code> | Whether at least one visible monster type exists in the direction. |
| <code>dangerous</code> | <code>boolean</code> | Native safe-mode danger state in the direction. |

#### `HordeEntityToken` {#hordeentitytoken}

<!-- ccb-lua-class:HordeEntityToken -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15901</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15901)

Data structure for horde entity token.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute map-square position captured by this token. |
| <code>monster</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;monster&gt; captured by this token. |
| <code>runtime_generation</code> | <code>integer</code> | Lua Platform runtime generation bound at issuance. |
| <code>world_generation</code> | <code>integer</code> | World generation bound at issuance. |
| <code>owner_generation</code> | <code>integer</code> | Horde-token owner generation; changes when Platform runtime/world ownership is reset. |
| <code>identity_generation</code> | <code>integer</code> | Process-local native identity generation of the referenced entity. |
| <code>is_valid</code> | <code>fun(self: HordeEntityToken): boolean</code> | False when the token no longer resolves to the same live entity. |
| <code>__tostring</code> | <code>fun(self: HordeEntityToken): string</code> | Stable token identity string. |

**Operators:** <code>eq(HordeEntityToken): boolean Equality compares position, monster, runtime, world, and native identity.</code>

#### `LegacyHordeToken` {#legacyhordetoken}

<!-- ccb-lua-class:LegacyHordeToken -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15912</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15912)

Data structure for legacy horde token.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute submap position captured by this token. |
| <code>group</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;monster_group&gt; captured by this token. |
| <code>runtime_generation</code> | <code>integer</code> | Lua Platform runtime generation bound at issuance. |
| <code>world_generation</code> | <code>integer</code> | World generation bound at issuance. |
| <code>owner_generation</code> | <code>integer</code> | Horde-token owner generation; changes when Platform runtime/world ownership is reset. |
| <code>identity_generation</code> | <code>integer</code> | Process-local native identity generation of the referenced group. |
| <code>is_valid</code> | <code>fun(self: LegacyHordeToken): boolean</code> | False when the token no longer resolves to the same live group. |
| <code>__tostring</code> | <code>fun(self: LegacyHordeToken): string</code> | Stable token identity string. |

**Operators:** <code>eq(LegacyHordeToken): boolean Equality compares position, group, runtime, world, and native identity.</code>
