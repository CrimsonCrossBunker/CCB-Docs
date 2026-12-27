---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.ui-canvas-and-media
title: 弹窗菜单、画布与音效贴图
language: zh_CN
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/ui-canvas-and-media/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.ui-canvas-and-media%29%3A+&body=Document+ID%3A+mods.ui-canvas-and-media%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 弹窗菜单、画布与音效贴图

一把会弹出模式切换菜单的多功能终端、一块实时显示反应堆压力的自绘仪表盘、一次能把隔墙丧尸引过来的警报鸣笛、一套专属物品贴图，再加上玩家通关时的成就解锁弹窗——这些直接触达玩家感官的交互反馈，决定了你的 Mod 玩起来像“临时拼凑的脚本”还是“浑然一体的正式扩展”。

查阅完整字典：[状态、任务与弹窗](../api/lua/v1/reference/state-tasks-presentation.md) · [NPC、派系与交互接口](../api/lua/v1/reference/services-npcs.md#ccbplatforminteractionapi) · [战斗与地图瞄准接口](../api/lua/v1/reference/services-combat.md#ccbtargetingapi) · [时间、音效与贴图接口](../api/lua/v1/reference/services-utility.md#ccbplatformsoundapi) · [角色、成就与统计接口](../api/lua/v1/reference/services-characters.md#ccbachievementsapi)。

---

## 界面与多媒体运行机制

在旧世代单机引擎里，脚本弹窗往往直接阻塞底层主线程（旧式 `uilist`），一旦放进多人联机、确定性录像回放（`--replay-play`）或无窗口自动化测试（`ccb_headless`）就会当场死锁。CCB 为所有玩家决策与视听接口制定了清晰的隔离契约：

1. **基于 `ChoiceSpec` 的可回放非阻塞协议**：
    - `ccb.presentation`、`ccb.services.interaction` 与 `ccb.services.targeting` 在底层统一走可录制、可回放的决策协议，绝不暴露裸 UI 窗口句柄。
    - 在无图形界面的 `ccb_headless` 自动化测试中，必填菜单会自动选中第一条可用项、可取消菜单自动走取消分支，而纯图形画布 `ccb.presentation.canvas` 则直接返回 `false` 跳过渲染回调，保证脚本在服务器与测试环境中零报错运行。
2. **`ccb.presentation` 与 `ccb.services.interaction` 怎么选**：

| 对比维度 | `ccb.presentation` | `ccb.services.interaction` |
| --- | --- | --- |
| **定位与返回值** | 简洁直观的 Mod 快捷弹窗；直接返回选中的 `id` 字符串、输入文本或 `nil`（取消） | 精细可控的底层交互协议；返回 `{ accepted, cancelled, index, id / value }` 结构表 |
| **菜单精细控制** | 支持 `label`、`description`、`enabled` 及全员统一的地图标记坐标 `position` | 支持单字符快捷键 `hotkey`、`allow_cancel`、`highlight_disabled` 与强制开关描述栏 |
| **文本与数字输入** | `input_text` 支持 `max_length` 与纯数字过滤 `only_digits` | 提供专用整数输入框 `input_number`、历史记录键 `identifier` 与延迟求值文本回调 |
| **多媒体专属能力** | 独有 2D 图形画布 `canvas`、多样式通知（`notice_large` / `notice_top`）与直接播 Mod 音频 `play_sound` | 不负责图形画布与音频播放 |

3. **加载时机、路径沙箱与数值单位**：
    - **加载期注册 vs 运行期触发**：侧边栏组件（`Widget` / `define_widget` / `extend_sidebar`）、Mod 专属贴图集（`ccb.services.tileset.register`）、音效与歌单（`SoundEffect` / `Playlist`）以及成就和事件统计（`Achievement` / `define_achievement` / `EventStatistic`）必须在 `world_ready` 之前的加载期完成声明；弹窗、瞄准、播音与解锁成就则在 `world_ready` 后的活跃回调中调用。
    - **Mod 根目录路径沙箱**：`play_sound`、`canvas` 的 `music` 以及 `tileset.register` 的图集图片都只接受**当前 Mod 根目录内部的相对路径**，任何绝对路径或 `..` 越界访问都会被直接拦截。
    - **关键单位**：客户端播放音量范围为 **`0..128`**（`play_sound` 默认 `100`，`play_if_audible` 默认 `80`），而模拟世界中能惊动怪物的物理响度范围为 **`0..1000`**；画布帧间隔与环境音淡入时间单位为**毫秒**（`ms`），画布颜色通道使用 **`0..1` 浮点数 RGBA**。

---

## 通知、菜单与文本数字输入

无论是像官方示例 `Lua_First_Example/runtime/tutorial_ui.lua` 那样搭建一套循环子菜单终端，还是让玩家给信标命名、输入提取数量，两套弹窗接口都能在十几行内搞定。

### 轻量弹窗与多级终端菜单

在不需要手写快捷键或区分“输入了默认值”与“按下 Esc 取消”的场景中，`ccb.presentation` 是最顺手的首选。配合 `while true` 循环就能做出清晰的多级终端界面：

```lua
local ccb = require("ccb")

-- 用 while 循环构建可反复操作的终端菜单，玩家按 Esc（返回 nil）或选 exit 时退出
while true do
    local choice = ccb.presentation.choose("=== 净水中继控制台 ===", {
        { id = "scan", label = "水质共振扫描", description = "检测当前区块地下水污染度" },
        { id = "rename", label = "重命名信标", description = "修改地图标记显示名称" },
        { id = "purge", label = "高压反冲排污", description = "缺少高压阀组件", enabled = false },
        { id = "exit", label = "退出终端", description = "关闭面板并返回世界" },
    })
    if not choice or choice == "exit" then
        break
    elseif choice == "scan" and ccb.presentation.confirm("确认消耗 1 点滤芯耐久执行扫描？") then
        ccb.presentation.notice("扫描完成：未检出异常孢子。")
    elseif choice == "rename" then
        -- 弹出文本输入框，限制最多 32 个 Unicode 字符；按 Esc 取消时返回 nil
        local tag = ccb.presentation.input_text("输入新信标代号：", { initial = "东区一号", max_length = 32 })
        if tag and tag ~= "" then ccb.state.world.set("relay_tag", tag) end
    end
end
```

`ccb.presentation` 弹窗方法与配置字段全解：

- **四种提示横幅**：`notice(message)`（标准弹窗）、`notice_any_key(message)`（按任意键继续提示）、`notice_large(message)`（大版面长文弹窗，适合章节说明或诊断报告）与 `notice_top(message)`（屏幕顶部提示）。
- `confirm(question)`：返回 `true`（确认）或 `false`（取消）。
- `choose(prompt, entries)`：
    - `entries` 必须是 `1..N` 连续稠密数组（允许空数组，严禁含空洞或非整数键）。
    - 每项 `PlatformChoice` 支持必填的 `id`（选中后原样返回的字符串）与 `label`（显示名称），以及可选的 `description`、`enabled`（默认 `true`，设 `false` 呈置灰禁用）和 `position`（已加载地图的 `abs_ms` 预览坐标——注意**要么所有选项都填 `position`，要么全都不填**）。
- `input_text(prompt, options?)`：`options` 支持 `initial`（初始文本）、`description`（辅助说明）、`width`（`0..240` 字符宽，`0` 用原生默认）、`max_length`（`1..32768` 个 Unicode 字符）与 `only_digits`（设为 `true` 时拒绝一切非数字输入）；取消时返回 `nil`。

### 快捷键菜单与整数输入

当你想给常用操作固定单键热键（比如按 `q` 快速补给、按 `d` 排空储罐），或者需要输入精确的整数配额并明确知道玩家是否按了取消时，改用 `ccb.services.interaction`：

```lua
local ccb = require("ccb")

-- 打开带固定单字符快捷键与禁用项高亮的菜单，返回包含 accepted / cancelled 的结果表
local pick = ccb.services.interaction.choose({
    { id = "dispense", label = "定量提取净水", description = "按毫升提取储罐净水", hotkey = "d" },
    { id = "lockdown", label = "紧急封闭阀门", description = "需要管理员密钥", hotkey = "l", enabled = false },
}, {
    title = "储水罐阀门操作",
    allow_cancel = true,
    highlight_disabled = true,
})

if pick.accepted and pick.id == "dispense" then
    -- 弹出专用整数输入框（默认填 500 毫升）；取消时 res.cancelled 为 true 且 value 回退为默认值
    local amt = ccb.services.interaction.input_number("请输入提取净水量（单位：ml）：", 500)
    if amt.accepted and amt.value > 0 then
        ccb.services.message(string.format("已提取 %d ml 净水。", amt.value), "good")
    end
end
```

`ccb.services.interaction` 核心参数与默认行为：

- `interaction.choose(entries, options?)`：
    - `entries` 须为**非空**稠密数组；每项支持 `id`、`label`、`description`、`enabled` 与 `hotkey`（**恰好 1 字节**的原生字符；省略时由引擎自动分配，传空格 `" "` 可显式禁用该行热键）。
    - `options`：`title`（默认 `"Select an option."`）、`allow_cancel`、`highlight_disabled`、`show_descriptions`（默认只要任一选项有非空描述即自动开启右侧说明栏）。
    - 返回 `{ accepted: boolean, cancelled: boolean, index?: integer, id?: string }`。
- `interaction.input_number(description, default_value)`：返回 `{ accepted, cancelled, value }`；玩家按取消时 `accepted == false` 且 `value` 保持传入的 `default_value`。
- `interaction.input_text(title, options?)`（必须在可写回调中调用）：`title`、`options.description` 与输入历史分组键 `options.identifier` 均支持传字符串或单次求值的 `function() return "..." end`；`width` 默认 `40`，`default` 默认空串，返回 `{ accepted, cancelled, value }`。
- `interaction.confirm(message)`：返回布尔确认结果。

---

## 地图选格与生物瞄准

想做一件自定义钩爪、指向性法杖、无人机侦察镜或矩形建筑规划器，让玩家移动地图准星点选目标格或目标生物？`ccb.services.targeting` 封装了全部 10 种原生空间选点交互：

```lua
local ccb = require("ccb")

-- 让玩家在视野内 12 格范围内移动准星选一个绝对地图格（abs_ms），按 Esc 取消返回 nil
local target_pos = ccb.services.targeting.choose_visible_map_square("选择脉冲信标投射落点：", 12)
if not target_pos then
    return
end

-- 检查目标格周围半径 0 格内是否站着存活生物，实施精准点名
local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    local page = ccb.services.creatures.nearby(avatar, { origin = target_pos, radius = 0, limit = 4 })
    if page.ok ~= false and #page.items > 0 then
        ccb.services.message("已锁定目标：" .. page.items[1].name, "info")
    end
end
```

`ccb.services.targeting` 十大选点函数速查（玩家按 Esc 取消或无合法候选格时**统一返回 `nil`**，提示文本上限均为 `1024` UTF-8 字节）：

| 函数签名 | 返回坐标类型 | 典型场景与默认规则 |
| --- | --- | --- |
| `choose_visible_map_square(msg, range)` | `TripointCoord`（`abs_ms`） | 远程瞄准或投掷：限制在主角视野且距离 `0..1000` 格内 |
| `choose_map_square(msg, center?, allow_vertical?)` | `TripointCoord`（`abs_ms`） | 自由移动光标选已加载地图格；`allow_vertical` 默认 `false`（禁切 Z 层） |
| `choose_adjacent(msg, allow_vertical?)` | `TripointCoord`（`abs_ms`） | 点选紧邻的一格（如撬锁、安置家具），返回绝对地图格坐标 |
| `choose_direction(msg, allow_vertical?)` | `TripointCoord`（`rel_ms`） | 选择朝向偏移量（如 `{ x = 1, y = 0, z = 0 }`），适合推拉或喷射方向 |
| `choose_adjacent_where(msg, fail_msg, candidates, vert?, auto?)` | `TripointCoord`（`abs_ms`） | 仅允许从紧邻的 `candidates` 候选格数组中挑一格；`auto` 默认 `true`（仅 1 个合法格时免按键自动选中） |
| `choose_adjacent_where_at(center, msg, fail_msg, cands?, vert?, auto?)` | `TripointCoord`（`abs_ms`） | 以指定 `center` 为中心筛选紧邻候选格（兼容以同伴或远程机关为中心） |
| `choose_adjacent_for_action(msg, fail_msg, action, vert?, auto?)` | `TripointCoord`（`abs_ms`） | 按原生邻格动作名自动过滤可交互邻格 |
| `choose_area(msg, start?, allow_vertical?)` | `{ first, second }`（`abs_ms`） | 拉框圈选矩形对角顶点，适合自定义区域规划或批量清障 |
| `choose_overmap_point(msg, center?, distance?)` | `TripointCoord`（`abs_omt`） | 打开大地图光标选取远方大地图格坐标（如空投信标、远程传送点） |
| `look_around()` | `TripointCoord`（`abs_ms`） | 直接调起原生环顾检视模式，返回玩家最终停驻查看的地图格 |

---

## 自绘画布与侧边栏仪表

除了瞬时弹窗外，CCB 还支持两类高表现力图形界面：用 `ccb.presentation.canvas` 打开带独立帧循环的 **2D 交互小面板**，以及用 `ccb.content.Widget` 和 `extend_sidebar` 往主界面右侧状态栏嵌入**常驻 HUD 仪表**。

### 绘制交互画布与进度条

调用 `ccb.presentation.canvas(options, draw)` 可在运行期打开一个默认 `960×720` 逻辑像素、默认 `60` FPS 的原生 ImGui 渲染面板。面板开启期间**不会推进任何游戏回合**，支持直接画矩形色块、彩色文字、图块集精灵图标与可点击按钮，并实时响应键盘和鼠标：

```lua
local ccb = require("ccb")
local pressure = 0.65 -- 当前反应堆压力比例（0.0 到 1.0）

-- 打开 480x260 逻辑像素的自绘监控面板；无图形渲染器时安全返回 false
ccb.presentation.canvas({ title = "净水反应堆监控仪", width = 480, height = 260, fps = 60 }, function(ctx)
    -- 按 Q 或空格键泄压，每帧按 delta_ms（毫秒）平滑衰减；按 Escape 关闭面板
    if ctx:key_down("space") or ctx:key_pressed("q") then
        pressure = math.max(0.0, pressure - (ctx.delta_ms / 1000.0) * 0.4)
    end
    -- 用两个 0..1 RGBA 浮点颜色矩形拼出底框与动态进度条
    ctx:rect(24, 24, 432, 212, 0.08, 0.11, 0.15, 0.95)
    ctx:rect(48, 96, 384, 28, 0.18, 0.22, 0.28, 1.0)
    ctx:rect(48, 96, 384 * pressure, 28, 0.20, 0.78, 0.55, 1.0)
    -- 绘制已注册贴图图标（不可用时返回 false）与实时读数文本
    ctx:sprite("lua_first_cleanwater_cell", 48, 42, 32, 32)
    ctx:text(92, 50, string.format("堆芯压力：%d%%（按住空格泄压）", math.floor(pressure * 100)), 0.9, 0.95, 1.0, 1.0)
    if ctx:button("close_btn", "关闭监控台", 170, 176, 140, 36) then
        ctx:close()
    end
end)
```

画布配置（`PlatformCanvasOptions`）与帧上下文（`PlatformCanvasContext`）规则：

- **面板参数与边界**：`title`（`1..256` 字节）；`width` / `height`（逻辑像素 `1..2048`，默认 `960×720`，引擎自动按显示器缩放适配）；`fps`（`15..120`，默认 `60`）；`allow_quit`（默认 `true`；若设为 `false` 禁用右上角关闭键，回调内**必须**提供调用 `ctx:close()` 的退出按钮）；`music`（Mod 内相对音频路径，打开期间临时切换背景乐，任何退出或报错都会自动恢复原背景音乐）。禁止在画布回调内嵌套再开第二个画布。
- **严禁跨帧缓存 `ctx`**：`ctx` 仅在当帧 `draw(ctx)` 执行期间有效，只读属性包括 `ctx.width`、`ctx.height`、`ctx.elapsed_ms`（开启以来累计真实毫秒）与 `ctx.delta_ms`（距上一帧真实毫秒，上限封顶 `250 ms` 防卡顿跳变）。
- **每帧 `4096` 图元配额与输入读取**：
    - 绘制图元（坐标 `±8192`，尺寸 `0..8192`，颜色 `0..1` RGBA）：`ctx:rect(x, y, w, h, r, g, b, a)`、`ctx:text(x, y, str, r, g, b, a)`（最长 `4096` 字节）、`ctx:sprite(tile_id, x, y, w, h)`（贴图存在并成功绘制时返回 `true`）及 `ctx:button(id, label, x, y, w, h, request_focus?)`（同一帧内按钮 `id` 必须唯一，点击当帧返回 `true`）。
    - 键鼠状态：`ctx:key_down(key)`（按住）与 `ctx:key_pressed(key)`（当帧按下沿触发）支持不区分大小写的 `"w"`/`"a"`/`"s"`/`"d"`、方向键 `"up"`/`"down"`/`"left"`/`"right"`、`"space"`、`"enter"`、`"escape"`、`"tab"`、`"shift"`、`"ctrl"`、`"e"`、`"r"`、`"q"`、`"f"` 与 `"1"`..`"9"`（未知键名安全返回 `false`）；`ctx:mouse()` 返回逻辑像素下的 `{ x, y, inside, left_down, left_pressed, right_down, right_pressed }`。

### 扩展主界面侧边栏组件

如果你想在游戏平时走路战斗的右侧状态栏里常驻一行“滤芯能量”或自定义状态指示灯，无需每回合弹窗——在加载期定义 `Widget` 并调用 `ccb.content.extend_sidebar` 挂载即可：

```lua
local ccb = require("ccb")

-- 注册子句判定回调：当主角持久化状态中的反应堆过热标记为真时点亮警告字样
ccb.runtime.handler("my_mod_reactor_hot_clause", function(payload)
    return ccb.state.character.get("reactor_overheated", false) == true
end, 1)

-- 在 main.lua 中定义条件文字侧边栏组件，并追加到原版侧边栏布局末尾
ccb.content.Widget {
    id = "cleanwater_reactor_status_widget",
    label = ccb.content.text("净水核心"),
    style = "text",
}:clause({
    id = "hot",
    text = ccb.content.text("过热告警"),
    color = "red",
    condition = "my_mod_reactor_hot_clause",
}):default_clause({ text = ccb.content.text("运转正常"), color = "light_green" })

ccb.content.extend_sidebar("sidebar_classic", { "cleanwater_reactor_status_widget" })
```

侧边栏组件两种写法与核心选项：

- **`main.lua` 构建器（`ccb.content.Widget`）**：支持链式追加 `:clause(options)`（含 `id`、`text`、`symbol`、`color`、`value`、`parse_tags`、`widgets` 与命名布尔回调 `condition`）及兜底 `:default_clause(options)`；需要后续在同一 Mod 内二次编辑时可调 `ccb.content.edit_widget(id)`。
- **`*.data.lua` 有序声明（`ccb.content.define_widget`）**：支持 `copy_from`、数值仪表 `style`（如数字、进度条、符号条）、`colors` 渐变色阶与 `breaks` 阈值数组、免写回调的静态条件工厂 `ccb.content.widget_conditions.compare(reading, op, threshold, arg?)` 与 `widget_conditions.test(state, arg?)`，或者绑定返回动态数值区间的 `custom_handler`。
- **挂载到侧边栏（`ccb.content.extend_sidebar(sidebar_id, children_ids)`）**：按当前 Mod 的加载顺位把一组自定义 `Widget` ID 追加进目标侧边栏面板。

---

## 音效、音乐与自定义贴图

出色的视听反馈同样区分“仅玩家耳机里听见的界面音效”与“游戏世界里会引来丧尸群的物理声响”。

### 客户端音效、音景与物理声源

在运行期，`ccb.services.sound` 负责音效包变体播放、多声道环境音景与地图物理发声；若你的 Mod 自带独立 `.ogg` / `.wav` 文件，也可直接用 `ccb.presentation.play_sound` 播放，或在加载期通过 `ccb.content.SoundEffect` 与 `Playlist` 注册进音效包与音乐列表：

```lua
local ccb = require("ccb")

-- 1. 直接播放当前 Mod 目录内的相对路径音效文件（客户端音量 0..128，默认 100，不惊动怪物）
ccb.presentation.play_sound("sounds/purifier_chime.ogg", 95)

-- 2. 在指定环境声道淡入循环背景音景（fade_in_ms 单位为毫秒，loops = -1 持续循环）
ccb.services.sound.play_ambient("cleanwater_hum", "default", 70, {
    channel = "indoors_env",
    fade_in_ms = 1200,
    pitch = 1.0,
})

-- 3. 在地图格发射响度 45（0..1000）的真实物理警报声：会吸引周围怪物并显示听觉方向字幕
ccb.services.sound.emit(
    beacon_pos,
    45,
    "alarm",
    ccb.services.translate("刺耳的高压排汽笛声！"),
    false
)
```

音频播放与注册接口全表：

- **客户端纯音频（不惊动怪物，音量 `0..128`）**：
    - `ccb.presentation.play_sound(relative_file, volume?)`：直接播放本 Mod 目录内音频文件（默认音量 `100`）。
    - `ccb.services.sound.play(id, variant, volume, options?)`：播放音效包中的 `(id, variant)`，`options` 支持声源角度 `angle_degrees` 及随机音高区间 `pitch_min` / `pitch_max`。
    - `ccb.services.sound.play_ambient(id, variant, volume, options?)`：在指定声道播放环境音；合法声道名可由 `sound.channels()` 动态查询（共 31 条，如 `"indoors_env"`、`"daytime_outdoors_env"`、`"underground_env"`、`"radio"`），`options` 支持 `channel`、`fade_in_ms`（毫秒）、`pitch` 与 `loops`。
    - `sound.play_if_audible(id, variant, volume?, native_direction?)` 与 `sound.play_from_outdoors(id, variant, volume?)`：自动检查主角是否耳聋/熟睡或身处地下深层（默认音量 `80`），通过门控返回 `true`。
- **模拟世界物理声源（会惊动怪物与 NPC，响度 `0..1000`）**：
    - `ccb.services.sound.emit(abs_ms_pos, volume, category, description, ambient?, id?, variant?)`：`volume` 决定在地图上传播的格数半径；`category` 取 `"alarm"`、`"combat"`、`"activity"`、`"destructive_activity"`、`"speech"`、`"electronic_speech"`、`"weather"`、`"music"`、`"alert"` 等原生类别；`description` 须传入已本地化好的字幕文本。
- **加载期扩展音效包与歌单**：`ccb.content.SoundEffect { id, variant?, season?, is_indoors?, is_night?, volume? }:file(rel_path)`（配合 `SoundEffectPreload` 预加载）以及 `ccb.content.Playlist { id, shuffle? }:track(rel_path, volume)`。

### 注册图块集与检测精灵贴图

想给你新加的物品、家具或怪物绑上专属 PNG 精灵图，无需手写复杂的旧式图块 JSON——在 `main.lua` 引导加载期（`world_ready` 之前）调用 `ccb.services.tileset.register(descriptor)` 即可一步挂载图集：

```lua
local ccb = require("ccb")

-- 先检查图块集注册配额，再在引导加载期将 Mod 内的 32x32 精灵图集挂载到主流图块集
local quotas = ccb.services.tileset.limits()
if quotas.definitions > 0 then
    ccb.services.tileset.register {
        id = "cleanwater_mod_sprites",
        compatibility = { "UltimateCataclysm", "Chibi_Ultica", "MshockXottoplus" },
        atlases = {
            {
                file = "gfx/cleanwater_atlas.png", -- 必须为当前 Mod 根目录内的相对路径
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

`ccb.services.tileset` 字段规范与运行期贴图可用性检测：

- **`tileset.register(descriptor)` 核心约束**：
    - 仅限在 `world_ready` 之前的 Mod 引导期调用；`id`（`1..256` 字节）在本 Mod 内唯一，`compatibility` 填写兼容的目标基础图块集名数组（不可为空），且必须至少提供 `atlases` 或 `overlay_ordering` 之一。
    - 每张 `atlases` 支持：Mod 内相对路径 `file`、必须成对提供的 `sprite_width` 与 `sprite_height`（`0..4096`）、偏移量 `sprite_offset_x` / `sprite_offset_y`（及 `*_retracted`）、缩放倍率 `pixelscale`（默认 `1.0`）、透明色键 `transparency = { r, g, b }`，以及 `tiles` 数组（每项支持 `id`、`fg`、`bg`、`rotates`、`multitile`、`subtile_scale`、`animated`、`height_3d` 与 `additional_tiles`）或 `ascii` 回退表。
    - `overlay_ordering` 支持最多 `4096` 条 `{ id = "变异或穿戴ID", order = 9999 }` 图层前后顺序声明；全部容量上限可随时通过 `ccb.services.tileset.limits()` 读取。
- **检测当前图块集与精灵是否可用**：当玩家开启纯字符模式或切换了不在 `compatibility` 列表里的图块集时，在自绘画布 `PlatformCanvasContext` 中调用 `local ok = ctx:sprite("tile_id", x, y, w, h)` 会干净地返回 `false`——你可以据此无缝回退为 `ctx:text(...)` 字符图标；而在普通地图渲染中，为物品和怪物填好 `looks_like = "原版相近ID"` 即可自动获得原版贴图回退。

---

## 成就解锁与生涯数据统计

用里程碑成就与生涯统计面板记录玩家的高光时刻，由 `ccb.services.achievements` 与 `ccb.services.statistics` 两套接口协同支撑。

### 定义与解锁自定义成就

成就有两种触发方式：在 `*.data.lua` 中用 `ccb.content.define_achievement` 绑定事件统计阈值由引擎自动判定（或设 `manual = true` 交由脚本手动颁发），亦可在 `main.lua` 用 `ccb.content.Achievement` 快速声明；进入世界后通过 `ccb.services.achievements` 查询进度或直接解锁：

```lua
local ccb = require("ccb")
local types = ccb.services.types

-- 在运行期查询成就当前状态，若尚未达成则直接解锁（仅在状态首次变为达成时 value 为 true）
local ach_id = types.id("achievement", "ach_first_cleanwater_purified")
local state = ccb.services.achievements.get(ach_id)
if state.ok and state.value.pending then
    local awarded = ccb.services.achievements.complete(ach_id)
    if awarded.ok and awarded.value then
        ccb.services.message("解锁新成就：" .. state.value.name, "good")
    end
end
```

成就定义构建器与运行期接口对比：

- **加载期声明**：
    - `ccb.content.Achievement { id, name, description?, is_conduct? }:hidden_by("前置成就ID")`（`main.lua` 快捷构建器；行为准则另有 `Conduct`）。
    - `ccb.content.define_achievement(options)` 与 `define_conduct(options)`（`*.data.lua` 有序声明）：支持 `copy_from`、`hidden_by`、`time_limit = { since = "cataclysm" | "game_start", comparison = "<=", duration = "3 days" }`、`manual = true`（手动授予成就传空需求表 `requirements = {}`），以及自动追踪的 `requirements = { { statistic = "...", comparison = ">=", target = 10 } }`。
- **`ccb.services.achievements` 运行期方法**：
    - 查静态目录：`definitions(options?)`（支持 `offset`、`limit`、`query`、`conduct`、`manually_given`；**切勿**在此传实时过滤项 `completion` 或 `valid`）与 `definition(ach_id)`，返回裸表快照。
    - 查本局实时进度：`list(options?)`（额外支持按 `completion` 与 `valid` 筛选）与 `get(ach_id)`，返回 `CcbResult`（含 `pending`、`completed`、`failed`、`hidden` 与格式化好的进度文案 `ui_text`）。
    - **解锁、上报与开关**：`achievements.complete(ach_id)` 可将任意追踪中的待达成成就按原生颁奖流程直接标记为完成；而 `achievements.report(ach_id, completion)` 与 `achievements.reset(ach_id)` **仅限**标记为 `manually_given`（`manual = true`）的手动成就使用（对自动统计成就调用会返回 `not_manual` 错误）；`set_enabled(boolean)` 可全局启停本局成就追踪。

### 读取与定制生涯统计指标

`ccb.services.statistics` 连接着引擎底层的生涯统计追踪器（`stats_tracker`），可以随时读取玩家本局击杀怪物数、制作物品次数、行走步数、各类原生事件分桶历史以及总得分：

```lua
local ccb = require("ccb")
local types = ccb.services.types

-- 注意：统计项的强类型 GameId 种类名固定为 "event_statistic"（切勿误写成 "statistic"）
local kills_id = types.id("event_statistic", "num_avatar_kills")
local kills_res = ccb.services.statistics.value(kills_id)
if kills_res.ok then
    ccb.services.message("本局累计击杀数：" .. tostring(kills_res.value.value), "info")
end

-- 按关键词检索已注册的制作或移动相关统计项定义目录（只读阶段同样安全可用）
local defs = ccb.services.statistics.definitions({ query = "craft", limit = 10 })
for _, item in ipairs(defs.items) do
    -- item 包含 id、本地化 description、值类型 type 与单调性 monotonicity
end
```

`ccb.services.statistics` 全家桶与自定义计数技巧：

- **查统计项定义与实时累计值**：
    - `statistics.definitions(options?)` 与 `statistics.definition(stat_id)`：读取静态定义快照（直接返回裸表；**谨记构造 ID 时种类名填 `"event_statistic"`**）。
    - `statistics.values(options?)` 与 `statistics.value(stat_id)`：读取当前世界中的实时累计值快照（返回 `CcbResult`）。
- **查原生事件历史分桶、事件变换与得分**：
    - `statistics.event_types(options?)` 列出全部受追踪的原生事件类型；`statistics.event(event_name, { offset?, limit? })` 读取某类原生事件（如击杀、合成、穿戴）按参数组合聚合的发生次数、首次与最近发生时间（**注意**：`statistics.event` 不接受非空 `options.query` 过滤）。
    - `statistics.transformations(options?)` / `transformation(id, options?)`（`GameId<event_transformation>`）与 `statistics.scores(options?)` / `score(id)`（`GameId<score>`）用于查询派生事件过滤流与生涯得分面板。
- **记录 Mod 自定义玩法计数**：
    - 若只需为自己的终端面板或剧情保留持久化计数，优先存入本 Mod 隔离的 `ccb.state.character.set("my_craft_count", n)`（详见[给游戏写逻辑](scripting-and-services.md)）。
    - 若希望你的自定义指标接入原生统计流与自动成就判定，可在加载期声明 `ccb.content.EventTransformation` 与 `ccb.content.EventStatistic`（及 `Score`），并在运行期调用 `ccb.services.variables.set_string_notifying(avatar, key, value)` 写入角色变量并即时广播原生变量变更事件，让关联的统计项、侧边栏 `Widget` 与自动成就同步刷新。

---

## 延伸阅读与接口字典

- **配套进阶教程**：
    - 回顾 `ccb.state` 持久化存储、`ccb.tasks` 定时任务与 `CcbResult` 错误处理，请参阅 [给游戏写逻辑](scripting-and-services.md)。
    - 想在角色近战命中、合成出炉或安装义体等时刻触发上述音效、弹窗与成就，请接续阅读 [在游戏事件里插代码](native-hooks-and-events.md)。
    - 想了解如何在 `ccb_headless` 无界面环境下自动化验证包含菜单和画布的脚本，请参阅 [调试、热重载与补全](debugging-and-testing.md)。
- **完整 API 参考分卷**：
    - [状态、任务与弹窗](../api/lua/v1/reference/state-tasks-presentation.md)（`ccb.presentation` 与 `PlatformCanvasContext` 完整签名）
    - [NPC、派系与任务接口](../api/lua/v1/reference/services-npcs.md#ccbplatforminteractionapi)（`ccb.services.interaction` 全部选项与返回结构）
    - [战斗、怪物与法术接口](../api/lua/v1/reference/services-combat.md#ccbtargetingapi)（`ccb.services.targeting` 十大空间选点函数卡片）
    - [时间、弹窗与工具接口](../api/lua/v1/reference/services-utility.md#ccbplatformsoundapi)（`ccb.services.sound`、`tileset` 与 `variables` 详情）
    - [角色与属性接口](../api/lua/v1/reference/services-characters.md#ccbachievementsapi)（`ccb.services.achievements` 与 `statistics` 完整参考）
    - [内容定义字典](../api/lua/v1/reference/content.md)（`Widget`、`extend_sidebar`、`SoundEffect`、`Playlist`、`Achievement`、`EventStatistic` 构建器）
