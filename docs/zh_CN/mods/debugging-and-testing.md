---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.debugging-and-testing
title: 调试、热重载、补全与测试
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
- src/legacy_frontends/debug_console.cpp
- src/legacy_frontends/imgui/debug_console_hooks_tab.cpp
- src/legacy_frontends/imgui/debug_console_lua_tab.cpp
- src/legacy_frontends/imgui/debug_console_lua_errors_tab.cpp
- src/domains/systems/lua_error_log.h
- src/domains/systems/lua_error_log.cpp
- tools/lua_api/mod_sdk.py
- src/session/headless_main.cpp
source_symbols:
- LUA_ERROR_NOTIFY
- tab_hooks_view
- tab_lua_view
- tab_lua_errors_view
- requires_full_data_reload
- --list-hooks
- compare-release
source_queries: []
source_fingerprint: e4632b00ff8fc55c00faf983251f62eb592bb643072770682ab6808159a2e050
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 196c375f7fcf2428b27cb355554220371b78c83ea3d4dc6908c40e72e67ac882
prerequisites:
- mods.dialogue-and-mapgen
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; verified against Cataclysm-Cleanwater-Bomb source.
example_validation_ids:
- lua-sdk
- lua-mod-load
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: mods
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/debugging-and-testing/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/debugging-and-testing/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/debugging-and-testing/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/debugging-and-testing/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/legacy_frontends/debug_console.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/debug_console.cpp
- path: src/legacy_frontends/imgui/debug_console_hooks_tab.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/imgui/debug_console_hooks_tab.cpp
- path: src/legacy_frontends/imgui/debug_console_lua_tab.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/imgui/debug_console_lua_tab.cpp
- path: src/legacy_frontends/imgui/debug_console_lua_errors_tab.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/imgui/debug_console_lua_errors_tab.cpp
- path: src/domains/systems/lua_error_log.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/lua_error_log.h
- path: src/domains/systems/lua_error_log.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/lua_error_log.cpp
- path: tools/lua_api/mod_sdk.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/mod_sdk.py
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/headless_main.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.debugging-and-testing%29%3A+&body=Document+ID%3A+mods.debugging-and-testing%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 调试、热重载、补全与测试

写 Mod 最怕两件事：一是拼错一个字段名要重启整款游戏才能发现；二是玩家反馈某个存档坏了，自己却无从复现。CCB 为 Mod 作者准备了一整套从**写代码前**到**发布上线前**的效率工具链：

1. **编辑器内**：用 `mod_sdk.py` 一键生成 VS Code + LuaLS 类型补全，边打字边抓出拼写和参数类型错误。
2. **游戏窗口内**：打开调试控制台现场跑代码、看去重报错堆栈、检查跨 Mod 钩子归属，并一键热重载运行时脚本。
3. **命令行与自动化**：用 `inspect_state.py` 离线体检存档，用 `ccb_headless` 无界面跑回合验证，再配一套毫秒级 `.lua` 单元测试锁死核心逻辑。

