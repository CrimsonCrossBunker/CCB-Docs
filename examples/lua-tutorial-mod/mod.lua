local ccb = require("ccb")

return ccb.ModDefinition {
    id = "ccb_docs_tutorial_mod",
    name = ccb.content.text("CCB Docs Tutorial Mod"),
    version = "0.1.0",
    dependencies = { "ccb" },
    ordered_data_files = true,
}
