---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: architecture.design-principles
title: 设计原则与核心扩展契约
language: zh_CN
status: active
doc_type: explanation
audiences:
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
- src/protocol/command.h
- src/sim/world/world_runtime.h
- src/sim/world/content_database.h
- src/sim/world/choice_session.h
- src/sim/world/component_codec.h
- src/sim/scripting/script_hook_registry.h
- src/domains/character/player_session_state.h
- tools/agent/check_arch_boundaries.py
- tools/agent/check_sim_link_wall.py
- tools/agent/check_ui_blocking.py
source_symbols:
- class WorldRuntime
- struct ContentDatabase
- struct ChoiceSpec
- class ChoiceSession
- class IScriptHookRegistry
- struct PlayerSessionState
source_queries: []
source_fingerprint: fcc6218b9627bae41871ad546fdf3fc8ff8793d4e8cf10d94868d16ef517ef5b
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 219319b3a2260cae5f97e160ab6f6a2c4a07b742f1538db094cfe640bec0399a
prerequisites:
- architecture.overview
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: design
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/design-principles/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/design-principles/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/design-principles/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/design-principles/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/protocol/command.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/protocol/command.h
- path: src/sim/world/world_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/world_runtime.h
- path: src/sim/world/content_database.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/content_database.h
- path: src/sim/world/choice_session.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/choice_session.h
- path: src/sim/world/component_codec.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/component_codec.h
- path: src/sim/scripting/script_hook_registry.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/scripting/script_hook_registry.h
- path: src/domains/character/player_session_state.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/player_session_state.h
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_arch_boundaries.py
- path: tools/agent/check_sim_link_wall.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_sim_link_wall.py
- path: tools/agent/check_ui_blocking.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_ui_blocking.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.design-principles%29%3A+&body=Document+ID%3A+architecture.design-principles%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 设计原则与四组好坏写法对比

规矩如果只写成条款，读起来很枯燥。这一页直接用 **4 组“以前踩坑的坏写法 vs CCB 现在的好写法”**，讲清楚 CCB 为什么坚持现在的架构设计。

## 原则 1：显式传递世界，别偷拿全局单例

以前很多函数悄悄去拿全局的 `g->` 或 `get_map()`。一旦想同时跑两个世界做测试或联机，它们就会互相踩数据。

```cpp
// 坏写法：偷偷依赖全局世界，没法隔离测试
void apply_rain( const tripoint_abs_ms &p ) {
    map &here = get_map();
    here.set_field( p, fd_water, 1 );
}

// 好写法：明确把世界传进来，谁的数据就改谁的
void apply_rain( WorldRuntime &rt, map &here, const tripoint_abs_ms &p ) {
    rt.mutation_log().record_tile_change( p );
    here.set_field( p, fd_water, 1 );
}
```

- **`WorldRuntime &rt`**（`src/sim/world/world_runtime.h`）：独占一个运行中世界的全部可变状态，比如时钟、随机种子、调度器、命令分发器、选择会话和变更日志。两个世界互不干扰。
- **`ContentDatabase`**（`src/sim/world/content_database.h`）：存放物品、配方、怪物模板等只读图纸。加载完成后调用 `freeze(generation)` 锁死，供所有世界安全共享。

## 原则 2：需要玩家点选时，发一张请求纸条，别卡住整个模拟

以前模拟代码遇到“是否继续”就直接弹出确认框并死等键盘输入。这样做会让无头测试卡死，也让联机和回放彻底没法工作。

```cpp
// 坏写法：在模拟逻辑里死等弹窗返回值
if( !query_yn( "确定拆解这件装备吗？" ) ) {
    return;
}

// 好写法：查不到答案就先退回请求，不改任何世界状态
ChoiceSpec spec = ChoiceSpec::confirm( "disassemble_ok", "确定拆解？" );
if( auto ans = ChoiceSession::consume_active( rt, spec ); !ans ) {
    return CommandResult::need_choice( spec );
}
```