相关参考：[常用写法速查：命令行工具](../api/lua/v1/cheatsheet.md#cli-and-tooling) · [接口返回值与常见坑](../api/lua/v1/reference/services-contracts.md) · [验证快速上手](../validation/quickstart.md) · [三层测试金字塔](../validation/testing.md)。

---

## 编辑器自动补全

CCB 的两千多个 Lua 函数、选项表和返回值全部声明在 `data/lua/types/ccb_platform_v1.d.lua` 中。给 VS Code 安装 **Lua** 扩展（`sumneko.lua` / `lua-language-server`）后，用仓库自带的 `tools/lua_api/mod_sdk.py` 就能把整份智能提示接入你的 Mod 目录：

```sh
# validation: lua-sdk
python3 tools/lua_api/mod_sdk.py init /path/to/my_mod
python3 tools/lua_api/mod_sdk.py check /path/to/my_mod
```

执行 `init` 后，工具会在你的 Mod 目录下创建三个只供编辑器读取的文件（游戏本体永远直接绑定内置 C++ `ccb` 模块，**不会**加载 `.ccb-sdk/` 里的声明文件）：

- `.ccb-sdk/ccb.lua`：完整拷贝自当前游戏版本的 `ccb_platform_v1.d.lua`，让编辑器立刻识别 `local ccb = require("ccb")`。
- `.ccb-sdk/version.json`：记录 `schema_version = 1`、`platform_version = 1`、`lua_version = "5.4"` 以及声明文件的 SHA-256 校验值。
- `.luarc.json`：自动配置 `"runtime.version": "Lua 5.4"`、`"workspace.library": [".ccb-sdk"]` 与 `"workspace.ignoreDir": [".ccb-sdk"]`。如果目录里已经有 `.luarc.json` 或 `.ccb-sdk`，`init` 会安全报错退出，绝不覆盖你手写的编辑器配置。

如果你的 Mod 还用到了 `require("ccb_hooks")`，只需把 `.luarc.json` 里的 `workspace.library` 扩充一行，连钩子参数表也能享受完整补全：

```json
{
  "runtime.version": "Lua 5.4",
  "workspace.library": [
    ".ccb-sdk",
    "/path/to/Cataclysm-Cleanwater-Bomb/data/lua/types"
  ]
}
```

### 初始化与升级检查

`tools/lua_api/mod_sdk.py` 共提供 4 个子命令，既能做本地静态体检，也能在游戏版本更新后对比哪些 API 发生了变化：

| 子命令与参数 | 作用与退出码规则 |
| --- | --- |
| `init <mod_dir> [--declarations <path>]` | 为尚无 `.ccb-sdk` 的 Mod 目录初始化编辑器补全与 `.luarc.json`（默认读取当前仓库 `ccb_platform_v1.d.lua`）。 |
| `check <mod_dir> [--language-server <bin>]` | 不启动游戏，直接调用 `lua-language-server --checklevel=Warning` 静态扫描整个 Mod；零警告返回退出码 `0`，发现警告或错误时逐行打印 `文件路径:行:列` 并返回 `1`。 |
| `compare-release <mod_dir> --declarations <path>` | 把 Mod 当前锁定的 `.ccb-sdk` 与新版游戏的 `.d.lua` 对比，以 JSON 输出 `added`、`removed` 和 `changed` 签名列表。 |
| `compare <old_mod_dir> <new_mod_dir>` | 对比两个不同 Mod 目录中的 `.ccb-sdk` 快照差异。 |

游戏升级到新版本后，先跑下面这条命令即可一眼看清有没有影响你 Mod 的函数改动：

```sh
python3 tools/lua_api/mod_sdk.py compare-release /path/to/my_mod \
    --declarations data/lua/types/ccb_platform_v1.d.lua
```

---

## 游戏内调试控制台

在游戏内打开调试控制台后，与 Lua Mod 关系最密切的是 **`Lua`**、**`Lua Errors`** 和 **`Hooks`** 三个标签页。

### 脚本面板与体检

切换到 **`Lua`** 标签页后，顶部下拉框可以选择当前已加载的任意 Mod 运行时环境，直接在它的独立虚拟机里交互测试代码：

- **多行即时执行器**：在代码框写完多行脚本后按 **`Ctrl+Enter`** 立即运行。按 `Ctrl+Up` / `Ctrl+Down`（单行时直接按上下方向键）或点开 `History` 下拉框可翻阅最近 **50 条**执行历史（自动跨会话保存）。工具栏还自带 `Turn`、`Avatar`、`GC Info`、`Print Demo` 四个一键插入代码模板。
- **输出格式化上限**：脚本里的 `print(...)` 与 `return` 结果都会显示在下方输出区。为了防止超大表卡顿界面，面板最多展示 **16 个**返回值、单个字符串最多显示 **1024 字节**、单张表最多展开 **20 个**原始键值，嵌套子表只显示类型而不触发 `__pairs` 或 `__tostring` 元方法（这只是界面展示截断，不影响脚本实际运行）。
- **无事务立即生效**：控制台里跑的代码**没有自动回滚**——如果第 2 行给主角加了血、第 4 行报错，第 2 行的加血依然保留；重载期间或回调重入期间禁止重复触发执行。
- **运行健康与任务监控**：点开折叠栏 **`Runtime Health & Tasks`**，能实时查看每个已启用 Mod 的 **Lua 内存占用**、已注册 `Handlers` 数量、`Hooks` 数量、排队中的持久 `Tasks` 数量，支持对单个 Mod 点 `Step` / `Full` GC 或点 `GC Full (All Mods)` 立即回收垃圾，并在下方表格直接核对 `avatar` 与 `character` 回合任务队列的到期回合 `Due Turn` 与键数量。

### 报错面板与提醒

无论是否开启游戏调试模式，所有 Lua 加载期与运行期错误都会自动收进 **`Lua Errors`** 标签页：

- **按签名智能去重**：引擎按 `(mod_id, source, handler, error)` 四元组归并相同报错，最多保留最近 **256 类**唯一错误，并记录首次发生回合、最近发生回合以及累计次数 `Count`（避免每回合触发的 Bug 瞬间刷爆日志）。
- **筛选与一键导出**：支持按 Mod、阶段 `Stage`（即 `source`）与任意关键词过滤堆栈；选中条目即可查看完整 Lua Traceback，并支持 **`Copy This Error`**、**`Copy Report`**（完整 Markdown 报告）、**`Copy JSON`** 或 **`Clear`** 清空。一旦存在未清空错误，控制台顶栏会常驻亮起红色 **`Lua Errors: N`** 快捷跳转按钮。

你可以通过面板左上角的 **Notify** 下拉框（对应游戏设置项 **`LUA_ERROR_NOTIFY`**）切换游玩时的报错提醒强度：

| `LUA_ERROR_NOTIFY` 取值 | 面板选项名称 | 游戏内表现 |
| --- | --- | --- |
| `popup`（默认） | `Popup alert (deduplicated)` | 首次遇到某条新错误时弹窗提醒，同一签名重复出错不再反复弹窗。 |
| `notice` | `Notice + console badge` | 不弹模态窗；在第 `1`、`10`、`100` 次及此后每满 `500` 次时往左下角消息栏推一条简短提示，并点亮控制台红标。 |
| `silent`（兼容 `record_only`） | `Record only` | 静默记入 `Lua Errors` 面板，完全不打断画面。 |

> 无界面运行（`ccb_headless`）与自动化测试期间永远不会弹出报错阻塞窗口。

### 钩子面板与追踪

切换到 **`Hooks`** 标签页，可以直观排查多 Mod 混装时的钩子覆盖关系：

- **单行回合观察框**：选定 Mod 后输入单行表达式按回车即可求值；勾选 `auto/turn` 后，每推进一回合都会自动重新计算最新值。
- **跨 Mod 钩子浏览器**：按钩子 ID 或 Mod 名称搜索，右侧详情栏会列出整数槽位 `slot`、`Kind`（`action` / `query` / `event`）、定义方 `owner_mod_id`、最终生效的 `when_owner_mod_id` 与 `run_owner_mod_id`。
- **冲突与包裹链透视**：如果两个无依赖关系的兄弟 Mod 同时 `override` 了同一个钩子，**`Sibling Conflicts`** 区块会用醒目黄字标出 `mod_a vs mod_b -> winner_mod_id`；下方依次展示完整的 **`Provider Chain`**、**`Wrappers`**、**`Listeners`** 和参数校验表，点击 **`Filter in Trace`** 还能一键跳到追踪页只看该钩子的调用轨迹。

### 常见报错排查

读报错条目时，按 **`Mod` → `Stage`（阶段）→ `Handler`（回调名）→ 错误正文与行号** 顺藤摸瓜最快。下面看两条新手最常碰到的真实引擎报错：

**案例一：静态物品 `description` 误传了单复数文本**

如果在加载 Mod 时看到如下报错：

```text
item description does not accept plural text
```

原因是物品 `name` 支持单复数 `ccb.content.plural_text(...)`，但说明文字 `description` 只接受单数文本。把 `description` 改成 `ccb.content.text(...)` 即可修复：

```lua
local ccb = require("ccb")

-- 物品名称支持单复数 plural_text，但说明文本 description 只接受单数 text(...)
ccb.content.define_item {
    id = "my_first_charm",
    name = ccb.content.plural_text("lucky charm", "lucky charms"),
    description = ccb.content.text("A tiny charm carved by Lua."),
}
```

**案例二：跨读档或跨热重载缓存了失效的 `GameHandle`**

如果你把某次回调拿到的 `avatar` 句柄存进了模块顶层 `local cached_avatar` 变量，在热重载脚本、读档或切换世界后继续拿它调服务，会收到 `stale_world` 或 `stale_runtime` 错误：

```text
stale_world: GameHandle belongs to a different world generation
```

`GameHandle` 严格绑定创建它时的运行时世代与世界世代。正确做法是在每次回调内部现场获取句柄并检查 `:is_valid()`：

```lua
local ccb = require("ccb")

local function heal_player_safely()
    -- 每次回调执行时现场取回当前世界世代的主角句柄，切勿缓存在模块顶层变量里
    local avatar = ccb.services.handles.avatar()
    if not avatar or not avatar:is_valid() then
        return
    end
    -- 全身各部位恢复 5 点生命值
    ccb.services.characters.heal_all(avatar, 5)
end
```

---

## 脚本热重载规则

调整回调数值、对话分支或钩子逻辑时，完全不必退出游戏——通过以下任一入口即可原地热重载所有已启用 Mod 的 Lua 脚本：

- **调试菜单 → 游戏 → `Reload Lua Mod scripts`**（支持在调试动作列表直接按键搜索）。
- 调试控制台 **`Lua` 标签页**顶部的 **`Reload Lua Mod scripts`** 按钮。

按下热重载按钮后，引擎在后台按严格事务步骤完成热替换：

1. **检查执行栈空闲**：确认当前没有正在进行中的重载，且所有 Mod 的 Lua 调用栈均为空（因此在控制台代码或回调运行中途无法嵌套触发热重载）。
2. **预加载候选状态并比对静态内容指纹**：引擎在独立候选虚拟机中重新跑一遍所有已启用 Mod，并计算静态内容指纹。如果指纹一致才继续切换；如果静态定义变了，引擎立即丢弃候选虚拟机，保留原运行环境不动。
3. **平滑迁移运行时状态**：对旧运行时依次触发 `shutdown`，作废旧世代的所有 `GameHandle`、地图/大地图/尸潮令牌、打开中的对话会话和交易报价；同时把内存里的 **`ccb.state.world`**、**`ccb.state.character`**、排队中的 **`ccb.tasks`**、任务 ID 计数器和随机数引擎状态原封不动搬进新运行时。
4. **重新冻结钩子并唤醒世界**：重新运行 `hooks_frozen` 组装最新 `ccb_hooks` 链条，随后向所有新运行时派发带 **`{ new_game = false, reloaded = true }`** 的 `world_ready` 事件。

### 何时必须重载世界

并不是所有修改都能靠脚本热重载替换。用下面这张表判断该点热重载还是重进存档：

| 你改动了什么 | 热重载能否生效？ | 原因与处理办法 |
| --- | --- | --- |
| `ccb.runtime.handler`、`on`、`hook` 回调体内部逻辑 | **立即生效** | 纯运行时行为替换，点完 `Reload Lua Mod scripts` 即可直接测试。 |
| `ccb_hooks` 的 `run`、`when`、`wrap`、`on` 函数实现 | **立即生效** | 热重载会重新执行 `main.lua` 并重走 `hooks_frozen` 合成新闭包。 |
| `ccb.dialogue.register_topic` / `extend_topic` 的动态台词与动作 | **立即生效** | 旧对话会话会被安全关闭，再次与 NPC 对话即运行新逻辑。 |
| `main.lua` 通过 `require("...")` 拆分的业务子模块 | **立即生效** | 重载会创建全新 Lua 虚拟机并重新从磁盘加载全部 `.lua` 模块。 |
| `*.data.lua` 文件，或 `ccb.content.*` 物品/配方/怪物/法术/`add_update_mapgen` | **不可热重载** | 静态内容指纹变化，控制台提示 `requires_full_data_reload: Lua-first static content changed`；需**退回主菜单重进世界或重启游戏**。 |
| `mod.lua` 元数据、Mod 启用列表或依赖顺序 | **不可热重载** | Mod 拓扑在建档/载入世界时确定，修改后需重新载入世界。 |

> **热重载防重小贴士**：如果你的 `world_ready` 回调里有“每次进世界弹一句欢迎语或初始化一次界面”的代码，记得加上 `if event and event.reloaded then return end`，避免每次点热重载按钮都重复执行一遍。

---

## 离线检查存档状态

怀疑 `ccb.state` 存错了字段类型，或者想查某个定时任务到底排到了第几回合，却不想打开游戏加载大存档？直接用 `tools/lua_api/inspect_state.py` 离线读取存档目录里的 `lua_platform_world.json` 或角色状态快照文件。

该脚本纯只读解析 JSON（单文件上限 16 MiB，不会启动引擎、不会执行任何 Lua 代码，也绝不会改动存档文件）：

```sh
# 查看所有 Mod 的状态键名、类型与任务队列概览
python3 tools/lua_api/inspect_state.py /path/to/save/lua_platform_world.json

# 只看指定 Mod 的具体键值内容，并单独定位第 3 号持久任务
python3 tools/lua_api/inspect_state.py /path/to/save/lua_platform_world.json \
    --mod my_first_mod --values --task 3
```

`inspect_state.py` 全部命令行参数与校验输出说明：

- `--mod <mod_id>`：只输出指定 Mod 的存档记录（若该存档中不存在此 Mod 则返回退出码 `2` 并提示）。
- `--task <task_id>`：只查看指定编号的定时任务（任务编号在每个 Mod 内独立递增，因此**必须配合 `--mod` 一起传**）。
- `--limit <1..200>`：限制每个列表展示的最大条数，默认 `20`。
- `--values`：默认输出只列出每个键的 `key` 与 `type`（`boolean` / `integer` / `float` / `string`），避免大字符串刷屏；加上 `--values` 后会一并打印真实存储值与任务 `payload` 取值。
- **自动结构体检**：如果存档被手改损坏（例如出现重复 JSON 键、非法 `NaN`/`Infinity` 浮点数、`task.id` 超过 `last_task_id`、参与者 `stable_id` 越界），脚本会直接指出具体损坏字段路径并返回退出码 `2`。

顺手准备多语言翻译包时，还可以运行同目录下的字符串提取工具：

```sh
python3 tools/lua_api/extract_translations.py /path/to/my_mod
```

它会扫描 Mod 源码中字面量形式的 `ccb.content.text`、`ccb.content.plural_text`、`ccb.services.translate` 和 `ccb.services.translate_plural` 调用，导出待翻译词条清单。

---

## 无界面命令行验证

发布 Mod 或提交代码前，用无界面可执行文件 `ccb_headless` 可以在几秒内完成加载校验、钩子冲突审计和固定种子多回合仿真，非常适合放进本地脚本或 GitHub Actions 自动跑。

最常用的一键加载体检命令：

```sh
# validation: lua-mod-load
./ccb_headless --check-mods my_first_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

想进一步验证开局流程、固定随机种子连续推进 50 回合，以及导出跨 Mod 钩子解析表：

```sh
# 只验证世界初始化与启动流程，不推进回合
./ccb_headless --verify-only --seed 20261227 --datadir data --user-dir /tmp/ccb-mod-check/

# 固定种子确定性推进 50 回合，并导出钩子归属 JSON
./ccb_headless --seed 424242 --turns 50 --datadir data --user-dir /tmp/ccb-mod-check/
./ccb_headless --list-hooks --json my_first_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

`ccb_headless` 支持的全部命令行参数（核自 `src/session/headless_main.cpp`）：

| 参数 | 作用说明 |
| --- | --- |
| `--check-mods [mod...]` | 在数据目录与用户目录中发现并加载指定的一个或多个 Mod ID，验证 `mod.lua`、`*.data.lua` 与 `main.lua` 无加载错误。 |
| `--verify-only` | 走完世界初始化与启动校验后立即退出，不执行模拟回合。 |
| `--jsonverify` | 执行全量静态 JSON 与内容定义合法性校验。 |
| `--list-hooks [--json] [mod...]` | 完成 `hooks_frozen` 结算后打印所有 `ccb_hooks` 的归属链、包裹层与兄弟冲突（加 `--json` 输出机器可读 JSON）。 |
| `--seed <u64>` | 固定 64 位无符号随机种子，确保地图生成与回合演化 100% 可复现。 |
| `--turns <n>` | 确定性推进 `<n>` 个游戏回合，结束时打印 `seed`、`turns`、`calendar_turn` 和主角最终三维坐标 `pos`。 |
| `--datadir <dir>` | 指定游戏核心 `data/` 目录路径。 |
| `--user-dir <dir>`（或 `--userdir <dir>`） | 指定包含待测 `mods/` 与临时存档的隔离用户目录（推荐使用 `/tmp/...` 避免污染个人存档）。 |
| `--help` / `-h` | 打印命令行用法摘要。 |

---

## 自动化脚本测试

当你的 Mod 越写越大（比如包含自定义净水衰减公式、战利品权重计算、状态机或 `ccb.presentation.canvas` 小游戏绘制），每改一行算法就启动一次完整引擎依然偏慢。

最高效的做法是参考仓库内置的 `tests/mini_doom_test.lua`：**把纯算法与状态流转拆进不直接依赖全局 `ccb` 的独立 `.lua` 模块**（或通过参数传入轻量替身表），再用标准 `lua5.4` 写一个毫秒级自动化测试脚本。

例如你的 Mod 里有一个纯计算模块 `my_mod/logic/filter_wear.lua`：

```lua
local M = {}

-- 纯算法模块不依赖全局 ccb：按净化升数与水质硬度（默认 1）计算剩余滤芯耐久
function M.remaining_durability(current, liters, hardness)
    assert(current >= 0 and liters >= 0, "inputs must be non-negative")
    local cost = liters * math.max(1, hardness or 1)
    -- 耐久度下限钳制在 0，防止出现负数
    return math.max(0, current - cost)
end

return M
```

在仓库外或测试目录写一份 `my_mod_test.lua`，用原生 `assert` 覆盖正常值与边界值：

```lua
-- 将待测 Mod 根目录加入 Lua 搜索路径，无需启动游戏即可用 lua5.4 直接运行
package.path = "/path/to/my_mod/?.lua;" .. package.path
local wear = require("logic.filter_wear")

-- 依次校验常规磨损、归零下限钳制与 hardness = nil 时的默认硬度 1
assert(wear.remaining_durability(100, 12, 2) == 76, "standard wear mismatch")
assert(wear.remaining_durability(10, 20, 3) == 0, "durability must clamp at zero")
assert(wear.remaining_durability(50, 5, nil) == 45, "default hardness should be 1")

print("MY_MOD_UNIT_TESTS_PASSED")
```

然后在终端把“纯 Lua 单元测试 + LuaLS 静态检查 + `ccb_headless` 真实引擎加载与回合仿真”串成一条三步验收流水线：

```sh
lua5.4 /path/to/my_mod_test.lua
python3 tools/lua_api/mod_sdk.py check /path/to/my_mod
./ccb_headless --check-mods my_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

- 纯 Lua 测试在 `< 50 ms` 内跑完所有数学边界与绘制预算断言；
- `mod_sdk.py check` 保证调用的每一个 `ccb.*` 接口签名与当前版本严丝合缝；
- `ccb_headless` 在真实 C++ 世界运行时里验证静态数据、钩子冻结和跨回合运行零报错。

---

恭喜你完成了全部 CCB Mod 进阶教程！日常开发时建议把 **[Mod API 首页](../api/lua/v1/index.md)**、**[常用写法速查](../api/lua/v1/cheatsheet.md)** 与 **[游戏事件列表](../api/lua/v1/hooks-reference.md)** 收藏在手边，祝你做出独一无二的废土作品！
