---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.ui-canvas-and-media
title: Menus, Canvas UI & Sound
language: en
status: active
doc_type: tutorial
audiences:
- mod-author
- api-user
- new-contributor
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- data/lua/types/ccb_platform_v1.d.lua
- data/mods/Lua_First_Example/runtime/tutorial_ui.lua
source_symbols:
- CcbPlatformPresentation
- PlatformCanvasContext
- CcbPlatformInteractionApi
- CcbPlatformSoundApi
- CcbPlatformTilesetApi
source_queries: []
source_fingerprint: 0c8a8de5c06e981a6e148fda467d5ff6e3f3fcf7d6dfe3143cc8a66e298aa992
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 93f8b3463ceed1350d233b8f18f5bb5d8bc7290ea686d09cd2be26cf6478cdcf
prerequisites:
- mods.scripting-and-services
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; verified against Cataclysm-Cleanwater-Bomb source.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: mods
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/ui-canvas-and-media/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/ui-canvas-and-media/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/ui-canvas-and-media/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/ui-canvas-and-media/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/runtime/tutorial_ui.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/runtime/tutorial_ui.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.ui-canvas-and-media%29%3A+&body=Document+ID%3A+mods.ui-canvas-and-media%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Menus, Canvas UI & Sound

A multi-mode gadget menu, a live reactor-pressure gauge rendered on a custom 2D canvas, a klaxon alarm that draws zombies down the corridor, crisp custom item sprites, and a milestone achievement toast — sensory feedback and clean UI are what make a Mod feel like a first-class expansion rather than a hidden background script.

Full dictionaries: [State, Tasks & Presentation](../api/lua/v1/reference/state-tasks-presentation.md) · [NPCs, Factions & Interaction Services](../api/lua/v1/reference/services-npcs.md#ccbplatforminteractionapi) · [Combat & Targeting Services](../api/lua/v1/reference/services-combat.md#ccbtargetingapi) · [Time, Sound & Tileset Services](../api/lua/v1/reference/services-utility.md#ccbplatformsoundapi) · [Character, Achievements & Statistics Services](../api/lua/v1/reference/services-characters.md#ccbachievementsapi).

---

## How UI, Canvas & Media Work

In older singleplayer-only engines, script popups blocked the C++ main thread directly (legacy `uilist`), immediately deadlocking deterministic replays (`--replay-play`), cooperative multiplayer sessions, and headless test runs (`ccb_headless`). CCB enforces clean presentation boundaries across every UI and media API:

1. **Replay- & Multiplayer-Safe `ChoiceSpec` Prompts**:
    - `ccb.presentation`, `ccb.services.interaction`, and `ccb.services.targeting` all serialize player choices through the engine's replayable `ChoiceSpec` decision protocol rather than exposing raw blocking window pointers.
    - Under headless automated runs (`ccb_headless`), required menus deterministically pick the first enabled entry, cancellable menus take the cancel path, and graphical `ccb.presentation.canvas` calls return `false` without invoking the draw loop — keeping your scripts 100% testable without a display server.
2. **Choosing Between `ccb.presentation` and `ccb.services.interaction`**:

| Capability | `ccb.presentation` | `ccb.services.interaction` |
| --- | --- | --- |
| **Ergonomics & return shape** | Concise Mod-facing helpers returning bare `id` strings, entered text, `boolean`, or `nil` on cancel | Explicit protocol envelopes returning `{ accepted, cancelled, index, id / value }` tables |
| **Menu customization** | `label`, `description`, `enabled`, and all-or-none map preview markers (`position`) | Explicit single-byte `hotkey` bindings, `allow_cancel`, `highlight_disabled`, and `show_descriptions` |
| **Text & numeric prompts** | `input_text` with Unicode `max_length` and `only_digits` filtering | Dedicated integer prompt `input_number`, history `identifier`, and lazy label/help callbacks |
| **Canvas & audio extras** | 2D graphical `canvas`, banner variants (`notice_large` / `notice_top`), and Mod-relative `play_sound` | Not used for graphical canvases or audio playback |

3. **Registration Timing, Path Sandboxing & Units**:
    - **Load-time definitions vs live callbacks**: sidebar HUD widgets (`Widget` / `define_widget` / `extend_sidebar`), Mod sprite atlases (`ccb.services.tileset.register`), soundpack/music entries (`SoundEffect` / `Playlist`), and achievements or tracked statistics (`Achievement` / `define_achievement` / `EventStatistic`) register during Mod load before `world_ready`. Popups, targeting cursors, audio playback, and achievement unlocks run inside writable callbacks after `world_ready`.
    - **Mod-root file sandboxing**: `play_sound`, `canvas` `music`, and `tileset.register` `atlases[i].file` accept **only relative paths confined inside the owning Mod's root directory**; absolute paths and `..` traversals are rejected.
    - **Units**: client audio playback volume spans **`0..128`** (`play_sound` defaults to `100`; `play_if_audible` defaults to `80`), whereas physical in-world noise emitted via `sound.emit` spans **`0..1000`** map-propagation loudness; canvas timing and ambient fades use **milliseconds** (`ms`); canvas colors use **`0..1` floating-point RGBA**.

---

## Notices, Menus & Text or Number Inputs

Whether building a multi-screen codex terminal like `Lua_First_Example/runtime/tutorial_ui.lua` or asking the player to label a waypoint and enter a liquid dosage, CCB's two popup modules cover every prompt pattern cleanly.

### Quick Popups & Loopable Menus

When you want straightforward selection IDs and `nil`-on-cancel ergonomics without manual hotkeys, wrap `ccb.presentation.choose` in a `while true` loop and pair it with `confirm`, `notice`, and `input_text`:

```lua
local ccb = require("ccb")

-- Loop a multi-action terminal menu until the player presses Esc (nil) or picks "exit"
while true do
    local choice = ccb.presentation.choose("=== Cleanwater Relay Console ===", {
        { id = "scan", label = "Aquifer Resonance Scan", description = "Measure local groundwater contamination" },
        { id = "rename", label = "Rename Relay Beacon", description = "Update the saved station callsign" },
        { id = "purge", label = "High-Pressure Backflush", description = "Missing relief valve module", enabled = false },
        { id = "exit", label = "Close Console", description = "Exit terminal and return to the world" },
    })
    if not choice or choice == "exit" then
        break
    elseif choice == "scan" and ccb.presentation.confirm("Spend 1 filter charge to run the scan?") then
        ccb.presentation.notice("Scan complete: zero anomalous spores detected.")
    elseif choice == "rename" then
        -- Prompt for up to 32 Unicode characters; pressing Esc returns nil
        local tag = ccb.presentation.input_text("Enter new beacon callsign:", { initial = "East Relay 1", max_length = 32 })
        if tag and tag ~= "" then ccb.state.world.set("relay_tag", tag) end
    end
end
```

`ccb.presentation` popup functions and option fields:

- **Four notice styles**: `notice(message)` (standard popup), `notice_any_key(message)` (dismiss on any key), `notice_large(message)` (wide multi-paragraph reader ideal for codex pages or diagnostics), and `notice_top(message)` (top-of-screen banner).
- `confirm(question)`: returns `true` when confirmed or `false` when declined.
- `choose(prompt, entries)`:
    - `entries` must be a dense `1..N` array (empty arrays are permitted; holes and non-integer keys raise an error).
    - Each `PlatformChoice` accepts required `id` (returned verbatim when picked) and `label`, plus optional `description`, `enabled` (defaults to `true`; `false` grays out the row), and `position` (loaded `abs_ms` map preview marker — **must be supplied on every entry or on none**).
- `input_text(prompt, options?)`: `options` accepts `initial` (starting text), `description` (help caption), `width` (`0..240` cells; `0` uses native default), `max_length` (`1..32768` Unicode characters), and `only_digits` (`true` rejects non-digit characters); returns `nil` on cancel.

### Hotkey Menus & Integer Prompts

Reach for `ccb.services.interaction` whenever you want fixed single-key hotkeys (such as `d` to dispense or `l` to lock down), explicit disabled-entry highlighting, or a typed integer prompt that distinguishes "accepted the default number" from "pressed Esc":

```lua
local ccb = require("ccb")

-- Present a menu with explicit single-character hotkeys and disabled-option highlighting
local pick = ccb.services.interaction.choose({
    { id = "dispense", label = "Dispense Clean Water", description = "Draw a measured volume in ml", hotkey = "d" },
    { id = "lockdown", label = "Seal Main Intake", description = "Requires supervisor keycard", hotkey = "l", enabled = false },
}, {
    title = "Cistern Valve Controls",
    allow_cancel = true,
    highlight_disabled = true,
})

if pick.accepted and pick.id == "dispense" then
    -- Prompt for an integer volume (default 500 ml); on Esc, amt.cancelled is true
    local amt = ccb.services.interaction.input_number("Volume to dispense (ml):", 500)
    if amt.accepted and amt.value > 0 then
        ccb.services.message(string.format("Dispensed %d ml of clean water.", amt.value), "good")
    end
end
```

`ccb.services.interaction` methods and defaults:

- `interaction.choose(entries, options?)`:
    - `entries` must be a **non-empty** dense array; each entry supports `id`, `label`, `description`, `enabled`, and `hotkey` (**exactly 1 native char byte**; omit for automatic assignment, or pass `" "` to disable that row's hotkey).
    - `options`: `title` (defaults to `"Select an option."`), `allow_cancel`, `highlight_disabled`, and `show_descriptions` (defaults to `true` whenever any entry has a non-empty `description`).
    - Returns `{ accepted: boolean, cancelled: boolean, index?: integer, id?: string }`.
- `interaction.input_number(description, default_value)`: returns `{ accepted, cancelled, value }`, preserving `default_value` in `value` when `cancelled == true`.
- `interaction.input_text(title, options?)` (requires an active writable callback): `title`, `options.description`, and history key `options.identifier` accept either a string or a one-shot `function() return "..." end`; `width` defaults to `40`, `default` defaults to `""`, returning `{ accepted, cancelled, value }`.
- `interaction.confirm(message)`: returns `boolean`.

---

## Map & Creature Targeting Prompts

Need the player to aim a grappling hook, pick a visible tile for a drone drop, choose a push direction, or drag out a rectangular zone? `ccb.services.targeting` exposes all 10 native map and overmap cursor pickers:

```lua
local ccb = require("ccb")

-- Let the player pick a visible abs_ms map square within 12 tiles; Esc returns nil
local target_pos = ccb.services.targeting.choose_visible_map_square("Aim pulse beacon:", 12)
if not target_pos then
    return
end

-- Check whether a live creature occupies that exact square (radius 0 around target_pos)
local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    local page = ccb.services.creatures.nearby(avatar, { origin = target_pos, radius = 0, limit = 4 })
    if page.ok ~= false and #page.items > 0 then
        ccb.services.message("Locked onto target: " .. page.items[1].name, "info")
    end
end
```

All 10 `ccb.services.targeting` pickers at a glance (every picker returns **`nil`** when cancelled or when no valid candidate exists, and accepts prompt strings up to `1024` UTF-8 bytes):

| Function signature | Returned value | Typical use case & defaults |
| --- | --- | --- |
| `choose_visible_map_square(msg, range)` | `TripointCoord` (`abs_ms`) | Ranged tools & spells: restricts cursor to visible tiles within `0..1000` squares |
| `choose_map_square(msg, center?, allow_vertical?)` | `TripointCoord` (`abs_ms`) | Free loaded-map cursor; `allow_vertical` defaults to `false` (locks Z-level) |
| `choose_adjacent(msg, allow_vertical?)` | `TripointCoord` (`abs_ms`) | Pick an adjacent square around the avatar, returning its `abs_ms` coordinate |
| `choose_direction(msg, allow_vertical?)` | `TripointCoord` (`rel_ms`) | Pick a relative direction offset (`rel_ms`, e.g. `{ x = 1, y = 0, z = 0 }`) |
| `choose_adjacent_where(msg, fail_msg, candidates, vert?, auto?)` | `TripointCoord` (`abs_ms`) | Restrict selection to `candidates`; `auto` defaults to `true` (auto-picks a single match) |
| `choose_adjacent_where_at(center, msg, fail_msg, cands?, vert?, auto?)` | `TripointCoord` (`abs_ms`) | Filter adjacent tiles around an explicit `center` (works for NPCs or remote devices) |
| `choose_adjacent_for_action(msg, fail_msg, action, vert?, auto?)` | `TripointCoord` (`abs_ms`) | Filter adjacent squares matching a native adjacent-action selector |
| `choose_area(msg, start?, allow_vertical?)` | `{ first, second }` (`abs_ms`) | Drag-select two opposite rectangle corners for area blueprints or clearing |
| `choose_overmap_point(msg, center?, distance?)` | `TripointCoord` (`abs_omt`) | Open the overmap cursor to pick an `abs_omt` destination sector |
| `look_around()` | `TripointCoord` (`abs_ms`) | Open native look-around mode and return the inspected `abs_ms` square |

---

## Interactive Canvas UI & Sidebar HUDs

Beyond modal menus, CCB gives you two graphical UI tools: `ccb.presentation.canvas` for **interactive 2D mini-apps** with live frame loops, and `ccb.content.Widget` + `extend_sidebar` for **persistent HUD readouts** docked inside the main game sidebar.

### Drawing Interactive Canvas Panels

Call `ccb.presentation.canvas(options, draw)` inside a ready world to open a logical-pixel ImGui/tileset window (default `960×720` at `60` FPS). **Game turns never advance while a canvas is open**, and each frame can draw colored boxes, progress bars, text, registered tileset sprites, and buttons while polling keyboard and mouse input:

```lua
local ccb = require("ccb")
local pressure = 0.65 -- Current reactor pressure ratio (0.0 to 1.0)

-- Open a 480x260 logical-pixel dashboard; safely returns false in headless environments
ccb.presentation.canvas({ title = "Cleanwater Reactor Monitor", width = 480, height = 260, fps = 60 }, function(ctx)
    -- Hold Space or press Q to vent pressure smoothly using frame delta_ms (milliseconds)
    if ctx:key_down("space") or ctx:key_pressed("q") then
        pressure = math.max(0.0, pressure - (ctx.delta_ms / 1000.0) * 0.4)
    end
    -- Draw panel frame and progress bar using 0..1 floating-point RGBA rectangles
    ctx:rect(24, 24, 432, 212, 0.08, 0.11, 0.15, 0.95)
    ctx:rect(48, 96, 384, 28, 0.18, 0.22, 0.28, 1.0)
    ctx:rect(48, 96, 384 * pressure, 28, 0.20, 0.78, 0.55, 1.0)
    -- Render a registered tileset sprite (returns false if unavailable) and status readout
    ctx:sprite("lua_first_cleanwater_cell", 48, 42, 32, 32)
    ctx:text(92, 50, string.format("Core Pressure: %d%% (Hold Space to vent)", math.floor(pressure * 100)), 0.9, 0.95, 1.0, 1.0)
    if ctx:button("close_btn", "Close Monitor", 170, 176, 140, 36) then
        ctx:close()
    end
end)
```

`PlatformCanvasOptions` and `PlatformCanvasContext` rules:

- **Window options & lifecycle**: `title` (`1..256` bytes); `width` and `height` (`1..2048` logical pixels, default `960×720`, auto-scaled to the display); `fps` (`15..120`, default `60`); `allow_quit` (default `true`; if set to `false`, your callback **must** render a button calling `ctx:close()`); `music` (Mod-relative audio track played while open and automatically restored on close or error). Nested canvases are rejected.
- **Frame-scoped `ctx`**: never store `ctx` outside `draw(ctx)` (`ctx:is_open()` checks live state). Read-only timing and size properties: `ctx.width`, `ctx.height`, `ctx.elapsed_ms` (monotonic real `ms` since open), and `ctx.delta_ms` (real `ms` since previous frame, capped at `250` `ms`).
- **Drawing & input primitives (`4096` operations/frame cap)**:
    - Drawing (coordinates within `±8192`, sizes `0..8192`, colors `0..1` RGBA): `ctx:rect(x, y, w, h, r, g, b, a)`, `ctx:text(x, y, str, r, g, b, a)` (up to `4096` non-NUL bytes), `ctx:sprite(tile_id, x, y, w, h)` (returns `true` if drawn), and `ctx:button(id, label, x, y, w, h, request_focus?)` (`id` up to `96` bytes must be unique per frame; returns `true` when clicked).
    - Input: `ctx:key_down(key)` (held) and `ctx:key_pressed(key)` (edge-triggered this frame) accept case-insensitive `"w"`/`"a"`/`"s"`/`"d"`, `"up"`/`"down"`/`"left"`/`"right"`, `"space"`, `"enter"`, `"escape"`, `"tab"`, `"shift"`, `"ctrl"`, `"e"`, `"r"`, `"q"`, `"f"`, and `"1"`..`"9"` (unknown names safely return `false`); `ctx:mouse()` returns `{ x, y, inside, left_down, left_pressed, right_down, right_pressed }` in logical canvas pixels.

### Extending the Sidebar HUD

To display an always-visible indicator or meter inside the main HUD sidebar during normal gameplay, register a `Widget` during Mod load and attach it with `ccb.content.extend_sidebar`:

```lua
local ccb = require("ccb")

-- Boolean clause predicate evaluated by the sidebar HUD for the active avatar
ccb.runtime.handler("my_mod_reactor_hot_clause", function(payload)
    return ccb.state.character.get("reactor_overheated", false) == true
end, 1)

-- Define a conditional text widget in main.lua and append it to a native sidebar layout
ccb.content.Widget {
    id = "cleanwater_reactor_status_widget",
    label = ccb.content.text("Cleanwater Core"),
    style = "text",
}:clause({
    id = "hot",
    text = ccb.content.text("OVERHEATING"),
    color = "red",
    condition = "my_mod_reactor_hot_clause",
}):default_clause({ text = ccb.content.text("Nominal"), color = "light_green" })

ccb.content.extend_sidebar("sidebar_classic", { "cleanwater_reactor_status_widget" })
```

Sidebar widget builders and options:

- **`main.lua` builder (`ccb.content.Widget`)**: chains `:clause(options)` (`id`, `text`, `symbol`, `color`, `value`, `parse_tags`, `widgets`, and named boolean handler `condition`) plus `:default_clause(options)`. Re-open an earlier staged widget in the same Mod via `ccb.content.edit_widget(id)`.
- **Ordered `*.data.lua` builder (`ccb.content.define_widget`)**: adds `copy_from`, numeric/graph `style`, `colors` and `breaks` threshold arrays, declarative `ccb.content.widget_conditions.compare(reading, op, threshold, arg?)` and `widget_conditions.test(state, arg?)`, or a range-returning `custom_handler`.
- **Docking into sidebars (`ccb.content.extend_sidebar(sidebar_id, children_ids)`)**: appends your widget IDs into the target sidebar panel at your Mod's load-order position.

---

## Sound Effects, Music & Tileset Sprites

Great audio design separates **client-only UI/ambient sound** (heard only through the player's speakers) from **simulated world noise** (propagating across map tiles to wake and attract monsters).

### Sound Effects, Soundscapes & World Noise

At runtime, `ccb.services.sound` drives soundpack effects, multi-channel ambient soundscapes, and simulated map noise, while `ccb.presentation.play_sound` plays bundled audio files directly from your Mod folder:

```lua
local ccb = require("ccb")

-- 1. Play a bundled Mod-relative audio file directly (client volume 0..128, default 100)
ccb.presentation.play_sound("sounds/purifier_chime.ogg", 95)

-- 2. Fade in an ambient soundscape loop on a named channel (fade_in_ms in milliseconds)
ccb.services.sound.play_ambient("cleanwater_hum", "default", 70, {
    channel = "indoors_env",
    fade_in_ms = 1200,
    pitch = 1.0,
})

-- 3. Emit physical loudness-45 (0..1000) alarm noise at an abs_ms tile, alerting nearby monsters
ccb.services.sound.emit(
    beacon_pos,
    45,
    "alarm",
    ccb.services.translate("A piercing pressure-relief whistle!"),
    false
)
```

Audio playback and content-registration reference:

- **Client-only audio (`0..128` volume, zero monster aggro)**:
    - `ccb.presentation.play_sound(relative_file, volume?)`: plays an audio asset inside your Mod directory (default volume `100`).
    - `ccb.services.sound.play(id, variant, volume, options?)`: triggers soundpack `(id, variant)` with optional `angle_degrees`, `pitch_min`, and `pitch_max`.
    - `ccb.services.sound.play_ambient(id, variant, volume, options?)`: plays ambient loops on any channel listed by `ccb.services.sound.channels()` (31 channels including `"indoors_env"`, `"daytime_outdoors_env"`, `"underground_env"`, and `"radio"`), with `channel`, `fade_in_ms`, `pitch`, and `loops`.
    - `sound.play_if_audible(id, variant, volume?, native_direction?)` and `sound.play_from_outdoors(id, variant, volume?)`: gate playback on player deafness/sleep or underground depth (default volume `80`), returning `true` when passed.
- **Simulated world noise (`0..1000` loudness, alerts monsters & NPCs)**:
    - `ccb.services.sound.emit(abs_ms_pos, volume, category, description, ambient?, id?, variant?)`: propagates physical sound across loaded tiles with localized caption `description` under categories like `"alarm"`, `"combat"`, `"activity"`, `"destructive_activity"`, `"speech"`, `"electronic_speech"`, `"weather"`, `"music"`, or `"alert"`.
- **Load-time soundeffects & music playlists**: register ambient soundpack definitions via `ccb.content.SoundEffect { id, variant?, season?, is_indoors?, is_night?, volume? }:file(rel_path)` (`SoundEffectPreload` for preloading) and music playlists via `ccb.content.Playlist { id, shuffle? }:track(rel_path, volume)`.

### Registering Tilesets & Checking Sprites

Attach custom PNG sprite sheets to your Mod's items, furniture, monsters, or mutation overlays directly from Lua during `main.lua` bootstrap (before `world_ready`) using `ccb.services.tileset.register(descriptor)`:

```lua
local ccb = require("ccb")

-- Inspect per-Mod tileset quotas and register a 32x32 Mod sprite atlas during bootstrap
local quotas = ccb.services.tileset.limits()
if quotas.definitions > 0 then
    ccb.services.tileset.register {
        id = "cleanwater_mod_sprites",
        compatibility = { "UltimateCataclysm", "Chibi_Ultica", "MshockXottoplus" },
        atlases = {
            {
                file = "gfx/cleanwater_atlas.png", -- Must stay inside this Mod's root folder
                sprite_width = 32,
                sprite_height = 32,
                pixelscale = 1.0,
                tiles = {
                    { id = "lua_first_cleanwater_cell", fg = 0 },
                    { id = "sample_filter_core", fg = 1, animated = false },
                },
            },
        },
    }
end
```

`ccb.services.tileset` rules and sprite availability checks:

- **`tileset.register(descriptor)` schema**:
    - Bootstrap-only (calling after `world_ready` raises an error). Requires a Mod-unique `id` (`1..256` bytes), a non-empty `compatibility` list of target base tileset names, and at least one of `atlases` or `overlay_ordering`.
    - Each `atlases` table accepts a Mod-relative `file`, paired `sprite_width` and `sprite_height` (`0..4096`), optional `sprite_offset_x` / `sprite_offset_y` (and `*_retracted`), `pixelscale` (default `1.0`), `transparency = { r, g, b }`, and `tiles` entries (`id`, `fg`, `bg`, `rotates`, `multitile`, `subtile_scale`, `animated`, `height_3d`, `additional_tiles`) or `ascii` fallbacks.
    - `overlay_ordering` accepts up to `4096` `{ id = "overlay_id", order = 9999 }` entries; inspect full capacities anytime via `ccb.services.tileset.limits()`.
- **Sprite availability & fallbacks**: inside `PlatformCanvasContext`, `ctx:sprite(tile_id, x, y, w, h)` returns `false` whenever no graphical tileset or matching tile texture is active, letting your UI fall back cleanly to `ctx:text(...)`. On map entities, always set `looks_like = "vanilla_id"` on items and monsters so incompatible tilesets still render a sensible fallback icon.

---

## Achievements & Gameplay Statistics

Milestone toasts and lifetime gameplay counters pair `ccb.services.achievements` with the engine's event-driven `ccb.services.statistics` tracker.

### Defining & Unlocking Achievements

Declare achievements during data load with `ccb.content.define_achievement` in `*.data.lua` (supporting automatic statistic thresholds or `manual = true` scripted awards) or `ccb.content.Achievement` in `main.lua`, then inspect or unlock them live via `ccb.services.achievements`:

```lua
local ccb = require("ccb")
local types = ccb.services.types

-- Query live achievement state and award it if still pending (value is true on first transition)
local ach_id = types.id("achievement", "ach_first_cleanwater_purified")
local state = ccb.services.achievements.get(ach_id)
if state.ok and state.value.pending then
    local awarded = ccb.services.achievements.complete(ach_id)
    if awarded.ok and awarded.value then
        ccb.services.message("Achievement unlocked: " .. state.value.name, "good")
    end
end
```

Achievement builders and runtime methods:

- **Load-time registration**:
    - `ccb.content.Achievement { id, name, description?, is_conduct? }:hidden_by("prereq_id")` (`main.lua` builder; conducts also have `Conduct`).
    - `ccb.content.define_achievement(options)` and `define_conduct(options)` (`*.data.lua`): support `copy_from`, `hidden_by`, `time_limit = { since = "cataclysm" | "game_start", comparison = "<=", duration = "3 days" }`, `manual = true` (with `requirements = {}`), or automatic `requirements = { { statistic = "...", comparison = ">=", target = 10 } }`.
- **Runtime `ccb.services.achievements` API**:
    - Static catalog: `definitions(options?)` (`offset`, `limit`, `query`, `conduct`, `manually_given` — **do not** pass live-state filters `completion` or `valid` here) and `definition(ach_id)` return bare snapshot tables.
    - Live save progress: `list(options?)` (adds `completion` and `valid` filters) and `get(ach_id)` return `CcbResult` snapshots with `pending`, `completed`, `failed`, `hidden`, and formatted `ui_text`.
    - **Awarding & resetting**: `achievements.complete(ach_id)` completes any currently tracked pending achievement through the native award path. By contrast, `achievements.report(ach_id, completion)` and `achievements.reset(ach_id)` work **only** on `manually_given` (`manual = true`) achievements (returning `not_manual` otherwise). `set_enabled(boolean)` toggles achievement tracking for the current save.

### Querying & Defining Gameplay Statistics

`ccb.services.statistics` provides read access to the world's `stats_tracker` — including kill totals, crafting counts, distance traveled, native event history buckets, and scores:

```lua
local ccb = require("ccb")
local types = ccb.services.types

-- Important: statistic GameIds use the "event_statistic" kind (never "statistic")
local kills_id = types.id("event_statistic", "num_avatar_kills")
local kills_res = ccb.services.statistics.value(kills_id)
if kills_res.ok then
    ccb.services.message("Lifetime avatar kills: " .. tostring(kills_res.value.value), "info")
end

-- Search registered crafting-related statistic definitions (safe even in read-only phases)
local defs = ccb.services.statistics.definitions({ query = "craft", limit = 10 })
for _, item in ipairs(defs.items) do
    -- Each item carries id, localized description, value type, and monotonicity
end
```

`ccb.services.statistics` methods and custom counter patterns:

- **Statistic definitions & live values**:
    - `statistics.definitions(options?)` and `statistics.definition(stat_id)`: return bare static definition snapshots (**always construct `stat_id` with `types.id("event_statistic", ...)`**).
    - `statistics.values(options?)` and `statistics.value(stat_id)`: return `CcbResult` snapshots of live world totals.
- **Event buckets, transformations & scores**:
    - `statistics.event_types(options?)` lists tracked native event types; `statistics.event(event_name, { offset?, limit? })` returns aggregated occurrence counts and first/last timestamps per event field combination (**note**: `statistics.event` rejects non-empty `options.query`).
    - `statistics.transformations(options?)` / `transformation(id, options?)` (`GameId<event_transformation>`) and `statistics.scores(options?)` / `score(id)` (`GameId<score>`) inspect derived streams and scoreboards.
- **Recording custom Mod counters**:
    - For Mod-private counters displayed in your own menus or canvas panels, store integers directly in `ccb.state.character` or `ccb.state.world` (see [Scripting & Game Services](scripting-and-services.md)).
    - To feed custom gameplay milestones into native statistics, sidebar `Widget` clauses, and automatic achievements, register `ccb.content.EventTransformation` and `ccb.content.EventStatistic` during load, and write character variables at runtime via `ccb.services.variables.set_string_notifying(avatar, key, value)` so the engine broadcasts a variable-changed event immediately.

---

## Related Tutorials & API Dictionaries

- **Companion tutorials**:
    - Review `ccb.state` persistence, `ccb.tasks` timers, and `CcbResult` error handling in [Scripting & Game Services](scripting-and-services.md).
    - Trigger sounds, menus, canvas tools, and achievements from combat, crafting, and bionic hooks in [Native Hooks & Gameplay Events](native-hooks-and-events.md).
    - Test scripts containing menus and canvas callbacks deterministically with `ccb_headless` in [Debugging, Hot-Reload & Autocomplete](debugging-and-testing.md).
- **API dictionary volumes**:
    - [State, Tasks & Presentation](../api/lua/v1/reference/state-tasks-presentation.md) (`ccb.presentation` and `PlatformCanvasContext` method cards)
    - [NPCs, Factions & Missions Services](../api/lua/v1/reference/services-npcs.md#ccbplatforminteractionapi) (`ccb.services.interaction` options and result schemas)
    - [Combat, Monsters & Spawns Services](../api/lua/v1/reference/services-combat.md#ccbtargetingapi) (`ccb.services.targeting` spatial cursor pickers)
    - [Time, Sound & Utility Services](../api/lua/v1/reference/services-utility.md#ccbplatformsoundapi) (`ccb.services.sound`, `tileset`, and `variables`)
    - [Character & Progression Services](../api/lua/v1/reference/services-characters.md#ccbachievementsapi) (`ccb.services.achievements` and `statistics`)
    - [Content Builders Dictionary](../api/lua/v1/reference/content.md) (`Widget`, `extend_sidebar`, `SoundEffect`, `Playlist`, `Achievement`, and `EventStatistic`)