- **`ChoiceSpec`**（`src/protocol/command.h`）：把“确认、单选、多选、点选坐标、填数字、填文字”六种提问统一包装成纯数据纸条（`confirm`、`select_one`、`select_many`、`target_coord`、`integer_input`、`text_input`）。
- **`ChoiceSession::consume_active` / `query_active`**（`src/sim/world/choice_session.h`）：有现成答案就继续执行；没有答案就立刻返回 `CommandResult::need_choice(spec)`，等界面或回放队列把 `ChoiceAnswer` 填回来再重新进入。
- **自动检查**：提交前可运行 `python3 tools/agent/check_ui_blocking.py --check`。

## 原则 3：用“组合 + 回调插座”代替大类膨胀和反向依赖

旧版把所有玩家状态和接口全堆在 `avatar` 和 `character.h` 里，还让模拟代码直接调用脚本引擎，结果头文件越滚越大，想编一个纯模拟测试都要把整套脚本库拖进来。

```cpp
// 坏写法：规则层直接包含 Lua 和界面头文件
#include "cata_imgui.h"
#include "sol/sol.hpp"
void on_hit( Character &target );

// 好写法：规则层只留空插座，脚本层运行后再插上来
void on_hit( WorldRuntime &rt, Character &target ) {
    rt.hooks().dispatch( "on_creature_melee_attacked", target );
}
```

- **身体与会话态分开**：玩家和 NPC 共用 `Character`（`src/domains/character/character.h`）；只有玩家才用的地图记忆、兴趣点、随从列表、`local_player_id` 等放进 `PlayerSessionState`（`src/domains/character/player_session_state.h`）。控制权和观察者视角由 `player_control_registry` 与 `player_control_modes` 统一管理。
- **空插座反转依赖**：L1 只定义抽象接口 `IScriptHookRegistry`（`src/sim/scripting/script_hook_registry.h`）和 `IDomainScriptPort`（`src/sim/scripting/domain_script_port.h`），以及什么也不做的 `NullScriptHookRegistry`。L2 的 `LuaScriptHookAdapter` 在启动时再挂载进去。
- **别把大头文件越写越胖**：新增业务优先写成独立的领域函数（接收 `WorldRuntime&`），不要往 `character.h`、`item.h`、`map.h` 里硬塞新方法。

## 原则 4：同一份结构定义，同时服务存档、联机和检查工具

过去存档、蓝图、联机同步各自手写一套读写代码，加一个字段漏改一处就会产生隐蔽 Bug。现在统一用声明式结构描述。

```cpp
// 示意：一份 schema 同时声明版本号、字段名和旧名兼容
// 存档、联机快照和调试检查工具都按这份定义读写
```

- **位置**：L0 定义 `ccb::protocol::component_schema<Record>`，L1 提供 `src/sim/world/component_codec.h`，存档侧示例在 `src/domains/savegame/character_component_codec.h`。
- **好处**：新增或改名字段时，通过 `schema_version_t`、`field_descriptor`、`legacy_alias` 和默认值集中管理，读老存档不容易崩。

## 5. 新提案动工前的 4 个自问

1. **先说清现象**：玩家或开发者具体遇到了什么问题？成功怎么验证？
2. **新玩法优先走 Lua**：所有新增游戏行为、物品使用、任务和事件钩子都走 `require("ccb")`，不要让已移除的 EOC 死灰复燃。
3. **先拆分，再加功能**：要改的 `.cpp` 已经很长（超过 650 行）时，先把其中一块职责拆成独立小文件，再往里加新逻辑。
4. **明确责任人**：参考上游代码时写清哪些是共同行为、哪些是 CCB 有意不同的地方，每个 PR 都要写明真正的 `Responsible human`。

<details>
<summary>相关自动门禁命令</summary>

- `python3 tools/agent/check_arch_boundaries.py --check --strict-target`：校验单向引用与文件行数上限。
- `python3 tools/agent/check_sim_link_wall.py`：校验 `ccb_sim` 不含未解析的界面/音频库符号。
- `python3 tools/agent/check_ui_blocking.py --check`：校验模拟层与领域层没有偷调阻塞弹窗。

</details>
