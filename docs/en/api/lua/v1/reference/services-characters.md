---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services-characters
title: Characters & Stats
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
translation_source_fingerprint: 74853ed187c7984e862c330cc839909b413c3f3ea9deaf860c0dfe7abc7dc383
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-characters/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-characters/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-characters/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-characters/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services-characters%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services-characters%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Characters & Stats

Character HP, needs, wounds, vitamins, skills, mutations, bionics, and activities.

[Mod API Overview](../index.md) · [Quick Cheatsheet](../cheatsheet.md) · [Game Events & Hooks](../hooks-reference.md) · [A–Z Class & Function Index](class-index.md) · Tutorials: [Character Stats, Skills & Actions](../../../../mods/scripting-and-services.md) · [Food, Medicine, Needs & Wounds](../../../../mods/food-medicine-and-wounds.md) · [Effects, Mutations & Bionics](../../../../mods/effects-mutations-and-bionics.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=106 volume_functions=225 -->

> **Quick tip:** Most action calls return a `CcbResult` with `ok = true/false`. Queries like `nearby` / `visible_monsters` return a plain list on success, and `{ ok = false, error = ... }` only on error. See [Return Values & Pitfalls](services-contracts.md).

**Read the player's current stats and grant skill practice**

```lua
local ccb = require("ccb")
-- Fetch and validate the active avatar handle
local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    -- Grant 120 practice points to survival and check res.ok
    local res = ccb.services.skills.practice(avatar, "survival", 120)
    if res.ok then ccb.services.message("Practiced survival.") end
end
```

## Modules in this Page

| Sub-module | What it does | Functions |
| --- | --- | --- |
| [<code>ccb.services.handles</code>](entrypoint-and-core.md#ccbhandlesapi) | Get the player's temporary handle (`GameHandle`) | 1 |
| [<code>ccb.services.characters</code>](#ccbcharactersapi) | Read and change character HP, damage, healing, and stats | 60 |
| [<code>ccb.services.needs</code>](#ccbneedsapi) | Read and change hunger, thirst, calories, pain, and morale | 32 |
| [<code>ccb.services.wounds</code>](#ccbplatformwoundsapi) | Inspect, add, or remove wounds and save thermal snapshots | 11 |
| [<code>ccb.services.vitamins</code>](#ccbvitaminsapi) | Read and change character vitamin levels and definitions | 7 |
| [<code>ccb.services.addictions</code>](#ccbaddictionsapi) | Inspect and update character addictions and definitions | 8 |
| [<code>ccb.services.morale</code>](#ccbplatformmoraleapi) | Add or remove morale modifiers on a character | 2 |
| [<code>ccb.services.skills</code>](#ccbskillsapi) | Read or change skill levels and grant practice | 10 |
| [<code>ccb.services.proficiencies</code>](#ccbproficienciesapi) | Browse, grant, remove, or train character proficiencies | 12 |
| [<code>ccb.services.mutations</code>](#ccbmutationsapi) | Inspect and update character mutations and traits | 23 |
| [<code>ccb.services.bionics</code>](#ccbplatformbionicsapi) | List, install, remove, and toggle bionics (CBMs) | 14 |
| [<code>ccb.services.activities</code>](#ccbplatformactivitiesapi) | Queue actions like pickup, drop, read, or NPC jobs | 20 |
| [<code>ccb.services.progression</code>](#ccbplatformprogressionapi) | Grant a random missing progression unlock | 1 |
| [<code>ccb.services.achievements</code>](#ccbplatformachievementsapi) | Mark an achievement as completed | 1 |
| [<code>ccb.services.statistics</code>](#ccbstatisticsapi) | Inspect game stats, event logs, and scores | 10 |

## Modules & Functions

### `ccb.services.characters` {#ccbcharactersapi}

<!-- ccb-lua-class:CcbCharactersApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14653</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14653)

Data structure for ccb characters api.

**Functions & Methods (60):**

<!-- ccb-lua-function:CcbCharactersApi.add_faction_trust -->
#### `ccb.services.characters.add_faction_trust(character, amount)` {#ccbcharactersapi-add_faction_trust}

Add an integer trust delta to the exact Character's faction.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle with a faction.
    - `amount` (<code>integer</code>) — Integer delta in -1000000..1000000.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbCharactersApi.add_memorial -->
#### `ccb.services.characters.add_memorial(character, male, female)` {#ccbcharactersapi-add_memorial}

Perform the add memorial operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `male` (<code>string</code>) — Translated text for a male avatar.
    - `female` (<code>string</code>) — Translated text for a female avatar.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is false for a non-avatar Character.

<!-- ccb-lua-function:CcbCharactersApi.add_msg_if_player -->
#### `ccb.services.characters.add_msg_if_player(character, translated_format, argument)` {#ccbcharactersapi-add_msg_if_player}

Send one string argument through the exact Character's native player-only message hook. The format string must already be translated and follows native add_msg_if_player(format, argument) semantics. NPC hooks are no-ops; messages are not broadcast through the global messages service.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `translated_format` (<code>string</code>) — Already translated format string, at most 8192 UTF-8 bytes.
    - `argument` (<code>string</code>) — Single string formatting argument, at most 8192 UTF-8 bytes.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is true when the exact Character accepted the native call.

<!-- ccb-lua-function:CcbCharactersApi.add_wet -->
#### `ccb.services.characters.add_wet(character, amount)` {#ccbcharactersapi-add_wet}

Apply native wetness rules, including rain protection and periodic checks.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle; monsters are rejected.
    - `amount` (<code>integer</code>) — Native int amount after dbl_or_var truncation; service range is -1000000..1000000.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is true when the native wetness routine ran.

<!-- ccb-lua-function:CcbCharactersApi.adjust -->
#### `ccb.services.characters.adjust(character, adjustments)` {#ccbcharactersapi-adjust}

Apply bounded integer deltas to an exact live Character.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `adjustments` ([<code>CcbCharacterAdjustments</code>](#ccbcharacteradjustments)) — Value for adjustments.
- **Returns**
    - [<code>CcbCharacterAdjustmentResult</code>](#ccbcharacteradjustmentresult) — result

<!-- ccb-lua-function:CcbCharactersApi.armor -->
#### `ccb.services.characters.armor(character, damage_type, body_part)` {#ccbcharactersapi-armor}

Perform the armor operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `damage_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;damage_type&gt;.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;body_part&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the native armor protection value.

<!-- ccb-lua-function:CcbCharactersApi.attack -->
#### `ccb.services.characters.attack(attacker, target, technique, options)` {#ccbcharactersapi-attack}

Perform the attack operation on `CcbCharactersApi`.

- **Parameters**
    - `attacker` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle performing the attack.
    - `target` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Any live Creature handle to attack.
    - `technique` (<code>string</code>) — Literal martial-art technique id; empty means no forced technique.
    - `options` ([<code>CcbCharacterAttackOptions</code>](#ccbcharacterattackoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbCharactersApi.avatar -->
#### `ccb.services.characters.avatar()` {#ccbcharactersapi-avatar}

Return the actual game avatar, independently of dialogue participants.

- **Parameters**
    - None
- **Returns**
    - [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) — player Generation-checked player handle.

<!-- ccb-lua-function:CcbCharactersApi.body_parts -->
#### `ccb.services.characters.body_parts(character)` {#ccbcharactersapi-body_parts}

Return a detached complete list without sorting or truncation; the unqualified part is not included.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
- **Returns**
    - [<code>CcbBodyPartsResult</code>](#ccbbodypartsresult)

<!-- ccb-lua-function:CcbCharactersApi.by_id -->
#### `ccb.services.characters.by_id(id)` {#ccbcharactersapi-by_id}

Perform the by id operation on `CcbCharactersApi`.

- **Parameters**
    - `id` (<code>integer</code>) — Stable native character_id integer.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the matching live Character GameHandle.

<!-- ccb-lua-function:CcbCharactersApi.can_see_location -->
#### `ccb.services.characters.can_see_location(observer, position)` {#ccbcharactersapi-can_see_location}

Perform the can see location operation on `CcbCharactersApi`.

- **Parameters**
    - `observer` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character observer handle.
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square position to check visibility for.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean.

<!-- ccb-lua-function:CcbCharactersApi.cast_spell -->
#### `ccb.services.characters.cast_spell(character, spell, options)` {#ccbcharactersapi-cast_spell}

Perform the cast spell operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character caster.
    - `spell` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;spell&gt; to construct as a native fake spell.
    - `options` ([<code>CcbCharacterCastSpellOptions</code>](#ccbcharactercastspelloptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbCharactersApi.choose_body_part -->
#### `ccb.services.characters.choose_body_part(character, options)` {#ccbcharactersapi-choose_body_part}

Perform the choose body part operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `options` ([<code>CcbCharacterBodyPartChoiceOptions</code>](#ccbcharacterbodypartchoiceoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains the chosen body-part GameId or cancellation state.

<!-- ccb-lua-function:CcbCharactersApi.choose_technique -->
#### `ccb.services.characters.choose_technique(attacker, target, options)` {#ccbcharactersapi-choose_technique}

Select through native combat rules in an active write callback; does not execute the attack.

- **Parameters**
    - `attacker` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `target` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature.
    - `options` ([<code>CcbTechniqueChoiceOptions</code>](services-combat.md#ccbtechniquechoiceoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbTechniqueChoiceResult</code>](services-combat.md#ccbtechniquechoiceresult)

<!-- ccb-lua-function:CcbCharactersApi.consumption_count -->
#### `ccb.services.characters.consumption_count(character, item, window)` {#ccbcharactersapi-consumption_count}

Count recorded consumption events in the native history window. Item matching includes eats_like aliases.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `item` ([<code>GameId</code>](entrypoint-and-core.md#gameid), optional) — GameId&lt;item&gt;. Omit to count all items.
    - `window` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration), optional) — Defaults to 48 hours.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is the number of matching events.

<!-- ccb-lua-function:CcbCharactersApi.count_nearby -->
#### `ccb.services.characters.count_nearby(origin, observer, options)` {#ccbcharactersapi-count_nearby}

Perform the count nearby operation on `CcbCharactersApi`.

- **Parameters**
    - `origin` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square center.
    - `observer` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle), optional) — Optional observer Character handle for attitude filtering.
    - `options` ([<code>CcbCharacterCountNearbyOptions</code>](#ccbcharactercountnearbyoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the integer count of matching nearby characters.

<!-- ccb-lua-function:CcbCharactersApi.coverage -->
#### `ccb.services.characters.coverage(character, body_part)` {#ccbcharactersapi-coverage}

Perform the coverage operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;body_part&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the native armor coverage percentage.

<!-- ccb-lua-function:CcbCharactersApi.damage -->
#### `ccb.services.characters.damage(character, damage_type, amount, options)` {#ccbcharactersapi-damage}

Perform the damage operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character; native damage source is the Character itself.
    - `damage_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;damage_type&gt;
    - `amount` (<code>number</code>) — Finite -1000000..1000000.
    - `options` ([<code>CcbCharacterDamageOptions</code>](#ccbcharacterdamageoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbDamageResult</code>](services-combat.md#ccbdamageresult)

<!-- ccb-lua-function:CcbCharactersApi.die -->
#### `ccb.services.characters.die(character, options)` {#ccbcharactersapi-die}

Perform the die operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character to kill through native death rules.
    - `options` ([<code>CcbCharacterDieOptions</code>](#ccbcharacterdieoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbCharactersApi.drop_weapon -->
#### `ccb.services.characters.drop_weapon(character)` {#ccbcharactersapi-drop_weapon}

Immediately drop this exact avatar's wielded item with the native deliberate-drop behavior.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar Character handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value.dropped` is true when a physical wielded item was present.

<!-- ccb-lua-function:CcbCharactersApi.emit -->
#### `ccb.services.characters.emit(character, emission, chance)` {#ccbcharactersapi-emit}

Perform the emit operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character whose tile receives the emission.
    - `emission` (<code>string</code>) — Valid native emission id.
    - `chance` (<code>number</code>, optional) — Finite multiplier from 0 through 1000; defaults to 1.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbCharactersApi.enchantment_value -->
#### `ccb.services.characters.enchantment_value(character, key, base)` {#ccbcharactersapi-enchantment_value}

Read the current native enchantment cache's custom value for this character.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `key` (<code>string</code>) — Nonempty native custom value key, at most 256 bytes.
    - `base` (<code>number</code>, optional) — Value before the native modifier is applied. Defaults to zero.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the modified number.

<!-- ccb-lua-function:CcbCharactersApi.explosion -->
#### `ccb.services.characters.explosion(character, options)` {#ccbcharactersapi-explosion}

Perform the explosion operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character supplying the explosion source and default position.
    - `options` ([<code>CcbCharacterExplosionOptions</code>](#ccbcharacterexplosionoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbCharactersApi.get_gender -->
#### `ccb.services.characters.get_gender(character)` {#ccbcharactersapi-get_gender}

Read the exact live Character's gender.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for character.
- **Returns**
    - [<code>CcbCharacterGenderResult</code>](#ccbcharactergenderresult)

<!-- ccb-lua-function:CcbCharactersApi.has_flag -->
#### `ccb.services.characters.has_flag(character, flag)` {#ccbcharactersapi-has_flag}

Perform the has flag operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `flag` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;json_flag&gt;. MUTATION_THRESHOLD checks the native threshold state.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the native flag membership.

<!-- ccb-lua-function:CcbCharactersApi.has_part_temp -->
#### `ccb.services.characters.has_part_temp(character, body_part, minimum)` {#ccbcharactersapi-has_part_temp}

Perform the has part temp operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;body_part&gt;.
    - `minimum` (<code>number</code>) — Minimum temperature threshold.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean.

<!-- ccb-lua-function:CcbCharactersApi.has_profession -->
#### `ccb.services.characters.has_profession(character, profession_id)` {#ccbcharactersapi-has_profession}

Tests the Character's profession or a matching hobby.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `profession_id` (<code>string</code>) — Native profession id.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean.

<!-- ccb-lua-function:CcbCharactersApi.heal -->
#### `ccb.services.characters.heal(character, body_part, amount)` {#ccbcharactersapi-heal}

Perform the heal operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;body_part&gt; present on the Character.
    - `amount` (<code>integer</code>) — 1..10000.
- **Returns**
    - [<code>CcbHealingResult</code>](#ccbhealingresult)

<!-- ccb-lua-function:CcbCharactersApi.heal_all -->
#### `ccb.services.characters.heal_all(character, amount)` {#ccbcharactersapi-heal_all}

Perform the heal all operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `amount` (<code>integer</code>) — Native healing amount applied to all body parts.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)
- **Example** (Heal all body parts by 10 HP)

  ```lua
  local ccb = require("ccb")
  -- Restore 10 HP across every body part on the player character
  local avatar = ccb.services.handles.avatar()
  if not avatar:is_valid() then return end
  local res = ccb.services.characters.heal_all(avatar, 10)
  if res.ok then ccb.services.message("Feeling much better!") end
  ```

<!-- ccb-lua-function:CcbCharactersApi.hp -->
#### `ccb.services.characters.hp(character, body_part)` {#ccbcharactersapi-hp}

Perform the hp operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — Registered GameId&lt;body_part&gt;; current anatomy membership is not required.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is the native current HP, including the native null-body-part result when this Character lacks the registered part.

<!-- ccb-lua-function:CcbCharactersApi.hp_group -->
#### `ccb.services.characters.hp_group(character, group)` {#ccbcharactersapi-hp_group}

Read the native raw HP sum for all, major or minor body parts.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `group` (<code>&#x27;ALL&#x27;|&#x27;ALL_MAJOR&#x27;|&#x27;ALL_MINOR&#x27;</code>) — Value for group.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the integer HP sum.

<!-- ccb-lua-function:CcbCharactersApi.hp_max -->
#### `ccb.services.characters.hp_max(character, body_part)` {#ccbcharactersapi-hp_max}

Perform the hp max operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — Registered GameId&lt;body_part&gt;; current anatomy membership is not required.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is the native maximum HP for the requested part.

<!-- ccb-lua-function:CcbCharactersApi.hurt_all -->
#### `ccb.services.characters.hurt_all(character, amount)` {#ccbcharactersapi-hurt_all}

Perform the hurt all operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `amount` (<code>integer</code>) — Native damage amount applied to all body parts without an attacker.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbCharactersApi.intimidation -->
#### `ccb.services.characters.intimidation(character)` {#ccbcharactersapi-intimidation}

Read native intimidation, including weapons, stimulants, drunkenness and enchantment modifiers.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character; no implicit dialogue participant.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the current integer score; unavailable/stale handles return an error.

<!-- ccb-lua-function:CcbCharactersApi.is_alive -->
#### `ccb.services.characters.is_alive(character)` {#ccbcharactersapi-is_alive}

Perform the is alive operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean.

<!-- ccb-lua-function:CcbCharactersApi.is_in_vehicle -->
#### `ccb.services.characters.is_in_vehicle(character)` {#ccbcharactersapi-is_in_vehicle}

Query vehicle occupancy at the Character's current map square, matching the native vehicle-at-position lookup. This may differ from snapshot movement.in_vehicle, which is a cached passenger flag.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is true when a vehicle occupies character.pos_bub().

<!-- ccb-lua-function:CcbCharactersApi.is_safe -->
#### `ccb.services.characters.is_safe(character)` {#ccbcharactersapi-is_safe}

Perform the is safe operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the NPC danger-cache safety result; non-NPC Characters return true.

<!-- ccb-lua-function:CcbCharactersApi.is_underwater -->
#### `ccb.services.characters.is_underwater(character)` {#ccbcharactersapi-is_underwater}

Perform the is underwater operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean.

<!-- ccb-lua-function:CcbCharactersApi.kill_experience -->
#### `ccb.services.characters.kill_experience(character)` {#ccbcharactersapi-kill_experience}

Perform the kill experience operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is the Character's native signed kill-experience counter.

<!-- ccb-lua-function:CcbCharactersApi.knockback -->
#### `ccb.services.characters.knockback(creature, options)` {#ccbcharactersapi-knockback}

Perform the knockback operation on `CcbCharactersApi`.

- **Parameters**
    - `creature` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature handle (Character or monster) to knock back.
    - `options` ([<code>CcbCharacterKnockbackOptions</code>](#ccbcharacterknockbackoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbCharactersApi.limb_score -->
#### `ccb.services.characters.limb_score(character, score, body_part_type)` {#ccbcharactersapi-limb_score}

Perform the limb score operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `score` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;limb_score&gt;.
    - `body_part_type` (<code>string</code>, optional) — Optional body-part type filter.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the effective limb score number.

<!-- ccb-lua-function:CcbCharactersApi.modify_attributes -->
#### `ccb.services.characters.modify_attributes(character, deltas)` {#ccbcharactersapi-modify_attributes}

Perform the modify attributes operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `deltas` ([<code>CcbCharacterAttributeMutation</code>](#ccbcharacterattributemutation)) — Value for deltas.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains before and after attribute snapshots.

<!-- ccb-lua-function:CcbCharactersApi.modify_kill_xp -->
#### `ccb.services.characters.modify_kill_xp(character, delta)` {#ccbcharactersapi-modify_kill_xp}

Perform the modify kill xp operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `delta` (<code>integer</code>) — Signed kill XP delta.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbCharactersApi.nearby -->
#### `ccb.services.characters.nearby(observer, options)` {#ccbcharactersapi-nearby}

Perform the nearby operation on `CcbCharactersApi`.

- **Parameters**
    - `observer` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character observer handle.
    - `options` ([<code>CcbCharacterNearbyOptions</code>](#ccbcharacternearbyoptions), optional) — Value for options.
- **Returns**
    - <code>CcbCharacterNearbyPage|CcbResult</code> — page Returns a bare CcbCharacterNearbyPage on valid handle, or a CcbResult error envelope (`ok = false`) on invalid handle.

<!-- ccb-lua-function:CcbCharactersApi.open_topic -->
#### `ccb.services.characters.open_topic(character, topic)` {#ccbcharactersapi-open_topic}

Open a native topic-only conversation for the exact Avatar. NPC Characters keep the native no-op behavior. No dialogue participant or Avatar fallback is inferred for a stale or invalid handle.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `topic` (<code>string</code>) — Nonempty native dialogue-topic id, with no extra byte limit.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is true when the topic conversation opened, false for a non-Avatar Character.

<!-- ccb-lua-function:CcbCharactersApi.pick_body_part -->
#### `ccb.services.characters.pick_body_part(character, options)` {#ccbcharactersapi-pick_body_part}

Select a uniform random main body part without opening a UI; an empty candidate set returns `no_match`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `options` ([<code>CcbCharacterBodyPartPickOptions</code>](#ccbcharacterbodypartpickoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains accepted, cancelled, body_part, candidates, interactive and optional wounded.

<!-- ccb-lua-function:CcbCharactersApi.prevent_death -->
#### `ccb.services.characters.prevent_death(character)` {#ccbcharactersapi-prevent_death}

Perform the prevent death operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character whose vital parts should be restored through the virtual hook.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbCharactersApi.random_body_part -->
#### `ccb.services.characters.random_body_part(character, main_parts_only)` {#ccbcharactersapi-random_body_part}

Select using the character anatomy weights. Unlike pick_body_part, this is not uniform over parts.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `main_parts_only` (<code>boolean</code>, optional) — Map the weighted selection to its main part; defaults to false.
- **Returns**
    - [<code>CcbBodyPartIdResult</code>](#ccbbodypartidresult)

<!-- ccb-lua-function:CcbCharactersApi.ranged_attack -->
#### `ccb.services.characters.ranged_attack(attacker, target)` {#ccbcharactersapi-ranged_attack}

Perform the ranged attack operation on `CcbCharactersApi`.

- **Parameters**
    - `attacker` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle with the wielded firearm.
    - `target` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Any live Creature handle at which to fire.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbCharactersApi.recalculate_enchantments -->
#### `ccb.services.characters.recalculate_enchantments(character)` {#ccbcharactersapi-recalculate_enchantments}

Perform the recalculate enchantments operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character whose native enchantment cache should be rebuilt.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbCharactersApi.set_attributes -->
#### `ccb.services.characters.set_attributes(character, values)` {#ccbcharactersapi-set_attributes}

Perform the set attributes operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `values` ([<code>CcbCharacterAttributeMutation</code>](#ccbcharacterattributemutation)) — Value for values.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains before and after attribute snapshots.

<!-- ccb-lua-function:CcbCharactersApi.set_demographics -->
#### `ccb.services.characters.set_demographics(character, updates)` {#ccbcharactersapi-set_demographics}

Update age, base height or the saved gender flag of an exact Character.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `updates` ([<code>CcbCharacterDemographicsUpdate</code>](#ccbcharacterdemographicsupdate)) — At least one field is required.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value.before` and `value.after` contain demographic snapshots.

<!-- ccb-lua-function:CcbCharactersApi.set_faction_relationship -->
#### `ccb.services.characters.set_faction_relationship(source, target, relationship, enabled)` {#ccbcharactersapi-set_faction_relationship}

Perform the set faction relationship operation on `CcbCharactersApi`.

- **Parameters**
    - `source` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live source Character handle.
    - `target` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live target Character handle.
    - `relationship` (<code>string</code>) — Native faction relationship rule id.
    - `enabled` (<code>boolean</code>) — Value for enabled.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbCharactersApi.set_gender -->
#### `ccb.services.characters.set_gender(character, gender)` {#ccbcharactersapi-set_gender}

Set the exact live Character's gender and notify on changes only. Returns a handle error if an observer removes or invalidates the Character.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for character.
    - `gender` (<code>CcbCharacterGender</code>) — Only 'male' and 'female' are accepted.
- **Returns**
    - [<code>CcbCharacterSetGenderResult</code>](#ccbcharactersetgenderresult)

<!-- ccb-lua-function:CcbCharactersApi.set_hp -->
#### `ccb.services.characters.set_hp(character, body_part, hp, native_fallback)` {#ccbcharactersapi-set_hp}

Assign raw HP directly without healing, affliction removal or a maximum-HP clamp.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — Registered GameId&lt;body_part&gt;; must be present unless native_fallback is true.
    - `hp` (<code>integer</code>) — Native signed-int HP value.
    - `native_fallback` (<code>boolean</code>, optional) — Use the native best-match anatomy lookup, including equivalent or secondary parts.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value contains body_part, before, after, maximum and changed.

<!-- ccb-lua-function:CcbCharactersApi.set_hp_group -->
#### `ccb.services.characters.set_hp_group(character, group, hp)` {#ccbcharactersapi-set_hp_group}

Set each selected body's raw HP to the same value; this does not clamp to maximum HP or add a healing delta.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `group` (<code>&#x27;ALL&#x27;|&#x27;ALL_MAJOR&#x27;|&#x27;ALL_MINOR&#x27;</code>) — Value for group.
    - `hp` (<code>integer</code>) — Native signed-int raw HP value.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` includes group, value_per_part, parts, before and after.

<!-- ccb-lua-function:CcbCharactersApi.set_kill_xp -->
#### `ccb.services.characters.set_kill_xp(character, value)` {#ccbcharactersapi-set_kill_xp}

Perform the set kill xp operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `value` (<code>integer</code>) — Target kill XP value.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbCharactersApi.set_movement_mode -->
#### `ccb.services.characters.set_movement_mode(character, mode)` {#ccbcharactersapi-set_movement_mode}

Perform the set movement mode operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `mode` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;movement_mode&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbCharactersApi.snapshot -->
#### `ccb.services.characters.snapshot(character, body_part_limit)` {#ccbcharactersapi-snapshot}

Perform the snapshot operation on `CcbCharactersApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle; subtype and lifecycle are checked before access.
    - `body_part_limit` (<code>integer</code>, optional) — Value for body part limit.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached CcbCharacterSnapshot.
- **Example** (Safely read a character snapshot)

  ```lua
  local ccb = require("ccb")
  -- Validate the handle first, then inspect snap.value when snap.ok is true
  local avatar = ccb.services.handles.avatar()
  if not avatar:is_valid() then return end
  local snap = ccb.services.characters.snapshot(avatar)
  if snap.ok then
      ccb.services.message("Character: " .. tostring(snap.value.name))
  end
  ```

<!-- ccb-lua-function:CcbCharactersApi.training_offers -->
#### `ccb.services.characters.training_offers(trainer, student)` {#ccbcharactersapi-training_offers}

Query native offers between two exact Character handles; counts are complete even if lists are truncated.

- **Parameters**
    - `trainer` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live trainer Character handle.
    - `student` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live student Character handle.
- **Returns**
    - [<code>CcbCharacterTrainingOffersResult</code>](#ccbcharactertrainingoffersresult)

### `ccb.services.needs` {#ccbneedsapi}

<!-- ccb-lua-class:CcbNeedsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17034</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17034)

Data structure for ccb needs api.

**Functions & Methods (32):**

<!-- ccb-lua-function:CcbNeedsApi.add_morale -->
#### `ccb.services.needs.add_morale(character, type, bonus, options)` {#ccbneedsapi-add_morale}

Perform the add morale operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;morale&gt;.
    - `bonus` (<code>integer</code>) — Morale bonus magnitude.
    - `options` ([<code>CcbNeedsMoraleOptions</code>](#ccbneedsmoraleoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNeedsApi.clear_morale -->
#### `ccb.services.needs.clear_morale(character)` {#ccbneedsapi-clear_morale}

Perform the clear morale operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNeedsApi.daily_calories -->
#### `ccb.services.needs.daily_calories(character, day, kind)` {#ccbneedsapi-daily_calories}

Perform the daily calories operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `day` (<code>integer</code>, optional) — Optional day offset.
    - `kind` (<code>string</code>, optional) — Optional calorie bucket selector.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the daily calorie snapshot.

<!-- ccb-lua-function:CcbNeedsApi.fall_asleep -->
#### `ccb.services.needs.fall_asleep(character, duration)` {#ccbneedsapi-fall_asleep}

Perform the fall asleep operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `duration` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Native requested sleep duration.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNeedsApi.fill_stomach -->
#### `ccb.services.needs.fill_stomach(character, capacity_fraction, calories_per_ml)` {#ccbneedsapi-fill_stomach}

Perform the fill stomach operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `capacity_fraction` (<code>number</code>) — Target fraction of native stomach capacity.
    - `calories_per_ml` (<code>number</code>) — Kilocalories added per additional milliliter.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is the added volume in milliliters, or zero when already full enough.

<!-- ccb-lua-function:CcbNeedsApi.get -->
#### `ccb.services.needs.get(character)` {#ccbneedsapi-get}

Perform the get operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is the detached native needs snapshot, including thirst, stamina/stamina_max, oxygen/oxygen_max and stored_kcal.

<!-- ccb-lua-function:CcbNeedsApi.get_base_pain -->
#### `ccb.services.needs.get_base_pain(creature)` {#ccbneedsapi-get_base_pain}

Read raw base pain (`Creature::get_pain()`) excluding wound pain.

- **Parameters**
    - `creature` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature handle (Character or monster).
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is integer base pain.

<!-- ccb-lua-function:CcbNeedsApi.get_gut_calories -->
#### `ccb.services.needs.get_gut_calories(character)` {#ccbneedsapi-get_gut_calories}

Perform the get gut calories operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is current stomach/gut kilocalories.

<!-- ccb-lua-function:CcbNeedsApi.get_gut_vitamin -->
#### `ccb.services.needs.get_gut_vitamin(character, id)` {#ccbneedsapi-get_gut_vitamin}

Perform the get gut vitamin operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;vitamin&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is stomach/gut vitamin amount.

<!-- ccb-lua-function:CcbNeedsApi.get_vitamin -->
#### `ccb.services.needs.get_vitamin(character, id)` {#ccbneedsapi-get_vitamin}

Perform the get vitamin operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;vitamin&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the current vitamin amount.

<!-- ccb-lua-function:CcbNeedsApi.modify -->
#### `ccb.services.needs.modify(character, deltas)` {#ccbneedsapi-modify}

Perform the modify operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `deltas` ([<code>CcbNeedsSetOptions</code>](#ccbneedssetoptions)) — Signed need deltas to apply.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains before and after needs snapshots.

<!-- ccb-lua-function:CcbNeedsApi.modify_base_pain -->
#### `ccb.services.needs.modify_base_pain(creature, delta)` {#ccbneedsapi-modify_base_pain}

Adjust raw base pain directly, clamping at zero.

- **Parameters**
    - `creature` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature handle (Character or monster).
    - `delta` (<code>integer</code>) — Signed change to base pain.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the updated base pain.

<!-- ccb-lua-function:CcbNeedsApi.modify_calories -->
#### `ccb.services.needs.modify_calories(character, delta, ignore_weariness)` {#ccbneedsapi-modify_calories}

Adjust stored calories through native calorie accounting.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `delta` (<code>integer</code>) — Signed kilocalorie change whose multiplication by 1000 fits the native signed-int calorie unit.
    - `ignore_weariness` (<code>boolean</code>, optional) — Skip the weariness adjustment when true.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains before and after needs snapshots and the applied delta.

<!-- ccb-lua-function:CcbNeedsApi.modify_gut_calories -->
#### `ccb.services.needs.modify_gut_calories(character, delta)` {#ccbneedsapi-modify_gut_calories}

Perform the modify gut calories operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `delta` (<code>integer</code>) — Signed stomach/gut kilocalories delta.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNeedsApi.modify_gut_vitamin -->
#### `ccb.services.needs.modify_gut_vitamin(character, id, delta)` {#ccbneedsapi-modify_gut_vitamin}

Perform the modify gut vitamin operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;vitamin&gt;.
    - `delta` (<code>integer</code>) — Signed stomach/gut vitamin delta.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNeedsApi.modify_health -->
#### `ccb.services.needs.modify_health(character, deltas)` {#ccbneedsapi-modify_health}

Apply the supplied health adjustments through native Character setters.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `deltas` ([<code>CcbHealthDeltas</code>](#ccbhealthdeltas)) — At least one adjustment must be supplied.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains before and after health snapshots.

<!-- ccb-lua-function:CcbNeedsApi.modify_pain -->
#### `ccb.services.needs.modify_pain(character, delta)` {#ccbneedsapi-modify_pain}

Apply a signed pain change through native Character rules, including pain resistance.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `delta` (<code>integer</code>) — Native signed-int pain change.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNeedsApi.modify_raw_pain -->
#### `ccb.services.needs.modify_raw_pain(character, delta)` {#ccbneedsapi-modify_raw_pain}

Adjust raw pain through the native setter, ignoring pain resistance.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `delta` (<code>integer</code>) — Signed change to raw pain.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the updated raw pain.

<!-- ccb-lua-function:CcbNeedsApi.modify_sleep -->
#### `ccb.services.needs.modify_sleep(character, adjustments)` {#ccbneedsapi-modify_sleep}

Perform the modify sleep operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `adjustments` ([<code>CcbNeedsSleepAdjustments</code>](#ccbneedssleepadjustments)) — Value for adjustments.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNeedsApi.modify_vitamin -->
#### `ccb.services.needs.modify_vitamin(character, id, delta)` {#ccbneedsapi-modify_vitamin}

Adjust one Character's vitamin level through native clamping and daily tracking.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;vitamin&gt;.
    - `delta` (<code>integer</code>) — Value for delta.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains before and after vitamin levels.

<!-- ccb-lua-function:CcbNeedsApi.morale -->
#### `ccb.services.needs.morale(character, type)` {#ccbneedsapi-morale}

Perform the morale operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `type` ([<code>GameId</code>](entrypoint-and-core.md#gameid), optional) — Optional GameId&lt;morale&gt;; omitted returns aggregate morale state.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNeedsApi.relieve_pain -->
#### `ccb.services.needs.relieve_pain(character, amount, thermal_relief, duration)` {#ccbneedsapi-relieve_pain}

Relieve character pain using a budget that lowers base pain first and spills remainder into a thermal pain relief effect.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `amount` (<code>integer</code>) — Non-negative pain relief budget.
    - `thermal_relief` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;effect&gt; of the thermal pain relief effect.
    - `duration` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Duration for any applied thermal pain relief effect.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean.

<!-- ccb-lua-function:CcbNeedsApi.remove_morale -->
#### `ccb.services.needs.remove_morale(character, type)` {#ccbneedsapi-remove_morale}

Perform the remove morale operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;morale&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNeedsApi.reset_sleep -->
#### `ccb.services.needs.reset_sleep(character, scope)` {#ccbneedsapi-reset_sleep}

Perform the reset sleep operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `scope` (<code>string</code>) — Sleep counter scope to reset ('daily', 'continuous', or 'all').
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNeedsApi.set -->
#### `ccb.services.needs.set(character, values)` {#ccbneedsapi-set}

Assign the supplied fields through their native setters. At least one field is required; native clamps still apply.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `values` ([<code>CcbNeedsSetOptions</code>](#ccbneedssetoptions)) — Value for values.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value contains before and after needs snapshots.

<!-- ccb-lua-function:CcbNeedsApi.set_base_pain -->
#### `ccb.services.needs.set_base_pain(creature, amount)` {#ccbneedsapi-set_base_pain}

Assign raw base pain directly via native `Creature::set_pain()`.

- **Parameters**
    - `creature` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature handle (Character or monster).
    - `amount` (<code>integer</code>) — Target non-negative base pain.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the updated base pain.

<!-- ccb-lua-function:CcbNeedsApi.set_calories -->
#### `ccb.services.needs.set_calories(character, kcal)` {#ccbneedsapi-set_calories}

Perform the set calories operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `kcal` (<code>integer</code>) — Target stored kilocalories.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNeedsApi.set_gut_calories -->
#### `ccb.services.needs.set_gut_calories(character, kcal)` {#ccbneedsapi-set_gut_calories}

Perform the set gut calories operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `kcal` (<code>integer</code>) — Target stomach/gut kilocalories.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNeedsApi.set_gut_vitamin -->
#### `ccb.services.needs.set_gut_vitamin(character, id, amount)` {#ccbneedsapi-set_gut_vitamin}

Perform the set gut vitamin operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;vitamin&gt;.
    - `amount` (<code>integer</code>) — Target stomach/gut vitamin amount.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNeedsApi.set_health -->
#### `ccb.services.needs.set_health(character, adjustments)` {#ccbneedsapi-set_health}

Perform the set health operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `adjustments` ([<code>CcbNeedsHealthAdjustments</code>](#ccbneedshealthadjustments)) — Value for adjustments.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNeedsApi.set_vitamin -->
#### `ccb.services.needs.set_vitamin(character, id, amount)` {#ccbneedsapi-set_vitamin}

Perform the set vitamin operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;vitamin&gt;.
    - `amount` (<code>integer</code>) — Requested vitamin level before native clamping.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains before and after vitamin levels.

<!-- ccb-lua-function:CcbNeedsApi.vomit -->
#### `ccb.services.needs.vomit(character)` {#ccbneedsapi-vomit}

Perform the vomit operation on `CcbNeedsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

### `ccb.services.wounds` {#ccbplatformwoundsapi}

<!-- ccb-lua-class:CcbPlatformWoundsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18817</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18817)

Data structure for ccb platform wounds api.

**Functions & Methods (11):**

<!-- ccb-lua-function:CcbPlatformWoundsApi.add -->
#### `ccb.services.wounds.add(character, body_part, wound)` {#ccbplatformwoundsapi-add}

Add or worsen one typed wound on an exact body part; runtime-callback write only. The Wound per-part limit is authoritative; reaching it returns `changed = false`. The explicit body part is authoritative: direct add bypasses the Wound's natural damage-selection body-part eligibility. A changed add immediately resynchronizes the Character's perceived-pain derived state. Wrong GameId kinds or unknown ids raise invalid_argument before mutation.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;body_part&gt;
    - `wound` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;wound&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbPlatformWoundMutation with detached native-order before/after arrays.

<!-- ccb-lua-function:CcbPlatformWoundsApi.add_unbounded -->
#### `ccb.services.wounds.add_unbounded(character, body_part, wound)` {#ccbplatformwoundsapi-add_unbounded}

Apply the native direct wound operation to the native next-best body part; runtime-callback write only. This intentionally bypasses Wound per-part limits and does not call Character::apply_wound, so it does not trigger that method's perceived-pain resynchronization. Wrong GameId kinds or unknown ids raise invalid_argument before mutation.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;body_part&gt;; native next-best body-part fallback is used.
    - `wound` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;wound&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbPlatformWoundMutation with detached native-order before/after arrays.

<!-- ccb-lua-function:CcbPlatformWoundsApi.count -->
#### `ccb.services.wounds.count(character, wound, body_part)` {#ccbplatformwoundsapi-count}

Count instances of one wound type across the whole body or on a single exact body part.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `wound` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;wound&gt;.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid), optional) — Optional GameId&lt;body_part&gt; to restrict counting to one part.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the integer count.

<!-- ccb-lua-function:CcbPlatformWoundsApi.record_last_damage -->
#### `ccb.services.wounds.record_last_damage(character, body_part, amount, pain)` {#ccbplatformwoundsapi-record_last_damage}

Record a scripted damage event for subsequent last-damage reversal.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;body_part&gt;.
    - `amount` (<code>integer</code>) — Damage amount.
    - `pain` (<code>integer</code>, optional) — Pain added (defaults to 0).
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the resolved recipient body-part ID string.

<!-- ccb-lua-function:CcbPlatformWoundsApi.remove -->
#### `ccb.services.wounds.remove(character, body_part, wound)` {#ccbplatformwoundsapi-remove}

Remove every instance of one wound type from an exact body part; runtime-callback write only. A changed removal immediately resynchronizes the Character's perceived-pain derived state. Wrong GameId kinds or unknown ids raise invalid_argument before mutation.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;body_part&gt;
    - `wound` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;wound&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` has detached native-order before/after arrays; absent instances produce `changed = false`.

<!-- ccb-lua-function:CcbPlatformWoundsApi.remove_all_direct -->
#### `ccb.services.wounds.remove_all_direct(character, body_part, wound)` {#ccbplatformwoundsapi-remove_all_direct}

Remove every matching wound directly from the native next-best body part; runtime-callback write only. This intentionally does not call Character::on_stat_change or resynchronize perceived pain. Wrong GameId kinds or unknown ids raise invalid_argument before mutation.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;body_part&gt;; native next-best body-part fallback is used.
    - `wound` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;wound&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` has detached native-order before/after arrays.

<!-- ccb-lua-function:CcbPlatformWoundsApi.remove_all_parts -->
#### `ccb.services.wounds.remove_all_parts(character, wound, body_part)` {#ccbplatformwoundsapi-remove_all_parts}

Remove all instances of one wound type from all body parts or a specific body part; resynchronizes perceived pain for thermal wounds.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `wound` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;wound&gt;.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid), optional) — Optional GameId&lt;body_part&gt;; omit to remove from all body parts.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean indicating whether any wound was removed.

<!-- ccb-lua-function:CcbPlatformWoundsApi.restore_thermal_snapshot -->
#### `ccb.services.wounds.restore_thermal_snapshot(character, slot, options)` {#ccbplatformwoundsapi-restore_thermal_snapshot}

Restore the character's thermal wound state from a named rewind slot.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `slot` (<code>string</code>) — Named snapshot slot identifier.
    - `options` ([<code>CcbThermalSnapshotRestoreOptions</code>](#ccbthermalsnapshotrestoreoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains `restored` and `has_hp_baseline` booleans.

<!-- ccb-lua-function:CcbPlatformWoundsApi.revert_last_damage -->
#### `ccb.services.wounds.revert_last_damage(character, revert)` {#ccbplatformwoundsapi-revert_last_damage}

Consume and revert (or discard when `revert` is false) the character's recorded last damage.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `revert` (<code>boolean</code>) — True to revert and return details; false to forget the record.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains `recorded`, `amount`, `pain`, `body_part`, and `burn_reverted`.

<!-- ccb-lua-function:CcbPlatformWoundsApi.save_thermal_snapshot -->
#### `ccb.services.wounds.save_thermal_snapshot(character, slot, include_hp)` {#ccbplatformwoundsapi-save_thermal_snapshot}

Save the character's current thermal wound state (and optionally HP baseline) into a named rewind slot.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `slot` (<code>string</code>) — Named snapshot slot identifier.
    - `include_hp` (<code>boolean</code>, optional) — Whether to capture limb HP baseline alongside thermal wound state.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean.

<!-- ccb-lua-function:CcbPlatformWoundsApi.snapshot -->
#### `ccb.services.wounds.snapshot(character, body_part)` {#ccbplatformwoundsapi-snapshot}

Read one Character's wounds on an exact current-anatomy body part. No nearest-part or other body-part fallback is performed. Wrong GameId kinds or unknown ids raise invalid_argument; handle, target, and missing-part failures use the returned CcbResult error.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;body_part&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a dense native-order CcbPlatformWoundSnapshot array.

### `ccb.services.vitamins` {#ccbvitaminsapi}

<!-- ccb-lua-class:CcbVitaminsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20777</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20777)

Data structure for ccb vitamins api.

**Functions & Methods (7):**

<!-- ccb-lua-function:CcbVitaminsApi.definition -->
#### `ccb.services.vitamins.definition(id)` {#ccbvitaminsapi-definition}

Perform the definition operation on `CcbVitaminsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;vitamin&gt;.
- **Returns**
    - <code>table</code> — Detached vitamin definition snapshot.

<!-- ccb-lua-function:CcbVitaminsApi.definitions -->
#### `ccb.services.vitamins.definitions(options)` {#ccbvitaminsapi-definitions}

Read detached vitamin definitions with bounded pagination.

- **Parameters**
    - `options` ([<code>CcbVitaminDefinitionQuery</code>](#ccbvitamindefinitionquery), optional) — Value for options.
- **Returns**
    - <code>table</code> — page Contains items, total, offset, limit, returned and has_more; items contain vitamin GameIds in id.

<!-- ccb-lua-function:CcbVitaminsApi.get -->
#### `ccb.services.vitamins.get(character, id)` {#ccbvitaminsapi-get}

Perform the get operation on `CcbVitaminsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;vitamin&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached vitamin state snapshot.

<!-- ccb-lua-function:CcbVitaminsApi.list -->
#### `ccb.services.vitamins.list(character, options)` {#ccbvitaminsapi-list}

Perform the list operation on `CcbVitaminsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `options` ([<code>CcbVitaminStateQueryOptions</code>](#ccbvitaminstatequeryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a bounded page of vitamin state snapshots.

<!-- ccb-lua-function:CcbVitaminsApi.modify -->
#### `ccb.services.vitamins.modify(character, id, delta)` {#ccbvitaminsapi-modify}

Perform the modify operation on `CcbVitaminsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;vitamin&gt;.
    - `delta` (<code>integer</code>) — Signed vitamin delta.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbVitaminsApi.reset_daily -->
#### `ccb.services.vitamins.reset_daily(character, id)` {#ccbvitaminsapi-reset_daily}

Perform the reset daily operation on `CcbVitaminsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;vitamin&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbVitaminsApi.set -->
#### `ccb.services.vitamins.set(character, id, amount)` {#ccbvitaminsapi-set}

Perform the set operation on `CcbVitaminsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;vitamin&gt;.
    - `amount` (<code>integer</code>) — Target vitamin amount.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

### `ccb.services.addictions` {#ccbaddictionsapi}

<!-- ccb-lua-class:CcbAddictionsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16229</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16229)

Data structure for ccb addictions api.

**Functions & Methods (8):**

<!-- ccb-lua-function:CcbAddictionsApi.definition -->
#### `ccb.services.addictions.definition(id)` {#ccbaddictionsapi-definition}

Perform the definition operation on `CcbAddictionsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;addiction&gt;.
- **Returns**
    - <code>table</code> — Detached addiction definition snapshot.

<!-- ccb-lua-function:CcbAddictionsApi.definitions -->
#### `ccb.services.addictions.definitions(options)` {#ccbaddictionsapi-definitions}

Perform the definitions operation on `CcbAddictionsApi`.

- **Parameters**
    - `options` ([<code>CcbAddictionQueryOptions</code>](#ccbaddictionqueryoptions), optional) — Value for options.
- **Returns**
    - <code>table</code> — Detached bounded page of registered addiction definitions.

<!-- ccb-lua-function:CcbAddictionsApi.expose -->
#### `ccb.services.addictions.expose(character, id, strength)` {#ccbaddictionsapi-expose}

Perform the expose operation on `CcbAddictionsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;addiction&gt;.
    - `strength` (<code>integer</code>) — Exposure strength.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbAddictionsApi.get -->
#### `ccb.services.addictions.get(character, id)` {#ccbaddictionsapi-get}

Perform the get operation on `CcbAddictionsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;addiction&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached addiction state snapshot.

<!-- ccb-lua-function:CcbAddictionsApi.list -->
#### `ccb.services.addictions.list(character, options)` {#ccbaddictionsapi-list}

Perform the list operation on `CcbAddictionsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `options` ([<code>CcbAddictionQueryOptions</code>](#ccbaddictionqueryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a bounded page of active addiction snapshots.

<!-- ccb-lua-function:CcbAddictionsApi.remove -->
#### `ccb.services.addictions.remove(character, id)` {#ccbaddictionsapi-remove}

Perform the remove operation on `CcbAddictionsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;addiction&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbAddictionsApi.run_effect -->
#### `ccb.services.addictions.run_effect(character, id)` {#ccbaddictionsapi-run_effect}

Perform the run effect operation on `CcbAddictionsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;addiction&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbAddictionsApi.set -->
#### `ccb.services.addictions.set(character, id, adjustments)` {#ccbaddictionsapi-set}

Perform the set operation on `CcbAddictionsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;addiction&gt;.
    - `adjustments` ([<code>CcbAddictionSetAdjustments</code>](#ccbaddictionsetadjustments)) — Value for adjustments.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

### `ccb.services.morale` {#ccbplatformmoraleapi}

<!-- ccb-lua-class:CcbPlatformMoraleApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20075</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20075)

Data structure for ccb platform morale api.

**Functions & Methods (2):**

<!-- ccb-lua-function:CcbPlatformMoraleApi.add -->
#### `ccb.services.morale.add(character, id, bonus, max_bonus, options)` {#ccbplatformmoraleapi-add}

Add or combine one typed morale instance through native stacking rules.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;morale&gt;
    - `bonus` (<code>integer</code>) — Value for bonus.
    - `max_bonus` (<code>integer</code>) — Value for max bonus.
    - `options` ([<code>CcbPlatformMoraleOptions</code>](#ccbplatformmoraleoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value.before` and `value.after` are the matching net bonuses.

<!-- ccb-lua-function:CcbPlatformMoraleApi.remove -->
#### `ccb.services.morale.remove(character, id)` {#ccbplatformmoraleapi-remove}

Remove all item-specific variants of one morale type.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;morale&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value.before` and `value.after` are the matching net bonuses; `value.changed` reports whether they differ.

### `ccb.services.skills` {#ccbskillsapi}

<!-- ccb-lua-class:CcbSkillsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18967</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18967)

Data structure for ccb skills api.

**Functions & Methods (10):**

<!-- ccb-lua-function:CcbSkillsApi.definition -->
#### `ccb.services.skills.definition(id)` {#ccbskillsapi-definition}

Perform the definition operation on `CcbSkillsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;skill&gt;.
- **Returns**
    - <code>table</code> — Detached skill definition snapshot.

<!-- ccb-lua-function:CcbSkillsApi.definitions -->
#### `ccb.services.skills.definitions(options)` {#ccbskillsapi-definitions}

Perform the definitions operation on `CcbSkillsApi`.

- **Parameters**
    - `options` ([<code>CcbSkillQueryOptions</code>](#ccbskillqueryoptions), optional) — Value for options.
- **Returns**
    - <code>table</code> — Detached bounded page of registered skill definitions.

<!-- ccb-lua-function:CcbSkillsApi.get -->
#### `ccb.services.skills.get(character, id)` {#ccbskillsapi-get}

Perform the get operation on `CcbSkillsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;skill&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is a detached CcbSkillState.

<!-- ccb-lua-function:CcbSkillsApi.level -->
#### `ccb.services.skills.level(character, id)` {#ccbskillsapi-level}

Return the Character's effective skill level for an exact live Character handle. The raw ID is passed to the native getter without registry validation or an extra byte limit; unregistered IDs retain native zero-base-level and modifier behavior.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle; never inferred from the avatar.
    - `id` (<code>string</code>) — Raw skill ID text; empty, embedded NUL and long strings follow native ID lookup.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the effective numeric level from Character:get_skill_level.

<!-- ccb-lua-function:CcbSkillsApi.list -->
#### `ccb.services.skills.list(character, options)` {#ccbskillsapi-list}

Perform the list operation on `CcbSkillsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `options` ([<code>CcbSkillQueryOptions</code>](#ccbskillqueryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a bounded page of detached CcbSkillState entries.

<!-- ccb-lua-function:CcbSkillsApi.offered -->
#### `ccb.services.skills.offered(teacher, student)` {#ccbskillsapi-offered}

Skills the teacher can teach this student, using the student's knowledge level.

- **Parameters**
    - `teacher` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `student` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle; never inferred from the avatar.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is CcbOfferedSkills; stale handles return an error.

<!-- ccb-lua-function:CcbSkillsApi.practice -->
#### `ccb.services.skills.practice(character, id, amount, options)` {#ccbskillsapi-practice}

Perform the practice operation on `CcbSkillsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;skill&gt;.
    - `amount` (<code>integer</code>) — Practice amount.
    - `options` ([<code>CcbSkillPracticeOptions</code>](#ccbskillpracticeoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbSkillsApi.set -->
#### `ccb.services.skills.set(character, id, adjustments)` {#ccbskillsapi-set}

Perform the set operation on `CcbSkillsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;skill&gt;.
    - `adjustments` ([<code>CcbSkillSetOptions</code>](#ccbskillsetoptions)) — Value for adjustments.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value contains before and after CcbSkillState snapshots.

<!-- ccb-lua-function:CcbSkillsApi.set_level -->
#### `ccb.services.skills.set_level(character, id, level)` {#ccbskillsapi-set_level}

Assign through native Character::set_skill_level, including its practical/theory bookkeeping and native clamping.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;skill&gt;.
    - `level` (<code>integer</code>) — Native signed-int level; no additional Platform level cap.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is the resulting effective skill level.

<!-- ccb-lua-function:CcbSkillsApi.set_training -->
#### `ccb.services.skills.set_training(character, id, training)` {#ccbskillsapi-set_training}

Perform the set training operation on `CcbSkillsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;skill&gt;.
    - `training` (<code>boolean</code>) — Whether skill training is enabled.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

### `ccb.services.proficiencies` {#ccbproficienciesapi}

<!-- ccb-lua-class:CcbProficienciesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19432</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19432)

Data structure for ccb proficiencies api.

**Functions & Methods (12):**

<!-- ccb-lua-function:CcbProficienciesApi.categories -->
#### `ccb.services.proficiencies.categories(options)` {#ccbproficienciesapi-categories}

Perform the categories operation on `CcbProficienciesApi`.

- **Parameters**
    - `options` ([<code>CcbProficiencyQueryOptions</code>](#ccbproficiencyqueryoptions), optional) — Value for options.
- **Returns**
    - <code>table</code> — Detached bounded page of proficiency category definitions.

<!-- ccb-lua-function:CcbProficienciesApi.category -->
#### `ccb.services.proficiencies.category(id)` {#ccbproficienciesapi-category}

Perform the category operation on `CcbProficienciesApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;proficiency_category&gt;.
- **Returns**
    - <code>table</code> — Detached proficiency category snapshot.

<!-- ccb-lua-function:CcbProficienciesApi.definition -->
#### `ccb.services.proficiencies.definition(id)` {#ccbproficienciesapi-definition}

Perform the definition operation on `CcbProficienciesApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;proficiency&gt;.
- **Returns**
    - <code>table</code> — Definition snapshot with time_to_learn as TimeDuration.

<!-- ccb-lua-function:CcbProficienciesApi.definitions -->
#### `ccb.services.proficiencies.definitions(options)` {#ccbproficienciesapi-definitions}

Perform the definitions operation on `CcbProficienciesApi`.

- **Parameters**
    - `options` ([<code>CcbProficiencyQueryOptions</code>](#ccbproficiencyqueryoptions), optional) — Value for options.
- **Returns**
    - <code>table</code> — Detached bounded page of registered proficiency definitions.

<!-- ccb-lua-function:CcbProficienciesApi.get -->
#### `ccb.services.proficiencies.get(character, id)` {#ccbproficienciesapi-get}

Perform the get operation on `CcbProficienciesApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;proficiency&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result The state snapshot in value includes practiced and remaining as TimeDuration.

<!-- ccb-lua-function:CcbProficienciesApi.grant -->
#### `ccb.services.proficiencies.grant(character, id, options)` {#ccbproficienciesapi-grant}

Perform the grant operation on `CcbProficienciesApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;proficiency&gt;.
    - `options` ([<code>CcbProficiencyGrantOptions</code>](#ccbproficiencygrantoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbProficienciesApi.has_id_text -->
#### `ccb.services.proficiencies.has_id_text(character, id_text)` {#ccbproficienciesapi-has_id_text}

Read whether an exact Character knows a proficiency using native ID-text lookup. Unknown IDs return false, matching Character::has_proficiency; no registry lookup is required.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `id_text` (<code>string</code>) — Raw native proficiency ID text without GameId validation.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean.

<!-- ccb-lua-function:CcbProficienciesApi.list -->
#### `ccb.services.proficiencies.list(character, options)` {#ccbproficienciesapi-list}

Perform the list operation on `CcbProficienciesApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `options` ([<code>CcbProficiencyStateOptions</code>](#ccbproficiencystateoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a bounded page of proficiency state snapshots.

<!-- ccb-lua-function:CcbProficienciesApi.practice -->
#### `ccb.services.proficiencies.practice(character, id, amount)` {#ccbproficienciesapi-practice}

Practice a proficiency with native prerequisites, focus and learning rules.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;proficiency&gt;.
    - `amount` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Positive practice duration.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbProficienciesApi.remove -->
#### `ccb.services.proficiencies.remove(character, id)` {#ccbproficienciesapi-remove}

Perform the remove operation on `CcbProficienciesApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;proficiency&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbProficienciesApi.set_practiced_time -->
#### `ccb.services.proficiencies.set_practiced_time(character, id, progress)` {#ccbproficienciesapi-set_practiced_time}

Write the native practiced time directly. A negative time removes the proficiency. At or beyond the learning threshold, the engine clears partial progress and tries to learn it with native prerequisites.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;proficiency&gt;.
    - `progress` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Native signed turn range.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result The before and after proficiency snapshots are in value.

<!-- ccb-lua-function:CcbProficienciesApi.set_progress -->
#### `ccb.services.proficiencies.set_progress(character, id, progress)` {#ccbproficienciesapi-set_progress}

Perform the set progress operation on `CcbProficienciesApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;proficiency&gt;.
    - `progress` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Target practiced duration.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

### `ccb.services.mutations` {#ccbmutationsapi}

<!-- ccb-lua-class:CcbMutationsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19498</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19498)

Data structure for ccb mutations api.

**Functions & Methods (23):**

<!-- ccb-lua-function:CcbMutationsApi.category_count -->
#### `ccb.services.mutations.category_count(character, category, count_type, owned_only)` {#ccbmutationsapi-category_count}

Count native mutation-category entries. With owned_only, count the Character's held mutations.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC handle.
    - `category` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mutation_category&gt;.
    - `count_type` (<code>&quot;POSITIVE&quot;|&quot;NEGATIVE&quot;|&quot;ALL&quot;</code>, optional) — Defaults to ALL.
    - `owned_only` (<code>boolean</code>, optional) — Count currently held mutations rather than all entries in the category; defaults to false.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the native mutation count.

<!-- ccb-lua-function:CcbMutationsApi.definition -->
#### `ccb.services.mutations.definition(id)` {#ccbmutationsapi-definition}

Perform the definition operation on `CcbMutationsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mutation&gt;.
- **Returns**
    - <code>table</code> — Detached mutation definition snapshot.

<!-- ccb-lua-function:CcbMutationsApi.definitions -->
#### `ccb.services.mutations.definitions(options)` {#ccbmutationsapi-definitions}

Read detached mutation definitions in pages, optionally preserving native registry order.

- **Parameters**
    - `options` ([<code>CcbMutationDefinitionQuery</code>](#ccbmutationdefinitionquery), optional) — Value for options.
- **Returns**
    - <code>table</code> — page Contains items, total, offset, limit, returned and has_more; each item has a mutation GameId in id.

<!-- ccb-lua-function:CcbMutationsApi.erase -->
#### `ccb.services.mutations.erase(character, mutation)` {#ccbmutationsapi-erase}

Clear native mutation state, retaining base-trait bookkeeping and adding no loss event. An absent mutation is accepted; native unset hooks and cache updates still run as applicable.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC handle; runtime-callback write only.
    - `mutation` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mutation&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains existed, present and base_trait.

<!-- ccb-lua-function:CcbMutationsApi.get -->
#### `ccb.services.mutations.get(character, id)` {#ccbmutationsapi-get}

Perform the get operation on `CcbMutationsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mutation&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached mutation state snapshot.

<!-- ccb-lua-function:CcbMutationsApi.grant -->
#### `ccb.services.mutations.grant(character, mutation, variant)` {#ccbmutationsapi-grant}

Grant a new permanent mutation without clearing other mutations sharing its types. An existing mutation returns already_present; success emits gains_mutation.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC handle; runtime-callback write only.
    - `mutation` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mutation&gt;.
    - `variant` (<code>string</code>, optional) — Optional known variant id.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached mutation state snapshot.

<!-- ccb-lua-function:CcbMutationsApi.has -->
#### `ccb.services.mutations.has(character, mutation)` {#ccbmutationsapi-has}

Read whether the explicit Character has a mutation; compose multiple queries with Lua `or`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC handle.
    - `mutation` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mutation&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean.

<!-- ccb-lua-function:CcbMutationsApi.has_id_text -->
#### `ccb.services.mutations.has_id_text(character, id_text)` {#ccbmutationsapi-has_id_text}

Read a Character's mutation cache by the exact native ID text used by native `has_trait` and `has_any_trait` predicates. Unknown text returns false like Character::has_trait. Long and control-containing text is passed through unchanged.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC handle.
    - `id_text` (<code>string</code>) — Raw native mutation ID text; no GameId length or character validation is applied.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean.

<!-- ccb-lua-function:CcbMutationsApi.invoke_activation -->
#### `ccb.services.mutations.invoke_activation(character, mutation, active)` {#ccbmutationsapi-invoke_activation}

Invoke the native activation/deactivation action, including repeat costs, transforms and callbacks. Does not require a permanent or activatable trait. The native action may create cached mutation state.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC handle; runtime-callback write only.
    - `mutation` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mutation&gt;.
    - `active` (<code>boolean</code>) — true invokes activation; false invokes deactivation.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains resulting present and active flags.

<!-- ccb-lua-function:CcbMutationsApi.is_purifiable -->
#### `ccb.services.mutations.is_purifiable(character, mutation)` {#ccbmutationsapi-is_purifiable}

Read the explicit Character's current purifiability, including intrinsic overrides. This is not the static mutation definition's purifiable flag.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC handle.
    - `mutation` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mutation&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean; stale handles return an error envelope.

<!-- ccb-lua-function:CcbMutationsApi.is_purifiable_id_text -->
#### `ccb.services.mutations.is_purifiable_id_text(character, id_text)` {#ccbmutationsapi-is_purifiable_id_text}

Read purifiability with the exact native ID text used by EOC conditions. Unknown text returns false; long and control-containing text passes through unchanged. This includes the definition flag and the Character's intrinsic override.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC handle.
    - `id_text` (<code>string</code>) — Raw native mutation ID text, without GameId validation.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean; stale handles return an error envelope.

<!-- ccb-lua-function:CcbMutationsApi.is_visible_to -->
#### `ccb.services.mutations.is_visible_to(observed, observer, mutation)` {#ccbmutationsapi-is_visible_to}

Check a mutation's visibility to the explicit observer, including the native visibility threshold.

- **Parameters**
    - `observed` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character whose mutation is inspected.
    - `observer` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character performing the observation.
    - `mutation` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mutation&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean.

<!-- ccb-lua-function:CcbMutationsApi.list -->
#### `ccb.services.mutations.list(character, options)` {#ccbmutationsapi-list}

Perform the list operation on `CcbMutationsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC handle.
    - `options` ([<code>CcbMutationStateQueryOptions</code>](#ccbmutationstatequeryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a bounded page of active mutation state snapshots.

<!-- ccb-lua-function:CcbMutationsApi.mutate -->
#### `ccb.services.mutations.mutate(character, true_random_chance, use_vitamins)` {#ccbmutationsapi-mutate}

Invoke native random mutation selection for the explicit Character.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC handle; runtime-callback write only.
    - `true_random_chance` (<code>integer</code>, optional) — Non-negative chance from 0 through 1000000; defaults to 0.
    - `use_vitamins` (<code>boolean</code>, optional) — Defaults to true.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains changed, before_count and after_count.

<!-- ccb-lua-function:CcbMutationsApi.mutate_category -->
#### `ccb.services.mutations.mutate_category(character, category, use_vitamins, true_random)` {#ccbmutationsapi-mutate_category}

Invoke native category mutation selection for the explicit Character.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC handle; runtime-callback write only.
    - `category` ([<code>GameId</code>](entrypoint-and-core.md#gameid), optional) — GameId&lt;mutation_category&gt;; nil selects any category.
    - `use_vitamins` (<code>boolean</code>, optional) — Defaults to true.
    - `true_random` (<code>boolean</code>, optional) — Defaults to false.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains changed, before_count and after_count.

<!-- ccb-lua-function:CcbMutationsApi.mutate_towards -->
#### `ccb.services.mutations.mutate_towards(character, mutation, category, use_vitamins)` {#ccbmutationsapi-mutate_towards}

Mutate the explicit Character toward a permanent mutation using native rules.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC handle; runtime-callback write only.
    - `mutation` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — Valid GameId&lt;mutation&gt;.
    - `category` ([<code>GameId</code>](entrypoint-and-core.md#gameid), optional) — Optional GameId&lt;mutation_category&gt;; nil uses native default category selection.
    - `use_vitamins` (<code>boolean</code>, optional) — Defaults to true.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains changed, before_count, after_count and accepted.

<!-- ccb-lua-function:CcbMutationsApi.remove -->
#### `ccb.services.mutations.remove(character, mutation)` {#ccbmutationsapi-remove}

Remove a permanent mutation and synchronize base-trait bookkeeping and native events. An absent permanent mutation returns not_permanent. This is not legacy unset_mutation semantics.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC handle; runtime-callback write only.
    - `mutation` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mutation&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains the removed snapshot and remaining present flag.

<!-- ccb-lua-function:CcbMutationsApi.remove_category -->
#### `ccb.services.mutations.remove_category(character, category)` {#ccbmutationsapi-remove_category}

Remove all mutations of a category using native unset semantics, without purifier downgrades.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC handle; runtime-callback write only.
    - `category` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — Valid GameId&lt;mutation_category&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains category, removed GameId&lt;mutation&gt;[] and removed_count.

<!-- ccb-lua-function:CcbMutationsApi.remove_type -->
#### `ccb.services.mutations.remove_type(character, mutation_type)` {#ccbmutationsapi-remove_type}

Remove all mutations of a type from the explicit avatar or NPC; runtime-callback write only. Uses native unset semantics, without purifier downgrades or restoring prerequisites. Unknown types succeed with an empty result. Invalid types raise invalid_argument; expired, wrong-kind or stale handles return the normal GameHandle error envelope.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact Character handle.
    - `mutation_type` (<code>string</code>) — Nonempty, NUL-free mutation type, at most 256 bytes.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is CcbMutationTypeRemoval.

<!-- ccb-lua-function:CcbMutationsApi.replace -->
#### `ccb.services.mutations.replace(character, mutation, variant)` {#ccbmutationsapi-replace}

Replace other mutations sharing any type, then apply the requested mutation using native set semantics. Keeps base-trait bookkeeping and adds no gain/loss events; native hooks still apply.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC handle; runtime-callback write only.
    - `mutation` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mutation&gt;.
    - `variant` (<code>string</code>, optional) — Native variant selection; unknown or omitted variants use native fallback.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains present and variant.

<!-- ccb-lua-function:CcbMutationsApi.set_active -->
#### `ccb.services.mutations.set_active(character, mutation, active, retrigger)` {#ccbmutationsapi-set_active}

Request an activatable permanent mutation's state, skipping an already-satisfied state. Not-permanent or non-activatable mutations return errors; accepted indicates the resulting state.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC handle; runtime-callback write only.
    - `mutation` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mutation&gt;.
    - `active` (<code>boolean</code>) — Value for active.
    - `retrigger` (<code>boolean</code>, optional) — Invoke activation/deactivation again even if already in the requested state; defaults to false. Repeated calls may consume resources or run callbacks.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains before, after, requested, accepted and present.

<!-- ccb-lua-function:CcbMutationsApi.set_purifiable -->
#### `ccb.services.mutations.set_purifiable(character, mutation, purifiable)` {#ccbmutationsapi-set_purifiable}

Set a present mutation's intrinsic purifiability override; runtime-callback write only. Absent mutations are unchanged. The definition's own non-purifiable flag still applies.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC handle.
    - `mutation` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mutation&gt;.
    - `purifiable` (<code>boolean</code>) — Value for purifiable.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains present, before, after and changed booleans.

<!-- ccb-lua-function:CcbMutationsApi.set_variant -->
#### `ccb.services.mutations.set_variant(character, id, variant)` {#ccbmutationsapi-set_variant}

Perform the set variant operation on `CcbMutationsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mutation&gt;.
    - `variant` (<code>string</code>) — Variant identifier for the mutation.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

### `ccb.services.bionics` {#ccbplatformbionicsapi}

<!-- ccb-lua-class:CcbPlatformBionicsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19679</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19679) · **Inherits:** [<code>CcbBionicsApi</code>](#ccbbionicsapi)

Data structure for ccb platform bionics api.

**Functions & Methods (14):**

<!-- ccb-lua-function:CcbPlatformBionicsApi.activate -->
#### `ccb.services.bionics.activate(character, uid)` {#ccbplatformbionicsapi-activate}

Perform the activate operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `uid` (<code>integer</code>) — Installed bionic instance UID.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbPlatformBionicsApi.configure -->
#### `ccb.services.bionics.configure(character, uid, options)` {#ccbplatformbionicsapi-configure}

Perform the configure operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `uid` (<code>integer</code>) — Installed bionic instance UID.
    - `options` ([<code>CcbBionicConfigureOptions</code>](#ccbbionicconfigureoptions)) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains before and after bionic instance snapshots.

<!-- ccb-lua-function:CcbPlatformBionicsApi.deactivate -->
#### `ccb.services.bionics.deactivate(character, uid)` {#ccbplatformbionicsapi-deactivate}

Perform the deactivate operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `uid` (<code>integer</code>) — Installed bionic instance UID.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbPlatformBionicsApi.definitions -->
#### `ccb.services.bionics.definitions(options)` {#ccbplatformbionicsapi-definitions}

Perform the definitions operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `options` ([<code>CcbBionicDefinitionQueryOptions</code>](#ccbbionicdefinitionqueryoptions), optional) — Value for options.
- **Returns**
    - <code>table</code> — Detached bounded page of registered bionic definitions.

<!-- ccb-lua-function:CcbPlatformBionicsApi.get -->
#### `ccb.services.bionics.get(character, uid)` {#ccbplatformbionicsapi-get}

Perform the get operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `uid` (<code>integer</code>) — Installed bionic instance UID.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached bionic instance snapshot.

<!-- ccb-lua-function:CcbPlatformBionicsApi.grant -->
#### `ccb.services.bionics.grant(character, id)` {#ccbplatformbionicsapi-grant}

Grant a bionic through native gameplay rules without an inspection-list limit.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;bionic&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value.changed` reports whether the character gained instances.

<!-- ccb-lua-function:CcbPlatformBionicsApi.install -->
#### `ccb.services.bionics.install(character, id)` {#ccbplatformbionicsapi-install}

Perform the install operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;bionic&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains the installed bionic snapshot and uid.

<!-- ccb-lua-function:CcbPlatformBionicsApi.list -->
#### `ccb.services.bionics.list(character, limit)` {#ccbplatformbionicsapi-list}

Perform the list operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `limit` (<code>integer</code>, optional) — Maximum number of installed bionic snapshots returned.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a bounded page of installed bionic instance snapshots.

<!-- ccb-lua-function:CcbPlatformBionicsApi.quote_limb_repairs -->
#### `ccb.services.bionics.quote_limb_repairs(character)` {#ccbplatformbionicsapi-quote_limb_repairs}

Perform the quote limb repairs operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a quote of bionic limb repair costs and targets.

<!-- ccb-lua-function:CcbPlatformBionicsApi.remove -->
#### `ccb.services.bionics.remove(character, uid)` {#ccbplatformbionicsapi-remove}

Perform the remove operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `uid` (<code>integer</code>) — Installed bionic instance UID.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbPlatformBionicsApi.remove_type -->
#### `ccb.services.bionics.remove_type(character, id)` {#ccbplatformbionicsapi-remove_type}

Remove the first matching bionic instance through native gameplay rules.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;bionic&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value.changed` reports whether an instance was removed.

<!-- ccb-lua-function:CcbPlatformBionicsApi.repair_limbs -->
#### `ccb.services.bionics.repair_limbs(character)` {#ccbplatformbionicsapi-repair_limbs}

Perform the repair limbs operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbPlatformBionicsApi.set_power -->
#### `ccb.services.bionics.set_power(character, power)` {#ccbplatformbionicsapi-set_power}

Perform the set power operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `power` ([<code>UnitValue</code>](entrypoint-and-core.md#unitvalue)) — Target stored bionic energy (`energy` UnitValue).
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbPlatformBionicsApi.summary -->
#### `ccb.services.bionics.summary(character)` {#ccbplatformbionicsapi-summary}

Read composable installed-count and power-capacity facts without a paginated instance scan.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbPlatformBionicSummary.

### `ccb.services.activities` {#ccbplatformactivitiesapi}

<!-- ccb-lua-class:CcbPlatformActivitiesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16497</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16497)

Data structure for ccb platform activities api.

**Functions & Methods (20):**

<!-- ccb-lua-function:CcbPlatformActivitiesApi.assign_npc_job -->
#### `ccb.services.activities.assign_npc_job(handle, job)` {#ccbplatformactivitiesapi-assign_npc_job}

Perform the assign npc job operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for handle.
    - `job` (<code>string</code>) — Native NPC job. find_mount returns no_match when no mount is available and restores the NPC if it was performing a player activity.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbPlatformActivitiesApi.assign_timed -->
#### `ccb.services.activities.assign_timed(character, id, duration, options)` {#ccbplatformactivitiesapi-assign_timed}

Assign a plain time-based activity through native Character assignment rules. Native actors/handlers, EOC policies, multi-activity workflows, and speed/neither budgets require dedicated services.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;activity&gt;
    - `duration` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Positive duration whose move budget fits the native integer range.
    - `options` ([<code>CcbTimedActivityOptions</code>](#ccbtimedactivityoptions), optional) — Authorizes automatic-needs handling when the activity opts into it.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbPlatformActivityMutation.

<!-- ccb-lua-function:CcbPlatformActivitiesApi.cancel -->
#### `ccb.services.activities.cancel(character)` {#ccbplatformactivitiesapi-cancel}

Cancel the current activity through native cleanup, backlog, and resumption rules.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbPlatformActivityCancellation.

<!-- ccb-lua-function:CcbPlatformActivitiesApi.clear_backlog -->
#### `ccb.services.activities.clear_backlog(character_handle)` {#ccbplatformactivitiesapi-clear_backlog}

Perform the clear backlog operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `character_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for character handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbPlatformActivitiesApi.dismount -->
#### `ccb.services.activities.dismount(npc_handle)` {#ccbplatformactivitiesapi-dismount}

Perform the dismount operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `npc_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for npc handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbPlatformActivitiesApi.drop_item -->
#### `ccb.services.activities.drop_item(character_handle, item_handle, quantity, placement, force_ground)` {#ccbplatformactivitiesapi-drop_item}

Perform the drop item operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `character_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for character handle.
    - `item_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for item handle.
    - `quantity` (<code>integer</code>) — Value for quantity.
    - `placement` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Required explicit relative map-square placement.
    - `force_ground` (<code>boolean</code>, optional) — Value for force ground.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbItemActivityResult; the input handle is retired before scheduling.

<!-- ccb-lua-function:CcbPlatformActivitiesApi.drop_nonfavorite_items -->
#### `ccb.services.activities.drop_nonfavorite_items(npc_handle)` {#ccbplatformactivitiesapi-drop_nonfavorite_items}

Perform the drop nonfavorite items operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `npc_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for npc handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbPlatformActivitiesApi.offer_interruption -->
#### `ccb.services.activities.offer_interruption(reason)` {#ccbplatformactivitiesapi-offer_interruption}

Perform the offer interruption operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `reason` (<code>string</code>) — Value for reason.
- **Returns**
    - <code>any</code>

<!-- ccb-lua-function:CcbPlatformActivitiesApi.offer_portal_storm_interruption -->
#### `ccb.services.activities.offer_portal_storm_interruption(message)` {#ccbplatformactivitiesapi-offer_portal_storm_interruption}

Perform the offer portal storm interruption operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `message` (<code>string</code>) — Value for message.
- **Returns**
    - <code>any</code>

<!-- ccb-lua-function:CcbPlatformActivitiesApi.pickup_at -->
#### `ccb.services.activities.pickup_at(character_handle, target, options)` {#ccbplatformactivitiesapi-pickup_at}

Perform the pickup at operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `character_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC whose activity receives the selected batch.
    - `target` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square target passed to the native pickup selector.
    - `options` ([<code>CcbPickupAtOptions</code>](services-items.md#ccbpickupatoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbPickupAtResult. Requires a write phase and active callback; the native picker presents map and vehicle items at the target, then schedules one pickup activity with the selected quantities. Options constrain the picker only; the activity receives the same default pick_info as native f_pickup_items. An empty or cancelled selection leaves the character activity unchanged.

<!-- ccb-lua-function:CcbPlatformActivitiesApi.pickup_item -->
#### `ccb.services.activities.pickup_item(character_handle, item_handle, quantity, autopickup)` {#ccbplatformactivitiesapi-pickup_item}

Perform the pickup item operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `character_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for character handle.
    - `item_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for item handle.
    - `quantity` (<code>integer</code>) — Value for quantity.
    - `autopickup` (<code>boolean</code>, optional) — Value for autopickup.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbItemActivityResult; the input handle is retired before scheduling.

<!-- ccb-lua-function:CcbPlatformActivitiesApi.read -->
#### `ccb.services.activities.read(character_handle, book_handle, duration, ereader_handle, continuous, learner_handle)` {#ccbplatformactivitiesapi-read}

Perform the read operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `character_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for character handle.
    - `book_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for book handle.
    - `duration` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Value for duration.
    - `ereader_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle), optional) — Value for ereader handle.
    - `continuous` (<code>boolean</code>, optional) — Value for continuous.
    - `learner_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle), optional) — Value for learner handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbPlatformActivitiesApi.resume -->
#### `ccb.services.activities.resume(character_handle)` {#ccbplatformactivitiesapi-resume}

Perform the resume operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `character_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for character handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbPlatformActivitiesApi.revert_npc_job -->
#### `ccb.services.activities.revert_npc_job(handle)` {#ccbplatformactivitiesapi-revert_npc_job}

Perform the revert npc job operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result Always restores native mission/attitude and clears activity, backlog and destination. value.restored is true; legacy value.changed indicates a previously active job only.

<!-- ccb-lua-function:CcbPlatformActivitiesApi.snapshot -->
#### `ccb.services.activities.snapshot(character)` {#ccbplatformactivitiesapi-snapshot}

Read a detached snapshot of one Character's current native activity.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbPlatformCharacterActivitySnapshot.

<!-- ccb-lua-function:CcbPlatformActivitiesApi.socialize -->
#### `ccb.services.activities.socialize(character_handle, partner_handle, duration)` {#ccbplatformactivitiesapi-socialize}

Perform the socialize operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `character_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for character handle.
    - `partner_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for partner handle.
    - `duration` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Value for duration.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbPlatformActivitiesApi.start_training -->
#### `ccb.services.activities.start_training(teacher_handle, trainee_handles, subject_id, duration)` {#ccbplatformactivitiesapi-start_training}

Perform the start training operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `teacher_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for teacher handle.
    - `trainee_handles` (<code>table</code>) — Value for trainee handles.
    - `subject_id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — Value for subject id.
    - `duration` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Value for duration.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbPlatformActivitiesApi.suspend -->
#### `ccb.services.activities.suspend(character_handle)` {#ccbplatformactivitiesapi-suspend}

Perform the suspend operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `character_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for character handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbPlatformActivitiesApi.target_practice -->
#### `ccb.services.activities.target_practice(character_handle)` {#ccbplatformactivitiesapi-target_practice}

Perform the target practice operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `character_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for character handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbPlatformActivitiesApi.wait_for_npc -->
#### `ccb.services.activities.wait_for_npc(character_handle, npc_handle, duration)` {#ccbplatformactivitiesapi-wait_for_npc}

Perform the wait for npc operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `character_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for character handle.
    - `npc_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for npc handle.
    - `duration` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Value for duration.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

### `ccb.services.progression` {#ccbplatformprogressionapi}

<!-- ccb-lua-class:CcbPlatformProgressionApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20111</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20111)

Data structure for ccb platform progression api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbPlatformProgressionApi.grant_random_missing -->
#### `ccb.services.progression.grant_random_missing(character, kind, ids)` {#ccbplatformprogressionapi-grant_random_missing}

Select one missing progression entry with the native global game RNG and invoke its native setter. Filtering follows native talker has_* checks; for recipes this means learned recipes, not recipes merely available from books/groups. The input must be a dense ordered list of 1..64 valid GameIds of the requested kind, each at most 256 UTF-8 bytes. Duplicate IDs remain separate weighted rows. If every candidate is already present, returns granted=false without drawing. Otherwise consumes exactly one native rng(0, n-1) draw, including when only one missing row remains.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Live Character handle.
    - `kind` (<code>CcbProgressionKind</code>) — Value for kind.
    - `ids` (<code>GameId[]</code>) — Dense ordered list of same-kind typed IDs; duplicate rows contribute duplicate weight.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbProgressionGrantMissingResult; `id` and `name` are set when `granted` is true.

### `ccb.services.achievements` {#ccbplatformachievementsapi}

<!-- ccb-lua-class:CcbPlatformAchievementsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18749</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18749) · **Inherits:** [<code>CcbAchievementsApi</code>](#ccbachievementsapi)

Data structure for ccb platform achievements api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbPlatformAchievementsApi.complete -->
#### `ccb.services.achievements.complete(id)` {#ccbplatformachievementsapi-complete}

Complete any currently tracked pending achievement, matching native gameplay awards.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;achievement&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is true only when this call changed the completion state.

### `ccb.services.statistics` {#ccbstatisticsapi}

<!-- ccb-lua-class:CcbStatisticsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16366</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16366)

Data structure for ccb statistics api.

**Functions & Methods (10):**

<!-- ccb-lua-function:CcbStatisticsApi.definition -->
#### `ccb.services.statistics.definition(id)` {#ccbstatisticsapi-definition}

Perform the definition operation on `CcbStatisticsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;statistic&gt;.
- **Returns**
    - <code>table</code> — Detached statistic definition snapshot.

<!-- ccb-lua-function:CcbStatisticsApi.definitions -->
#### `ccb.services.statistics.definitions(options)` {#ccbstatisticsapi-definitions}

Perform the definitions operation on `CcbStatisticsApi`.

- **Parameters**
    - `options` ([<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions), optional) — Value for options.
- **Returns**
    - <code>table</code> — Detached bounded page of registered statistic definitions.

<!-- ccb-lua-function:CcbStatisticsApi.event -->
#### `ccb.services.statistics.event(name, options)` {#ccbstatisticsapi-event}

Perform the event operation on `CcbStatisticsApi`.

- **Parameters**
    - `name` (<code>string</code>) — Registered native event type name.
    - `options` ([<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached event history snapshot.

<!-- ccb-lua-function:CcbStatisticsApi.event_types -->
#### `ccb.services.statistics.event_types(options)` {#ccbstatisticsapi-event_types}

Perform the event types operation on `CcbStatisticsApi`.

- **Parameters**
    - `options` ([<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions), optional) — Value for options.
- **Returns**
    - <code>table</code> — Detached bounded page of native event-type descriptors.

<!-- ccb-lua-function:CcbStatisticsApi.score -->
#### `ccb.services.statistics.score(id)` {#ccbstatisticsapi-score}

Perform the score operation on `CcbStatisticsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;score&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached score snapshot.

<!-- ccb-lua-function:CcbStatisticsApi.scores -->
#### `ccb.services.statistics.scores(options)` {#ccbstatisticsapi-scores}

Perform the scores operation on `CcbStatisticsApi`.

- **Parameters**
    - `options` ([<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a bounded page of score snapshots.

<!-- ccb-lua-function:CcbStatisticsApi.transformation -->
#### `ccb.services.statistics.transformation(id, options)` {#ccbstatisticsapi-transformation}

Perform the transformation operation on `CcbStatisticsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;event_transformation&gt;.
    - `options` ([<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached event-transformation snapshot.

<!-- ccb-lua-function:CcbStatisticsApi.transformations -->
#### `ccb.services.statistics.transformations(options)` {#ccbstatisticsapi-transformations}

Perform the transformations operation on `CcbStatisticsApi`.

- **Parameters**
    - `options` ([<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions), optional) — Value for options.
- **Returns**
    - <code>table</code> — Detached bounded page of event-transformation definitions.

<!-- ccb-lua-function:CcbStatisticsApi.value -->
#### `ccb.services.statistics.value(id)` {#ccbstatisticsapi-value}

Perform the value operation on `CcbStatisticsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;statistic&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached statistic value snapshot.

<!-- ccb-lua-function:CcbStatisticsApi.values -->
#### `ccb.services.statistics.values(options)` {#ccbstatisticsapi-values}

Perform the values operation on `CcbStatisticsApi`.

- **Parameters**
    - `options` ([<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a bounded page of statistic value snapshots.

### `CcbAchievementsApi` {#ccbachievementsapi}

<!-- ccb-lua-class:CcbAchievementsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18717</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18717)

Data structure for ccb achievements api.

**Functions & Methods (7):**

<!-- ccb-lua-function:CcbAchievementsApi.definition -->
#### `CcbAchievementsApi.definition(id)` {#ccbachievementsapi-definition}

Perform the definition operation on `CcbAchievementsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;achievement&gt;.
- **Returns**
    - <code>table</code> — Detached achievement definition snapshot.

<!-- ccb-lua-function:CcbAchievementsApi.definitions -->
#### `CcbAchievementsApi.definitions(options)` {#ccbachievementsapi-definitions}

Perform the definitions operation on `CcbAchievementsApi`.

- **Parameters**
    - `options` ([<code>CcbAchievementQueryOptions</code>](#ccbachievementqueryoptions), optional) — Value for options.
- **Returns**
    - <code>table</code> — Detached bounded page of achievement definitions.

<!-- ccb-lua-function:CcbAchievementsApi.get -->
#### `CcbAchievementsApi.get(id)` {#ccbachievementsapi-get}

Perform the get operation on `CcbAchievementsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;achievement&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached live achievement state snapshot.

<!-- ccb-lua-function:CcbAchievementsApi.list -->
#### `CcbAchievementsApi.list(options)` {#ccbachievementsapi-list}

Perform the list operation on `CcbAchievementsApi`.

- **Parameters**
    - `options` ([<code>CcbAchievementQueryOptions</code>](#ccbachievementqueryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a bounded page of live achievement state snapshots.

<!-- ccb-lua-function:CcbAchievementsApi.report -->
#### `CcbAchievementsApi.report(id, completion)` {#ccbachievementsapi-report}

Perform the report operation on `CcbAchievementsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;achievement&gt;.
    - `completion` (<code>string</code>) — Completion status reported for a manual achievement.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbAchievementsApi.reset -->
#### `CcbAchievementsApi.reset(id)` {#ccbachievementsapi-reset}

Perform the reset operation on `CcbAchievementsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;achievement&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbAchievementsApi.set_enabled -->
#### `CcbAchievementsApi.set_enabled(enabled)` {#ccbachievementsapi-set_enabled}

Perform the set enabled operation on `CcbAchievementsApi`.

- **Parameters**
    - `enabled` (<code>boolean</code>) — Enable or disable achievement tracking.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

### `CcbBionicsApi` {#ccbbionicsapi}

<!-- ccb-lua-class:CcbBionicsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19051</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19051)

Data structure for ccb bionics api.

**Functions & Methods (5):**

<!-- ccb-lua-function:CcbBionicsApi.definition -->
#### `CcbBionicsApi.definition(bionic)` {#ccbbionicsapi-definition}

Perform the definition operation on `CcbBionicsApi`.

- **Parameters**
    - `bionic` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;bionic&gt;.
- **Returns**
    - [<code>CcbBionicDefinition</code>](#ccbbionicdefinition) — detached definition snapshot.

<!-- ccb-lua-function:CcbBionicsApi.grant -->
#### `CcbBionicsApi.grant(character, bionic)` {#ccbbionicsapi-grant}

Grant directly through native Character rules, including storage capacity and duplicates.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for character.
    - `bionic` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;bionic&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains changed, uid and count.

<!-- ccb-lua-function:CcbBionicsApi.has -->
#### `CcbBionicsApi.has(character, bionic)` {#ccbbionicsapi-has}

Query one concrete bionic type; ANY is not a bionic GameId.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for character.
    - `bionic` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;bionic&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean.

<!-- ccb-lua-function:CcbBionicsApi.remove_type -->
#### `CcbBionicsApi.remove_type(character, bionic)` {#ccbbionicsapi-remove_type}

Remove the first matching native instance; absent types are harmless.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for character.
    - `bionic` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;bionic&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains changed and count.

<!-- ccb-lua-function:CcbBionicsApi.summary -->
#### `CcbBionicsApi.summary(character)` {#ccbbionicsapi-summary}

Inspect native installed count, stored power, maximum power and capacity independently.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar or NPC handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains installed_count, power, maximum_power and has_capacity.

### `CcbMoraleApi` {#ccbmoraleapi}

<!-- ccb-lua-class:CcbMoraleApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19028</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19028)

Data structure for ccb morale api.

**Functions & Methods (2):**

<!-- ccb-lua-function:CcbMoraleApi.add -->
#### `CcbMoraleApi.add(character, morale, bonus, max_bonus, options)` {#ccbmoraleapi-add}

Add morale to the explicit Character, preserving native caps, stacking and decay.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for character.
    - `morale` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;morale&gt;.
    - `bonus` (<code>integer</code>) — Native signed 32-bit amount.
    - `max_bonus` (<code>integer</code>) — Native signed 32-bit cap.
    - `options` ([<code>CcbMoraleAddOptions</code>](#ccbmoraleaddoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains before, after and changed.

<!-- ccb-lua-function:CcbMoraleApi.remove -->
#### `CcbMoraleApi.remove(character, morale)` {#ccbmoraleapi-remove}

Remove one morale type. Repeated removal has no further effect.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Value for character.
    - `morale` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;morale&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains before, after and changed.

## Option & Snapshot Tables (89)

#### `CcbAchievementQueryOptions` {#ccbachievementqueryoptions}

<!-- ccb-lua-class:CcbAchievementQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18708</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18708)

Data structure for ccb achievement query options.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |
| <code>conduct?</code> | <code>boolean</code> | Filter conduct achievements. |
| <code>manually_given?</code> | <code>boolean</code> | Filter manually-given achievements. |
| <code>completion?</code> | <code>string</code> | Filter completion status. |
| <code>valid?</code> | <code>boolean</code> | Filter valid achievements. |

#### `CcbAddictionQueryOptions` {#ccbaddictionqueryoptions}

<!-- ccb-lua-class:CcbAddictionQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16220</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16220)

Data structure for ccb addiction query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

#### `CcbAddictionSetAdjustments` {#ccbaddictionsetadjustments}

<!-- ccb-lua-class:CcbAddictionSetAdjustments -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16225</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16225)

Data structure for ccb addiction set adjustments.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>intensity?</code> | <code>integer</code> | Target addiction intensity. |
| <code>sated?</code> | <code>integer</code> | Target sated duration/ticks. |

#### `CcbBionicConfigureOptions` {#ccbbionicconfigureoptions}

<!-- ccb-lua-class:CcbBionicConfigureOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19674</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19674)

Data structure for ccb bionic configure options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>auto_shutdown?</code> | <code>boolean</code> | Whether the bionic shuts down automatically at low power. |
| <code>safe_fuel_threshold?</code> | <code>number</code> | Safe fuel threshold percentage. |
| <code>show_sprite?</code> | <code>boolean</code> | Whether to render the bionic sprite. |

#### `CcbBionicDefinition` {#ccbbionicdefinition}

<!-- ccb-lua-class:CcbBionicDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19048</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19048)

Bionic definition field shape confirmed by current migration sources. Other snapshot fields are not declared here until their Lua contract is audited.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | Localized display name. |

#### `CcbBionicDefinitionQueryOptions` {#ccbbionicdefinitionqueryoptions}

<!-- ccb-lua-class:CcbBionicDefinitionQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19669</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19669)

Data structure for ccb bionic definition query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

#### `CcbBodyPartIdResult` {#ccbbodypartidresult}

<!-- ccb-lua-class:CcbBodyPartIdResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14578</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14578) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

by the same generation-safe native layer used by `ccb.services.characters`.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value</code> | <code>GameId&#124;nil</code> | Anatomy-weighted selected body part; present on success. |

#### `CcbBodyPartsResult` {#ccbbodypartsresult}

<!-- ccb-lua-class:CcbBodyPartsResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14581</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14581) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb body parts result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value</code> | <code>GameId[]&#124;nil</code> | Complete body-part IDs in native anatomy order; present on success. |

#### `CcbCharacterActivityStateSnapshot` {#ccbcharacteractivitystatesnapshot}

<!-- ccb-lua-class:CcbCharacterActivityStateSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20354</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20354)

Data structure for ccb character activity state snapshot.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>active</code> | <code>boolean</code> | Whether the current native player_activity is non-null. |
| <code>id?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;activity&gt; for the current activity, when present. |
| <code>level_index</code> | <code>integer</code> | Native Character activity level index. |

#### `CcbCharacterAdjustmentResult` {#ccbcharacteradjustmentresult}

<!-- ccb-lua-class:CcbCharacterAdjustmentResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14648</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14648) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb character adjustment result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbCharacterAdjustmentValue</code>](#ccbcharacteradjustmentvalue) | Present on success. |

#### `CcbCharacterAdjustmentValue` {#ccbcharacteradjustmentvalue}

<!-- ccb-lua-class:CcbCharacterAdjustmentValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14644</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14644)

Data structure for ccb character adjustment value.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>before</code> | [<code>CcbCharacterMutableState</code>](#ccbcharactermutablestate) | State before changes. |
| <code>after</code> | [<code>CcbCharacterMutableState</code>](#ccbcharactermutablestate) | State after changes. |

#### `CcbCharacterAdjustments` {#ccbcharacteradjustments}

<!-- ccb-lua-class:CcbCharacterAdjustments -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14631</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14631)

Only the listed fields are accepted; each supplied integer must be within [-1000000, 1000000] (except `cash`, which accepts [-1000000000, 1000000000]).

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>moves?</code> | <code>integer</code> | Move delta. |
| <code>pain?</code> | <code>integer</code> | Pain delta. |
| <code>stamina?</code> | <code>integer</code> | Stamina delta. |
| <code>hunger?</code> | <code>integer</code> | Hunger delta. |
| <code>thirst?</code> | <code>integer</code> | Thirst delta. |
| <code>sleepiness?</code> | <code>integer</code> | Sleepiness delta. |
| <code>focus?</code> | <code>integer</code> | Focus delta. |
| <code>radiation?</code> | <code>integer</code> | Radiation delta. |
| <code>painkiller?</code> | <code>integer</code> | Painkiller delta. |
| <code>stored_kcal?</code> | <code>integer</code> | Stored-calorie delta. |
| <code>cash?</code> | <code>integer</code> | Cash delta in cents (bounded to ±1000000000). |

#### `CcbCharacterAttackOptions` {#ccbcharacterattackoptions}

<!-- ccb-lua-class:CcbCharacterAttackOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14921</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14921)

Data structure for ccb character attack options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>allow_special?</code> | <code>boolean</code> | Allow special attack triggers. |
| <code>allow_unarmed?</code> | <code>boolean</code> | Allow unarmed attack fallback. |
| <code>forced_movecost?</code> | <code>integer</code> | Override native move cost for the attack. |

#### `CcbCharacterAttributeMutation` {#ccbcharacterattributemutation}

<!-- ccb-lua-class:CcbCharacterAttributeMutation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14961</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14961)

Data structure for ccb character attribute mutation.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strength_base?</code> | <code>integer</code> | Base strength value or delta. |
| <code>dexterity_base?</code> | <code>integer</code> | Base dexterity value or delta. |
| <code>intelligence_base?</code> | <code>integer</code> | Base intelligence value or delta. |
| <code>perception_base?</code> | <code>integer</code> | Base perception value or delta. |
| <code>strength_bonus?</code> | <code>integer</code> | Bonus strength value or delta. |
| <code>dexterity_bonus?</code> | <code>integer</code> | Bonus dexterity value or delta. |
| <code>intelligence_bonus?</code> | <code>integer</code> | Bonus intelligence value or delta. |
| <code>perception_bonus?</code> | <code>integer</code> | Bonus perception value or delta. |

#### `CcbCharacterAttributesSnapshot` {#ccbcharacterattributessnapshot}

<!-- ccb-lua-class:CcbCharacterAttributesSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20454</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20454)

Data structure for ccb character attributes snapshot.

**Fields (12):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strength</code> | <code>integer</code> | Current native strength. |
| <code>dexterity</code> | <code>integer</code> | Current native dexterity. |
| <code>perception</code> | <code>integer</code> | Current native perception. |
| <code>intelligence</code> | <code>integer</code> | Current native intelligence; matches Character::get_int()/talker int_cur(). |
| <code>strength_base</code> | <code>integer</code> | Native base strength. |
| <code>dexterity_base</code> | <code>integer</code> | Native base dexterity. |
| <code>perception_base</code> | <code>integer</code> | Native base perception. |
| <code>intelligence_base</code> | <code>integer</code> | Native base intelligence. |
| <code>strength_bonus</code> | <code>integer</code> | Native strength bonus. |
| <code>dexterity_bonus</code> | <code>integer</code> | Native dexterity bonus. |
| <code>perception_bonus</code> | <code>integer</code> | Native perception bonus. |
| <code>intelligence_bonus</code> | <code>integer</code> | Native intelligence bonus. |

#### `CcbCharacterBodyPartChoiceOptions` {#ccbcharacterbodypartchoiceoptions}

<!-- ccb-lua-class:CcbCharacterBodyPartChoiceOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14951</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14951)

Data structure for ccb character body part choice options.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>title?</code> | <code>string</code> | Prompt title. |
| <code>source?</code> | <code>string</code> | Selection source mode. |
| <code>body_part?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | Explicit pre-selected GameId&lt;body_part&gt;. |
| <code>wounded?</code> | <code>boolean</code> | Restrict to wounded body parts. |
| <code>types?</code> | <code>string[]</code> | Allowed body-part type names. |
| <code>exclude_types?</code> | <code>string[]</code> | Excluded body-part type names. |
| <code>flags?</code> | <code>string[]</code> | Required body-part flags. |
| <code>exclude_flags?</code> | <code>string[]</code> | Excluded body-part flags. |

#### `CcbCharacterBodyPartPickOptions` {#ccbcharacterbodypartpickoptions}

<!-- ccb-lua-class:CcbCharacterBodyPartPickOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14754</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14754)

Data structure for ccb character body part pick options.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>wounded?</code> | <code>boolean</code> | If set, only select parts whose wound state matches this value. |
| <code>types?</code> | <code>string[]</code> | Keep parts matching at least one native body-part type. |
| <code>exclude_types?</code> | <code>string[]</code> | Exclude parts matching any native body-part type. |
| <code>flags?</code> | <code>string[]</code> | Require every listed JSON character flag. |
| <code>exclude_flags?</code> | <code>string[]</code> | Exclude parts with any listed JSON character flag. |
| <code>title?</code> | <code>string</code> | Accepted but ignored by the non-interactive picker. |
| <code>allow_cancel?</code> | <code>boolean</code> | Accepted but ignored by the non-interactive picker. |

#### `CcbCharacterCarryingSnapshot` {#ccbcharactercarryingsnapshot}

<!-- ccb-lua-class:CcbCharacterCarryingSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20400</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20400)

Data structure for ccb character carrying snapshot.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>weight_grams</code> | <code>integer</code> | Integer value for weight grams. |
| <code>weight_capacity_grams</code> | <code>integer</code> | Integer value for weight capacity grams. |
| <code>free_weight_capacity_grams</code> | <code>integer</code> | Integer value for free weight capacity grams. |
| <code>volume_ml</code> | <code>integer</code> | Integer value for volume ml. |

#### `CcbCharacterCastSpellOptions` {#ccbcharactercastspelloptions}

<!-- ccb-lua-class:CcbCharacterCastSpellOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15087</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15087)

Data structure for ccb character cast spell options.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>hit_self?</code> | <code>boolean</code> | Build the native fake spell with the self-hit policy. |
| <code>min_level?</code> | <code>integer</code> | Native minimum spell level. Defaults to zero. |
| <code>max_level?</code> | <code>integer</code> | Native level cap. Use -1 for no cap. |
| <code>message?</code> | <code>string</code> | Message shown for the player caster after casting. |
| <code>npc_message?</code> | <code>string</code> | Message shown for an NPC caster after casting. |
| <code>target?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Explicit native target for a noninteractive cast. |
| <code>targeted?</code> | <code>boolean</code> | Run native targeting. Cannot be combined with an explicit target. |

#### `CcbCharacterCombatSnapshot` {#ccbcharactercombatsnapshot}

<!-- ccb-lua-class:CcbCharacterCombatSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20362</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20362)

Data structure for ccb character combat snapshot.

**Fields (13):**

| Field | Type | Description |
| --- | --- | --- |
| <code>dodge</code> | <code>number</code> | Effective native dodge, including current bonuses and penalties. |
| <code>dodge_base</code> | <code>number</code> | Base native dodge. |
| <code>hit</code> | <code>number</code> | Effective native hit modifier. |
| <code>hit_base</code> | <code>number</code> | Base native hit modifier. |
| <code>melee</code> | <code>number</code> | Effective melee skill/modifier. |
| <code>blocks_left</code> | <code>integer</code> | Remaining blocks this turn. |
| <code>dodges_left</code> | <code>integer</code> | Remaining dodges this turn. |
| <code>working_arms</code> | <code>integer</code> | Working arm count. |
| <code>working_legs</code> | <code>integer</code> | Working leg count. |
| <code>attack_speed</code> | <code>integer</code> | Move cost for attacking with current weapon. |
| <code>artifact_resonance</code> | <code>number</code> | Raw native cached artifact-resonance modifier; truncate toward zero for the Character's integer resonance. |
| <code>ugliness</code> | <code>integer</code> | Effective ugliness score. |
| <code>vision_range</code> | <code>integer</code> | Unimpaired sight range. |

#### `CcbCharacterCountNearbyOptions` {#ccbcharactercountnearbyoptions}

<!-- ccb-lua-class:CcbCharacterCountNearbyOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14946</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14946)

Data structure for ccb character count nearby options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | Native search radius in map squares. |
| <code>attitude?</code> | <code>&#x27;any&#x27;&#124;&#x27;hostile&#x27;&#124;&#x27;friendly&#x27;&#124;&#x27;allies&#x27;&#124;&#x27;enemies&#x27;</code> | Relative attitude filter. |
| <code>allow_hallucinations?</code> | <code>boolean</code> | Include hallucination characters. |

#### `CcbCharacterDamageOptions` {#ccbcharacterdamageoptions}

<!-- ccb-lua-class:CcbCharacterDamageOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14656</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14656)

Data structure for ccb character damage options.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>body_part?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;body_part&gt;; omitted selects through native hit rules. |
| <code>armor_penetration?</code> | <code>number</code> | -1000000..1000000; defaults to 0. |
| <code>armor_penetration_multiplier?</code> | <code>number</code> | -1000..1000; defaults to 1. |
| <code>damage_multiplier?</code> | <code>number</code> | -1000..1000; defaults to 1. |
| <code>min_hit?</code> | <code>integer</code> | -1..1000000; defaults to -1. |
| <code>max_hit?</code> | <code>integer</code> | -1..1000000; defaults to -1, otherwise at least min_hit. |
| <code>hit_roll?</code> | <code>integer</code> | -1000000..1000000; defaults to 0. |
| <code>can_attack_high?</code> | <code>boolean</code> | Defaults to true. |

#### `CcbCharacterDemographicsUpdate` {#ccbcharacterdemographicsupdate}

<!-- ccb-lua-class:CcbCharacterDemographicsUpdate -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14806</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14806)

Data structure for ccb character demographics update.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>age?</code> | <code>integer</code> | Effective age in years, 0 through 10000. |
| <code>height_cm?</code> | <code>integer</code> | Base height in centimeters, 1 through 10000. |
| <code>male?</code> | <code>boolean</code> | Native Character gender flag. |

#### `CcbCharacterDieOptions` {#ccbcharacterdieoptions}

<!-- ccb-lua-class:CcbCharacterDieOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15102</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15102)

Data structure for ccb character die options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>remove_corpse?</code> | <code>boolean</code> | Native NPC corpse policy; not applied to the Avatar. |
| <code>suppress_message?</code> | <code>boolean</code> | Native NPC quiet-death policy; not applied to the Avatar. |
| <code>final_effect?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | Registered GameId&lt;effect&gt; applied for one permanent turn after the native death attempt, even if death prevention saves the Character. The retained native Character is used; other APIs still reject dead handles. |

#### `CcbCharacterEnvironmentSnapshot` {#ccbcharacterenvironmentsnapshot}

<!-- ccb-lua-class:CcbCharacterEnvironmentSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20468</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20468)

Data structure for ccb character environment snapshot.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>outside</code> | <code>boolean</code> | Native is_creature_outside result, including its surface-z check. |
| <code>safe_space</code> | <code>boolean</code> | Native overmap safe-state combined with NPC danger-cache safety. |
| <code>climate_control_heat</code> | <code>integer</code> | Effective heating climate control strength. |
| <code>climate_control_chill</code> | <code>integer</code> | Effective cooling climate control strength. |

#### `CcbCharacterExplosionOptions` {#ccbcharacterexplosionoptions}

<!-- ccb-lua-class:CcbCharacterExplosionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14933</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14933)

Data structure for ccb character explosion options.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>power?</code> | <code>number</code> | Explosion power. |
| <code>distance_factor?</code> | <code>number</code> | Distance falloff factor. |
| <code>max_noise?</code> | <code>integer</code> | Maximum noise generated by the explosion. |
| <code>fire?</code> | <code>boolean</code> | Whether the explosion creates fire. |
| <code>flashbang?</code> | <code>boolean</code> | Trigger flashbang effect instead of standard blast. |
| <code>flashbang_radius?</code> | <code>integer</code> | Flashbang radius. |
| <code>flashbang_avatar_is_immune?</code> | <code>boolean</code> | Whether the avatar is immune to the flashbang. |
| <code>emp_blast?</code> | <code>boolean</code> | Trigger EMP blast. |
| <code>scrambler_blast?</code> | <code>boolean</code> | Trigger scrambler blast. |
| <code>shrapnel?</code> | <code>table&lt;string, any&gt;</code> | Optional shrapnel parameters. |
| <code>target?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Explicit absolute map-square explosion origin. |

#### `CcbCharacterGenderResult` {#ccbcharactergenderresult}

<!-- ccb-lua-class:CcbCharacterGenderResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14858</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14858) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb character gender result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCharacterGender</code> | Configuration field for value. |

#### `CcbCharacterKnockbackOptions` {#ccbcharacterknockbackoptions}

<!-- ccb-lua-class:CcbCharacterKnockbackOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14926</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14926)

Data structure for ccb character knockback options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>force?</code> | <code>integer</code> | Knockback distance/force. |
| <code>stun?</code> | <code>integer</code> | Stun duration applied to knocked-back target. |
| <code>dam_mult?</code> | <code>integer</code> | Damage multiplier applied on collision. |
| <code>target?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Explicit absolute map-square target tile; defaults to creature position. |
| <code>direction?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Explicit absolute map-square source direction tile; defaults to creature position (random direction if equal to target). |

#### `CcbCharacterMovementSnapshot` {#ccbcharactermovementsnapshot}

<!-- ccb-lua-class:CcbCharacterMovementSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20336</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20336)

Data structure for ccb character movement snapshot.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Active movement mode id. |
| <code>name</code> | <code>string</code> | Localized active movement mode name. |
| <code>speed</code> | <code>integer</code> | Current effective speed. |
| <code>speed_base</code> | <code>integer</code> | Base speed. |
| <code>speed_bonus</code> | <code>integer</code> | Speed bonus. |
| <code>mounted</code> | <code>boolean</code> | Boolean flag for mounted. |
| <code>driving</code> | <code>boolean</code> | Native absolute-position vehicle query converted to the Character's map square; true only when that vehicle is moving and the Character controls it. |
| <code>in_vehicle</code> | <code>boolean</code> | Boolean flag for in vehicle. |
| <code>controlling_vehicle</code> | <code>boolean</code> | Native bubble-position vehicle query; true when the Character controls the vehicle at its map square, whether or not it is moving. |

#### `CcbCharacterMutableState` {#ccbcharactermutablestate}

<!-- ccb-lua-class:CcbCharacterMutableState -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14616</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14616)

Data structure for ccb character mutable state.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>moves</code> | <code>integer</code> | Current moves. |
| <code>pain</code> | <code>integer</code> | Current pain. |
| <code>stamina</code> | <code>integer</code> | Current stamina. |
| <code>hunger</code> | <code>integer</code> | Current hunger. |
| <code>thirst</code> | <code>integer</code> | Current thirst. |
| <code>sleepiness</code> | <code>integer</code> | Current sleepiness. |
| <code>focus</code> | <code>integer</code> | Current focus. |
| <code>radiation</code> | <code>integer</code> | Current radiation. |
| <code>painkiller</code> | <code>integer</code> | Current painkiller level. |
| <code>stored_kcal</code> | <code>integer</code> | Current stored calories. |
| <code>cash</code> | <code>integer</code> | Current cash in cents. |

#### `CcbCharacterNearbyOptions` {#ccbcharacternearbyoptions}

<!-- ccb-lua-class:CcbCharacterNearbyOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:425</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L425)

Data structure for ccb character nearby options.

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

#### `CcbCharacterNearbyPage` {#ccbcharacternearbypage}

<!-- ccb-lua-class:CcbCharacterNearbyPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14905</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14905)

Data structure for ccb character nearby page.

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>table[]</code> | Dense bounded array of nearby character entries (`handle`, `snapshot`, etc.). |
| <code>total</code> | <code>integer</code> | Total matching characters before pagination. |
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

#### `CcbCharacterNeedsSnapshot` {#ccbcharacterneedssnapshot}

<!-- ccb-lua-class:CcbCharacterNeedsSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20377</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20377)

Data structure for ccb character needs snapshot.

**Fields (21):**

| Field | Type | Description |
| --- | --- | --- |
| <code>stamina</code> | <code>integer</code> | Integer value for stamina. |
| <code>stamina_max</code> | <code>integer</code> | Integer value for stamina max. |
| <code>hunger</code> | <code>integer</code> | Integer value for hunger. |
| <code>thirst</code> | <code>integer</code> | Integer value for thirst. |
| <code>sleepiness</code> | <code>integer</code> | Integer value for sleepiness. |
| <code>sleep_deprivation</code> | <code>integer</code> | Integer value for sleep deprivation. |
| <code>instant_thirst</code> | <code>integer</code> | Integer value for instant thirst. |
| <code>oxygen</code> | <code>integer</code> | Integer value for oxygen. |
| <code>oxygen_max</code> | <code>integer</code> | Integer value for oxygen max. |
| <code>stimulant</code> | <code>integer</code> | Integer value for stimulant. |
| <code>stored_kcal</code> | <code>integer</code> | Integer value for stored kcal. |
| <code>healthy_kcal</code> | <code>integer</code> | Integer value for healthy kcal. |
| <code>kcal_percent</code> | <code>number</code> | Numeric value for kcal percent. |
| <code>focus</code> | <code>integer</code> | Integer value for focus. |
| <code>effective_focus</code> | <code>integer</code> | Integer value for effective focus. |
| <code>morale</code> | <code>integer</code> | Integer value for morale. |
| <code>radiation</code> | <code>integer</code> | Integer value for radiation. |
| <code>painkiller</code> | <code>integer</code> | Integer value for painkiller. |
| <code>lifestyle</code> | <code>integer</code> | Integer value for lifestyle. |
| <code>daily_health</code> | <code>integer</code> | Integer value for daily health. |
| <code>health_tally</code> | <code>integer</code> | Integer value for health tally. |

#### `CcbCharacterNpcStateSnapshot` {#ccbcharacternpcstatesnapshot}

<!-- ccb-lua-class:CcbCharacterNpcStateSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20347</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20347)

Data structure for ccb character npc state snapshot.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>present</code> | <code>boolean</code> | Whether the Character is an NPC. |
| <code>enemy?</code> | <code>boolean</code> | Present for NPCs. |
| <code>following?</code> | <code>boolean</code> | Present for NPCs; native FOLLOW or WAIT attitude. |
| <code>player_ally?</code> | <code>boolean</code> | Present for NPCs. |
| <code>marked_for_death?</code> | <code>boolean</code> | Present for NPCs. |

#### `CcbCharacterSensesSnapshot` {#ccbcharactersensessnapshot}

<!-- ccb-lua-class:CcbCharacterSensesSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20324</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20324)

Data structure for ccb character senses snapshot.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>blind</code> | <code>boolean</code> | Boolean flag for blind. |
| <code>deaf</code> | <code>boolean</code> | Boolean flag for deaf. |
| <code>invisible</code> | <code>boolean</code> | Boolean flag for invisible. |
| <code>quiet</code> | <code>boolean</code> | Boolean flag for quiet. |
| <code>stealthy</code> | <code>boolean</code> | Boolean flag for stealthy. |
| <code>can_see</code> | <code>boolean</code> | Native Character visibility state: not blind and either awake or flagged SEESLEEP. |
| <code>has_watch</code> | <code>boolean</code> | Boolean flag for has watch. |
| <code>has_alarm_clock</code> | <code>boolean</code> | Boolean flag for has alarm clock. |
| <code>fine_detail_vision_modifier</code> | <code>number</code> | Numeric value for fine detail vision modifier. |
| <code>fine_detail_vision_legacy</code> | <code>integer</code> | Native fine-detail vision modifier rounded up for activity visibility checks. |

#### `CcbCharacterSetGenderResult` {#ccbcharactersetgenderresult}

<!-- ccb-lua-class:CcbCharacterSetGenderResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14865</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14865) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb character set gender result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbCharacterSetGenderValue</code>](#ccbcharactersetgendervalue) | Configuration field for value. |

#### `CcbCharacterSetGenderValue` {#ccbcharactersetgendervalue}

<!-- ccb-lua-class:CcbCharacterSetGenderValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14861</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14861)

Data structure for ccb character set gender value.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>gender</code> | <code>CcbCharacterGender</code> | Gender after synchronous observers finish. |
| <code>changed</code> | <code>boolean</code> | Whether the requested write changed the previous value. |

#### `CcbCharacterSnapshot` {#ccbcharactersnapshot}

<!-- ccb-lua-class:CcbCharacterSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20406</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20406)

Data structure for ccb character snapshot.

**Fields (46):**

| Field | Type | Description |
| --- | --- | --- |
| <code>creature?</code> | [<code>CcbCreatureSnapshot</code>](services-combat.md#ccbcreaturesnapshot) | Present in `services.characters.snapshot`. |
| <code>id?</code> | <code>integer</code> | Native character_id; present in `services.characters.snapshot`. |
| <code>avatar?</code> | <code>boolean</code> | Present in `services.characters.snapshot`. |
| <code>npc?</code> | <code>boolean</code> | Present in `services.characters.snapshot`. |
| <code>male?</code> | <code>boolean</code> | Present in `services.characters.snapshot`. |
| <code>cash?</code> | <code>integer</code> | Present in `services.characters.snapshot`. |
| <code>faction_id?</code> | <code>string</code> | Present in `services.characters.snapshot`. |
| <code>demographics?</code> | <code>table&lt;string, any&gt;</code> | Present in `services.characters.snapshot`. |
| <code>progression?</code> | <code>{ kill_xp: integer }</code> | Present in `services.characters.snapshot`. |
| <code>needs?</code> | [<code>CcbCharacterNeedsSnapshot</code>](#ccbcharacterneedssnapshot) | Present in `services.characters.snapshot`. |
| <code>carrying?</code> | [<code>CcbCharacterCarryingSnapshot</code>](#ccbcharactercarryingsnapshot) | Present in `services.characters.snapshot`. |
| <code>temperature?</code> | <code>table&lt;string, any&gt;</code> | Present in `services.characters.snapshot`. |
| <code>body_parts?</code> | <code>table[]</code> | Present in `services.characters.snapshot`. |
| <code>combat</code> | [<code>CcbCharacterCombatSnapshot</code>](#ccbcharactercombatsnapshot) | Configuration field for combat. |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>x</code> | <code>integer</code> | Integer value for x. |
| <code>y</code> | <code>integer</code> | Integer value for y. |
| <code>z</code> | <code>integer</code> | Integer value for z. |
| <code>moves</code> | <code>integer</code> | Integer value for moves. |
| <code>stamina</code> | <code>integer</code> | Integer value for stamina. |
| <code>stamina_max</code> | <code>integer</code> | Integer value for stamina max. |
| <code>pain</code> | <code>integer</code> | Integer value for pain. |
| <code>focus</code> | <code>integer</code> | Integer value for focus. |
| <code>speed</code> | <code>integer</code> | Integer value for speed. |
| <code>hunger</code> | <code>integer</code> | Integer value for hunger. |
| <code>thirst</code> | <code>integer</code> | Integer value for thirst. |
| <code>sleepiness</code> | <code>integer</code> | Integer value for sleepiness. |
| <code>morale?</code> | <code>integer</code> | Present in quick world character snapshot. |
| <code>stored_kcal?</code> | <code>integer</code> | Present in quick world character snapshot. |
| <code>healthy_kcal?</code> | <code>integer</code> | Present in quick world character snapshot. |
| <code>kcal_percent?</code> | <code>number</code> | Present in quick world character snapshot. |
| <code>radiation?</code> | <code>integer</code> | Present in quick world character snapshot. |
| <code>bionic_power_kj?</code> | <code>number</code> | Present in quick world character snapshot. |
| <code>bionic_power_max_kj?</code> | <code>number</code> | Present in quick world character snapshot. |
| <code>movement_mode_id?</code> | <code>string</code> | Present in quick world character snapshot. |
| <code>movement_mode_name?</code> | <code>string</code> | Present in quick world character snapshot. |
| <code>desired_movement_mode_id?</code> | <code>string</code> | Present in quick world character snapshot. |
| <code>desired_movement_mode_name?</code> | <code>string</code> | Present in quick world character snapshot. |
| <code>movement_mode_pending?</code> | <code>boolean</code> | Present in quick world character snapshot. |
| <code>stats</code> | [<code>CcbCharacterAttributesSnapshot</code>](#ccbcharacterattributessnapshot) | Configuration field for stats. |
| <code>senses</code> | [<code>CcbCharacterSensesSnapshot</code>](#ccbcharactersensessnapshot) | Configuration field for senses. |
| <code>environment</code> | [<code>CcbCharacterEnvironmentSnapshot</code>](#ccbcharacterenvironmentsnapshot) | Configuration field for environment. |
| <code>movement</code> | [<code>CcbCharacterMovementSnapshot</code>](#ccbcharactermovementsnapshot) | Configuration field for movement. |
| <code>npc_state</code> | [<code>CcbCharacterNpcStateSnapshot</code>](#ccbcharacternpcstatesnapshot) | Configuration field for npc state. |
| <code>activity</code> | [<code>CcbCharacterActivityStateSnapshot</code>](#ccbcharacteractivitystatesnapshot) | Configuration field for activity. |
| <code>travel</code> | [<code>CcbCharacterTravelSnapshot</code>](#ccbcharactertravelsnapshot) | Configuration field for travel. |

#### `CcbCharacterTeleportOptions` {#ccbcharacterteleportoptions}

<!-- ccb-lua-class:CcbCharacterTeleportOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15375</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15375) · **Inherits:** [<code>CcbAvatarTeleportOptions</code>](services-world.md#ccbavatarteleportoptions)

Data structure for ccb character teleport options.

#### `CcbCharacterTeleportResult` {#ccbcharacterteleportresult}

<!-- ccb-lua-class:CcbCharacterTeleportResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15385</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15385) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb character teleport result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbCharacterTeleportValue</code>](#ccbcharacterteleportvalue) | Present when the exact Character resolved and the request was well-formed. |
| <code>error?</code> | [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror) | Present for unsupported, stale or invalid handles; malformed options or coordinates raise errors. |

#### `CcbCharacterTeleportValue` {#ccbcharacterteleportvalue}

<!-- ccb-lua-class:CcbCharacterTeleportValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15377</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15377)

Data structure for ccb character teleport value.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | Native teleport_to_point return value; a rejected attempt may still unboard the Character. |
| <code>changed</code> | <code>boolean</code> | True when native accepted the operation or position/boarded state changed. |
| <code>scope</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;</code> | Configuration field for scope. |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact Character handle after the attempt. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Current absolute map-square position. |
| <code>overmap_terrain</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Current absolute overmap-terrain position. |

#### `CcbCharacterTrainingOffers` {#ccbcharactertrainingoffers}

<!-- ccb-lua-class:CcbCharacterTrainingOffers -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14602</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14602)

Data structure for ccb character training offers.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>skills</code> | <code>GameId[]</code> | Up to 256 offered skill IDs in native order. |
| <code>proficiencies</code> | <code>GameId[]</code> | Up to 256 offered proficiency IDs in native order. |
| <code>styles</code> | <code>GameId[]</code> | Up to 256 offered martial-art style IDs in native order. |
| <code>spells</code> | <code>GameId[]</code> | Up to 256 offered spell IDs in native order. |
| <code>skill_count</code> | <code>integer</code> | Complete number of offered skills. |
| <code>proficiency_count</code> | <code>integer</code> | Complete number of offered proficiencies. |
| <code>style_count</code> | <code>integer</code> | Complete number of offered styles. |
| <code>spell_count</code> | <code>integer</code> | Complete number of offered spells; remains exact when the returned list is truncated. |
| <code>truncated</code> | <code>boolean</code> | True if any returned list exceeded its 256-entry cap. |

#### `CcbCharacterTrainingOffersResult` {#ccbcharactertrainingoffersresult}

<!-- ccb-lua-class:CcbCharacterTrainingOffersResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14613</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14613) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb character training offers result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbCharacterTrainingOffers</code>](#ccbcharactertrainingoffers) | Present on success. |

#### `CcbCharacterTravelSnapshot` {#ccbcharactertravelsnapshot}

<!-- ccb-lua-class:CcbCharacterTravelSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20359</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20359)

Data structure for ccb character travel snapshot.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>has_path</code> | <code>boolean</code> | Whether the native overmap travel path is non-empty. |

#### `CcbHealingResult` {#ccbhealingresult}

<!-- ccb-lua-class:CcbHealingResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14691) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb healing result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbHealingValue</code>](#ccbhealingvalue) | Configuration field for value. |

#### `CcbHealingValue` {#ccbhealingvalue}

<!-- ccb-lua-class:CcbHealingValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14683</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14683)

Data structure for ccb healing value.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>body_part</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;body_part&gt; |
| <code>requested</code> | <code>integer</code> | Integer value for requested. |
| <code>before</code> | <code>integer</code> | Integer value for before. |
| <code>after</code> | <code>integer</code> | Integer value for after. |
| <code>maximum</code> | <code>integer</code> | Integer value for maximum. |
| <code>healed</code> | <code>integer</code> | Integer value for healed. |

#### `CcbHealthDeltas` {#ccbhealthdeltas}

<!-- ccb-lua-class:CcbHealthDeltas -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17166</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17166)

Data structure for ccb health deltas.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>lifestyle?</code> | <code>integer</code> | Native lifestyle delta within -200..200. |
| <code>daily_health?</code> | <code>integer</code> | Daily health delta within -200..200; requires daily_health_cap. |
| <code>daily_health_cap?</code> | <code>integer</code> | Native daily health cap within -200..200; requires daily_health. |
| <code>health_tally?</code> | <code>integer</code> | Native health tally delta within -1000000..1000000. |

#### `CcbMoraleAddOptions` {#ccbmoraleaddoptions}

<!-- ccb-lua-class:CcbMoraleAddOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18929</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18929)

Data structure for ccb morale add options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>duration?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Nonnegative; defaults to one hour. |
| <code>decay_start?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Nonnegative; defaults to thirty minutes. |
| <code>capped?</code> | <code>boolean</code> | Defaults to false; uses native stacking rules. |

#### `CcbMovementModesSnapshot` {#ccbmovementmodessnapshot}

<!-- ccb-lua-class:CcbMovementModesSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20474</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20474)

Data structure for ccb movement modes snapshot.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>table</code> | Mapping table for items. |
| <code>count</code> | <code>integer</code> | Integer value for count. |
| <code>current_id</code> | <code>string</code> | String or ID for current id. |
| <code>desired_id</code> | <code>string</code> | String or ID for desired id. |

#### `CcbMutationAttackOptions` {#ccbmutationattackoptions}

<!-- ccb-lua-class:CcbMutationAttackOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7459</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7459)

Data structure for ccb mutation attack options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>player_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for player message. |
| <code>attack_text_u?</code> | <code>string&#124;LocalizedText</code> | Translatable text for attack text u. |
| <code>npc_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for npc message. |
| <code>attack_text_npc?</code> | <code>string&#124;LocalizedText</code> | Translatable text for attack text npc. |
| <code>[string]</code> | <code>any</code> | Additional extension key/value entries. |

#### `CcbMutationComfortOptions` {#ccbmutationcomfortoptions}

<!-- ccb-lua-class:CcbMutationComfortOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7474</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7474)

Data structure for ccb mutation comfort options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>try_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for try message. |
| <code>hint_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for hint message. |
| <code>sleep_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for sleep message. |
| <code>[string]</code> | <code>any</code> | Additional extension key/value entries. |

#### `CcbMutationDefinitionQuery` {#ccbmutationdefinitionquery}

<!-- ccb-lua-class:CcbMutationDefinitionQuery -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19521</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19521)

Data structure for ccb mutation definition query.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Integer value for offset. |
| <code>limit?</code> | <code>integer</code> | Integer value for limit. |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | Default id; native preserves the loaded mutation registry order. |

#### `CcbMutationReflexCondition` {#ccbmutationreflexcondition}

<!-- ccb-lua-class:CcbMutationReflexCondition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7466</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7466)

Data structure for ccb mutation reflex condition.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handler?</code> | <code>string</code> | Named boolean reflex handler evaluated for this condition. |
| <code>message_on?</code> | <code>string&#124;LocalizedText</code> | Translatable text for message on. |
| <code>msg_on?</code> | <code>string&#124;LocalizedText</code> | Translatable text for msg on. |
| <code>message_off?</code> | <code>string&#124;LocalizedText</code> | Translatable text for message off. |
| <code>msg_off?</code> | <code>string&#124;LocalizedText</code> | Translatable text for msg off. |
| <code>[string]</code> | <code>any</code> | Additional extension key/value entries. |

#### `CcbMutationReflexOptions` {#ccbmutationreflexoptions}

<!-- ccb-lua-class:CcbMutationReflexOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7480</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7480)

Data structure for ccb mutation reflex options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>conditions</code> | <code>CcbMutationReflexCondition[]</code> | Array list for conditions. |

#### `CcbMutationStateQueryOptions` {#ccbmutationstatequeryoptions}

<!-- ccb-lua-class:CcbMutationStateQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19493)

Data structure for ccb mutation state query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

#### `CcbMutationTransformOptions` {#ccbmutationtransformoptions}

<!-- ccb-lua-class:CcbMutationTransformOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7453</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7453)

Data structure for ccb mutation transform options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>target</code> | <code>string</code> | String or ID for target. |
| <code>message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for message. |
| <code>msg_transform?</code> | <code>string&#124;LocalizedText</code> | Translatable text for msg transform. |
| <code>[string]</code> | <code>any</code> | Additional extension key/value entries. |

#### `CcbMutationTypeRemoval` {#ccbmutationtyperemoval}

<!-- ccb-lua-class:CcbMutationTypeRemoval -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18916</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18916)

Data structure for ccb mutation type removal.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>type</code> | <code>string</code> | Requested mutation type (a mutation's `types` membership, not its category). |
| <code>removed</code> | <code>GameId[]</code> | Detached GameId&lt;mutation&gt; array; ordering is unspecified. |
| <code>removed_count</code> | <code>integer</code> | Number of removed mutations; zero when nothing matches. |

#### `CcbMutationVariantOptions` {#ccbmutationvariantoptions}

<!-- ccb-lua-class:CcbMutationVariantOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7447</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7447)

Data structure for ccb mutation variant options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Translatable text for name. |
| <code>description</code> | <code>string&#124;LocalizedText</code> | Translatable text for description. |
| <code>[string]</code> | <code>any</code> | Additional extension key/value entries. |

#### `CcbNeedsHealthAdjustments` {#ccbneedshealthadjustments}

<!-- ccb-lua-class:CcbNeedsHealthAdjustments -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17028</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17028)

Data structure for ccb needs health adjustments.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>lifestyle?</code> | <code>integer</code> | Target lifestyle value. |
| <code>daily_health?</code> | <code>integer</code> | Target daily health value. |
| <code>daily_health_cap?</code> | <code>integer</code> | Target daily health cap. |
| <code>health_tally?</code> | <code>integer</code> | Target health tally. |

#### `CcbNeedsMoraleOptions` {#ccbneedsmoraleoptions}

<!-- ccb-lua-class:CcbNeedsMoraleOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17018</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17018)

Data structure for ccb needs morale options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>maximum_bonus?</code> | <code>integer</code> | Maximum stacked bonus. |
| <code>duration?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Effect duration. |
| <code>decay_start?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Duration before decay starts. |
| <code>capped?</code> | <code>boolean</code> | Whether bonus stacking is capped. |

#### `CcbNeedsSetOptions` {#ccbneedssetoptions}

<!-- ccb-lua-class:CcbNeedsSetOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17124</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17124)

Data structure for ccb needs set options.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>hunger?</code> | <code>integer</code> | Native signed-int hunger request. |
| <code>thirst?</code> | <code>integer</code> | Native signed-int thirst request. |
| <code>sleepiness?</code> | <code>integer</code> | Native signed-int sleepiness request. |
| <code>sleep_deprivation?</code> | <code>integer</code> | Native signed-int sleep-deprivation request. |
| <code>stamina?</code> | <code>integer</code> | Native signed-int stamina request. |
| <code>focus?</code> | <code>integer</code> | Effective focus request within -1000000..1000000; preserves the current fractional focus pool. |
| <code>radiation?</code> | <code>integer</code> | Native signed-int radiation request. |
| <code>painkiller?</code> | <code>integer</code> | Native signed-int painkiller request. |
| <code>oxygen?</code> | <code>integer</code> | Native signed-int oxygen request; clamped to zero through the Character's current maximum. |
| <code>stimulant?</code> | <code>integer</code> | Native signed-int stimulant request. |

#### `CcbNeedsSleepAdjustments` {#ccbneedssleepadjustments}

<!-- ccb-lua-class:CcbNeedsSleepAdjustments -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17024</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17024)

Data structure for ccb needs sleep adjustments.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>daily?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Daily sleep delta. |
| <code>continuous?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Continuous sleep delta. |

#### `CcbPlatformActivityCancellation` {#ccbplatformactivitycancellation}

<!-- ccb-lua-class:CcbPlatformActivityCancellation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18779</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18779) · **Inherits:** [<code>CcbPlatformActivityMutation</code>](#ccbplatformactivitymutation)

Data structure for ccb platform activity cancellation.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>activity</code> | [<code>CcbPlatformCharacterActivitySnapshot</code>](#ccbplatformcharacteractivitysnapshot) | Resulting current activity and backlog. |

#### `CcbPlatformActivityMutation` {#ccbplatformactivitymutation}

<!-- ccb-lua-class:CcbPlatformActivityMutation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18775</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18775)

Data structure for ccb platform activity mutation.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | Boolean flag for changed. |
| <code>activity</code> | [<code>CcbPlatformActivitySnapshot</code>](#ccbplatformactivitysnapshot) | Resulting current activity. |

#### `CcbPlatformActivitySnapshot` {#ccbplatformactivitysnapshot}

<!-- ccb-lua-class:CcbPlatformActivitySnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18757</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18757)

Data structure for ccb platform activity snapshot.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>active</code> | <code>boolean</code> | Boolean flag for active. |
| <code>id?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;activity&gt;; nil when no activity is active. |
| <code>verb</code> | <code>string</code> | Player-facing progressive verb, or an empty string when inactive. |
| <code>moves_total</code> | <code>integer</code> | Native total move budget. |
| <code>moves_left</code> | <code>integer</code> | Native remaining move budget. |
| <code>interruptible</code> | <code>boolean</code> | Boolean flag for interruptible. |
| <code>interruptible_with_keyboard</code> | <code>boolean</code> | Boolean flag for interruptible with keyboard. |
| <code>auto_resume</code> | <code>boolean</code> | Boolean flag for auto resume. |
| <code>rooted</code> | <code>boolean</code> | Boolean flag for rooted. |
| <code>resumable</code> | <code>boolean</code> | Boolean flag for resumable. |
| <code>progress</code> | <code>number</code> | Clamped progress from zero through one when the move budget permits it. |

#### `CcbPlatformBeforInstallsCbmActors` {#ccbplatformbeforinstallscbmactors}

<!-- ccb-lua-class:CcbPlatformBeforInstallsCbmActors -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12627</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12627)

Data structure for ccb platform befor installs cbm actors.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Patient Character. |
| <code>installer</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Installer Character; may be the same as the patient. |

#### `CcbPlatformBeforInstallsCbmData` {#ccbplatformbeforinstallscbmdata}

<!-- ccb-lua-class:CcbPlatformBeforInstallsCbmData -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12621</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12621)

Data structure for ccb platform befor installs cbm data.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character</code> | <code>integer</code> | Patient character id. |
| <code>installer</code> | <code>integer</code> | Installer character id. |
| <code>bionic</code> | <code>string</code> | Bionic id being considered for installation. |
| <code>autodoc</code> | <code>boolean</code> | Whether this is an autodoc installation. |

#### `CcbPlatformBeforInstallsCbmEvent` {#ccbplatformbeforinstallscbmevent}

<!-- ccb-lua-class:CcbPlatformBeforInstallsCbmEvent -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12631</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12631) · **Inherits:** [<code>CcbPlatformNativeEvent</code>](runtime-and-events.md#ccbplatformnativeevent)

Data structure for ccb platform befor installs cbm event.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>type</code> | <code>&#x27;befor_installs_cbm&#x27;</code> | Lua-only synchronous installation permission request. |
| <code>data</code> | [<code>CcbPlatformBeforInstallsCbmData</code>](#ccbplatformbeforinstallscbmdata) | Configuration field for data. |
| <code>actors</code> | [<code>CcbPlatformBeforInstallsCbmActors</code>](#ccbplatformbeforinstallscbmactors) | Configuration field for actors. |

#### `CcbPlatformBionicSummary` {#ccbplatformbionicsummary}

<!-- ccb-lua-class:CcbPlatformBionicSummary -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19735</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19735)

Data structure for ccb platform bionic summary.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>installed_count</code> | <code>integer</code> | Number of installed bionic instances; power-storage capacity may exist without an instance. |
| <code>power</code> | [<code>UnitValue</code>](entrypoint-and-core.md#unitvalue) | Current bionic energy. |
| <code>maximum_power</code> | [<code>UnitValue</code>](entrypoint-and-core.md#unitvalue) | Maximum bionic energy. |
| <code>has_capacity</code> | <code>boolean</code> | Whether maximum bionic energy is greater than zero. |

#### `CcbPlatformCharacterActivitySnapshot` {#ccbplatformcharacteractivitysnapshot}

<!-- ccb-lua-class:CcbPlatformCharacterActivitySnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18770</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18770) · **Inherits:** [<code>CcbPlatformActivitySnapshot</code>](#ccbplatformactivitysnapshot)

Data structure for ccb platform character activity snapshot.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>backlog_size</code> | <code>integer</code> | Total number of suspended native activities. |
| <code>backlog</code> | <code>CcbPlatformActivitySnapshot[]</code> | Detached snapshots of the first 128 suspended activities, in native order. |
| <code>backlog_truncated</code> | <code>boolean</code> | True when backlog_size exceeds the returned backlog length. |

#### `CcbPlatformCharacterGenderChangedActors` {#ccbplatformcharactergenderchangedactors}

<!-- ccb-lua-class:CcbPlatformCharacterGenderChangedActors -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12641</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12641)

Data structure for ccb platform character gender changed actors.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Character whose gender changed. |

#### `CcbPlatformCharacterGenderChangedData` {#ccbplatformcharactergenderchangeddata}

<!-- ccb-lua-class:CcbPlatformCharacterGenderChangedData -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12636</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12636)

Data structure for ccb platform character gender changed data.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character</code> | <code>integer</code> | Character id. |
| <code>old_male</code> | <code>boolean</code> | Gender before the change. |
| <code>new_male</code> | <code>boolean</code> | Gender after the change. |

#### `CcbPlatformCharacterGenderChangedEvent` {#ccbplatformcharactergenderchangedevent}

<!-- ccb-lua-class:CcbPlatformCharacterGenderChangedEvent -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12644</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12644) · **Inherits:** [<code>CcbPlatformNativeEvent</code>](runtime-and-events.md#ccbplatformnativeevent)

Data structure for ccb platform character gender changed event.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>type</code> | <code>&#x27;character_gender_changed&#x27;</code> | Configuration field for type. |
| <code>data</code> | [<code>CcbPlatformCharacterGenderChangedData</code>](#ccbplatformcharactergenderchangeddata) | Configuration field for data. |
| <code>actors</code> | [<code>CcbPlatformCharacterGenderChangedActors</code>](#ccbplatformcharactergenderchangedactors) | Configuration field for actors. |

#### `CcbPlatformMoraleOptions` {#ccbplatformmoraleoptions}

<!-- ccb-lua-class:CcbPlatformMoraleOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20070</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20070)

Data structure for ccb platform morale options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>duration?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Non-negative; defaults to one hour. |
| <code>decay_start?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Non-negative; defaults to thirty minutes. |
| <code>capped?</code> | <code>boolean</code> | Defaults to false. |

#### `CcbPlatformWoundMutation` {#ccbplatformwoundmutation}

<!-- ccb-lua-class:CcbPlatformWoundMutation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18812)

Data structure for ccb platform wound mutation.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | Whether the exact body-part wound sequence changed. |
| <code>before</code> | <code>CcbPlatformWoundSnapshot[]</code> | Detached native-order snapshot before mutation. |
| <code>after</code> | <code>CcbPlatformWoundSnapshot[]</code> | Detached native-order snapshot after mutation. |

#### `CcbPlatformWoundSnapshot` {#ccbplatformwoundsnapshot}

<!-- ccb-lua-class:CcbPlatformWoundSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18804</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18804)

Data structure for ccb platform wound snapshot.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;wound&gt; |
| <code>base_pain</code> | <code>integer</code> | Pain rolled when this wound instance was created. |
| <code>current_pain</code> | <code>integer</code> | Current pain after native healing attenuation. |
| <code>healing_time</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Total native healing duration. |
| <code>healing_progress</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Accumulated native healing progress. |
| <code>healing_fraction</code> | <code>number</code> | Native healing fraction from zero through one. |

#### `CcbProficiencyGrantOptions` {#ccbproficiencygrantoptions}

<!-- ccb-lua-class:CcbProficiencyGrantOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19429</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19429)

Data structure for ccb proficiency grant options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>ignore_requirements?</code> | <code>boolean</code> | Grant without checking prerequisites. |

#### `CcbProficiencyQueryOptions` {#ccbproficiencyqueryoptions}

<!-- ccb-lua-class:CcbProficiencyQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19417</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19417)

Data structure for ccb proficiency query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

#### `CcbProficiencyStateOptions` {#ccbproficiencystateoptions}

<!-- ccb-lua-class:CcbProficiencyStateOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19422</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19422)

Data structure for ccb proficiency state options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>include_known?</code> | <code>boolean</code> | Include known proficiencies. |
| <code>include_learning?</code> | <code>boolean</code> | Include partially practiced proficiencies. |
| <code>include_unstarted?</code> | <code>boolean</code> | Include unstarted proficiencies. |

#### `CcbProgressionGrantMissingResult` {#ccbprogressiongrantmissingresult}

<!-- ccb-lua-class:CcbProgressionGrantMissingResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20106</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20106)

Data structure for ccb progression grant missing result.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>granted</code> | <code>boolean</code> | True when one missing candidate was selected and its native setter was invoked. |
| <code>id?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | Selected typed id; present only when granted is true. |
| <code>name?</code> | <code>string</code> | Native display name for the selected candidate; present only when granted is true. |

#### `CcbSkillPracticeOptions` {#ccbskillpracticeoptions}

<!-- ccb-lua-class:CcbSkillPracticeOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18960</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18960)

Data structure for ccb skill practice options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>cap?</code> | <code>integer</code> | Optional skill level cap for practice. |
| <code>practical?</code> | <code>boolean</code> | Whether to train practical level. |
| <code>allow_multilevel?</code> | <code>boolean</code> | Allow multiple level-ups in one call. |
| <code>exercise_percent?</code> | <code>integer</code> | Explicit exercise percentage. |
| <code>exercise_raw?</code> | <code>integer</code> | Explicit raw exercise points. |

#### `CcbSkillQueryOptions` {#ccbskillqueryoptions}

<!-- ccb-lua-class:CcbSkillQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18953</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18953)

Data structure for ccb skill query options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |
| <code>include_obsolete?</code> | <code>boolean</code> | Include obsolete skills. |
| <code>include_contextual?</code> | <code>boolean</code> | Include contextual skills. |

#### `CcbSkillSetOptions` {#ccbskillsetoptions}

<!-- ccb-lua-class:CcbSkillSetOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18947</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18947)

Data structure for ccb skill set options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>practical?</code> | <code>integer</code> | Requested practical level in 0..10. |
| <code>knowledge?</code> | <code>integer</code> | Requested theoretical level in 0..10, at least the practical level. |
| <code>exercise_percent?</code> | <code>integer</code> | Practical exercise percent in 0..99. Mutually exclusive with exercise_raw. |
| <code>exercise_raw?</code> | <code>integer</code> | Native signed-int practical exercise points. Applies native level rollover without training or focus modifiers. |

#### `CcbSkillState` {#ccbskillstate}

<!-- ccb-lua-class:CcbSkillState -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18940</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18940)

Data structure for ccb skill state.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>practical</code> | <code>integer</code> | Native practical skill level. |
| <code>practical_effective</code> | <code>integer</code> | Effective level including native modifiers. |
| <code>practical_exercise_percent</code> | <code>integer</code> | Practical exercise as a percentage. |
| <code>practical_exercise_raw</code> | <code>integer</code> | Native practical exercise points. |
| <code>knowledge</code> | <code>integer</code> | Native theoretical skill level. |

#### `CcbStatisticsQueryOptions` {#ccbstatisticsqueryoptions}

<!-- ccb-lua-class:CcbStatisticsQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16361</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16361)

Data structure for ccb statistics query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

#### `CcbThermalSnapshotRestoreOptions` {#ccbthermalsnapshotrestoreoptions}

<!-- ccb-lua-class:CcbThermalSnapshotRestoreOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18890</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18890)

Data structure for ccb thermal snapshot restore options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>keep_snapshot?</code> | <code>boolean</code> | Keep the snapshot slot after restoring instead of consuming it. |
| <code>discard_last_damage_if_missing?</code> | <code>boolean</code> | Discard recorded last damage when the snapshot slot is missing. |
| <code>fallback_hit?</code> | <code>table</code> | Optional fallback legacy hit `{ part: string, amount: integer, pain?: integer }`. |

#### `CcbTimedActivityOptions` {#ccbtimedactivityoptions}

<!-- ccb-lua-class:CcbTimedActivityOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18787</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18787)

Data structure for ccb timed activity options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>allow_auto_needs?</code> | <code>boolean</code> | Permit an activity whose definition enables native automatic needs. |

#### `CcbVitaminDefinitionQuery` {#ccbvitamindefinitionquery}

<!-- ccb-lua-class:CcbVitaminDefinitionQuery -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20766</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20766)

Data structure for ccb vitamin definition query.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Integer value for offset. |
| <code>limit?</code> | <code>integer</code> | Integer value for limit. |
| <code>query?</code> | <code>string</code> | Filter identifier or translated name. |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | Default id; native preserves loaded registry order after filtering. |

#### `CcbVitaminStateQueryOptions` {#ccbvitaminstatequeryoptions}

<!-- ccb-lua-class:CcbVitaminStateQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20772</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20772)

Data structure for ccb vitamin state query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |
