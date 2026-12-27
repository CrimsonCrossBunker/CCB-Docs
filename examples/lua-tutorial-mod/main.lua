local ccb = require("ccb")
local behaviour = require("runtime.behaviour")

assert(ccb.platform_version == 1,
    "This Mod requires CCB Lua Platform v1; got " .. tostring(ccb.platform_version))

-- Register named runtime handlers (versioned payloads survive save/reload).
ccb.runtime.handler("tutorial_on_world_ready", behaviour.on_world_ready, 1)
ccb.runtime.handler("tutorial_use_beacon", behaviour.use_beacon, 1)
ccb.runtime.handler("tutorial_beacon_ping", behaviour.beacon_ping, 1)

ccb.runtime.on("world_ready", "tutorial_on_world_ready")

-- Stage a pure-Lua item and recipe using transactional content builders.
local beacon = ccb.content.Item {
    id = "tutorial_signal_beacon",
    name = ccb.content.text("signal beacon"),
    description = ccb.content.text("A tiny beacon demonstrating Lua Platform v1 handlers and tasks."),
    symbol = "*",
}
beacon:mass_grams(40)
beacon:volume_ml(20)
beacon:price_cents(400)
beacon:material("steel", 1)
beacon:on_use("tutorial_use_beacon", "Ping signal beacon")
ccb.content.add(beacon)

local recipe = ccb.content.Recipe {
    id = "tutorial_signal_beacon",
    result = "tutorial_signal_beacon",
    category = "CC_OTHER",
    subcategory = "CSC_OTHER_OTHER",
    skill = "fabrication",
    difficulty = 1,
    duration_moves = 500,
    autolearn = true,
}
recipe:component("scrap", 1)
ccb.content.add(recipe)
