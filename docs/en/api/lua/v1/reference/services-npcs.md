---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services-npcs
title: NPCs, Factions & Missions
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
translation_source_fingerprint: 2aa85deef236b0e064222d742611b46409974988276cea7dfa4e271a707ba39a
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-npcs/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-npcs/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-npcs/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-npcs/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services-npcs%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services-npcs%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# NPCs, Factions & Missions

NPCs, factions, followers, basecamps, missions, prompts, lore, and text snippets.

[Mod API Overview](../index.md) · [Quick Cheatsheet](../cheatsheet.md) · [Game Events & Hooks](../hooks-reference.md) · [A–Z Class & Function Index](class-index.md) · Tutorials: [NPCs, Followers, Factions & Camps](../../../../mods/npcs-factions-and-camps.md) · [Dialogue Trees, Lore & Missions](../../../../mods/dialogue-and-mapgen.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=98 volume_functions=169 -->

> **Quick tip:** Most action calls return a `CcbResult` with `ok = true/false`. Queries like `nearby` / `visible_monsters` return a plain list on success, and `{ ok = false, error = ... }` only on error. See [Return Values & Pitfalls](services-contracts.md).

**Show a quick yes/no confirmation prompt**

```lua
local ccb = require("ccb")
-- Open a replay-safe confirmation dialog; res.value is true when confirmed
local res = ccb.services.interaction.confirm("Claim the supply pack?")
if res.ok and res.value then
    ccb.services.message("Confirmed.")
end
```

## Modules in this Page

| Sub-module | What it does | Functions |
| --- | --- | --- |
| [<code>ccb.services.npcs</code>](#ccbnpcsapi) | Manage NPCs, orders, medical care, training, and dialogue | 55 |
| [<code>ccb.services.factions</code>](#ccbfactionsapi) | Query and edit factions, members, reputation, and ties | 15 |
| [<code>ccb.services.followers</code>](#ccbfollowersapi) | List, add, or remove companion followers | 3 |
| [<code>ccb.services.camps</code>](#ccbcampsapi) | Create and manage player basecamps, workers, and boards | 10 |
| [<code>ccb.services.missions</code>](#ccbmissionsapi) | Browse, reserve, assign, and update missions | 21 |
| [<code>ccb.services.interaction</code>](#ccbplatforminteractionapi) | Show confirm dialogs, menus, and text or number prompts | 4 |
| [<code>ccb.services.lore</code>](#ccbplatformloreapi) | Track and query lore snippets the player knows | 3 |
| [<code>ccb.services.snippets</code>](#ccbplatformsnippetsapi) | Look up, pick, and expand text snippets | 9 |
| [<code>ccb.services.text</code>](#ccbplatformtextapi) | Expand dynamic text for speakers, items, and context | 1 |

## Modules & Functions

### `ccb.services.npcs` {#ccbnpcsapi}

<!-- ccb-lua-class:CcbNpcsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18218</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18218)

Data structure for ccb npcs api.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>orders</code> | [<code>CcbNpcOrdersApi</code>](#ccbnpcordersapi) | Configuration field for orders. |
| <code>medical</code> | [<code>CcbNpcMedicalApi</code>](#ccbnpcmedicalapi) | Configuration field for medical. |
| <code>grooming</code> | [<code>CcbNpcGroomingApi</code>](#ccbnpcgroomingapi) | Configuration field for grooming. |
| <code>training</code> | [<code>CcbNpcTrainingApi</code>](#ccbnpctrainingapi) | Configuration field for training. |
| <code>missions</code> | [<code>CcbNpcMissionsApi</code>](#ccbnpcmissionsapi) | Configuration field for missions. |
| <code>dialogue</code> | [<code>CcbNpcDialogueActionsApi</code>](dialogue.md#ccbnpcdialogueactionsapi) | Configuration field for dialogue. |

**Functions & Methods (55):**

<!-- ccb-lua-function:CcbNpcsApi.add_debt -->
#### `ccb.services.npcs.add_debt(handle, amount)` {#ccbnpcsapi-add_debt}

Perform the add debt operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `amount` (<code>integer</code>) — Value for amount.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.add_faction_rep -->
#### `ccb.services.npcs.add_faction_rep(handle, amount)` {#ccbnpcsapi-add_faction_rep}

Perform the add faction rep operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `amount` (<code>integer</code>) — Value for amount.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.ai_rule_catalog -->
#### `ccb.services.npcs.ai_rule_catalog()` {#ccbnpcsapi-ai_rule_catalog}

Perform the ai rule catalog operation on `CcbNpcsApi`.

- **Parameters**
    - None
- **Returns**
    - <code>table</code>

<!-- ccb-lua-function:CcbNpcsApi.ai_rules -->
#### `ccb.services.npcs.ai_rules(handle)` {#ccbnpcsapi-ai_rules}

Perform the ai rules operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbNpcAiRulesSnapshot.

<!-- ccb-lua-function:CcbNpcsApi.become_hostile -->
#### `ccb.services.npcs.become_hostile(handle)` {#ccbnpcsapi-become_hostile}

Perform the become hostile operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.class -->
#### `ccb.services.npcs.class(id)` {#ccbnpcsapi-class}

Perform the class operation on `CcbNpcsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;npc_class&gt;
- **Returns**
    - [<code>CcbNpcClassSnapshot</code>](#ccbnpcclasssnapshot) — snapshot Bare detached NPC-class definition snapshot.

<!-- ccb-lua-function:CcbNpcsApi.classes -->
#### `ccb.services.npcs.classes(options)` {#ccbnpcsapi-classes}

Perform the classes operation on `CcbNpcsApi`.

- **Parameters**
    - `options` ([<code>CcbNpcQueryOptions</code>](#ccbnpcqueryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbNpcClassPage</code>](#ccbnpcclasspage) — page Bare bounded NPC-class page.

<!-- ccb-lua-function:CcbNpcsApi.clear_stolen_item_claim -->
#### `ccb.services.npcs.clear_stolen_item_claim(handle)` {#ccbnpcsapi-clear_stolen_item_claim}

Perform the clear stolen item claim operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.companion_state -->
#### `ccb.services.npcs.companion_state(handle)` {#ccbnpcsapi-companion_state}

Perform the companion state operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.copy_ai_rules -->
#### `ccb.services.npcs.copy_ai_rules(target, source)` {#ccbnpcsapi-copy_ai_rules}

Copies AI rules only; does not re-equip or advance the NPC. Self-copy is a no-op.

- **Parameters**
    - `target` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact target NPC handle.
    - `source` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact source NPC handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.count_allies -->
#### `ccb.services.npcs.count_allies(global)` {#ccbnpcsapi-count_allies}

Perform the count allies operation on `CcbNpcsApi`.

- **Parameters**
    - `global` (<code>boolean</code>, optional) — Value for global.
- **Returns**
    - <code>integer</code>

<!-- ccb-lua-function:CcbNpcsApi.destinations -->
#### `ccb.services.npcs.destinations(handle)` {#ccbnpcsapi-destinations}

Perform the destinations operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.drop_stolen_items -->
#### `ccb.services.npcs.drop_stolen_items(handle)` {#ccbnpcsapi-drop_stolen_items}

Perform the drop stolen items operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact dialogue beta NPC whose faction owns the stolen items.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result Value.dropped reports whether any matching items were returned; matching items are recursively removed from the active avatar's inventory and placed at their current tile by the native operation.

<!-- ccb-lua-function:CcbNpcsApi.drop_weapon -->
#### `ccb.services.npcs.drop_weapon(handle)` {#ccbnpcsapi-drop_weapon}

Run the native talk-effect drop on this NPC; hallucinations are ignored and even an unarmed call passes its null weapon to the map-drop path.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value.dropped` is true only when a physical wielded item was dropped.

<!-- ccb-lua-function:CcbNpcsApi.find_unique -->
#### `ccb.services.npcs.find_unique(unique_id)` {#ccbnpcsapi-find_unique}

Perform the find unique operation on `CcbNpcsApi`.

- **Parameters**
    - `unique_id` (<code>string</code>) — Explicit stable unique NPC id; no nearby/first lookup.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached CcbNpcSnapshot.

<!-- ccb-lua-function:CcbNpcsApi.follow -->
#### `ccb.services.npcs.follow(follower, leader)` {#ccbnpcsapi-follow}

Recruit an NPC through the native follower operation, including roster, faction, goals and cash transfer.

- **Parameters**
    - `follower` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC.
    - `leader` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character leading the NPC.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.follow_temporarily -->
#### `ccb.services.npcs.follow_temporarily(handle)` {#ccbnpcsapi-follow_temporarily}

Clear prior mission, destination and guard goals without joining the player faction.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.get -->
#### `ccb.services.npcs.get(handle)` {#ccbnpcsapi-get}

Perform the get operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached CcbNpcSnapshot.

<!-- ccb-lua-function:CcbNpcsApi.has_follower_nearby -->
#### `ccb.services.npcs.has_follower_nearby(origin, class, radius)` {#ccbnpcsapi-has_follower_nearby}

Perform the has follower nearby operation on `CcbNpcsApi`.

- **Parameters**
    - `origin` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact observer/Character/Creature handle.
    - `class` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;npc_class&gt;
    - `radius` (<code>integer</code>, optional) — Value for radius.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.has_role_nearby -->
#### `ccb.services.npcs.has_role_nearby(origin, role, radius)` {#ccbnpcsapi-has_role_nearby}

Perform the has role nearby operation on `CcbNpcsApi`.

- **Parameters**
    - `origin` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact observer/Character/Creature handle.
    - `role` (<code>string</code>) — Role ID of at most 256 bytes; embedded NUL is rejected.
    - `radius` (<code>integer</code>, optional) — Same-z rl_dist radius; defaults to 48 and must be within 0..1000.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.join_player -->
#### `ccb.services.npcs.join_player(handle, avatar)` {#ccbnpcsapi-join_player}

Join the player faction, transfer cash and clear previous mission, destination and guard goals.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `avatar` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar owner handle; required, no global-player fallback.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.lead_to -->
#### `ccb.services.npcs.lead_to(handle, goal)` {#ccbnpcsapi-lead_to}

Perform the lead to operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `goal` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Value for goal.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.leave_player -->
#### `ccb.services.npcs.leave_player(handle, avatar)` {#ccbnpcsapi-leave_player}

Perform the leave player operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `avatar` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar owner handle; required, no global-player fallback.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.list -->
#### `ccb.services.npcs.list(options)` {#ccbnpcsapi-list}

Perform the list operation on `CcbNpcsApi`.

- **Parameters**
    - `options` ([<code>CcbNpcQueryOptions</code>](#ccbnpcqueryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a bounded list of exact NPC snapshots.

<!-- ccb-lua-function:CcbNpcsApi.loaded -->
#### `ccb.services.npcs.loaded()` {#ccbnpcsapi-loaded}

Complete loaded NPC snapshot in native scene iteration order, without ID sorting, visibility or allegiance filters. Capture once before moving NPCs; later position changes do not change the copied selection.

- **Parameters**
    - None
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a dense CcbNpcSnapshot[] with exact generation-bound handles.

<!-- ccb-lua-function:CcbNpcsApi.make_neutral -->
#### `ccb.services.npcs.make_neutral(handle)` {#ccbnpcsapi-make_neutral}

Perform the make neutral operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.make_thankful -->
#### `ccb.services.npcs.make_thankful(handle)` {#ccbnpcsapi-make_thankful}

Perform the make thankful operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.modify_opinion -->
#### `ccb.services.npcs.modify_opinion(handle, deltas)` {#ccbnpcsapi-modify_opinion}

Perform the modify opinion operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `deltas` ([<code>CcbNpcOpinion</code>](#ccbnpcopinion)) — Value for deltas.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.offer_item -->
#### `ccb.services.npcs.offer_item(recipient, giver, item, use_item)` {#ccbnpcsapi-offer_item}

Perform the offer item operation on `CcbNpcsApi`.

- **Parameters**
    - `recipient` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC recipient handle.
    - `giver` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact Character giver handle; no avatar fallback.
    - `item` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact item owned by giver.
    - `use_item` (<code>boolean</code>, optional) — Value for use item.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.open_companion_missions -->
#### `ccb.services.npcs.open_companion_missions(handle, role)` {#ccbnpcsapi-open_companion_missions}

Perform the open companion missions operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `role` (<code>string</code>, optional) — Value for role.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.open_control_menu -->
#### `ccb.services.npcs.open_control_menu(avatar)` {#ccbnpcsapi-open_control_menu}

Perform the open control menu operation on `CcbNpcsApi`.

- **Parameters**
    - `avatar` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle), optional) — Optional exact avatar handle; when omitted, falls back to the primary active avatar.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbNpcControlMenuResult.

<!-- ccb-lua-function:CcbNpcsApi.open_dialogue -->
#### `ccb.services.npcs.open_dialogue(target, speaker, topic)` {#ccbnpcsapi-open_dialogue}

Perform the open dialogue operation on `CcbNpcsApi`.

- **Parameters**
    - `target` (<code>GameHandle|CcbDialogueParticipant</code>) — Exact NPC, talkative monster, or computer interlocutor (`GameHandle` or computer dialogue participant table).
    - `speaker` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar speaker; no global-avatar fallback.
    - `topic` (<code>string</code>, optional) — Optional registered topic id; when omitted, opens the target's default chat topics.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached CcbNpcDialogueResult after synchronous UI teardown; it never carries a persistent or live dialogue session token.

<!-- ccb-lua-function:CcbNpcsApi.open_rules -->
#### `ccb.services.npcs.open_rules(handle)` {#ccbnpcsapi-open_rules}

Perform the open rules operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle; ally membership is not required.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.plan_travel -->
#### `ccb.services.npcs.plan_travel(handle, goal)` {#ccbnpcsapi-plan_travel}

Perform the plan travel operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `goal` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Value for goal.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.record_refusal -->
#### `ccb.services.npcs.record_refusal(handle, request)` {#ccbnpcsapi-record_refusal}

Perform the record refusal operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `request` (<code>CcbNpcRefusalRequest</code>) — Exact legacy refusal category; applies the same native effect and duration as its talk effect.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbNpcRefusalResult; unsupported request strings are rejected.

<!-- ccb-lua-function:CcbNpcsApi.rename -->
#### `ccb.services.npcs.rename(handle, name)` {#ccbnpcsapi-rename}

Perform the rename operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `name` (<code>string</code>) — Value for name.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.request_talk -->
#### `ccb.services.npcs.request_talk(handle)` {#ccbnpcsapi-request_talk}

Perform the request talk operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result Value.changed is false when already talking. Otherwise sets talk attitude and emits the native notification only when the NPC sees the avatar.

<!-- ccb-lua-function:CcbNpcsApi.set_ai_policy -->
#### `ccb.services.npcs.set_ai_policy(handle, family, rule)` {#ccbnpcsapi-set_ai_policy}

Perform the set ai policy operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `family` (<code>&#x27;aim&#x27;|&#x27;engagement&#x27;|&#x27;cbm_recharge&#x27;|&#x27;cbm_reserve&#x27;</code>) — Value for family.
    - `rule` (<code>string</code>) — Native rule id from the selected family's ai_rule_catalog() entry.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.set_ally_override -->
#### `ccb.services.npcs.set_ally_override(handle, rule, state)` {#ccbnpcsapi-set_ally_override}

Perform the set ally override operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `rule` (<code>string</code>) — Value for rule.
    - `state` (<code>&#x27;inherit&#x27;|&#x27;allow&#x27;|&#x27;deny&#x27;</code>) — Value for state.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.set_ally_rule -->
#### `ccb.services.npcs.set_ally_rule(handle, rule, enabled)` {#ccbnpcsapi-set_ally_rule}

Perform the set ally rule operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `rule` (<code>string</code>) — Native ally rule id from ai_rule_catalog().allies.
    - `enabled` (<code>boolean</code>, optional) — When omitted, toggle according to the effective rule (including overrides); before/after report the base flag.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.set_attitude -->
#### `ccb.services.npcs.set_attitude(handle, attitude)` {#ccbnpcsapi-set_attitude}

Perform the set attitude operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `attitude` (<code>string</code>) — Value for attitude.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.set_class -->
#### `ccb.services.npcs.set_class(handle, class)` {#ccbnpcsapi-set_class}

Perform the set class operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `class` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;npc_class&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.set_companion_role -->
#### `ccb.services.npcs.set_companion_role(handle, role)` {#ccbnpcsapi-set_companion_role}

Perform the set companion role operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `role` (<code>string</code>) — Value for role.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.set_faction -->
#### `ccb.services.npcs.set_faction(handle, faction)` {#ccbnpcsapi-set_faction}

Perform the set faction operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `faction` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;faction&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.set_first_topic -->
#### `ccb.services.npcs.set_first_topic(handle, topic)` {#ccbnpcsapi-set_first_topic}

Perform the set first topic operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `topic` (<code>string</code>) — Explicit topic id.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.set_goal -->
#### `ccb.services.npcs.set_goal(handle, goal)` {#ccbnpcsapi-set_goal}

Perform the set goal operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `goal` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Value for goal.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.set_guard_position -->
#### `ccb.services.npcs.set_guard_position(handle, position)` {#ccbnpcsapi-set_guard_position}

Perform the set guard position operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Value for position.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.set_guarding -->
#### `ccb.services.npcs.set_guarding(handle, enabled)` {#ccbnpcsapi-set_guarding}

Perform the set guarding operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `enabled` (<code>boolean</code>) — Value for enabled.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.set_radio_representative -->
#### `ccb.services.npcs.set_radio_representative(handle, avatar, enabled)` {#ccbnpcsapi-set_radio_representative}

Perform the set radio representative operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `avatar` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar owner handle; required, no global-player fallback.
    - `enabled` (<code>boolean</code>) — Value for enabled.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.start_fleeing -->
#### `ccb.services.npcs.start_fleeing(handle)` {#ccbnpcsapi-start_fleeing}

Perform the start fleeing operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.start_mugging -->
#### `ccb.services.npcs.start_mugging(handle)` {#ccbnpcsapi-start_mugging}

Perform the start mugging operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.stop_temporary_following -->
#### `ccb.services.npcs.stop_temporary_following(handle)` {#ccbnpcsapi-stop_temporary_following}

Perform the stop temporary following operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.take_control -->
#### `ccb.services.npcs.take_control(handle, avatar)` {#ccbnpcsapi-take_control}

Perform the take control operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact allied NPC handle.
    - `avatar` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar owner handle; required, no global-player fallback.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcsApi.visible_allies -->
#### `ccb.services.npcs.visible_allies()` {#ccbnpcsapi-visible_allies}

Loaded scene NPCs allied to the player and visible to the active player view. Preserves native scene iteration order; a complete snapshot, not the persistent follower roster.

- **Parameters**
    - None
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a dense CcbNpcSnapshot[] with exact live handles.

<!-- ccb-lua-function:CcbNpcsApi.warn_player_departure -->
#### `ccb.services.npcs.warn_player_departure(handle)` {#ccbnpcsapi-warn_player_departure}

Perform the warn player departure operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

### `CcbNpcOrdersApi` {#ccbnpcordersapi}

<!-- ccb-lua-class:CcbNpcOrdersApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18183</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18183)

Data structure for ccb npc orders api.

**Functions & Methods (4):**

<!-- ccb-lua-function:CcbNpcOrdersApi.choose_combat_style -->
#### `CcbNpcOrdersApi.choose_combat_style(handle)` {#ccbnpcordersapi-choose_combat_style}

Perform the choose combat style operation on `CcbNpcOrdersApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcOrdersApi.open_character_sheet -->
#### `CcbNpcOrdersApi.open_character_sheet(handle)` {#ccbnpcordersapi-open_character_sheet}

Perform the open character sheet operation on `CcbNpcOrdersApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcOrdersApi.open_pickup_rules -->
#### `CcbNpcOrdersApi.open_pickup_rules(handle)` {#ccbnpcordersapi-open_pickup_rules}

Perform the open pickup rules operation on `CcbNpcOrdersApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle; ally membership is not required.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcOrdersApi.run -->
#### `CcbNpcOrdersApi.run(handle, order)` {#ccbnpcordersapi-run}

Perform the run operation on `CcbNpcOrdersApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `order` (<code>&#x27;dismount&#x27;|&#x27;drop_carried_items&#x27;|&#x27;drop_weapon&#x27;|&#x27;wake&#x27;|&#x27;clear_temporary_rules&#x27;|&#x27;lead_to_safety&#x27;</code>) — Value for order.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

### `CcbNpcMissionsApi` {#ccbnpcmissionsapi}

<!-- ccb-lua-class:CcbNpcMissionsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18043</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18043)

Data structure for ccb npc missions api.

**Functions & Methods (15):**

<!-- ccb-lua-function:CcbNpcMissionsApi.add_assigned -->
#### `CcbNpcMissionsApi.add_assigned(provider, owner, mission)` {#ccbnpcmissionsapi-add_assigned}

Perform the add assigned operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC provider handle.
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar owner handle; no ambient avatar is selected.
    - `mission` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mission&gt; definition to reserve and assign.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbNpcMissionAssignmentResult.

<!-- ccb-lua-function:CcbNpcMissionsApi.assign_selected -->
#### `CcbNpcMissionsApi.assign_selected(provider, owner)` {#ccbnpcmissionsapi-assign_selected}

Perform the assign selected operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC provider handle.
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or active remotely controlled dialogue participant.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbNpcMissionActionResult.

<!-- ccb-lua-function:CcbNpcMissionsApi.assigned_for_owner -->
#### `CcbNpcMissionsApi.assigned_for_owner(provider, owner)` {#ccbnpcmissionsapi-assigned_for_owner}

Perform the assigned for owner operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC provider handle.
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or active remotely controlled dialogue participant.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the owner's assigned CcbNpcMissionPage, matching native dialogue mission ownership.

<!-- ccb-lua-function:CcbNpcMissionsApi.available_count -->
#### `CcbNpcMissionsApi.available_count(provider)` {#ccbnpcmissionsapi-available_count}

Perform the available count operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC provider handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` counts live, unassigned missions offered by this NPC, matching native dialogue filtering.

<!-- ccb-lua-function:CcbNpcMissionsApi.claim_selected_reward -->
#### `CcbNpcMissionsApi.claim_selected_reward(provider, owner)` {#ccbnpcmissionsapi-claim_selected_reward}

Perform the claim selected reward operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC provider handle.
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or active remotely controlled dialogue participant.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbNpcMissionActionResult; `error.code` is `no_generic_reward`, `already_claimed`, `not_successful`, or `reward_overflow` when claim preflight rejects.

<!-- ccb-lua-function:CcbNpcMissionsApi.clear_selected -->
#### `CcbNpcMissionsApi.clear_selected(provider, owner)` {#ccbnpcmissionsapi-clear_selected}

Perform the clear selected operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC provider handle.
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or active remotely controlled dialogue participant.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbNpcMissionActionResult.

<!-- ccb-lua-function:CcbNpcMissionsApi.fail_selected -->
#### `CcbNpcMissionsApi.fail_selected(provider, owner)` {#ccbnpcmissionsapi-fail_selected}

Perform the fail selected operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC provider handle.
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or active remotely controlled dialogue participant.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbNpcMissionActionResult.

<!-- ccb-lua-function:CcbNpcMissionsApi.offer -->
#### `CcbNpcMissionsApi.offer(provider, mission)` {#ccbnpcmissionsapi-offer}

Perform the offer operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC provider handle.
    - `mission` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mission&gt; definition to reserve and offer.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbNpcMissionOfferResult.

<!-- ccb-lua-function:CcbNpcMissionsApi.open_selected_reward_trade -->
#### `CcbNpcMissionsApi.open_selected_reward_trade(provider, owner)` {#ccbnpcmissionsapi-open_selected_reward_trade}

Perform the open selected reward trade operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC provider handle used as native dialogue beta.
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact active avatar or active remotely controlled dialogue participant.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is true when the native reward trade opens or is queued for the current dialogue. The reward is credited once. A standalone local call with a missing selection retains the native diagnostic path.

<!-- ccb-lua-function:CcbNpcMissionsApi.select -->
#### `CcbNpcMissionsApi.select(provider, token)` {#ccbnpcmissionsapi-select}

Perform the select operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC provider handle.
    - `token` ([<code>MissionToken</code>](#missiontoken)) — Exact mission-instance token offered or assigned by this provider.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbNpcMissionsStateResult.

<!-- ccb-lua-function:CcbNpcMissionsApi.selected_condition -->
#### `CcbNpcMissionsApi.selected_condition(provider, owner, predicate)` {#ccbnpcmissionsapi-selected_condition}

Perform the selected condition operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC provider handle.
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or active remotely controlled dialogue participant for native mission goal checks.
    - `predicate` (<code>CcbNpcSelectedMissionPredicate</code>) — Native selected-mission predicate to evaluate.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean; missing or stale selections return false. Live selected pointers are evaluated even if they are not in this provider's mission collections.

<!-- ccb-lua-function:CcbNpcMissionsApi.selected_has_generic_rewards -->
#### `CcbNpcMissionsApi.selected_has_generic_rewards(provider)` {#ccbnpcmissionsapi-selected_has_generic_rewards}

Perform the selected has generic rewards operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC provider handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result Boolean matches the native condition; an empty selection returns true, stale nonempty selection errors, and native debugmsg logging is omitted.

<!-- ccb-lua-function:CcbNpcMissionsApi.selected_has_goal -->
#### `CcbNpcMissionsApi.selected_has_goal(provider, goal)` {#ccbnpcmissionsapi-selected_has_goal}

Perform the selected has goal operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC provider handle.
    - `goal` (<code>CcbNpcMissionGoal</code>) — Native mission goal enum name.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean; a missing or stale selection returns false.

<!-- ccb-lua-function:CcbNpcMissionsApi.state -->
#### `CcbNpcMissionsApi.state(provider)` {#ccbnpcmissionsapi-state}

Perform the state operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC provider handle; no ambient provider is selected.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbNpcMissionsState.

<!-- ccb-lua-function:CcbNpcMissionsApi.succeed_selected -->
#### `CcbNpcMissionsApi.succeed_selected(provider, owner, force)` {#ccbnpcmissionsapi-succeed_selected}

Perform the succeed selected operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC provider handle.
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or active remotely controlled dialogue participant.
    - `force` (<code>boolean</code>, optional) — Explicit incomplete-goal success override.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbNpcMissionActionResult.

### `CcbNpcMedicalApi` {#ccbnpcmedicalapi}

<!-- ccb-lua-class:CcbNpcMedicalApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18106</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18106)

Data structure for ccb npc medical api.

**Functions & Methods (3):**

<!-- ccb-lua-function:CcbNpcMedicalApi.open_bionic_service -->
#### `CcbNpcMedicalApi.open_bionic_service(provider, operation, patient)` {#ccbnpcmedicalapi-open_bionic_service}

Perform the open bionic service operation on `CcbNpcMedicalApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC provider handle.
    - `operation` (<code>&#x27;install&#x27;|&#x27;remove&#x27;</code>) — Value for operation.
    - `patient` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact Character handle, including the provider; no ally restriction or implicit avatar fallback.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcMedicalApi.provide_aid -->
#### `CcbNpcMedicalApi.provide_aid(provider, patient, level, include_allies)` {#ccbnpcmedicalapi-provide_aid}

Perform the provide aid operation on `CcbNpcMedicalApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC provider handle.
    - `patient` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact active avatar handle; required, no avatar fallback.
    - `level` (<code>&#x27;basic&#x27;|&#x27;advanced&#x27;</code>, optional) — Value for level.
    - `include_allies` (<code>boolean</code>, optional) — Value for include allies.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcMedicalApi.repair_bionic_limbs -->
#### `CcbNpcMedicalApi.repair_bionic_limbs(provider, patient)` {#ccbnpcmedicalapi-repair_bionic_limbs}

Perform the repair bionic limbs operation on `CcbNpcMedicalApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC provider handle.
    - `patient` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact active avatar handle; required, no fallback.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

### `CcbNpcTrainingApi` {#ccbnpctrainingapi}

<!-- ccb-lua-class:CcbNpcTrainingApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18150</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18150)

Data structure for ccb npc training api.

**Functions & Methods (3):**

<!-- ccb-lua-function:CcbNpcTrainingApi.offerings -->
#### `CcbNpcTrainingApi.offerings(teacher, student)` {#ccbnpctrainingapi-offerings}

Perform the offerings operation on `CcbNpcTrainingApi`.

- **Parameters**
    - `teacher` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact Character/NPC teacher handle.
    - `student` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact Character student handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached CcbNpcTrainingOfferings snapshot.

<!-- ccb-lua-function:CcbNpcTrainingApi.start -->
#### `CcbNpcTrainingApi.start(teacher, students, subject)` {#ccbnpctrainingapi-start}

Perform the start operation on `CcbNpcTrainingApi`.

- **Parameters**
    - `teacher` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact Character/NPC teacher handle.
    - `students` (<code>GameHandle[]</code>) — Exact student handles.
    - `subject` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;skill&#124;proficiency&#124;martial_art&#124;spell&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcTrainingApi.start_selected -->
#### `CcbNpcTrainingApi.start_selected(provider, student, mode)` {#ccbnpctrainingapi-start_selected}

Perform the start selected operation on `CcbNpcTrainingApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC provider handle.
    - `student` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact active avatar or active remotely controlled dialogue participant. In npc mode this participant teaches the NPC.
    - `mode` (<code>&#x27;player&#x27;|&#x27;seminar&#x27;|&#x27;npc&#x27;</code>) — Uses the NPC's selected course. Seminar mode lets the initiating player choose eligible nearby followers and themselves.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — Activity flags describe current state. A remote seminar can queue participant selection and a paid course can queue payment before training starts.

### `CcbNpcGroomingApi` {#ccbnpcgroomingapi}

<!-- ccb-lua-class:CcbNpcGroomingApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18124</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18124)

Data structure for ccb npc grooming api.

**Functions & Methods (2):**

<!-- ccb-lua-function:CcbNpcGroomingApi.open_style -->
#### `CcbNpcGroomingApi.open_style(provider, client, area)` {#ccbnpcgroomingapi-open_style}

Perform the open style operation on `CcbNpcGroomingApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC provider handle.
    - `client` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact active avatar handle; required, no fallback.
    - `area` (<code>&#x27;hair&#x27;|&#x27;beard&#x27;</code>) — Value for area.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcGroomingApi.provide -->
#### `CcbNpcGroomingApi.provide(provider, client, service)` {#ccbnpcgroomingapi-provide}

Perform the provide operation on `CcbNpcGroomingApi`.

- **Parameters**
    - `provider` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC provider handle.
    - `client` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact active avatar handle; required, no fallback.
    - `service` (<code>&#x27;haircut&#x27;|&#x27;shave&#x27;</code>) — Value for service.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

### `ccb.services.factions` {#ccbfactionsapi}

<!-- ccb-lua-class:CcbFactionsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17201</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17201)

Data structure for ccb factions api.

**Functions & Methods (15):**

<!-- ccb-lua-function:CcbFactionsApi.food -->
#### `ccb.services.factions.food(id, options)` {#ccbfactionsapi-food}

Perform the food operation on `CcbFactionsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;faction&gt;
    - `options` ([<code>CcbFactionQueryOptions</code>](#ccbfactionqueryoptions), optional) — Bounded `offset` and `limit`.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains food and vitamin snapshots.

<!-- ccb-lua-function:CcbFactionsApi.for_character -->
#### `ccb.services.factions.for_character(character)` {#ccbfactionsapi-for_character}

Perform the for character operation on `CcbFactionsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle; no global player fallback.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the Character's faction snapshot.

<!-- ccb-lua-function:CcbFactionsApi.get -->
#### `ccb.services.factions.get(id)` {#ccbfactionsapi-get}

Perform the get operation on `CcbFactionsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;faction&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbFactionSnapshot.

<!-- ccb-lua-function:CcbFactionsApi.list -->
#### `ccb.services.factions.list(options)` {#ccbfactionsapi-list}

Perform the list operation on `CcbFactionsApi`.

- **Parameters**
    - `options` ([<code>CcbFactionQueryOptions</code>](#ccbfactionqueryoptions), optional) — `offset`, `limit`, and bounded text `query`.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbFactionPage.

<!-- ccb-lua-function:CcbFactionsApi.members -->
#### `ccb.services.factions.members(id, options)` {#ccbfactionsapi-members}

Perform the members operation on `CcbFactionsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;faction&gt;
    - `options` ([<code>CcbFactionQueryOptions</code>](#ccbfactionqueryoptions), optional) — Bounded `offset` and `limit`.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a bounded member page.

<!-- ccb-lua-function:CcbFactionsApi.modify_food -->
#### `ccb.services.factions.modify_food(id, kcal)` {#ccbfactionsapi-modify_food}

Perform the modify food operation on `CcbFactionsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;faction&gt;
    - `kcal` (<code>integer</code>) — Bounded food delta.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result

<!-- ccb-lua-function:CcbFactionsApi.modify_reputation -->
#### `ccb.services.factions.modify_reputation(id, deltas)` {#ccbfactionsapi-modify_reputation}

Perform the modify reputation operation on `CcbFactionsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;faction&gt;
    - `deltas` (<code>table&lt;string, integer&gt;</code>) — Typed `likes`, `respects`, and/or `trusts` deltas.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result

<!-- ccb-lua-function:CcbFactionsApi.modify_resources -->
#### `ccb.services.factions.modify_resources(id, deltas)` {#ccbfactionsapi-modify_resources}

Perform the modify resources operation on `CcbFactionsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;faction&gt;
    - `deltas` (<code>table&lt;string, integer&gt;</code>) — Typed `size`, `power`, and/or `wealth` deltas.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result

<!-- ccb-lua-function:CcbFactionsApi.relationship -->
#### `ccb.services.factions.relationship(id, target)` {#ccbfactionsapi-relationship}

Perform the relationship operation on `CcbFactionsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;faction&gt;
    - `target` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;faction&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the typed relationship snapshot.

<!-- ccb-lua-function:CcbFactionsApi.relationships -->
#### `ccb.services.factions.relationships(id, options)` {#ccbfactionsapi-relationships}

Perform the relationships operation on `CcbFactionsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;faction&gt;
    - `options` ([<code>CcbFactionQueryOptions</code>](#ccbfactionqueryoptions), optional) — Bounded `offset` and `limit`.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a bounded relationship page.

<!-- ccb-lua-function:CcbFactionsApi.rename -->
#### `ccb.services.factions.rename(id, name)` {#ccbfactionsapi-rename}

Perform the rename operation on `CcbFactionsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;faction&gt;
    - `name` (<code>string</code>) — Non-empty bounded faction name.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result

<!-- ccb-lua-function:CcbFactionsApi.set_known -->
#### `ccb.services.factions.set_known(id, known)` {#ccbfactionsapi-set_known}

Perform the set known operation on `CcbFactionsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;faction&gt;
    - `known` (<code>boolean</code>) — Value for known.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result

<!-- ccb-lua-function:CcbFactionsApi.set_policy -->
#### `ccb.services.factions.set_policy(id, options)` {#ccbfactionsapi-set_policy}

Perform the set policy operation on `CcbFactionsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;faction&gt;
    - `options` ([<code>CcbFactionPolicyOptions</code>](#ccbfactionpolicyoptions)) — Typed `consumes_food` and/or `stealing` values.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result

<!-- ccb-lua-function:CcbFactionsApi.set_relationship -->
#### `ccb.services.factions.set_relationship(id, target, options)` {#ccbfactionsapi-set_relationship}

Perform the set relationship operation on `CcbFactionsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;faction&gt;
    - `target` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;faction&gt;
    - `options` ([<code>CcbFactionRelationshipOptions</code>](#ccbfactionrelationshipoptions)) — Typed relationship flags.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result

<!-- ccb-lua-function:CcbFactionsApi.set_reputation -->
#### `ccb.services.factions.set_reputation(id, values)` {#ccbfactionsapi-set_reputation}

Sets the supplied reputation fields to absolute values and preserves omitted fields.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;faction&gt;
    - `values` (<code>table&lt;string, integer&gt;</code>) — Typed `likes`, `respects`, and/or `trusts` values.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result

### `ccb.services.followers` {#ccbfollowersapi}

<!-- ccb-lua-class:CcbFollowersApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16304</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16304)

Data structure for ccb followers api.

**Functions & Methods (3):**

<!-- ccb-lua-function:CcbFollowersApi.add -->
#### `ccb.services.followers.add(npc)` {#ccbfollowersapi-add}

Perform the add operation on `CcbFollowersApi`.

- **Parameters**
    - `npc` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC handle to add to the follower roster.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbFollowersApi.list -->
#### `ccb.services.followers.list()` {#ccbfollowersapi-list}

Perform the list operation on `CcbFollowersApi`.

- **Parameters**
    - None
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached list of persistent follower NPC snapshots/handles.

<!-- ccb-lua-function:CcbFollowersApi.remove -->
#### `ccb.services.followers.remove(npc)` {#ccbfollowersapi-remove}

Perform the remove operation on `CcbFollowersApi`.

- **Parameters**
    - `npc` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC handle to remove from the follower roster.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

### `ccb.services.camps` {#ccbcampsapi}

<!-- ccb-lua-class:CcbCampsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14509</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14509)

Data structure for ccb camps api.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>resources</code> | [<code>CcbCampResourcesApi</code>](#ccbcampresourcesapi) | Configuration field for resources. |
| <code>food</code> | [<code>CcbCampFoodApi</code>](#ccbcampfoodapi) | Configuration field for food. |
| <code>inventory</code> | [<code>CcbCampInventoryApi</code>](#ccbcampinventoryapi) | Configuration field for inventory. |
| <code>tasks</code> | [<code>CcbCampTasksApi</code>](#ccbcamptasksapi) | Configuration field for tasks. |
| <code>expansions</code> | [<code>CcbCampExpansionsApi</code>](#ccbcampexpansionsapi) | Configuration field for expansions. |

**Functions & Methods (10):**

<!-- ccb-lua-function:CcbCampsApi.assign_worker -->
#### `ccb.services.camps.assign_worker(camp, manager, worker)` {#ccbcampsapi-assign_worker}

Perform the assign worker operation on `CcbCampsApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `worker` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC worker handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains current camp/worker handles and assignment state.

<!-- ccb-lua-function:CcbCampsApi.create -->
#### `ccb.services.camps.create(owner_faction, manager, omt_position, name, options)` {#ccbcampsapi-create}

Perform the create operation on `CcbCampsApi`.

- **Parameters**
    - `owner_faction` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — Explicit faction owner; no player/avatar owner is inferred.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character belonging to owner_faction.
    - `omt_position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute OMT position.
    - `name` (<code>string</code>) — Bounded camp name.
    - `options` ([<code>CcbCampCreateOptions</code>](#ccbcampcreateoptions)) — Explicit camp type options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached CcbCampSnapshot with a new camp handle.

<!-- ccb-lua-function:CcbCampsApi.get -->
#### `ccb.services.camps.get(camp, manager)` {#ccbcampsapi-get}

Perform the get operation on `CcbCampsApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached CcbCampSnapshot.

<!-- ccb-lua-function:CcbCampsApi.has_player_owned_camp -->
#### `ccb.services.camps.has_player_owned_camp()` {#ccbcampsapi-has_player_owned_camp}

Perform the has player owned camp operation on `CcbCampsApi`.

- **Parameters**
    - None
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a boolean from the native global player camp-list and current-faction ownership query.

<!-- ccb-lua-function:CcbCampsApi.list -->
#### `ccb.services.camps.list(center, options)` {#ccbcampsapi-list}

Perform the list operation on `CcbCampsApi`.

- **Parameters**
    - `center` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain query center; never inferred from the avatar.
    - `options` ([<code>CcbCampListOptions</code>](#ccbcamplistoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a bounded CcbCampListPage.

<!-- ccb-lua-function:CcbCampsApi.recall_worker -->
#### `ccb.services.camps.recall_worker(camp, manager, worker)` {#ccbcampsapi-recall_worker}

Perform the recall worker operation on `CcbCampsApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `worker` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC worker handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains current camp/worker handles and assignment state.

<!-- ccb-lua-function:CcbCampsApi.remove -->
#### `ccb.services.camps.remove(camp, manager)` {#ccbcampsapi-remove}

Perform the remove operation on `CcbCampsApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains the retired camp handle and stable id.

<!-- ccb-lua-function:CcbCampsApi.rename -->
#### `ccb.services.camps.rename(camp, manager, name)` {#ccbcampsapi-rename}

Perform the rename operation on `CcbCampsApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `name` (<code>string</code>) — New bounded camp name.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains the current camp handle and before/after names.

<!-- ccb-lua-function:CcbCampsApi.set_board_position -->
#### `ccb.services.camps.set_board_position(camp, manager, position)` {#ccbcampsapi-set_board_position}

Perform the set board position operation on `CcbCampsApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute map-square board position inside this camp.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains the current camp handle and before/after positions.

<!-- ccb-lua-function:CcbCampsApi.set_owner -->
#### `ccb.services.camps.set_owner(camp, manager, owner)` {#ccbcampsapi-set_owner}

Perform the set owner operation on `CcbCampsApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `owner` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — Faction owner.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains the current camp handle and before/after owner.

### `CcbCampExpansionsApi` {#ccbcampexpansionsapi}

<!-- ccb-lua-class:CcbCampExpansionsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14433</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14433)

Data structure for ccb camp expansions api.

**Functions & Methods (4):**

<!-- ccb-lua-function:CcbCampExpansionsApi.create -->
#### `CcbCampExpansionsApi.create(camp, manager, position, type, name)` {#ccbcampexpansionsapi-create}

Perform the create operation on `CcbCampExpansionsApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute OMT expansion position in the camp domain.
    - `type` (<code>string</code>) — Valid Platform camp expansion type.
    - `name` (<code>string</code>) — Bounded detached expansion name.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbCampExpansionSnapshot with a stable token.

<!-- ccb-lua-function:CcbCampExpansionsApi.get -->
#### `CcbCampExpansionsApi.get(camp, manager, token)` {#ccbcampexpansionsapi-get}

Perform the get operation on `CcbCampExpansionsApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `token` ([<code>CampExpansionToken</code>](#campexpansiontoken)) — Exact token for this camp and owner generation.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached CcbCampExpansionSnapshot.

<!-- ccb-lua-function:CcbCampExpansionsApi.list -->
#### `CcbCampExpansionsApi.list(camp, manager, options)` {#ccbcampexpansionsapi-list}

Perform the list operation on `CcbCampExpansionsApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `options` ([<code>CcbCampExpansionPageOptions</code>](#ccbcampexpansionpageoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a bounded CcbCampExpansionPage.

<!-- ccb-lua-function:CcbCampExpansionsApi.remove -->
#### `CcbCampExpansionsApi.remove(camp, manager, token)` {#ccbcampexpansionsapi-remove}

Perform the remove operation on `CcbCampExpansionsApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `token` ([<code>CampExpansionToken</code>](#campexpansiontoken)) — Exact token for this camp and owner generation.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains the retired expansion identity.

### `CcbCampFoodApi` {#ccbcampfoodapi}

<!-- ccb-lua-class:CcbCampFoodApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14123</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14123)

Data structure for ccb camp food api.

**Functions & Methods (2):**

<!-- ccb-lua-function:CcbCampFoodApi.add -->
#### `CcbCampFoodApi.add(camp, manager, kcal)` {#ccbcampfoodapi-add}

Perform the add operation on `CcbCampFoodApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `kcal` (<code>integer</code>) — Positive bounded calorie quantity.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbCampFoodMutation.

<!-- ccb-lua-function:CcbCampFoodApi.consume -->
#### `CcbCampFoodApi.consume(camp, manager, kcal)` {#ccbcampfoodapi-consume}

Perform the consume operation on `CcbCampFoodApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `kcal` (<code>integer</code>) — Positive bounded calorie quantity.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbCampFoodMutation.

### `CcbCampInventoryApi` {#ccbcampinventoryapi}

<!-- ccb-lua-class:CcbCampInventoryApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14476</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14476)

Data structure for ccb camp inventory api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbCampInventoryApi.storage_tiles -->
#### `CcbCampInventoryApi.storage_tiles(camp, manager, options)` {#ccbcampinventoryapi-storage_tiles}

Perform the storage tiles operation on `CcbCampInventoryApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `options` (<code>table&lt;string, integer&gt;</code>, optional) — Bounded `offset` and `limit`.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbCampStorageTilePage; call services.items.page for live items.

### `CcbCampResourcesApi` {#ccbcampresourcesapi}

<!-- ccb-lua-class:CcbCampResourcesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14085</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14085)

Data structure for ccb camp resources api.

**Functions & Methods (4):**

<!-- ccb-lua-function:CcbCampResourcesApi.add -->
#### `CcbCampResourcesApi.add(camp, manager, resource_id, amount)` {#ccbcampresourcesapi-add}

Perform the add operation on `CcbCampResourcesApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `resource_id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt; existing camp resource fake id.
    - `amount` (<code>integer</code>) — Positive bounded native quantity.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result

<!-- ccb-lua-function:CcbCampResourcesApi.adjust -->
#### `CcbCampResourcesApi.adjust(camp, manager, changes)` {#ccbcampresourcesapi-adjust}

Perform the adjust operation on `CcbCampResourcesApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `changes` (<code>CcbCampResourceChange[]</code>) — Dense typed resource changes; all are checked before commit.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result

<!-- ccb-lua-function:CcbCampResourcesApi.consume -->
#### `CcbCampResourcesApi.consume(camp, manager, resource_id, amount)` {#ccbcampresourcesapi-consume}

Perform the consume operation on `CcbCampResourcesApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `resource_id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt; existing camp resource fake id.
    - `amount` (<code>integer</code>) — Positive bounded native quantity.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result

<!-- ccb-lua-function:CcbCampResourcesApi.snapshot -->
#### `CcbCampResourcesApi.snapshot(camp, manager, options)` {#ccbcampresourcesapi-snapshot}

Perform the snapshot operation on `CcbCampResourcesApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `options` (<code>table&lt;string, integer&gt;</code>, optional) — Bounded `offset` and `limit`.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbCampResourcePage.

### `CcbCampTasksApi` {#ccbcamptasksapi}

<!-- ccb-lua-class:CcbCampTasksApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14323</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14323)

Data structure for ccb camp tasks api.

**Functions & Methods (10):**

<!-- ccb-lua-function:CcbCampTasksApi.cancel -->
#### `CcbCampTasksApi.cancel(camp, manager, worker, token)` {#ccbcamptasksapi-cancel}

Perform the cancel operation on `CcbCampTasksApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `worker` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC worker handle.
    - `token` ([<code>CampTaskToken</code>](#camptasktoken)) — Exact active task token.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a cancelled or `refund_pending` CcbCampTaskSnapshot; recipe/upgrade escrow is never silently dropped.

<!-- ccb-lua-function:CcbCampTasksApi.claim -->
#### `CcbCampTasksApi.claim(camp, manager, worker, token, destination_holder)` {#ccbcamptasksapi-claim}

Perform the claim operation on `CcbCampTasksApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `worker` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact worker identity carried by the token; recoverable escrow may use a stale unloaded handle.
    - `token` ([<code>CampTaskToken</code>](#camptasktoken)) — Exact refund_pending or completed_unclaimed token.
    - `destination_holder` ([<code>CcbCampRecipeHolder</code>](#ccbcamprecipeholder)) — Explicit Character destination for recipe/upgrade escrow; all values must fit atomically.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a retired CcbCampTaskSnapshot after successful claim.

<!-- ccb-lua-function:CcbCampTasksApi.complete -->
#### `CcbCampTasksApi.complete(camp, manager, worker, token)` {#ccbcamptasksapi-complete}

Perform the complete operation on `CcbCampTasksApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `worker` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC worker handle.
    - `token` ([<code>CampTaskToken</code>](#camptasktoken)) — Exact due running task token.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a `completed_unclaimed` CcbCampTaskSnapshot for recipe_work or upgrade_work when escrow remains, or a completed snapshot otherwise.

<!-- ccb-lua-function:CcbCampTasksApi.create -->
#### `CcbCampTasksApi.create(camp, manager, worker, kind, descriptor)` {#ccbcamptasksapi-create}

Perform the create operation on `CcbCampTasksApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `worker` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC worker handle; no selected/current worker is used.
    - `kind` (<code>CcbCampTaskKind</code>) — Registered task kind; unsupported kinds fail closed.
    - `descriptor` (<code>CcbCampResourceWorkDescriptor|CcbCampRecipeWorkDescriptor|CcbCampUpgradeWorkDescriptor</code>, optional) — Required for typed task kinds; forbidden for `worker_reservation`.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a pending CcbCampTaskSnapshot with a CampTaskToken.

<!-- ccb-lua-function:CcbCampTasksApi.get -->
#### `CcbCampTasksApi.get(camp, manager, worker, token)` {#ccbcamptasksapi-get}

Perform the get operation on `CcbCampTasksApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `worker` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC worker handle.
    - `token` ([<code>CampTaskToken</code>](#camptasktoken)) — Exact task token bound to all three handles.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbCampTaskSnapshot.

<!-- ccb-lua-function:CcbCampTasksApi.page -->
#### `CcbCampTasksApi.page(camp, manager, worker, options)` {#ccbcamptasksapi-page}

Perform the page operation on `CcbCampTasksApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `worker` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC worker handle.
    - `options` (<code>table&lt;string, integer&gt;</code>, optional) — Bounded `offset` and `limit`.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbCampTaskPage.

<!-- ccb-lua-function:CcbCampTasksApi.recall -->
#### `CcbCampTasksApi.recall(camp, manager, worker, token)` {#ccbcamptasksapi-recall}

Perform the recall operation on `CcbCampTasksApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `worker` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC worker handle.
    - `token` ([<code>CampTaskToken</code>](#camptasktoken)) — Exact active task token.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a cancelled or `refund_pending` CcbCampTaskSnapshot; recipe/upgrade escrow is never silently dropped.

<!-- ccb-lua-function:CcbCampTasksApi.resolve -->
#### `CcbCampTasksApi.resolve(camp, manager, worker, token, destination_holder)` {#ccbcamptasksapi-resolve}

Perform the resolve operation on `CcbCampTasksApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `worker` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC worker handle.
    - `token` ([<code>CampTaskToken</code>](#camptasktoken)) — Exact task token bound to all three handles.
    - `destination_holder` ([<code>CcbCampRecipeHolder</code>](#ccbcamprecipeholder), optional) — Explicit Character destination for recipe/upgrade `refund_pending` or `completed_unclaimed` escrow; omitted means detached read only.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbCampTaskSnapshot.

<!-- ccb-lua-function:CcbCampTasksApi.retry -->
#### `CcbCampTasksApi.retry(camp, manager, worker, token, destination_holder)` {#ccbcamptasksapi-retry}

Perform the retry operation on `CcbCampTasksApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `worker` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact worker identity carried by the token; recoverable escrow may use a stale unloaded handle.
    - `token` ([<code>CampTaskToken</code>](#camptasktoken)) — Exact retryable refund_pending or completed_unclaimed token.
    - `destination_holder` ([<code>CcbCampRecipeHolder</code>](#ccbcamprecipeholder)) — Explicit fallback holder for recipe/upgrade escrow; failure keeps escrow and token intact.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a retired CcbCampTaskSnapshot after successful retry.

<!-- ccb-lua-function:CcbCampTasksApi.start -->
#### `CcbCampTasksApi.start(camp, manager, worker, token, requests_or_duration, duration_turns)` {#ccbcamptasksapi-start}

Perform the start operation on `CcbCampTasksApi`.

- **Parameters**
    - `camp` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live camp handle.
    - `manager` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC Character authorized for the camp.
    - `worker` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC worker handle.
    - `token` ([<code>CampTaskToken</code>](#camptasktoken)) — Exact pending task token.
    - `requests_or_duration` (<code>CcbCampRecipeItemRequest[]|integer</code>, optional) — Typed recipe/upgrade Item requests, or the existing duration integer for worker/resource tasks.
    - `duration_turns` (<code>integer</code>, optional) — Optional second duration; recipe/upgrade/resource descriptors must match it exactly.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a running CcbCampTaskSnapshot with task-owned escrow for recipe_work or upgrade_work.

### `ccb.services.missions` {#ccbmissionsapi}

<!-- ccb-lua-class:CcbMissionsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16885</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16885)

Data structure for ccb missions api.

**Functions & Methods (21):**

<!-- ccb-lua-function:CcbMissionsApi.abandon -->
#### `ccb.services.missions.abandon(owner, token)` {#ccbmissionsapi-abandon}

Perform the abandon operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar owner.
    - `token` ([<code>MissionToken</code>](#missiontoken)) — Exact mission-instance token.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbMissionMutation.

<!-- ccb-lua-function:CcbMissionsApi.active -->
#### `ccb.services.missions.active(owner, options)` {#ccbmissionsapi-active}

Perform the active operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character owner; results preserve native active-vector order.
    - `options` ([<code>CcbMissionActiveOptions</code>](#ccbmissionactiveoptions), optional) — `offset` and `limit`; continue through `has_more` to inspect every instance.
- **Returns**
    - [<code>CcbMissionActivePage</code>](#ccbmissionactivepage)

<!-- ccb-lua-function:CcbMissionsApi.assign -->
#### `ccb.services.missions.assign(owner, token)` {#ccbmissionsapi-assign}

Perform the assign operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Avatar or NPC owner.
    - `token` ([<code>MissionToken</code>](#missiontoken)) — Exact mission-instance token.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbMissionSnapshot.

<!-- ccb-lua-function:CcbMissionsApi.cancel -->
#### `ccb.services.missions.cancel(token)` {#ccbmissionsapi-cancel}

Perform the cancel operation on `CcbMissionsApi`.

- **Parameters**
    - `token` ([<code>MissionToken</code>](#missiontoken)) — Exact unassigned mission-instance token.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbMissionMutation.

<!-- ccb-lua-function:CcbMissionsApi.complete -->
#### `ccb.services.missions.complete(owner, token, force)` {#ccbmissionsapi-complete}

Perform the complete operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar owner.
    - `token` ([<code>MissionToken</code>](#missiontoken)) — Exact mission-instance token.
    - `force` (<code>boolean</code>, optional) — Explicit completion override.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbMissionMutation.

<!-- ccb-lua-function:CcbMissionsApi.definition -->
#### `ccb.services.missions.definition(id)` {#ccbmissionsapi-definition}

Perform the definition operation on `CcbMissionsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mission&gt;
- **Returns**
    - <code>table</code> — Detached mission definition.

<!-- ccb-lua-function:CcbMissionsApi.definitions -->
#### `ccb.services.missions.definitions(options)` {#ccbmissionsapi-definitions}

Perform the definitions operation on `CcbMissionsApi`.

- **Parameters**
    - `options` ([<code>CcbMissionQueryOptions</code>](#ccbmissionqueryoptions), optional) — `offset`, `limit`, and `status`; definitions are detached and bounded.
- **Returns**
    - <code>table</code>

<!-- ccb-lua-function:CcbMissionsApi.fail -->
#### `ccb.services.missions.fail(owner, token)` {#ccbmissionsapi-fail}

Perform the fail operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar owner.
    - `token` ([<code>MissionToken</code>](#missiontoken)) — Exact mission-instance token.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbMissionMutation.

<!-- ccb-lua-function:CcbMissionsApi.finish -->
#### `ccb.services.missions.finish(owner, token)` {#ccbmissionsapi-finish}

Perform the finish operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character owner.
    - `token` ([<code>MissionToken</code>](#missiontoken)) — Exact active mission instance.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbMissionMutation; wraps up without querying goal completion, like native finish_mission success.

<!-- ccb-lua-function:CcbMissionsApi.get -->
#### `ccb.services.missions.get(token)` {#ccbmissionsapi-get}

Perform the get operation on `CcbMissionsApi`.

- **Parameters**
    - `token` ([<code>MissionToken</code>](#missiontoken)) — Exact mission-instance token.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbMissionSnapshot.

<!-- ccb-lua-function:CcbMissionsApi.has_active -->
#### `ccb.services.missions.has_active(owner, id)` {#ccbmissionsapi-has_active}

Perform the has active operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Avatar or NPC owner.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mission&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean.

<!-- ccb-lua-function:CcbMissionsApi.is_complete -->
#### `ccb.services.missions.is_complete(owner, token, npc_id)` {#ccbmissionsapi-is_complete}

Perform the is complete operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar owner.
    - `token` ([<code>MissionToken</code>](#missiontoken)) — Exact mission-instance token.
    - `npc_id` (<code>integer</code>, optional) — Explicit mission-giver id used by the native goal check.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean.

<!-- ccb-lua-function:CcbMissionsApi.list -->
#### `ccb.services.missions.list(owner, options)` {#ccbmissionsapi-list}

Perform the list operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar owner; no ambient avatar is selected.
    - `options` ([<code>CcbMissionQueryOptions</code>](#ccbmissionqueryoptions), optional) — `offset`, `limit`, and `status`.
- **Returns**
    - [<code>CcbMissionPage</code>](#ccbmissionpage)

<!-- ccb-lua-function:CcbMissionsApi.random_definition -->
#### `ccb.services.missions.random_definition(origin, position)` {#ccbmissionsapi-random_definition}

Perform the random definition operation on `CcbMissionsApi`.

- **Parameters**
    - `origin` ([<code>GameEnum</code>](entrypoint-and-core.md#gameenum)) — GameEnum&lt;MissionOrigin&gt;
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute overmap-terrain position.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is GameId&lt;mission&gt;.

<!-- ccb-lua-function:CcbMissionsApi.reserve -->
#### `ccb.services.missions.reserve(id, npc_id)` {#ccbmissionsapi-reserve}

Perform the reserve operation on `CcbMissionsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;mission&gt;
    - `npc_id` (<code>integer</code>, optional) — Mission giver id, or nil when there is no giver.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a reserved CcbMissionSnapshot.

<!-- ccb-lua-function:CcbMissionsApi.reserve_random -->
#### `ccb.services.missions.reserve_random(origin, position, npc_id)` {#ccbmissionsapi-reserve_random}

Perform the reserve random operation on `CcbMissionsApi`.

- **Parameters**
    - `origin` ([<code>GameEnum</code>](entrypoint-and-core.md#gameenum)) — GameEnum&lt;MissionOrigin&gt;
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute overmap-terrain position.
    - `npc_id` (<code>integer</code>, optional) — Mission giver id, or nil when there is no giver.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a reserved CcbMissionSnapshot.

<!-- ccb-lua-function:CcbMissionsApi.select -->
#### `ccb.services.missions.select(owner, token)` {#ccbmissionsapi-select}

Perform the select operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar owner.
    - `token` ([<code>MissionToken</code>](#missiontoken)) — Exact mission-instance token.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbMissionSnapshot.

<!-- ccb-lua-function:CcbMissionsApi.selected -->
#### `ccb.services.missions.selected(owner)` {#ccbmissionsapi-selected}

Perform the selected operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar owner; no ambient current mission is selected.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the owner's selected mission snapshot.

<!-- ccb-lua-function:CcbMissionsApi.set_deadline -->
#### `ccb.services.missions.set_deadline(token, deadline)` {#ccbmissionsapi-set_deadline}

Perform the set deadline operation on `CcbMissionsApi`.

- **Parameters**
    - `token` ([<code>MissionToken</code>](#missiontoken)) — Exact mission-instance token.
    - `deadline` ([<code>TimePoint</code>](entrypoint-and-core.md#timepoint), optional) — Value for deadline.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbMissionMutation.

<!-- ccb-lua-function:CcbMissionsApi.set_target -->
#### `ccb.services.missions.set_target(owner, token, position)` {#ccbmissionsapi-set_target}

Perform the set target operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact Character holding the active mission.
    - `token` ([<code>MissionToken</code>](#missiontoken)) — Exact mission-instance token.
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute overmap-terrain target.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the assigned target position.

<!-- ccb-lua-function:CcbMissionsApi.step_complete -->
#### `ccb.services.missions.step_complete(owner, token, step)` {#ccbmissionsapi-step_complete}

Perform the step complete operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar owner.
    - `token` ([<code>MissionToken</code>](#missiontoken)) — Exact mission-instance token.
    - `step` (<code>integer</code>) — Bounded native step.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbMissionMutation.

### `ccb.services.interaction` {#ccbplatforminteractionapi}

<!-- ccb-lua-class:CcbPlatformInteractionApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13464</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13464)

Data structure for ccb platform interaction api.

**Functions & Methods (4):**

<!-- ccb-lua-function:CcbPlatformInteractionApi.choose -->
#### `ccb.services.interaction.choose(entries, options)` {#ccbplatforminteractionapi-choose}

In headless engine tests, required menus select the first enabled entry and optional menus cancel.

- **Parameters**
    - `entries` (<code>CcbPlatformInteractionChoice[]</code>) — Nonempty dense array, limited only by native int row indices.
    - `options` ([<code>CcbPlatformInteractionChoiceOptions</code>](#ccbplatforminteractionchoiceoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbPlatformInteractionChoiceResult</code>](#ccbplatforminteractionchoiceresult)

<!-- ccb-lua-function:CcbPlatformInteractionApi.confirm -->
#### `ccb.services.interaction.confirm(message)` {#ccbplatforminteractionapi-confirm}

Perform the confirm operation on `CcbPlatformInteractionApi`.

- **Parameters**
    - `message` (<code>string</code>) — Value for message.
- **Returns**
    - <code>boolean</code> — confirmed

<!-- ccb-lua-function:CcbPlatformInteractionApi.input_number -->
#### `ccb.services.interaction.input_number(description, default_value)` {#ccbplatforminteractionapi-input_number}

Perform the input number operation on `CcbPlatformInteractionApi`.

- **Parameters**
    - `description` (<code>string</code>) — Value for description.
    - `default_value` (<code>integer</code>) — Value for default value.
- **Returns**
    - [<code>PlatformInteractionNumberInputResult</code>](state-tasks-presentation.md#platforminteractionnumberinputresult) — result

<!-- ccb-lua-function:CcbPlatformInteractionApi.input_text -->
#### `ccb.services.interaction.input_text(title, options)` {#ccbplatforminteractionapi-input_text}

Requires an active writable callback. Providers run synchronously in label/help/identifier order and are not retained. Input length uses the native popup default, without an additional Platform quota.

- **Parameters**
    - `title` (<code>string|fun():string</code>) — Raw label or a provider evaluated once after popup construction. Empty, long and embedded-NUL strings pass through to native UI without an extra limit.
    - `options` ([<code>PlatformInteractionTextInputOptions</code>](state-tasks-presentation.md#platforminteractiontextinputoptions), optional) — Value for options.
- **Returns**
    - [<code>PlatformInteractionTextInputResult</code>](state-tasks-presentation.md#platforminteractiontextinputresult) — result

### `ccb.services.lore` {#ccbplatformloreapi}

<!-- ccb-lua-class:CcbPlatformLoreApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7648</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7648)

Data structure for ccb platform lore api.

**Functions & Methods (3):**

<!-- ccb-lua-function:CcbPlatformLoreApi.known_snippets -->
#### `ccb.services.lore.known_snippets()` {#ccbplatformloreapi-known_snippets}

Perform the known snippets operation on `CcbPlatformLoreApi`.

- **Parameters**
    - None
- **Returns**
    - <code>any</code>

<!-- ccb-lua-function:CcbPlatformLoreApi.knows_snippet -->
#### `ccb.services.lore.knows_snippet(id)` {#ccbplatformloreapi-knows_snippet}

Perform the knows snippet operation on `CcbPlatformLoreApi`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
- **Returns**
    - <code>any</code>

<!-- ccb-lua-function:CcbPlatformLoreApi.remember_snippet -->
#### `ccb.services.lore.remember_snippet(id)` {#ccbplatformloreapi-remember_snippet}

Perform the remember snippet operation on `CcbPlatformLoreApi`.

- **Parameters**
    - `id` (<code>string</code>) — Existing identified snippet ID or the native "null" sentinel.
- **Returns**
    - <code>boolean</code> — True if the avatar had not recorded the ID.

### `ccb.services.snippets` {#ccbplatformsnippetsapi}

<!-- ccb-lua-class:CcbPlatformSnippetsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7752</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7752)

Data structure for ccb platform snippets api.

**Functions & Methods (9):**

<!-- ccb-lua-function:CcbPlatformSnippetsApi.expand -->
#### `ccb.services.snippets.expand(text)` {#ccbplatformsnippetsapi-expand}

Perform the expand operation on `CcbPlatformSnippetsApi`.

- **Parameters**
    - `text` (<code>string</code>) — Value for text.
- **Returns**
    - <code>any</code>

<!-- ccb-lua-function:CcbPlatformSnippetsApi.get -->
#### `ccb.services.snippets.get(id)` {#ccbplatformsnippetsapi-get}

Perform the get operation on `CcbPlatformSnippetsApi`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
- **Returns**
    - <code>any</code>

<!-- ccb-lua-function:CcbPlatformSnippetsApi.has -->
#### `ccb.services.snippets.has(id)` {#ccbplatformsnippetsapi-has}

Perform the has operation on `CcbPlatformSnippetsApi`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
- **Returns**
    - <code>any</code>

<!-- ccb-lua-function:CcbPlatformSnippetsApi.has_category -->
#### `ccb.services.snippets.has_category(category)` {#ccbplatformsnippetsapi-has_category}

Perform the has category operation on `CcbPlatformSnippetsApi`.

- **Parameters**
    - `category` (<code>string</code>) — Value for category.
- **Returns**
    - <code>any</code>

<!-- ccb-lua-function:CcbPlatformSnippetsApi.native_expand -->
#### `ccb.services.snippets.native_expand(text)` {#ccbplatformsnippetsapi-native_expand}

Recursively expand native snippet tags with the shared native RNG during a live runtime callback.

- **Parameters**
    - `text` (<code>string</code>) — Input text. Dialogue tags are left for the appropriate context to expand.
- **Returns**
    - <code>string</code>

<!-- ccb-lua-function:CcbPlatformSnippetsApi.native_random -->
#### `ccb.services.snippets.native_random(category)` {#ccbplatformsnippetsapi-native_random}

Select and recursively expand a category with the game's shared native RNG. Available only in live runtime callbacks. Dialogue tags are left for text.expand_for.

- **Parameters**
    - `category` (<code>string</code>) — Native category id, without extra byte limits.
- **Returns**
    - <code>string|nil</code> — Localized expanded text; nil for a missing or empty category.

<!-- ccb-lua-function:CcbPlatformSnippetsApi.native_random_id -->
#### `ccb.services.snippets.native_random_id(category)` {#ccbplatformsnippetsapi-native_random_id}

Select an identified snippet using the shared native RNG during a live runtime callback.

- **Parameters**
    - `category` (<code>string</code>) — Native snippet category.
- **Returns**
    - <code>string</code> — Identified snippet ID, or the native "null" sentinel when none can be selected.

<!-- ccb-lua-function:CcbPlatformSnippetsApi.random -->
#### `ccb.services.snippets.random(category)` {#ccbplatformsnippetsapi-random}

Perform the random operation on `CcbPlatformSnippetsApi`.

- **Parameters**
    - `category` (<code>string</code>) — Value for category.
- **Returns**
    - <code>any</code>

<!-- ccb-lua-function:CcbPlatformSnippetsApi.random_named -->
#### `ccb.services.snippets.random_named(category)` {#ccbplatformsnippetsapi-random_named}

Perform the random named operation on `CcbPlatformSnippetsApi`.

- **Parameters**
    - `category` (<code>string</code>) — Value for category.
- **Returns**
    - <code>any</code>

### `ccb.services.text` {#ccbplatformtextapi}

<!-- ccb-lua-class:CcbPlatformTextApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7787</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7787)

Data structure for ccb platform text api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbPlatformTextApi.expand_for -->
#### `ccb.services.text.expand_for(text, speaker_handle, interlocutor_handle, item_id, context, fallback_to_avatar)` {#ccbplatformtextapi-expand_for}

Perform the expand for operation on `CcbPlatformTextApi`.

- **Parameters**
    - `text` (<code>string</code>) — Raw native text to expand through snippet and dialogue tags; empty, long and embedded-NUL strings are preserved without an extra byte limit.
    - `speaker_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle), optional) — Exact native dialogue alpha/speaker; nil requires fallback_to_avatar=true.
    - `interlocutor_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle), optional) — Exact native dialogue beta/interlocutor; nil means no beta.
    - `item_id` (<code>string</code>, optional) — Raw native item ID for item tags; omitted or empty means the native null ID. Registration and diagnostics remain with the native parser.
    - `context` (<code>table&lt;string,any&gt;</code>, optional) — Copied dialogue variables: raw string keys; strings, numbers, booleans as native 1/0, NullValue, absolute map-square TripointCoord, and dense arrays. Arrays may share children but cannot contain cycles. No extra text/tree byte, node or depth quota is imposed; input is not mutated.
    - `fallback_to_avatar` (<code>boolean</code>, optional) — Default false; true expands tags for missing participants through the current avatar while keeping them absent in the copied dialogue. Present invalid handles still fail and are never replaced by the avatar.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is expanded text; snippets and dialogue tags use the native text parser once with the shared native RNG.

## Option & Snapshot Tables (79)

#### `CampBlueprintNeeds` {#campblueprintneeds}

<!-- ccb-lua-class:CampBlueprintNeeds -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2039</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2039)

Data structure for camp blueprint needs.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>duration_moves?</code> | <code>integer</code> | Explicit build duration added to the root recipe duration. |
| <code>skills?</code> | <code>table&lt;string, integer&gt;</code> | Explicit skill levels merged with the root requirements. |
| <code>components?</code> | <code>RecipeComponentAlternative[][]</code> | Ordered groups of interchangeable components. |
| <code>tools?</code> | <code>RecipeToolAlternative[][]</code> | Ordered groups of interchangeable tools. |
| <code>qualities?</code> | <code>RequirementQualityAlternative[][]</code> | Ordered groups of interchangeable tool qualities. |

#### `CampBlueprintOptions` {#campblueprintoptions}

<!-- ccb-lua-class:CampBlueprintOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2046</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2046)

Data structure for camp blueprint options.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>update</code> | <code>string</code> | Native update-mapgen ID applied by camp construction. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Name of the upgrade. |
| <code>resources?</code> | <code>string[]</code> | Item IDs available after completion. |
| <code>provides?</code> | <code>CampBlueprintToken[]</code> | Capabilities added by the upgrade. |
| <code>requires?</code> | <code>CampBlueprintToken[]</code> | Capabilities required before starting the upgrade. |
| <code>excludes?</code> | <code>CampBlueprintToken[]</code> | Capabilities that prevent this upgrade. |
| <code>parameter_labels?</code> | <code>table&lt;string, table&lt;string, string&#124;LocalizedText&gt;&gt;</code> | Labels by mapgen parameter and parameter value. |
| <code>needs?</code> | [<code>CampBlueprintNeeds</code>](#campblueprintneeds) | Explicit build requirements. Omit to allow native calculation. |
| <code>check_needs?</code> | <code>boolean</code> | Use native mapgen requirement calculation or validation; defaults to true. |

#### `CampBlueprintToken` {#campblueprinttoken}

<!-- ccb-lua-class:CampBlueprintToken -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2035</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2035)

Data structure for camp blueprint token.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Native camp capability or upgrade ID. |
| <code>amount?</code> | <code>integer</code> | Positive contribution or required amount; defaults to one. |

#### `CampExpansionToken` {#campexpansiontoken}

<!-- ccb-lua-class:CampExpansionToken -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14138</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14138)

Data structure for camp expansion token.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>expansion_id</code> | <code>integer</code> | Stable Platform expansion identity; never reused. |
| <code>identity_generation</code> | <code>integer</code> | Retired when the expansion is removed, replaced, or its camp owner changes. |
| <code>runtime_generation</code> | <code>integer</code> | Runtime generation bound at issuance. |
| <code>world_generation</code> | <code>integer</code> | World generation bound at issuance. |
| <code>camp_stable_id</code> | <code>integer</code> | Stable owning camp identity. |
| <code>camp_identity_generation</code> | <code>integer</code> | Owning camp generation bound at issuance. |
| <code>owner_faction</code> | <code>string</code> | Stable faction id snapshot; owner changes stale the token. |
| <code>is_valid</code> | <code>fun(self: CampExpansionToken): boolean</code> | False after expansion/camp/owner/runtime/world retirement. |

#### `CampMigrationOptions` {#campmigrationoptions}

<!-- ccb-lua-class:CampMigrationOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:8093</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8093)

Data structure for camp migration options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>terrain</code> | <code>string</code> | Legacy overmap terrain that should have a camp. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Camp name without a context or plural. |
| <code>faction</code> | <code>string</code> | Owner of the migrated camp. |

#### `CampTaskToken` {#camptasktoken}

<!-- ccb-lua-class:CampTaskToken -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14273</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14273)

Data structure for camp task token.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>integer</code> | Stable persisted Platform task id. |
| <code>identity_generation</code> | <code>integer</code> | Task generation; terminal transitions retire the previous token. |
| <code>runtime_generation</code> | <code>integer</code> | Lua runtime generation bound to this token. |
| <code>world_generation</code> | <code>integer</code> | World generation bound to this token. |
| <code>camp_stable_id</code> | <code>integer</code> | Persisted camp identity bound to this token. |
| <code>camp_identity_generation</code> | <code>integer</code> | Camp identity generation bound to this token. |
| <code>manager_stable_id</code> | <code>integer</code> | Explicit manager Character identity. |
| <code>worker_stable_id</code> | <code>integer</code> | Explicit worker NPC identity. |
| <code>manager_identity_generation</code> | <code>integer</code> | Persisted manager identity generation, or zero for the avatar. |
| <code>worker_identity_generation</code> | <code>integer</code> | Persisted worker identity generation. |
| <code>is_valid</code> | <code>fun(self: CampTaskToken): boolean</code> | False after runtime/world/camp/actor/task retirement. |

#### `CcbCampCreateOptions` {#ccbcampcreateoptions}

<!-- ccb-lua-class:CcbCampCreateOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14517</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14517)

Data structure for ccb camp create options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>type</code> | <code>string</code> | Valid Platform camp type used to initialize the camp's base domain. |

#### `CcbCampExpansionDirection` {#ccbcampexpansiondirection}

<!-- ccb-lua-class:CcbCampExpansionDirection -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14402</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14402)

Data structure for ccb camp expansion direction.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>x</code> | <code>integer</code> | Relative OMT x direction in -1..1. |
| <code>y</code> | <code>integer</code> | Relative OMT y direction in -1..1. |

#### `CcbCampExpansionPage` {#ccbcampexpansionpage}

<!-- ccb-lua-class:CcbCampExpansionPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14423</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14423)

Data structure for ccb camp expansion page.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>camp</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact owning camp handle. |
| <code>items</code> | <code>CcbCampExpansionSnapshot[]</code> | Bounded expansion snapshots ordered by stable id. |
| <code>total</code> | <code>integer</code> | Total current expansions for this exact camp. |
| <code>offset</code> | <code>integer</code> | Explicit page offset. |
| <code>limit</code> | <code>integer</code> | Effective bounded page limit. |
| <code>returned</code> | <code>integer</code> | Number of snapshots in this page. |
| <code>complete</code> | <code>boolean</code> | True only when all expansions were returned. |
| <code>truncated</code> | <code>boolean</code> | True when the explicit page limit capped the result. |

#### `CcbCampExpansionPageOptions` {#ccbcampexpansionpageoptions}

<!-- ccb-lua-class:CcbCampExpansionPageOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14419</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14419)

Data structure for ccb camp expansion page options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Explicit page offset, from 0 through 1000000. |
| <code>limit?</code> | <code>integer</code> | Maximum returned expansions, from 0 through 256. |

#### `CcbCampExpansionSnapshot` {#ccbcampexpansionsnapshot}

<!-- ccb-lua-class:CcbCampExpansionSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14406</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14406)

Data structure for ccb camp expansion snapshot.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>token</code> | [<code>CampExpansionToken</code>](#campexpansiontoken) | Exact expansion token. |
| <code>expansion_id</code> | <code>integer</code> | Stable expansion identity. |
| <code>identity_generation</code> | <code>integer</code> | Current expansion generation. |
| <code>camp</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact owning camp handle. |
| <code>camp_stable_id</code> | <code>integer</code> | Stable owning camp identity. |
| <code>direction</code> | [<code>CcbCampExpansionDirection</code>](#ccbcampexpansiondirection) | Detached relative direction. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute OMT position. |
| <code>type</code> | <code>string</code> | Stable Platform expansion type. |
| <code>name</code> | <code>string</code> | Detached expansion name. |
| <code>owner?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | Faction owner snapshot. |
| <code>work_in_progress</code> | <code>boolean</code> | True when legacy/native expansion work occupies this identity. |

#### `CcbCampFoodMutation` {#ccbcampfoodmutation}

<!-- ccb-lua-class:CcbCampFoodMutation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14114</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14114)

Data structure for ccb camp food mutation.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>camp</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact camp handle used for the mutation. |
| <code>before_kcal</code> | <code>integer</code> | Food supply before the operation. |
| <code>after_kcal</code> | <code>integer</code> | Food supply after the operation. |
| <code>amount_kcal</code> | <code>integer</code> | Applied bounded quantity. |
| <code>added</code> | <code>boolean</code> | True for an add operation. |
| <code>consumed</code> | <code>boolean</code> | True for a consume operation. |
| <code>changed</code> | <code>boolean</code> | Whether the native calorie value changed. |

#### `CcbCampFoodSnapshot` {#ccbcampfoodsnapshot}

<!-- ccb-lua-class:CcbCampFoodSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14069</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14069)

Data structure for ccb camp food snapshot.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kcal</code> | <code>integer</code> | Current owner-faction food supply in kilocalories. |
| <code>consumes_food</code> | <code>boolean</code> | Whether the owner has a finite consumable food supply. |

#### `CcbCampListOptions` {#ccbcamplistoptions}

<!-- ccb-lua-class:CcbCampListOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14485</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14485)

Data structure for ccb camp list options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius_omt?</code> | <code>integer</code> | Explicit query radius around the supplied absolute OMT center, from 0 through 360. |
| <code>limit?</code> | <code>integer</code> | Maximum returned snapshots, from 0 through 256. |

#### `CcbCampListPage` {#ccbcamplistpage}

<!-- ccb-lua-class:CcbCampListPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14501</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14501)

Data structure for ccb camp list page.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbCampSnapshot[]</code> | Bounded explicit-center query results. |
| <code>center</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute overmap-terrain query center. |
| <code>radius_omt</code> | <code>integer</code> | Effective query radius. |
| <code>returned</code> | <code>integer</code> | Number of snapshots in this page. |
| <code>limit</code> | <code>integer</code> | Effective page limit. |
| <code>complete</code> | <code>boolean</code> | True only when the explicit query was not capped by limit. |

#### `CcbCampRecipeEscrowItemSnapshot` {#ccbcamprecipeescrowitemsnapshot}

<!-- ccb-lua-class:CcbCampRecipeEscrowItemSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14249</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14249)

Data structure for ccb camp recipe escrow item snapshot.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>uid</code> | <code>integer</code> | Stable Item UID; display-only and never a lookup key. |
| <code>identity_generation</code> | <code>integer</code> | Item identity generation captured at staging. |
| <code>charges</code> | <code>integer</code> | Exact detached charge count. |
| <code>tool</code> | <code>boolean</code> | Whether this value is retained as a non-consumable tool. |
| <code>valid</code> | <code>boolean</code> | Whether the serialized detached value passed snapshot decoding. |
| <code>item?</code> | <code>table&lt;string, any&gt;</code> | Bounded detached Item snapshot when valid. |
| <code>error?</code> | <code>string</code> | Diagnostic when the detached value is invalid. |
| <code>source_holder</code> | [<code>CcbCampRecipeHolderSnapshot</code>](#ccbcamprecipeholdersnapshot) | Original explicit holder identity. |

#### `CcbCampRecipeEscrowPage` {#ccbcamprecipeescrowpage}

<!-- ccb-lua-class:CcbCampRecipeEscrowPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14259</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14259)

Data structure for ccb camp recipe escrow page.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbCampRecipeEscrowItemSnapshot[]</code> | Dense bounded detached recipe/upgrade escrow values. |
| <code>total</code> | <code>integer</code> | Number of values in the task-owned escrow. |
| <code>returned</code> | <code>integer</code> | Number of values returned in this page. |
| <code>limit</code> | <code>integer</code> | Fixed bounded escrow page limit. |
| <code>complete</code> | <code>boolean</code> | Always true for the bounded task escrow snapshot. |
| <code>truncated</code> | <code>boolean</code> | Always false when the escrow bound is respected. |

#### `CcbCampRecipeHolder` {#ccbcamprecipeholder}

<!-- ccb-lua-class:CcbCampRecipeHolder -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14163</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14163)

Data structure for ccb camp recipe holder.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;</code> | Exact holder kind accepted by recipe_work and upgrade_work. |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact avatar or NPC Character handle owning the slot. |
| <code>slot</code> | <code>&#x27;inventory&#x27;&#124;&#x27;worn&#x27;&#124;&#x27;wielded&#x27;</code> | Explicit Character slot; no current-item fallback. |

#### `CcbCampRecipeHolderSnapshot` {#ccbcamprecipeholdersnapshot}

<!-- ccb-lua-class:CcbCampRecipeHolderSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14243</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14243)

Data structure for ccb camp recipe holder snapshot.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;</code> | Configuration field for kind. |
| <code>character_id</code> | <code>integer</code> | Stable Character id recorded in the task descriptor. |
| <code>identity_generation</code> | <code>integer</code> | Character identity generation recorded at binding time. |
| <code>slot</code> | <code>&#x27;inventory&#x27;&#124;&#x27;worn&#x27;&#124;&#x27;wielded&#x27;</code> | Configuration field for slot. |

#### `CcbCampRecipeItemRequest` {#ccbcamprecipeitemrequest}

<!-- ccb-lua-class:CcbCampRecipeItemRequest -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14237</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14237)

Data structure for ccb camp recipe item request.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>item</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact generation-safe Item handle to escrow. |
| <code>source_holder</code> | [<code>CcbCampRecipeHolder</code>](#ccbcamprecipeholder) | Exact holder containing `item` at start. |
| <code>quantity</code> | <code>integer</code> | Exact whole-item or charge quantity. |
| <code>tool</code> | <code>boolean</code> | True only for a complete owning tool Item; tools remain escrowed until claim. |

#### `CcbCampRecipeWorkDescriptor` {#ccbcamprecipeworkdescriptor}

<!-- ccb-lua-class:CcbCampRecipeWorkDescriptor -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14168</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14168)

Data structure for ccb camp recipe work descriptor.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>recipe_id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;recipe&gt; concrete craftable recipe. |
| <code>batch</code> | <code>integer</code> | Positive bounded recipe batch. |
| <code>duration_turns</code> | <code>integer</code> | Positive bounded duration matching the authoritative recipe. |
| <code>source_holders</code> | <code>CcbCampRecipeHolder[]</code> | Dense explicit source-holder descriptors. |
| <code>destination_holder</code> | [<code>CcbCampRecipeHolder</code>](#ccbcamprecipeholder) | Explicit Character inventory holder for outputs. |

#### `CcbCampRecipeWorkSnapshot` {#ccbcamprecipeworksnapshot}

<!-- ccb-lua-class:CcbCampRecipeWorkSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14205</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14205)

Data structure for ccb camp recipe work snapshot.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>recipe_id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;recipe&gt; recorded concrete recipe id. |
| <code>batch</code> | <code>integer</code> | Persisted recipe batch. |
| <code>duration_turns</code> | <code>integer</code> | Persisted authoritative duration. |
| <code>source_holders</code> | <code>CcbCampRecipeHolderSnapshot[]</code> | Detached source-holder identities. |
| <code>destination_holder</code> | [<code>CcbCampRecipeHolderSnapshot</code>](#ccbcamprecipeholdersnapshot) | Detached output-holder identity. |

#### `CcbCampResourceChange` {#ccbcampresourcechange}

<!-- ccb-lua-class:CcbCampResourceChange -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14065</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14065)

Data structure for ccb camp resource change.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;item&gt; Existing camp resource fake id; vector indexes are not accepted. |
| <code>delta</code> | <code>integer</code> | Positive adds and negative consumes; the whole batch is preflighted. |

#### `CcbCampResourceEntry` {#ccbcampresourceentry}

<!-- ccb-lua-class:CcbCampResourceEntry -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14059</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14059)

Data structure for ccb camp resource entry.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;item&gt; fake resource id; it is unique within this camp. |
| <code>ammo_id?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;item&gt; Native charge id when the resource has one. |
| <code>available</code> | <code>integer</code> | Current available native charges. |
| <code>consumed</code> | <code>integer</code> | Native consumption bookkeeping value. |

#### `CcbCampResourcePage` {#ccbcampresourcepage}

<!-- ccb-lua-class:CcbCampResourcePage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14073</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14073)

Data structure for ccb camp resource page.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>camp</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact camp handle used for the snapshot. |
| <code>resources</code> | <code>CcbCampResourceEntry[]</code> | Semantically unique camp resources. |
| <code>food</code> | [<code>CcbCampFoodSnapshot</code>](#ccbcampfoodsnapshot) | Real food supply of the camp owner faction. |
| <code>total</code> | <code>integer</code> | Number of unique resource keys. |
| <code>offset</code> | <code>integer</code> | Explicit resource-page offset. |
| <code>limit</code> | <code>integer</code> | Effective bounded page limit. |
| <code>returned</code> | <code>integer</code> | Number of entries in this page. |
| <code>complete</code> | <code>boolean</code> | True when the unique resource list was exhausted. |
| <code>truncated</code> | <code>boolean</code> | True when the page limit capped the list. |

#### `CcbCampResourceWorkChange` {#ccbcampresourceworkchange}

<!-- ccb-lua-class:CcbCampResourceWorkChange -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14152</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14152)

Data structure for ccb camp resource work change.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;item&gt; Existing camp resource fake id. |
| <code>amount</code> | <code>integer</code> | Positive bounded amount; duplicate keys are rejected. |

#### `CcbCampResourceWorkDescriptor` {#ccbcampresourceworkdescriptor}

<!-- ccb-lua-class:CcbCampResourceWorkDescriptor -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14156</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14156)

Data structure for ccb camp resource work descriptor.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>resource_inputs?</code> | <code>CcbCampResourceWorkChange[]</code> | Explicit resource inputs reserved at start. |
| <code>resource_outputs?</code> | <code>CcbCampResourceWorkChange[]</code> | Explicit resource outputs applied at completion. |
| <code>food_input_kcal?</code> | <code>integer</code> | Optional owner-faction food input reserved at start. |
| <code>food_output_kcal?</code> | <code>integer</code> | Optional owner-faction food output applied at completion. |
| <code>duration_turns</code> | <code>integer</code> | Positive bounded task duration; persisted with the task. |

#### `CcbCampSnapshot` {#ccbcampsnapshot}

<!-- ccb-lua-class:CcbCampSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14489</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14489)

Data structure for ccb camp snapshot.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact generation-safe camp handle. Position is a detached snapshot, never an identity lookup key. |
| <code>stable_id</code> | <code>integer</code> | Persisted stable camp identity. |
| <code>identity_generation</code> | <code>integer</code> | Camp identity generation for this handle. |
| <code>name</code> | <code>string</code> | Detached camp name. |
| <code>board_name</code> | <code>string</code> | Detached bulletin-board name. |
| <code>valid</code> | <code>boolean</code> | False when the native camp is not usable. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute overmap-terrain position snapshot. |
| <code>board_position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute map-square board position snapshot. |
| <code>owner?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | Camp owner faction, when present. |
| <code>assigned_worker_count</code> | <code>integer</code> | Current exact worker count snapshot. |

#### `CcbCampStorageTile` {#ccbcampstoragetile}

<!-- ccb-lua-class:CcbCampStorageTile -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14462</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14462)

Data structure for ccb camp storage tile.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>holder</code> | [<code>CcbItemHolder</code>](services-items.md#ccbitemholder) | Explicit `map_tile` holder for services.items.page/transfer. |

#### `CcbCampStorageTilePage` {#ccbcampstoragetilepage}

<!-- ccb-lua-class:CcbCampStorageTilePage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14465</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14465)

Data structure for ccb camp storage tile page.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>camp</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact camp handle used for the query. |
| <code>items</code> | <code>CcbCampStorageTile[]</code> | Bounded, sorted storage holders. |
| <code>total</code> | <code>integer</code> | Number of stored camp storage tiles. |
| <code>offset</code> | <code>integer</code> | Explicit page offset. |
| <code>limit</code> | <code>integer</code> | Effective bounded page limit. |
| <code>returned</code> | <code>integer</code> | Number of holders in this page. |
| <code>complete</code> | <code>boolean</code> | True when all stored holders were returned. |
| <code>truncated</code> | <code>boolean</code> | True when the page limit capped the holders. |
| <code>page_api</code> | <code>string</code> | Always `services.items.page` for exact item traversal. |

#### `CcbCampTaskPage` {#ccbcamptaskpage}

<!-- ccb-lua-class:CcbCampTaskPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14311</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14311)

Data structure for ccb camp task page.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>camp</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact camp handle used for the query. |
| <code>manager</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact manager handle used for the query. |
| <code>worker</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact worker handle used for the query. |
| <code>tasks</code> | <code>CcbCampTaskSnapshot[]</code> | Bounded records for the exact worker. |
| <code>total</code> | <code>integer</code> | Number of matching persisted task records. |
| <code>offset</code> | <code>integer</code> | Explicit task-page offset. |
| <code>limit</code> | <code>integer</code> | Effective bounded page limit. |
| <code>returned</code> | <code>integer</code> | Number of records in this page. |
| <code>complete</code> | <code>boolean</code> | True when all matching records were returned. |
| <code>truncated</code> | <code>boolean</code> | True when the page limit capped the records. |

#### `CcbCampTaskReservation` {#ccbcamptaskreservation}

<!-- ccb-lua-class:CcbCampTaskReservation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14267)

Data structure for ccb camp task reservation.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>resources</code> | <code>CcbCampResourceWorkChange[]</code> | Detached resource input liability currently held by the task. |
| <code>food_kcal</code> | <code>integer</code> | Detached owner-faction food liability currently held by the task. |
| <code>active</code> | <code>boolean</code> | True only while a reservation is held by a running task. |
| <code>discarded</code> | <code>boolean</code> | True when a terminal lifecycle boundary could not safely refund the liability. |

#### `CcbCampTaskSnapshot` {#ccbcamptasksnapshot}

<!-- ccb-lua-class:CcbCampTaskSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14286</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14286)

Data structure for ccb camp task snapshot.

**Fields (23):**

| Field | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>integer</code> | Stable persisted Platform task id. |
| <code>identity_generation</code> | <code>integer</code> | Current task generation. |
| <code>camp</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact camp handle. |
| <code>owner?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;faction&gt; owner recorded at task creation. |
| <code>manager</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact manager handle recorded by the task. |
| <code>worker</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact worker NPC handle recorded by the task. |
| <code>kind</code> | <code>CcbCampTaskKind</code> | Registered Platform task kind. |
| <code>parameter_schema</code> | <code>string</code> | Internal schema tag; no raw JSON or legacy object is accepted. |
| <code>resource_work?</code> | [<code>CcbCampResourceWorkDescriptor</code>](#ccbcampresourceworkdescriptor) | Typed descriptor for the resource_work kind. |
| <code>recipe_work?</code> | [<code>CcbCampRecipeWorkSnapshot</code>](#ccbcamprecipeworksnapshot) | Detached descriptor snapshot for the recipe_work kind. |
| <code>upgrade_work?</code> | [<code>CcbCampUpgradeWorkSnapshot</code>](#ccbcampupgradeworksnapshot) | Detached descriptor snapshot for the upgrade_work kind. |
| <code>recipe_escrow?</code> | [<code>CcbCampRecipeEscrowPage</code>](#ccbcamprecipeescrowpage) | Detached task-owned recipe/upgrade Item escrow; present while running, refund_pending, or completed_unclaimed; no ItemHandle is exposed here. |
| <code>recipe_commit_marker</code> | <code>integer</code> | Non-zero after one committed authoritative settlement; zero before settlement/refund. |
| <code>upgrade_commit_marker</code> | <code>integer</code> | Non-zero after one committed upgrade mapgen/metadata settlement; zero before settlement/refund. |
| <code>upgrade_applying_marker</code> | <code>integer</code> | Non-zero only while an upgrade mapgen transaction is in flight; unknown recovery states are never replayed. |
| <code>recipe_recovery_required</code> | <code>boolean</code> | True only for an isolated recipe/upgrade save record requiring explicit refund recovery. |
| <code>reservation</code> | [<code>CcbCampTaskReservation</code>](#ccbcamptaskreservation) | Detached task-owned reservation ledger. |
| <code>state</code> | <code>CcbCampTaskState</code> | `refund_pending` and `completed_unclaimed` retain escrow for explicit resolve/claim/retry. |
| <code>started_at</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | before_time_starts while pending. |
| <code>due_at</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | before_time_starts while pending. |
| <code>finished_at?</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | Present for completed/cancelled records. |
| <code>reservation_active</code> | <code>boolean</code> | True only while the exact worker is reserved. |
| <code>token?</code> | [<code>CampTaskToken</code>](#camptasktoken) | Present for pending/running/recoverable escrow records; retired after claim. |

#### `CcbCampUpgradeCoreTarget` {#ccbcampupgradecoretarget}

<!-- ccb-lua-class:CcbCampUpgradeCoreTarget -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14181</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14181)

Data structure for ccb camp upgrade core target.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;camp_core&#x27;</code> | Exact camp-core target discriminator. |
| <code>generation</code> | <code>integer</code> | Exact camp-core upgrade generation captured before start. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Exact absolute overmap-terrain target position. |
| <code>terrain</code> | <code>string</code> | Exact currently authoritative target terrain. |
| <code>mapgen_args</code> | <code>CcbCampUpgradeMapgenArguments</code> | Authoritative blueprint mapgen arguments. |

#### `CcbCampUpgradeCoreTargetSnapshot` {#ccbcampupgradecoretargetsnapshot}

<!-- ccb-lua-class:CcbCampUpgradeCoreTargetSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14212</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14212)

Data structure for ccb camp upgrade core target snapshot.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;camp_core&#x27;</code> | Configuration field for kind. |
| <code>generation</code> | <code>integer</code> | Exact camp-core generation recorded in the task. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Exact absolute overmap-terrain target position. |
| <code>terrain</code> | <code>string</code> | Exact expected pre-upgrade terrain. |
| <code>mapgen_args</code> | <code>CcbCampUpgradeMapgenArguments</code> | Detached authoritative blueprint arguments. |

#### `CcbCampUpgradeExpansionTarget` {#ccbcampupgradeexpansiontarget}

<!-- ccb-lua-class:CcbCampUpgradeExpansionTarget -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14188</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14188)

Data structure for ccb camp upgrade expansion target.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;expansion&#x27;</code> | Exact expansion target discriminator. |
| <code>expansion</code> | [<code>CampExpansionToken</code>](#campexpansiontoken) | Exact expansion token; no current/nearest lookup is performed. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Exact absolute overmap-terrain target position. |
| <code>terrain</code> | <code>string</code> | Exact currently authoritative target terrain. |
| <code>mapgen_args</code> | <code>CcbCampUpgradeMapgenArguments</code> | Authoritative blueprint mapgen arguments. |

#### `CcbCampUpgradeExpansionTargetSnapshot` {#ccbcampupgradeexpansiontargetsnapshot}

<!-- ccb-lua-class:CcbCampUpgradeExpansionTargetSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14219</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14219)

Data structure for ccb camp upgrade expansion target snapshot.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;expansion&#x27;</code> | Configuration field for kind. |
| <code>expansion_id</code> | <code>integer</code> | Stable expansion identity recorded in the task. |
| <code>expansion_generation</code> | <code>integer</code> | Expansion identity generation recorded in the task. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Exact absolute overmap-terrain target position. |
| <code>terrain</code> | <code>string</code> | Exact expected pre-upgrade terrain. |
| <code>mapgen_args</code> | <code>CcbCampUpgradeMapgenArguments</code> | Detached authoritative blueprint arguments. |

#### `CcbCampUpgradeMapgenArgument` {#ccbcampupgrademapgenargument}

<!-- ccb-lua-class:CcbCampUpgradeMapgenArgument -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14175</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14175)

Data structure for ccb camp upgrade mapgen argument.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>type</code> | <code>&#x27;int&#x27;&#124;&#x27;bool&#x27;&#124;&#x27;string&#x27;</code> | Detached primitive mapgen argument type. |
| <code>value</code> | <code>integer&#124;boolean&#124;string</code> | Detached primitive mapgen argument value. |

#### `CcbCampUpgradeWorkDescriptor` {#ccbcampupgradeworkdescriptor}

<!-- ccb-lua-class:CcbCampUpgradeWorkDescriptor -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14197</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14197)

Data structure for ccb camp upgrade work descriptor.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>upgrade_id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;recipe&gt; concrete blueprint result recipe. |
| <code>blueprint_id</code> | <code>string</code> | Exact update-mapgen blueprint id matching the recipe. |
| <code>target</code> | <code>CcbCampUpgradeTarget</code> | Exact camp-core or ExpansionToken target. |
| <code>duration_turns</code> | <code>integer</code> | Positive bounded duration matching the authoritative blueprint requirement. |
| <code>source_holders</code> | <code>CcbCampRecipeHolder[]</code> | Dense explicit source-holder descriptors. |
| <code>destination_holder</code> | [<code>CcbCampRecipeHolder</code>](#ccbcamprecipeholder) | Explicit Character inventory destination for retained/refunded values. |

#### `CcbCampUpgradeWorkSnapshot` {#ccbcampupgradeworksnapshot}

<!-- ccb-lua-class:CcbCampUpgradeWorkSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14229</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14229)

Data structure for ccb camp upgrade work snapshot.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>upgrade_id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;recipe&gt; recorded blueprint result recipe. |
| <code>blueprint_id</code> | <code>string</code> | Recorded update-mapgen blueprint id. |
| <code>target</code> | <code>CcbCampUpgradeTargetSnapshot</code> | Detached exact target identity. |
| <code>duration_turns</code> | <code>integer</code> | Persisted authoritative duration. |
| <code>source_holders</code> | <code>CcbCampRecipeHolderSnapshot[]</code> | Detached source-holder identities. |
| <code>destination_holder</code> | [<code>CcbCampRecipeHolderSnapshot</code>](#ccbcamprecipeholdersnapshot) | Detached refund/output-holder identity. |

#### `CcbFactionPage` {#ccbfactionpage}

<!-- ccb-lua-class:CcbFactionPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17008</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17008)

Data structure for ccb faction page.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbFactionSnapshot[]</code> | Array list for items. |
| <code>offset</code> | <code>integer</code> | Integer value for offset. |
| <code>limit</code> | <code>integer</code> | Integer value for limit. |
| <code>total</code> | <code>integer</code> | Integer value for total. |
| <code>returned</code> | <code>integer</code> | Integer value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |

#### `CcbFactionPolicy` {#ccbfactionpolicy}

<!-- ccb-lua-class:CcbFactionPolicy -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16988</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16988)

Data structure for ccb faction policy.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>consumes_food</code> | <code>boolean</code> | Boolean flag for consumes food. |
| <code>lone_wolf</code> | <code>boolean</code> | Boolean flag for lone wolf. |
| <code>limited_area_claim</code> | <code>boolean</code> | Boolean flag for limited area claim. |
| <code>stealing</code> | <code>&#x27;ask&#x27;&#124;&#x27;always&#x27;&#124;&#x27;never&#x27;</code> | Configuration field for stealing. |

#### `CcbFactionPolicyOptions` {#ccbfactionpolicyoptions}

<!-- ccb-lua-class:CcbFactionPolicyOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:465</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L465)

Data structure for ccb faction policy options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>consumes_food?</code> | <code>boolean</code> | Boolean flag for consumes food. |
| <code>stealing?</code> | <code>boolean</code> | Boolean flag for stealing. |

#### `CcbFactionQueryOptions` {#ccbfactionqueryoptions}

<!-- ccb-lua-class:CcbFactionQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:460</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L460)

Data structure for ccb faction query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Integer value for offset. |
| <code>limit?</code> | <code>integer</code> | Integer value for limit. |
| <code>query?</code> | <code>string</code> | String or ID for query. |

#### `CcbFactionRelationshipOptions` {#ccbfactionrelationshipoptions}

<!-- ccb-lua-class:CcbFactionRelationshipOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:469</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L469)

Data structure for ccb faction relationship options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kill_on_sight?</code> | <code>boolean</code> | Boolean flag for kill on sight. |
| <code>watch_your_back?</code> | <code>boolean</code> | Boolean flag for watch your back. |
| <code>share_my_stuff?</code> | <code>boolean</code> | Boolean flag for share my stuff. |
| <code>guard_your_stuff?</code> | <code>boolean</code> | Boolean flag for guard your stuff. |
| <code>lets_you_in?</code> | <code>boolean</code> | Boolean flag for lets you in. |

#### `CcbFactionReputation` {#ccbfactionreputation}

<!-- ccb-lua-class:CcbFactionReputation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16973</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16973)

Data structure for ccb faction reputation.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>likes</code> | <code>integer</code> | Integer value for likes. |
| <code>respects</code> | <code>integer</code> | Integer value for respects. |
| <code>trusts</code> | <code>integer</code> | Integer value for trusts. |
| <code>ranking</code> | <code>string</code> | String or ID for ranking. |
| <code>respect</code> | <code>string</code> | String or ID for respect. |

#### `CcbFactionResources` {#ccbfactionresources}

<!-- ccb-lua-class:CcbFactionResources -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16980</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16980)

Data structure for ccb faction resources.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>size</code> | <code>integer</code> | Integer value for size. |
| <code>power</code> | <code>integer</code> | Integer value for power. |
| <code>wealth</code> | <code>integer</code> | Integer value for wealth. |
| <code>food_kcal</code> | <code>integer</code> | Integer value for food kcal. |
| <code>wealth_description</code> | <code>string</code> | String or ID for wealth description. |
| <code>combat_ability</code> | <code>string</code> | String or ID for combat ability. |

#### `CcbFactionSnapshot` {#ccbfactionsnapshot}

<!-- ccb-lua-class:CcbFactionSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16994</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16994)

Data structure for ccb faction snapshot.

**Fields (12):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;faction&gt; |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>description</code> | <code>string</code> | String or ID for description. |
| <code>summary</code> | <code>string</code> | String or ID for summary. |
| <code>known_by_player</code> | <code>boolean</code> | Boolean flag for known by player. |
| <code>reputation</code> | [<code>CcbFactionReputation</code>](#ccbfactionreputation) | Configuration field for reputation. |
| <code>resources</code> | [<code>CcbFactionResources</code>](#ccbfactionresources) | Configuration field for resources. |
| <code>policy</code> | [<code>CcbFactionPolicy</code>](#ccbfactionpolicy) | Configuration field for policy. |
| <code>currency?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;item&gt; |
| <code>monster_faction?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;monster_faction&gt; |
| <code>members</code> | <code>integer</code> | Integer value for members. |
| <code>relationship_targets</code> | <code>integer</code> | Integer value for relationship targets. |

#### `CcbMissionActiveOptions` {#ccbmissionactiveoptions}

<!-- ccb-lua-class:CcbMissionActiveOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:456</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L456)

Data structure for ccb mission active options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Starting index from 0 through 1000000. |
| <code>limit?</code> | <code>integer</code> | Page size from 1 through 256. |

#### `CcbMissionActivePage` {#ccbmissionactivepage}

<!-- ccb-lua-class:CcbMissionActivePage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16865</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16865)

Data structure for ccb mission active page.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbMissionSnapshot[]</code> | Active missions in the owner's native active-vector order. |
| <code>total</code> | <code>integer</code> | Total active missions for this owner before pagination. |
| <code>offset</code> | <code>integer</code> | Starting native-vector index, bounded to 1000000. |
| <code>limit</code> | <code>integer</code> | Page size, bounded to 256. |
| <code>returned</code> | <code>integer</code> | Number of snapshots in this page. |
| <code>has_more</code> | <code>boolean</code> | Whether a later native-vector page exists; callers must continue while true to inspect every mission. |
| <code>owner</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact Character owner used for the query. |

#### `CcbMissionMutation` {#ccbmissionmutation}

<!-- ccb-lua-class:CcbMissionMutation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16874</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16874)

Data structure for ccb mission mutation.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>before?</code> | [<code>CcbMissionSnapshot</code>](#ccbmissionsnapshot) | Configuration field for before. |
| <code>after?</code> | [<code>CcbMissionSnapshot</code>](#ccbmissionsnapshot) | Configuration field for after. |
| <code>cancelled?</code> | [<code>CcbMissionSnapshot</code>](#ccbmissionsnapshot) | Configuration field for cancelled. |
| <code>abandoned?</code> | [<code>CcbMissionSnapshot</code>](#ccbmissionsnapshot) | Configuration field for abandoned. |
| <code>removed?</code> | <code>boolean</code> | Boolean flag for removed. |
| <code>cleared?</code> | <code>boolean</code> | Boolean flag for cleared. |
| <code>changed?</code> | <code>boolean</code> | Boolean flag for changed. |
| <code>step?</code> | <code>integer</code> | Integer value for step. |
| <code>forced?</code> | <code>boolean</code> | Boolean flag for forced. |

#### `CcbMissionPage` {#ccbmissionpage}

<!-- ccb-lua-class:CcbMissionPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16855</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16855)

Data structure for ccb mission page.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbMissionSnapshot[]</code> | Missions assigned to the explicit owner. |
| <code>total</code> | <code>integer</code> | Integer value for total. |
| <code>offset</code> | <code>integer</code> | Integer value for offset. |
| <code>limit</code> | <code>integer</code> | Integer value for limit. |
| <code>returned</code> | <code>integer</code> | Integer value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |
| <code>owner</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact avatar owner used for the query. |
| <code>status</code> | <code>&#x27;all&#x27;&#124;&#x27;reserved&#x27;&#124;&#x27;active&#x27;&#124;&#x27;success&#x27;&#124;&#x27;failure&#x27;</code> | Configuration field for status. |

#### `CcbMissionQueryOptions` {#ccbmissionqueryoptions}

<!-- ccb-lua-class:CcbMissionQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:451</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L451)

Data structure for ccb mission query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Integer value for offset. |
| <code>limit?</code> | <code>integer</code> | Integer value for limit. |
| <code>status?</code> | <code>string</code> | String or ID for status. |

#### `CcbMissionSnapshot` {#ccbmissionsnapshot}

<!-- ccb-lua-class:CcbMissionSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16832</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16832)

Data structure for ccb mission snapshot.

**Fields (21):**

| Field | Type | Description |
| --- | --- | --- |
| <code>token</code> | [<code>MissionToken</code>](#missiontoken) | Exact mission-instance token. |
| <code>uid</code> | <code>integer</code> | Display-only native mission uid. |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;mission&gt; definition id. |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>description</code> | <code>string</code> | String or ID for description. |
| <code>status</code> | <code>&#x27;reserved&#x27;&#124;&#x27;active&#x27;&#124;&#x27;success&#x27;&#124;&#x27;failure&#x27;</code> | Configuration field for status. |
| <code>assigned</code> | <code>boolean</code> | Boolean flag for assigned. |
| <code>in_progress</code> | <code>boolean</code> | Boolean flag for in progress. |
| <code>failed</code> | <code>boolean</code> | Boolean flag for failed. |
| <code>selected</code> | <code>boolean</code> | True only relative to the explicit owner supplied to the query. |
| <code>has_deadline</code> | <code>boolean</code> | Boolean flag for has deadline. |
| <code>deadline?</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | Configuration field for deadline. |
| <code>has_target</code> | <code>boolean</code> | Boolean flag for has target. |
| <code>target?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 3D map coordinate for target. |
| <code>follow_up?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;mission&gt; |
| <code>value</code> | <code>integer</code> | Integer value for value. |
| <code>item?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;item&gt; |
| <code>npc_id?</code> | <code>integer</code> | Integer value for npc id. |
| <code>assigned_player_id?</code> | <code>integer</code> | Integer value for assigned player id. |
| <code>likely_rewards</code> | <code>table</code> | Mapping table for likely rewards. |
| <code>has_generic_rewards</code> | <code>boolean</code> | Boolean flag for has generic rewards. |

#### `CcbNpcAiRulesSnapshot` {#ccbnpcairulessnapshot}

<!-- ccb-lua-class:CcbNpcAiRulesSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17890</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17890)

Data structure for ccb npc ai rules snapshot.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>aim</code> | <code>string</code> | Current native aim policy name. |
| <code>engagement</code> | <code>string</code> | Current native engagement policy name. |
| <code>cbm_recharge</code> | <code>string</code> | Current native CBM recharge policy name. |
| <code>cbm_reserve</code> | <code>string</code> | Current native CBM reserve policy name. |
| <code>allies</code> | <code>string[]</code> | Effective enabled native ally rules in native catalog order. |
| <code>base_allies</code> | <code>string[]</code> | Base enabled native ally rules, before overrides. |
| <code>overrides</code> | <code>table&lt;string, boolean&gt;</code> | Values for ally rules with an enabled override. |
| <code>pickup_whitelist</code> | <code>boolean</code> | Whether the native pickup whitelist is nonempty. |

#### `CcbNpcClassPage` {#ccbnpcclasspage}

<!-- ccb-lua-class:CcbNpcClassPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18204</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18204)

Data structure for ccb npc class page.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbNpcClassSnapshot[]</code> | Array list for items. |
| <code>offset</code> | <code>integer</code> | Integer value for offset. |
| <code>limit</code> | <code>integer</code> | Integer value for limit. |
| <code>total</code> | <code>integer</code> | Integer value for total. |
| <code>returned</code> | <code>integer</code> | Integer value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |

#### `CcbNpcClassSnapshot` {#ccbnpcclasssnapshot}

<!-- ccb-lua-class:CcbNpcClassSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18199</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18199)

Data structure for ccb npc class snapshot.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;npc_class&gt; |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>job_description</code> | <code>string</code> | String or ID for job description. |

#### `CcbNpcControlMenuResult` {#ccbnpccontrolmenuresult}

<!-- ccb-lua-class:CcbNpcControlMenuResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18212</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18212)

Data structure for ccb npc control menu result.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | Whether avatar control transferred to another character. |
| <code>speaker_id_before</code> | <code>integer</code> | Active avatar character id before the menu opened. |
| <code>speaker_id_after</code> | <code>integer</code> | Active avatar character id after the menu closed. |
| <code>handles_invalidated</code> | <code>boolean</code> | Whether live handles were invalidated due to control transfer. |

#### `CcbNpcMissionActionResult` {#ccbnpcmissionactionresult}

<!-- ccb-lua-class:CcbNpcMissionActionResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18033</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18033)

Data structure for ccb npc mission action result.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>action</code> | <code>&#x27;assign&#x27;&#124;&#x27;success&#x27;&#124;&#x27;failure&#x27;&#124;&#x27;clear&#x27;&#124;&#x27;reward&#x27;</code> | Native action performed. |
| <code>owner</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact avatar owner used for the action. |
| <code>forced</code> | <code>boolean</code> | True only for an explicit incomplete-goal success override. |
| <code>owed_delta</code> | <code>integer</code> | Change to the provider's owed balance. |
| <code>before</code> | [<code>CcbNpcMissionsState</code>](#ccbnpcmissionsstate) | Provider mission state before the action. |
| <code>after</code> | [<code>CcbNpcMissionsState</code>](#ccbnpcmissionsstate) | Provider mission state after the action. |
| <code>provider_before</code> | [<code>CcbNpcProviderState</code>](#ccbnpcproviderstate) | Provider state before the action. |
| <code>provider_after</code> | [<code>CcbNpcProviderState</code>](#ccbnpcproviderstate) | Provider state after the action. |

#### `CcbNpcMissionAssignmentResult` {#ccbnpcmissionassignmentresult}

<!-- ccb-lua-class:CcbNpcMissionAssignmentResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18027</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18027)

Data structure for ccb npc mission assignment result.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>mission</code> | [<code>CcbNpcMissionSnapshot</code>](#ccbnpcmissionsnapshot) | Newly assigned mission. |
| <code>owner</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact avatar owner used for assignment. |
| <code>before</code> | [<code>CcbNpcMissionsState</code>](#ccbnpcmissionsstate) | State before assignment. |
| <code>after</code> | [<code>CcbNpcMissionsState</code>](#ccbnpcmissionsstate) | State after assignment. |

#### `CcbNpcMissionOfferResult` {#ccbnpcmissionofferresult}

<!-- ccb-lua-class:CcbNpcMissionOfferResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18022</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18022)

Data structure for ccb npc mission offer result.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>mission</code> | [<code>CcbNpcMissionSnapshot</code>](#ccbnpcmissionsnapshot) | Newly offered mission. |
| <code>before</code> | [<code>CcbNpcMissionsState</code>](#ccbnpcmissionsstate) | State before offering the mission. |
| <code>after</code> | [<code>CcbNpcMissionsState</code>](#ccbnpcmissionsstate) | State after offering the mission. |

#### `CcbNpcMissionPage` {#ccbnpcmissionpage}

<!-- ccb-lua-class:CcbNpcMissionPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17976</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17976)

Data structure for ccb npc mission page.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbNpcMissionSnapshot[]</code> | Dense live mission snapshots in native order. |
| <code>total</code> | <code>integer</code> | Number of live entries belonging to the provider. |
| <code>returned</code> | <code>integer</code> | Number of live entries returned in `items`. |
| <code>truncated</code> | <code>boolean</code> | True when the bounded result omitted source entries. |

#### `CcbNpcMissionSnapshot` {#ccbnpcmissionsnapshot}

<!-- ccb-lua-class:CcbNpcMissionSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17963</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17963)

Data structure for ccb npc mission snapshot.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>token</code> | [<code>MissionToken</code>](#missiontoken) | Exact mission-instance token bound to this runtime and world. |
| <code>uid</code> | <code>integer</code> | Display-only native mission instance id. |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;mission&gt; definition id. |
| <code>name</code> | <code>string</code> | Native mission name. |
| <code>status</code> | <code>CcbNpcMissionStatus</code> | Native mission lifecycle status. |
| <code>assigned</code> | <code>boolean</code> | True when the mission is assigned to an avatar. |
| <code>in_progress</code> | <code>boolean</code> | True while the mission is active. |
| <code>failed</code> | <code>boolean</code> | True after native mission failure. |
| <code>has_generic_rewards</code> | <code>boolean</code> | Whether the mission has generic NPC rewards. |
| <code>generic_reward_claimed</code> | <code>boolean</code> | Whether Platform has committed this generic reward. |
| <code>follow_up?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;mission&gt; follow-up definition, when present. |

#### `CcbNpcMissionsState` {#ccbnpcmissionsstate}

<!-- ccb-lua-class:CcbNpcMissionsState -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17982</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17982)

Data structure for ccb npc missions state.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>provider_id</code> | <code>integer</code> | Exact NPC provider id. |
| <code>available</code> | [<code>CcbNpcMissionPage</code>](#ccbnpcmissionpage) | Missions currently offered by the provider. |
| <code>assigned</code> | [<code>CcbNpcMissionPage</code>](#ccbnpcmissionpage) | All missions assigned through this provider. |
| <code>selected?</code> | [<code>CcbNpcMissionSnapshot</code>](#ccbnpcmissionsnapshot) | Provider-selected mission, when live; selection is provider-scoped and is not owner-filtered. |
| <code>selected_stale?</code> | <code>boolean</code> | True when the provider's selected mission is no longer live. |
| <code>selected_invalid?</code> | <code>boolean</code> | True when a live selected mission is not uniquely owned by this provider. |

#### `CcbNpcMissionsStateResult` {#ccbnpcmissionsstateresult}

<!-- ccb-lua-class:CcbNpcMissionsStateResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18018</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18018)

Data structure for ccb npc missions state result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>before</code> | [<code>CcbNpcMissionsState</code>](#ccbnpcmissionsstate) | State before selecting a mission. |
| <code>after</code> | [<code>CcbNpcMissionsState</code>](#ccbnpcmissionsstate) | State after selecting a mission. |

#### `CcbNpcOpinion` {#ccbnpcopinion}

<!-- ccb-lua-class:CcbNpcOpinion -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17882</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17882)

Data structure for ccb npc opinion.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>trust</code> | <code>integer</code> | Integer value for trust. |
| <code>fear</code> | <code>integer</code> | Integer value for fear. |
| <code>value</code> | <code>integer</code> | Integer value for value. |
| <code>anger</code> | <code>integer</code> | Integer value for anger. |
| <code>owed</code> | <code>integer</code> | Integer value for owed. |
| <code>sold</code> | <code>integer</code> | Integer value for sold. |

#### `CcbNpcProviderState` {#ccbnpcproviderstate}

<!-- ccb-lua-class:CcbNpcProviderState -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17990</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17990)

Data structure for ccb npc provider state.

**Fields (17):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>integer</code> | Native provider character id. |
| <code>name</code> | <code>string</code> | Provider name. |
| <code>avatar</code> | <code>boolean</code> | Always false for an NPC provider. |
| <code>hp</code> | <code>integer</code> | Current summed main-body-part hit points. |
| <code>maximum_hp</code> | <code>integer</code> | Maximum summed main-body-part hit points. |
| <code>bionics</code> | <code>integer</code> | Number of bionics. |
| <code>mutations</code> | <code>integer</code> | Number of mutations. |
| <code>mounted</code> | <code>boolean</code> | Whether the provider is mounted. |
| <code>bleeding</code> | <code>boolean</code> | Whether the provider has the bleeding effect. |
| <code>bitten</code> | <code>boolean</code> | Whether the provider has the bite effect. |
| <code>infected</code> | <code>boolean</code> | Whether the provider has the infected effect. |
| <code>inventory_stacks</code> | <code>integer</code> | Number of inventory stacks. |
| <code>activity?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;activity&gt; for the current activity, when present. |
| <code>owed</code> | <code>integer</code> | Provider debt/reward balance owed to the avatar. |
| <code>attitude</code> | <code>integer</code> | Native NPC attitude enum value. |
| <code>busy_turns</code> | <code>integer</code> | Remaining `currently_busy` duration in turns. |
| <code>current_activity</code> | <code>string</code> | Native current-activity description. |

#### `CcbNpcQueryOptions` {#ccbnpcqueryoptions}

<!-- ccb-lua-class:CcbNpcQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:484</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L484)

Data structure for ccb npc query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Integer value for offset. |
| <code>limit?</code> | <code>integer</code> | Integer value for limit. |
| <code>query?</code> | <code>string</code> | String or ID for query. |

#### `CcbNpcRefusalResult` {#ccbnpcrefusalresult}

<!-- ccb-lua-class:CcbNpcRefusalResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18011</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18011)

Data structure for ccb npc refusal result.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>request</code> | <code>CcbNpcRefusalRequest</code> | Request recorded for this NPC. |
| <code>effect</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | Native refusal effect applied. |
| <code>duration</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Native duration in hours: follow/lead/training 6, equipment 1, personal_info 3. |
| <code>already_active</code> | <code>boolean</code> | Whether the refusal effect was active before the call. |
| <code>active</code> | <code>boolean</code> | Whether the refusal effect is active after the call. |

#### `CcbNpcSelectedMissionSnapshot` {#ccbnpcselectedmissionsnapshot}

<!-- ccb-lua-class:CcbNpcSelectedMissionSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17931</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17931)

Data structure for ccb npc selected mission snapshot.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>token</code> | [<code>MissionToken</code>](#missiontoken) | Configuration field for token. |
| <code>uid</code> | <code>integer</code> | Integer value for uid. |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;mission&gt; |
| <code>assigned</code> | <code>boolean</code> | Boolean flag for assigned. |
| <code>in_progress</code> | <code>boolean</code> | Boolean flag for in progress. |
| <code>failed</code> | <code>boolean</code> | Boolean flag for failed. |
| <code>has_generic_rewards</code> | <code>boolean</code> | Boolean flag for has generic rewards. |

#### `CcbNpcSnapshot` {#ccbnpcsnapshot}

<!-- ccb-lua-class:CcbNpcSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17900</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17900)

Data structure for ccb npc snapshot.

**Fields (23):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact live NPC handle. |
| <code>id</code> | <code>integer</code> | Native character identity; display-only. |
| <code>unique_id</code> | <code>string</code> | Stable unique NPC identity when present. |
| <code>assigned_missions_value</code> | <code>integer</code> | Native sum over every assigned mission, including finished entries until removed from the assigned list; not a paginated subtotal. |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>display_name</code> | <code>string</code> | String or ID for display name. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 3D map coordinate for position. |
| <code>class</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;npc_class&gt; |
| <code>template</code> | <code>GameId&#124;nil</code> | GameId&lt;npc_template&gt; when present. |
| <code>faction</code> | <code>GameId&#124;nil</code> | GameId&lt;faction&gt; when present. |
| <code>attitude</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | Typed game ID for attitude. |
| <code>attitude_name</code> | <code>string</code> | String or ID for attitude name. |
| <code>has_assigned_camp</code> | <code>boolean</code> | Boolean flag for has assigned camp. |
| <code>dead</code> | <code>boolean</code> | Boolean flag for dead. |
| <code>enemy</code> | <code>boolean</code> | Native NPC enemy state (KILL or FLEE attitude). |
| <code>friendly</code> | <code>boolean</code> | Native is_friendly result against the global avatar. |
| <code>following</code> | <code>boolean</code> | Native FOLLOW or WAIT attitude. |
| <code>leader</code> | <code>boolean</code> | Native LEAD attitude. |
| <code>player_ally</code> | <code>boolean</code> | Boolean flag for player ally. |
| <code>first_topic</code> | <code>string</code> | String or ID for first topic. |
| <code>opinion</code> | [<code>CcbNpcOpinion</code>](#ccbnpcopinion) | Stored opinion; no avatar lookup is performed. |
| <code>ai_rules</code> | [<code>CcbNpcAiRulesSnapshot</code>](#ccbnpcairulessnapshot) | Configuration field for ai rules. |
| <code>dialogue_missions</code> | [<code>CcbNpcDialogueMissions</code>](dialogue.md#ccbnpcdialoguemissions) | Configuration field for dialogue missions. |

#### `CcbNpcSpawnOptions` {#ccbnpcspawnoptions}

<!-- ccb-lua-class:CcbNpcSpawnOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20979</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20979)

Data structure for ccb npc spawn options.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | Native placement radius, 0..60; defaults to zero. |
| <code>max_radius?</code> | <code>integer</code> | Native placement radius, 0..60; defaults to zero and cannot be below min_radius. |
| <code>outdoor_only?</code> | <code>boolean</code> | Restrict native placement to outdoor tiles. |
| <code>indoor_only?</code> | <code>boolean</code> | Restrict native placement to indoor tiles; mutually exclusive with outdoor_only. |
| <code>open_air_allowed?</code> | <code>boolean</code> | Permit native open-air placement. |
| <code>hallucination?</code> | <code>boolean</code> | Add the native HALLUCINATION trait and clear unique_id. |
| <code>unique_id?</code> | <code>string</code> | Optional unique NPC ID, at most 256 bytes and without embedded NUL. |
| <code>traits?</code> | <code>GameId[]</code> | Dense GameId&lt;mutation&gt; array, at most 128 entries. |
| <code>lifespan?</code> | <code>TimeDuration&#124;{minimum:TimeDuration,maximum:TimeDuration}</code> | A positive constant up to 10000 days, or an inclusive native integer range within 0 turns..10000 days. Range endpoints must be ordered. A range draws only after a valid placement is found, before native NPC creation; equal endpoints still draw. A zero draw uses the native default lifetime. |

#### `CcbNpcTrainingOfferings` {#ccbnpctrainingofferings}

<!-- ccb-lua-class:CcbNpcTrainingOfferings -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18137</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18137)

Data structure for ccb npc training offerings.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>teacher</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact teacher Character. |
| <code>student</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact student Character. |
| <code>skills</code> | <code>GameId[]</code> | Complete skill offers in native order. |
| <code>proficiencies</code> | <code>GameId[]</code> | Complete proficiency offers in native order. |
| <code>styles</code> | <code>GameId[]</code> | Complete teachable martial-art style offers in native order. |
| <code>spells</code> | <code>GameId[]</code> | Complete teachable spell offers in native order. |
| <code>skill_count</code> | <code>integer</code> | Number of offered skills. |
| <code>proficiency_count</code> | <code>integer</code> | Number of offered proficiencies. |
| <code>style_count</code> | <code>integer</code> | Number of offered teachable martial-art styles. |
| <code>spell_count</code> | <code>integer</code> | Number of offered teachable spells. |
| <code>has_any</code> | <code>boolean</code> | Whether any of the four offer lists is non-empty. |

#### `CcbOfferedSkills` {#ccbofferedskills}

<!-- ccb-lua-class:CcbOfferedSkills -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18934</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18934)

Data structure for ccb offered skills.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | Detached skill ids, at most 256 entries. |
| <code>total</code> | <code>integer</code> | Number of teachable skills before truncation. |
| <code>returned</code> | <code>integer</code> | Number of returned ids. |
| <code>truncated</code> | <code>boolean</code> | Whether additional ids were omitted. |

#### `CcbPlatformInteractionChoice` {#ccbplatforminteractionchoice}

<!-- ccb-lua-class:CcbPlatformInteractionChoice -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13467</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13467)

Data structure for ccb platform interaction choice.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Unique Lua result ID; empty, long and embedded-NUL strings are allowed. |
| <code>label</code> | <code>string</code> | Native menu text; empty, long and embedded-NUL strings are preserved. |
| <code>description?</code> | <code>string</code> | Native menu description; no additional byte-length limit. |
| <code>enabled?</code> | <code>boolean</code> | Boolean flag for enabled. |
| <code>hotkey?</code> | <code>string</code> | Exactly one native char byte. Omission uses native automatic assignment; space and NUL disable the hotkey. Other bytes retain native key-mode behavior. |

#### `CcbPlatformInteractionChoiceOptions` {#ccbplatforminteractionchoiceoptions}

<!-- ccb-lua-class:CcbPlatformInteractionChoiceOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13474</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13474)

Data structure for ccb platform interaction choice options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>title?</code> | <code>string</code> | Defaults to 'Select an option.'; supplied empty, long and embedded-NUL text is preserved. |
| <code>allow_cancel?</code> | <code>boolean</code> | Boolean flag for allow cancel. |
| <code>highlight_disabled?</code> | <code>boolean</code> | Boolean flag for highlight disabled. |
| <code>show_descriptions?</code> | <code>boolean</code> | Explicitly show or hide the native description pane, even when every description is empty. Defaults to whether any description is nonempty. |

#### `CcbPlatformInteractionChoiceResult` {#ccbplatforminteractionchoiceresult}

<!-- ccb-lua-class:CcbPlatformInteractionChoiceResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13480</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13480)

Data structure for ccb platform interaction choice result.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | Boolean flag for accepted. |
| <code>cancelled</code> | <code>boolean</code> | Boolean flag for cancelled. |
| <code>index?</code> | <code>integer</code> | One-based selected index. |
| <code>id?</code> | <code>string</code> | Selected entry id. |

#### `CcbSellingOffer` {#ccbsellingoffer}

<!-- ccb-lua-class:CcbSellingOffer -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18659</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18659)

Data structure for ccb selling offer.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>source_holder</code> | [<code>CcbTradeQuoteHolder</code>](services-items.md#ccbtradequoteholder) | Exact source including container and pocket for nested Items; usable as quote line source_holder. |
| <code>item</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact live offered Item. |
| <code>item_name</code> | <code>string</code> | Complete native tname at query time, for translated offer messages. |
| <code>quantity</code> | <code>integer</code> | Whole Item quantity for exact transfers: all charges for charge-counted Items, otherwise one. Native offer count/charges fields below describe pricing, not the transfer quantity. |
| <code>price</code> | <code>number</code> | Native NPC selling-offer valuation; not a locked settlement quote. |
| <code>count</code> | <code>integer</code> | Native offer count. |
| <code>charges</code> | <code>integer</code> | Native offer charges. |

#### `MissionToken` {#missiontoken}

<!-- ccb-lua-class:MissionToken -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16825</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16825)

Data structure for mission token.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>uid</code> | <code>integer</code> | Native mission instance id; not sufficient to resume after replacement. |
| <code>identity_generation</code> | <code>integer</code> | Native mission-instance generation. |
| <code>runtime_generation</code> | <code>integer</code> | Lua runtime generation bound to this token. |
| <code>world_generation</code> | <code>integer</code> | World generation bound to this token. |
| <code>is_valid</code> | <code>fun(self: MissionToken): boolean</code> | False after mission replacement, runtime replacement, or world reload. |
