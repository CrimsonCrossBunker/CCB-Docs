local ccb = require("ccb")

-- Loaded during ordered data loading because mod.lua sets ordered_data_files = true.
ccb.content.define_item {
    id = "tutorial_water_sensor",
    category = "tools",
    name = ccb.content.plural_text("water purity sensor", "water purity sensors"),
    description = ccb.content.text("A compact probe built with Lua Platform v1."),
    mass = "120 g",
    volume = "100 ml",
    price = "15 USD",
    materials = { "plastic", "steel" },
    symbol = "?",
    color = "light_cyan",
}
