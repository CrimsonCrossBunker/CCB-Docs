---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: architecture.subsystem-map
title: 子系统地图
language: zh_CN
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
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
- tools/agent/check_arch_boundaries.py
source_symbols:
- LAYER_RANKS
source_queries:
- 'kind: project_map'
source_fingerprint: d8e2981955a69e427296a1983f2f0987d53882fc0e972edd5ae10fd1a43a59f4
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4c57557e5fcf00cdcaf1b704bc4d665481454e6a34583941c99b876c887bba35
prerequisites:
- architecture.overview
depends_on:
- architecture.project-map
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/subsystem-map/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/subsystem-map/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/subsystem-map/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/subsystem-map/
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
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_arch_boundaries.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.subsystem-map%29%3A+&body=Document+ID%3A+architecture.subsystem-map%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 子系统地图

如果[项目地图](project-map.md)是“楼层索引”，这一页就是“每个房间的门牌”。按玩家能感知的五大功能组列出子系统对应的源码路径、常见测试和延伸阅读。

> **提前说明**：旧版 `src/avatar.*`（`class avatar`）和 EOC（`effect_on_condition`）已经从引擎移除；`src/` 根目录已冻结，不要往里面加新模块。

## 1. 底层底座与世界调度（L0 / L1）

| 子系统 | 一句话职责 | 权威路径 | 常用测试入口 |
| --- | --- | --- | --- |
| 核心基础（L0） | 状态码、前置声明和内存分配器 | `src/core/` | `arch_foundation_test` |
| 协议与命令（L0） | 命令、`ChoiceSpec`、组件结构与演员句柄 | `src/protocol/` | `protocol_contracts_test` |
| 世界运行时与调度（L1） | 持有世界状态、推进五阶段回合、控制模式切换 | `src/sim/world/`、`src/sim/control/`、`src/sim/session/` | `world_runtime_test`、`world_runtime_isolation_test` |
| 脚本回调插座（L1） | 让规则层不依赖 Lua 也能调用钩子 | `src/sim/scripting/` | `domain_script_port_test` |

## 2. 角色、生物与战斗（L1）

| 子系统 | 一句话职责 | 权威路径 | 延伸阅读 |
| --- | --- | --- | --- |
| 角色与玩家会话态 | 统一建模玩家与 NPC，单独保存玩家记忆和随从 | `src/domains/character/` | [角色手册](../subsystems/character.md)、[C++ Character](../cpp/character.md) |
| 变异与状态效果 | 管理变异分支、Buff 效果与周期触发 | `src/domains/character/`（`mutation*`、`effect*`） | `mutation_test`、`periodic_effect_engine_test` |
| 生物与怪物 | 管理生物基类、怪物原型、寻路和特殊攻击 | `src/domains/creatures/` | [C++ Creatures](../cpp/creatures.md)、[C++ Monsters](../cpp/monsters.md) |
| 战斗与伤害 | 近战命中、格挡、弹道、护甲吸收与爆炸 | `src/domains/combat/` | [战斗手册](../subsystems/combat.md)、`combat_pipeline_test` |

## 3. 物品、合成与持续活动（L1）

| 子系统 | 一句话职责 | 权威路径 | 延伸阅读 |
| --- | --- | --- | --- |
| 物品、背包与口袋 | 图纸与实物、多层嵌套口袋和快捷栏索引 | `src/item.h`、`src/domains/items/` | [物品手册](../subsystems/items.md)、[C++ Items](../cpp/items.md)、[C++ Pockets](../cpp/pockets.md) |
| 合成与配方 | 管理配方库、临时材料检索和合成命令 | `src/domains/crafting/` | `crafting_test` |
| 持续活动 | 管理跨回合制作、修理、搬运和睡觉 | `src/activities/` | `activity_tracker_test` |

## 4. 地图、环境与载具（L1）

| 子系统 | 一句话职责 | 权威路径 | 延伸阅读 |
| --- | --- | --- | --- |
| 局部地图与有限水体 | 脚下 `11×11` 滑窗、火焰烟雾场和守恒水体 | `src/domains/map/` | [地图手册](../subsystems/map.md)、[水体手册](../subsystems/water.md)、[C++ Map](../cpp/map.md) |
| 大地图与地图生成 | `overmap` 索引、建筑和地形程序化生成 | `src/domains/worldgen/`、`src/domains/systems/overmapbuffer.cpp` | [C++ Overmap](../cpp/overmap.md)、[C++ Mapgen](../cpp/mapgen.md) |
| 载具与电器 | 模块化车架、动力传动、轮胎与可部署电器 | `src/domains/vehicles/` | [载具手册](../subsystems/vehicles.md)、[C++ Vehicles](../cpp/vehicles.md) |

## 5. 剧情、存档、脚本与画面外壳（L1–L3）

| 子系统 | 一句话职责 | 权威路径 | 延伸阅读 |
| --- | --- | --- | --- |
| 对话、任务与营地 | 原生与 Lua 对话、派系任务和幸存者营地 | `src/domains/dialogue/`、`missions/`、`camp/`、`npc/` | `faction_camp_test`、`live_dialogue_session` |
| 存档与组件编解码 | 原子存盘与版本化数据读写 | `src/domains/savegame/` | `component_codec_test`、`refactor_save_roundtrip_test` |
| Mod 加载与本地化 | 拓扑发现 Mod 与多语言翻译目录 | `src/domains/systems/`（`mod_manager*`、`translations*`） | [C++ Mod 加载](../cpp/mod-loading.md)、`translations_test` |
| Lua Platform v1 桥接（L2） | 有序数据加载、钩子适配器与安全句柄 | `src/scripting/lua_platform/`、`data/lua/`、`tools/lua_api/` | [C++ Lua 桥接](../cpp/lua-bridge.md) |
| 会话、联机与回放（L2） | 实时会话、调试桥接、联机和无头运行 | `src/session/` | `refactor_mp_replay_test`、`ccb_headless` |
| 画面、输入与声音外壳（L3） | SDL3 渲染、ImGui、输入映射与音频 | `src/legacy_frontends/`、`android/` | `ui_prompt_hook_test`、`ui_profile_test` |

## 6. 改动跨层引用后先跑门禁

修改头文件包含或跨子系统调用后，先运行这三条检查（避开 `obj-lua/`）：

```sh
# validation: agent-context
python3 tools/agent/check_arch_boundaries.py --check --strict-target
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_project_metadata.py
```

想看这几个系统怎么在一次真实玩法里串起来协作，请继续读[子系统是怎么串起来协作的](subsystems-deep-dive.md)。
