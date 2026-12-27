---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: architecture.overview
title: CCB 项目架构与四层边界
language: zh_CN
status: active
doc_type: explanation
audiences:
- new-contributor
- experienced-contributor
- maintainer
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- AGENTS.md
- ai/project-map.yml
- src/CMakeLists.txt
- src/core/arch_layer.h
- src/sim/world/world_runtime.h
- tools/agent/check_arch_boundaries.py
source_symbols:
- class WorldRuntime
- LAYER_RANKS
source_queries:
- 'kind: project_map'
source_fingerprint: 6ce0bedc0d74c10d3ebce2b65dbd7652fcc2a39acc15aed705071d85c0e2f057
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: c094b3e80d5301a270de8f8c626f436526cf639a3ff8a3ab292c4de688d8ab29
prerequisites:
- home
depends_on:
- architecture.project-map
- architecture.design-principles
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- agent-context
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: architecture
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/overview/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/overview/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/overview/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/overview/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/project-map.yml
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/CMakeLists.txt
- path: src/core/arch_layer.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/core/arch_layer.h
- path: src/sim/world/world_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/world_runtime.h
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_arch_boundaries.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.overview%29%3A+&body=Document+ID%3A+architecture.overview%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# CCB 项目架构与四层边界

如果你第一次打开《大灾变：净化协议》（CCB）的源码，不用急着记几十个类名。把整个引擎想象成一栋分工清晰的四层小楼：底层只放通用工具，中间层负责算游戏规则，再往上是脚本翻译官和存档会话管家，最顶层才是画画面和播声音的外壳。

这样分层只有一个朴素的目的：**改游戏规则时不牵动画面库，做 Mod 不用懂 C++，跑测试也不用弹窗启动整个游戏。**

## 1. 四层分工（从下往上依赖）

规则很简单：**上层可以找下层帮忙，下层绝不回头依赖上层。**

```mermaid
flowchart TD
    L3["L3 画面与声音外壳 (src/legacy_frontends/)"] --> L2
    L3 --> L1
    L2["L2 Lua 脚本与会话管家 (src/scripting/, src/session/)"] --> L1
    L1["L1 纯游戏规则大脑 (src/sim/, src/domains/, src/activities/)"] --> L0
    L0["L0 通用工具与消息纸条 (src/core/, src/protocol/)"]
```

| 层级 | 生活类比 | 所在目录 | 主要做什么 |
| --- | --- | --- | --- |
| **L0** | 通用工具箱与标准纸条 | `src/core/`、`src/protocol/` | 放状态码、前置声明、强类型编号，以及命令和选择弹窗的数据格式 |
| **L1** | 纯游戏规则大脑 | `src/sim/`、`src/domains/`、`src/activities/` | 算移动、战斗、背包、地图、天气和持续活动；不碰画面库，可单独编成无界面程序 `ccb_headless` |
| **L2** | 脚本翻译官与会话管家 | `src/scripting/`、`src/session/` | 把 Lua Platform v1 接入规则层，管理单机/联机会话、输入回放和调试桥接 |
| **L3** | 画面与声音外壳 | `src/legacy_frontends/` | 负责 SDL3 渲染、ImGui 界面、音频与按键输入；终端文字界面（`CURSES`/`ImTui`）已冻结退役 |

- **`src/` 根目录已冻结**：只保留 `main.cpp`、`item.h`、`version.cpp`、`version.cmake`、`resource.rc`、`lang_stats.inc`、`prefix.h.in` 等入口与构建公共文件（`version.h`/`prefix.h` 为构建生成），不要再往根目录塞新模块。
- **单向保护墙**：检查脚本 `tools/agent/check_arch_boundaries.py` 防止下层误引用上层头文件，`tools/agent/check_sim_link_wall.py` 防止纯模拟库 `ccb_sim` 意外沾上画面库或音频库符号。

## 2. 我想改某个功能，应该进哪一层？

| 你想做的事 | 优先去看哪 |
| --- | --- |
| 用 Lua 新增物品、任务、对话或事件 | 无需改 C++，直接看 [Lua Platform v1 总览](../api/lua/v1/overview.md) |
| 改角色、物品、地图、战斗、载具等游戏规则 | **L1**：`src/domains/<领域名>/` |
| 改回合推进、世界实例或命令调度 | **L1**：`src/sim/world/` |
| 给 Lua 新增一个引擎能力或回调 | **L2**：`src/scripting/lua_platform/`（并同步类型声明） |
| 改联机同步、输入回放或无头启动参数 | **L2**：`src/session/` |
| 改桌面窗口、菜单外观、着色器或音效 | **L3**：`src/legacy_frontends/` |

## 3. 四条必须记住的规矩

想看正反代码对比，继续读[设计原则与核心扩展契约](design-principles.md)。这里先记住大白话版本：

1. **模拟层保持“干净”**：L0/L1 不引用画面、弹窗或多线程锁，确保随时能跑无界面测试。
2. **世界状态不再塞进全局变量**：每个运行中的世界各自持有 `WorldRuntime`（运行中世界），静态图纸放在只读的 `ContentDatabase`（内容数据库）里。
3. **玩家和 NPC 共用同一副“身体”**：旧版 `avatar` 类已移除，大家都是 `Character`，只有玩家独有的地图记忆和日记放到 `PlayerSessionState`。需要玩家点选时，规则层发出 `ChoiceSpec`（选择请求），绝不直接弹阻塞窗口。
4. **规则层不直接依赖 Lua**：L1 只留空的回调插座（`IScriptHookRegistry` / `IDomainScriptPort`），L2 再把 Lua 插上去；存档、联机同步和蓝图则共用统一的版本化组件编解码（`component_codec`）。

## 4. 脚本与静态数据的边界

- **新玩法只用 Lua Platform v1**：所有 Mod 和可执行内容统一写 `require("ccb")`；旧版 EOC（`effect_on_condition`）已彻底移除。
- **JSON 退回底层配置**：只用来放界面配色、字体、键位、地理参数和兼容测试夹具。

## 5. 动完代码跑一下快速检查

不确定自己有没有越层或写错元数据？运行下面两条命令就能立刻看到结果：

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 tools/agent/check_arch_boundaries.py --check --strict-target
```

- `check_project_metadata.py`：检查仓库文档与路由配置是否一致。
- `check_arch_boundaries.py`：检查头文件是否跨层倒引，以及单个源文件是否超过建议行数。

<details>
<summary>给引擎维护者的底层标识说明</summary>

- `src/core/arch_layer.h` 提供 L0 通用状态类型 `ccb::core::status` 与 `status_code`；分层优先级表 `LAYER_RANKS` 定义在 `tools/agent/check_arch_boundaries.py`。
- 单个模块化 `.cpp` 建议不超过 `800` 行（硬上限 `1000` 行），`.h` 建议不超过 `600` 行；`ccb_sim` 链接墙确保模拟库对界面库的未解析符号为零。
- 三层验证路径见[测试策略](../validation/testing.md)。

</details>
