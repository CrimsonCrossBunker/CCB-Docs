---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.debugging-and-testing
title: 调试控制台、热重载、IDE 补全与自动化测试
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
translation_source_fingerprint: 41b6961a237f39ca3eb43264b97af284d17846f3da967f7d05c49b5b082ead8c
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

# 调试控制台、热重载、IDE 补全与自动化测试

完成功能编写后，这一章教你用 CCB 内置调试工具和命令行工具高效排错、快速迭代并建立自动化检查。

本章配套字典：[速查表：CLI 与工具](../api/lua/v1/cheatsheet.md#cli-and-tooling) · [验证快速上手](../validation/quickstart.md)。

## 1. 游戏内调试控制台（三个 Lua 核心标签页）

打开游戏内调试控制台后，Mod 开发最常用的是以下三个标签页：

### `Hooks` 标签页

- **实时 Eval 栏**：选择目标 Mod 的 `lua_State`，输入任意 Lua 表达式（如 `1 + 2`）按回车求值；勾选 `auto/turn` 可在每回合自动刷新。
- **Hook 浏览器**：按 Hook ID 或 Mod 名过滤，右侧详情面板展示 `slot`、`owner_mod_id`、`when_owner_mod_id`、`run_owner_mod_id`、**`Sibling Conflicts`**、**`Provider Chain`**、**`Wrappers`**、**`Listeners`** 与 **`Params`**。
- **联动追踪**：点击 `Filter in Trace` 可直接跳到 Trace 标签页过滤该 Hook 的执行记录。

### `Lua` 标签页

- **多行交互执行**：选择已加载的 Mod 状态，用 `Ctrl+Enter` 运行脚本（`Ctrl+Up/Down` 浏览最多 50 条历史）；自带 `Turn`、`Avatar`、`GC Info`、`Print Demo` 快捷片段。
- **返回显示限制**：`print(...)` 输出与 `return` 值显示在下方（最多 16 个返回值、每个字符串最多 1024 字节、返回表最多 20 个原始字段；嵌套表只显示类型，不调用 `__pairs` 或 `__tostring`）。注意这些只是显示限制，不是脚本执行配额。
- **热重载与健康面板**：顶部提供 `Reload Lua Mod scripts` 按钮；展开 `Runtime Health & Tasks` 可查看每个 Mod 的 Lua 内存、已注册 Handler 数、Hook 数、待处理持久任务数，并可手动触发单 Mod 或全 Mod `Step` / `Full` GC；下方表格展示 `avatar` 与 `character` 的回合任务队列。
- **注意事项**：控制台修改会立即生效，后续报错不会回滚；同一状态递归执行或重载期间的执行会被拒绝。

### `Lua Errors` 标签页

- **常开折叠记录**：无论是否开启 debug 模式，Lua 错误都会按 `(mod_id, source, handler, error)` 签名自动折叠并累计 `Count` 与首次/最近回合。
- **过滤与导出**：支持按 Mod、Stage 与关键字筛选；选中条目可查看完整 traceback，并支持 `Copy This Error`、`Copy Report`（Markdown）、`Copy JSON` 与 `Clear`。
- **顶栏徽标**：存在未清除错误时，控制台顶栏与 `Lua` 标签页会出现红色 `Lua Errors: N` 按钮，点击即可直达。

## 2. 脚本热重载（Hot Reload）

在游戏内可通过两个入口触发热重载：

- **调试菜单 → 游戏 → Reload Lua Mod scripts**（支持调试动作搜索）。
- 调试控制台 **`Lua` 标签页** 中的 **`Reload Lua Mod scripts`** 按钮。

热重载边界：

- 只有当**静态定义指纹（含 `.data.lua` 等静态内容）未变化**且**没有活动 Mod 正在执行 Lua 调用栈**时，脚本替换才会成功。
- 若修改了静态定义，控制台会提示 `requires_full_data_reload`——此时请执行完整数据/世界重载或重启游戏。
- 热重载成功仅表示注册表替换成功，不代表所有回调无误；请留意消息日志与 `Lua Errors` 标签页。

## 3. Lua 错误通知模式（`LUA_ERROR_NOTIFY`）

在 `Lua Errors` 标签页的 **Notify** 下拉框或游戏选项 `LUA_ERROR_NOTIFY` 中可切换三种模式：

| 选项值 | 界面名称 | 行为 |
| --- | --- | --- |
| `popup`（默认） | Popup alert (deduplicated) | 去重弹窗提醒 |
| `notice` | Notice + console badge | 仅消息提示 + 控制台徽标 |
| `silent`（亦接受 `record_only`） | Record only | 仅静默记录到 `Lua Errors` |

在无界面模式（`ccb_headless`）与自动化测试中，引擎永远不会阻塞在错误弹窗上。

## 4. LuaLS IDE 自动补全与静态检查

CCB 提供 `tools/lua_api/mod_sdk.py` 为 Mod 目录配置类型声明和静态诊断：

```sh
# validation: lua-sdk
python3 tools/lua_api/mod_sdk.py init /path/to/my_mod
python3 tools/lua_api/mod_sdk.py check /path/to/my_mod
```

- `init` 会创建 `.ccb-sdk/ccb.lua`（快照自 `data/lua/types/ccb_platform_v1.d.lua`）、`.ccb-sdk/version.json`（含 SHA-256 校验）以及 `.luarc.json`（配置 `runtime.version: "Lua 5.4"` 与 `workspace.library: [".ccb-sdk"]`）。
- 如需升级到新版游戏声明，先运行 `compare-release` 检查签名变化：

```sh
python3 tools/lua_api/mod_sdk.py compare-release /path/to/my_mod \
    --declarations data/lua/types/ccb_platform_v1.d.lua
```

- 如果 Mod 使用 `require("ccb_hooks")`，可将 CCB 的 `data/lua/types/ccb_hooks.d.lua` 也纳入本地编辑器 `workspace.library` 获取完整补全。

## 5. 无界面自动化测试（`ccb_headless`）

`ccb_headless` 支持以下全部命令行参数（源码依据：`src/session/headless_main.cpp`）：

| 参数 | 作用 |
| --- | --- |
| `--verify-only` | 仅验证数据与启动流程，不推进回合 |
| `--jsonverify` | 执行静态数据校验 |
| `--check-mods [mod...]` | 发现并验证指定 Mod 加载 |
| `--list-hooks [--json] [mod...]` | 列出解析后的 Native Hooks（支持 JSON 输出） |
| `--seed <u64>` | 固定随机种子进行确定性仿真 |
| `--turns <n>` | 推进指定回合数 |
| `--datadir <dir>` | 指定 `data/` 目录 |
| `--user-dir <dir>` / `--userdir <dir>` | 指定用户目录（含 `mods/`） |
| `--help` / `-h` | 显示帮助 |

典型 CI / 本地验证组合：

```sh
# validation: lua-mod-load
./ccb_headless --check-mods my_first_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

```sh
# 结合固定种子验证多回合运行与 Hook 解析
./ccb_headless --seed 424242 --turns 50 --datadir data --user-dir /tmp/ccb-mod-check/
./ccb_headless --list-hooks --json my_first_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

## 6. 离线存档与翻译辅助工具

- **离线检查持久化状态**：无需启动游戏即可查看 `lua_platform_world.json` 或角色侧车状态：
  `python3 tools/lua_api/inspect_state.py <save_file>`
- **提取翻译模板**：从字面量 `ccb.content.text` / `plural_text` 与 `ccb.services.translate` / `translate_plural` 调用生成提取报告：
  `python3 tools/lua_api/extract_translations.py <mod_dir>`

---

恭喜你完成了 CCB Lua Platform v1 渐进式教程的全部 7 章！后续开发随时查阅 **[Mod API 字典总入口](../api/lua/v1/index.md)** 与 **[快速速查表](../api/lua/v1/cheatsheet.md)**。
