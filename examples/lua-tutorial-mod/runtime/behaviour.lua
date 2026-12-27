local ccb = require("ccb")

local behaviour = {}

local function unwrap(result, label)
    if not result.ok then
        error(label .. " failed: " .. tostring(result.error and result.error.code))
    end
    return result.value
end

function behaviour.on_world_ready(event)
    if not ccb.state.world.get("tutorial_greeted", false) then
        ccb.state.world.set("tutorial_greeted", true)
        ccb.services.message(ccb.services.translate("Tutorial Mod loaded."))
    end
    if event and event.new_game then
        local avatar = ccb.services.handles.avatar()
        if avatar and avatar:is_valid() then
            local snap = unwrap(ccb.services.creatures.snapshot(avatar), "creatures.snapshot")
            ccb.state.character.set("spawn_pos", snap.position)
        end
    end
end

function behaviour.use_beacon(context)
    local uses = ccb.state.character.get("beacon_uses", 0) + 1
    ccb.state.character.set("beacon_uses", uses)

    local choice = ccb.presentation.choose("Signal beacon mode:", {
        { id = "ping", label = "Schedule a 5-turn ping" },
        { id = "status", label = "Show current position and turn" },
    })

    if choice == "ping" and context.character and context.character:is_valid() then
        ccb.tasks.after(5, "tutorial_beacon_ping", { seq = uses }, 1, "character", context.character)
        context:message("Scheduled beacon ping #" .. uses .. ".")
    elseif choice == "status" and context.character and context.character:is_valid() then
        local snap = unwrap(ccb.services.creatures.snapshot(context.character), "creatures.snapshot")
        local now = ccb.services.time.snapshot().turn
        context:message("Used " .. uses .. " time(s) at turn " .. tostring(now)
            .. " (" .. snap.position.x .. ", " .. snap.position.y .. ", " .. snap.position.z .. ").")
    end
    return 0
end

function behaviour.beacon_ping(task)
    ccb.services.message("Beacon ping #" .. tostring(task.payload.seq) .. " received.")
end

return behaviour
