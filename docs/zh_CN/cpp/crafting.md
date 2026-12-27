---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.crafting
title: Crafting 子系统
language: zh_CN
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/crafting/crafting.h
- src/domains/crafting/crafting.cpp
- src/domains/crafting/craft_command.h
- src/domains/crafting/craft_reservation.h
- src/activities/p1_craft.cpp
- tests/crafting_test.cpp
source_symbols:
- class craft_command
source_queries: []
source_fingerprint: 0c35f6a3e5d2fd131bb1686c17adc347d3d21c0ffe08603374041e76d9d48c3d
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 1d4aaac645408ff725d60f38e4c370f3cb3d9d34b17e20855e1c9f28a60ca949
prerequisites:
- cpp.character
- cpp.inventory
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
- json-load
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: cpp-crafting
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/crafting/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/crafting/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/crafting/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/crafting/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/crafting/crafting.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/crafting/crafting.h
- path: src/domains/crafting/crafting.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/crafting/crafting.cpp
- path: src/domains/crafting/craft_command.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/crafting/craft_command.h
- path: src/domains/crafting/craft_reservation.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/crafting/craft_reservation.h
- path: src/activities/p1_craft.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/activities/p1_craft.cpp
- path: tests/crafting_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/crafting_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.crafting%29%3A+&body=Document+ID%3A+cpp.crafting%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Crafting 子系统

## 它负责什么（3 句话看懂）

你可以把 Crafting（制作）子系统想成一套“备菜 → 占锅 → 慢慢炖”的厨房流程：先查配方、清点手边和周围能拿到的材料与工具，再把当前这道菜要用的东西贴上“正在使用”的标签预留下来，最后交给持续活动按步骤一点点做完。
这样即使玩家中途停下来喝水、打架或存档重进，材料和工具也不会被别的自动操作误拿，出错时还能退回这一步开始前的状态。
如果你只是想用 Lua 新增配方或改制作速度，直接看 [物品与配方实战](../api/lua/v1/cookbook/items-and-recipes.md) 就好；想改选料菜单、预留规则或分步回滚再往下读。

## 最常用的场景与源码入口

- **我想追一条“从点下制作到出成品”的完整流程**：
  1. 配方知识与材料检查：`src/domains/crafting/crafting.{h,cpp}`、`craft_command.{h,cpp}`（记录玩家选好的组件方案）。
  2. 临时清点与工具预留：`craft_inventory.cpp`、`temp_crafting_inventory.{h,cpp}`、`craft_providers.cpp`（把可用物品整理成只读视图）和 `craft_reservation.{h,cpp}`、`craft_reservations.cpp`、`craft_reservation_search.cpp`（负责锁定工具和供能来源）。
  3. 分回合推进与回滚：`src/domains/character/char_crafting_ops.h`、`src/activities/p1_craft.cpp` 和 `src/activities/p1_craft_progress.cpp`。
- **我想改制作界面**：界面展示独立放在 L3 层的 `src/legacy_frontends/crafting_gui.cpp`，规则层严禁直接弹出阻塞菜单。
- **我想扩展新配方**：优先用 **Lua Platform v1** 的 `ccb.content.Recipe` 与运行期制作回调；需要通用引擎逻辑时再改 `src/domains/crafting/`。

### 材料预留覆盖哪 6 类来源

`craft_reservation::provider_kind`（位于 `src/domains/crafting/craft_reservation.h`）统一追踪以下来源，并把 `binding` 记录保存到制作中的物品上：

| 来源类型 | 对应游戏里的什么 | 身份记录方式 |
| --- | --- | --- |
| `item` | 背包或地上的具体工具/材料 | `provider_uid`（物品唯一编号） |
| `furniture` | 带工具功能的家具（如工作台、炉灶） | `tile`（绝对坐标） |
| `terrain` | 地形提供的伪工具 | `tile`（绝对坐标） |
| `vehicle_part` | 车载工具部件 | 部件基础物品的 `provider_uid` |
| `intrinsic` | 角色自带的突变或仿生工具 | 绑定当前角色 |
| `environment` | 篝火、水池、油桶、水箱等环境来源 | 运行期环境判定 |

## 核心规则与避坑点

- **穿戴容器里的独立工具分别预留**：`craft_providers.cpp` 通过 `independent_contents` 区分独立工具单元——预留背包里的一把扳手，不会把同一背包里的另一把螺丝刀一起藏起来；但工具本身附带的弹匣或配件仍算作同一单元。
- **临时库存不是真实背包**：`Character::crafting_inventory(...)` 返回的 `temp_crafting_inventory` 只保存现有物品引用和伪工具视图，绝不能把它存进存档，也不能借它修改物品归属。
- **每一步都能安全回滚**：`p1_craft.cpp` 在推进步骤前会保存 `old_step` 与 `old_step_progress`；一旦中途失败或被取消，就退回这两项，避免白白多扣一次材料或进度。
- **消耗前确认物品还在**：被消耗的材料必须持有有效的 `item_location`；遇到需要询问玩家的情况时，通过 `ChoiceSession::consume_active` 提交可回放的选择请求。
- **历史草稿参考**：涉及制作材料预留同步的 PR 背景记录见 [制作材料预留与临时库存同步草稿](crafting-reservations-sync.md)。

## 完整工程细节（持久化 / 性能 / 验证）

### 所有权、依赖与持久化

- **所有权**：`recipe_dictionary`（`ContentDatabase::recipes`）持有不可变配方定义；`Character` 与周边容器拥有真实物品；进行中的制作物品与 `p1_craft` 持有选定组件、`craft_reservation::binding` 和步骤进度。
- **依赖边界**：依赖 `recipe`、`item_location` / `item_pocket`、技能、熟练度、工具品质、`clzones`、`player_activity`、`WorldRuntime&` 与 `ChoiceSession`。
- **持久化**：`craft_command` 的选料结果、制作中的半成品和 `craft_reservation::binding` 会随存档保留，读档时核对配方要求是否变更；`temp_crafting_inventory` 与界面过滤条件绝不落盘。

### 性能

筛选配方时会高频扫描大背包，应复用作用域内的需求快照和 `craft_reservation_index` 预留索引，避免给每个候选零件重复扫一遍全部物品。

### 验证命令

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "inventory_transaction"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[crafting]" --rng-seed 20261207

# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

<details>
<summary>CCB 相对上游的架构变化</summary>

CCB 把制作逻辑拆入 `src/domains/crafting/` 与 `src/activities/p1_craft.cpp`，将 `crafting_gui.cpp` 隔离在 L3，补充了独立穿戴工具预留、`old_step`/`old_step_progress` 回滚保护、Lua Platform v1 钩子以及非阻塞 `ChoiceSpec` 询问流程。

</details>
