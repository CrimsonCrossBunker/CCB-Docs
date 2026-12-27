---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.crafting-reservations-sync
title: 制作材料预留与临时库存同步草稿
language: zh_CN
status: draft
doc_type: reference
audiences:
- experienced-contributor
- maintainer
- mod-author
- api-user
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- src/crafting.cpp
- src/craft_reservation_search.cpp
- src/temp_crafting_inventory.cpp
- src/lua_platform_crafting.cpp
- src/lua_platform_items.cpp
- src/veh_interact.cpp
- src/version.cmake
- src/activity_actor.cpp
source_symbols:
- Character::crafting_inventory
- veh_interact::installation_requirement_availability
source_queries:
- independent_contents
- zero_move_dispatches
- CMAKE_MATCH_1
source_fingerprint: 0f5bdceaed57529203585c4a3974879562d58bc880b71ec16d6ce7d8dd5792b3
authority: api-contract
verified_commit: 5c786d383ebca5206607233fe1423dc9ae1c1a64
verified_at: '2026-11-14'
generated: false
generated_by: null
include_in_search: false
include_in_ai_index: false
translation_status: current
translation_stale_since: null
translation_source_fingerprint: a12c36e7b93f015ac980e6c3f17d536314066b5d2427977a2bc4aa0520921496
prerequisites:
- cpp.lua-bridge
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- lua-contract
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/crafting-reservations-sync/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/crafting-reservations-sync/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/crafting-reservations-sync/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/crafting-reservations-sync/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/5c786d383ebca5206607233fe1423dc9ae1c1a64
source_urls:
- path: src/crafting.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/5c786d383ebca5206607233fe1423dc9ae1c1a64/src/crafting.cpp
- path: src/craft_reservation_search.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/5c786d383ebca5206607233fe1423dc9ae1c1a64/src/craft_reservation_search.cpp
- path: src/temp_crafting_inventory.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/5c786d383ebca5206607233fe1423dc9ae1c1a64/src/temp_crafting_inventory.cpp
- path: src/lua_platform_crafting.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/5c786d383ebca5206607233fe1423dc9ae1c1a64/src/lua_platform_crafting.cpp
- path: src/lua_platform_items.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/5c786d383ebca5206607233fe1423dc9ae1c1a64/src/lua_platform_items.cpp
- path: src/veh_interact.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/5c786d383ebca5206607233fe1423dc9ae1c1a64/src/veh_interact.cpp
- path: src/version.cmake
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/5c786d383ebca5206607233fe1423dc9ae1c1a64/src/version.cmake
- path: src/activity_actor.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/5c786d383ebca5206607233fe1423dc9ae1c1a64/src/activity_actor.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.crafting-reservations-sync%29%3A+&body=Document+ID%3A+cpp.crafting-reservations-sync%0ALanguage%3A+zh_CN%0AVerified+commit%3A+5c786d383ebca5206607233fe1423dc9ae1c1a64%0A%0ADescribe+the+documentation+problem%3A%0A
search:
  exclude: true
---

# 制作材料预留与临时库存同步草稿

> 本页为草稿记录，对应 CCB #998 的制作材料预留同步（尚未加入正式导航）。当前正式架构与源码路径请优先查阅 [Crafting 子系统](crafting.md)；涉及组合版本的编译、Mod 加载和各平台 CI 验收当时仍待完成。

## 工具预留的粒度

无人值守的制作步骤会按实际物品身份锁定所需的工具、材料和供能来源，其他自动操作会跳过已被预留的对象。暂停后会保留暂停原因，因此反复检查也不会刷屏发送重复提示。

CCB 的穿戴容器结构和上游旧库存不同：背包或口袋里彼此独立的物品会各自作为独立工具单元参与预留，而工具自身的弹匣和配件仍和工具算成同一单元。这样一来，预留一把工具不会导致同背包里另一把独立工具也跟着不可用；但如果移动整个装有预留对象的容器，容器本身仍会受到整体保护。

## 临时库存与 Lua 接口

临时制作库存只存放对现有物品的引用，以及必要的临时伪工具或副本，并不是可以存盘的玩家背包。查询期间引用的物品必须保持有效，且不能借临时视图改变持有者或绕过预留保护。

Lua 侧继续使用 Platform v1 现有的制作、物品和任务服务。本次适配只更新了营地与 Lua 的库存查询类型，完整保留材料托管、退款、身份校验和防重复结算约束，没有引入第二套 Lua 接口。

## 载具安装与区域搬运

载具安装界面会先建立一次可用材料类型的快照，提前排除明显缺料的部件，再做完整的数量、工具品质和角色条件检查，避免临时库存导致每个部件都重复扫描成千上万件物品。

区域搬运保留了 CCB 的直接交付流程和批量搬运耗时。小推车装不下时会尝试改由角色携带；每回合的零移动点循环设有上限，在转交路线前会清空计数。

## 当时的验证范围与接口检查

这组改动当时的 `288` 个测试案例已有通过记录：领域测试完整运行通过 `287` 个，最后一个修正测试夹具后单独通过 `26` 条断言；另一次聚焦运行通过 `8` 个案例、`89` 条断言。覆盖范围包括材料预留、临时库存、有限水源、安装材料查询、区域搬运和 Lua 托管恢复。不要将这些局部结果等同于新组合版本、全部平台或旧存档的完整验收。

版本头文件由 CMake 生成。当版本值没有变化时，会保留原有文件时间戳，避免无意义地触发重复编译；对应生成器的回归测试已验证修复前失败、修复后通过。

在 CCB 源码根目录运行下面的命令，确认 Lua 平台接口检查脚本通过：

```sh
# validation: lua-contract
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

## 来源与署名

[CDDA #88559](https://github.com/CleverRaven/Cataclysm-DDA/pull/88559)：dobbry-vechur；[CDDA #88647](https://github.com/CleverRaven/Cataclysm-DDA/pull/88647)：dobbry-vechur；[CDDA #88606](https://github.com/CleverRaven/Cataclysm-DDA/pull/88606)：Curtis Merrill；[CDDA #88656](https://github.com/CleverRaven/Cataclysm-DDA/pull/88656)：dobbry-vechur；[CDDA #88767](https://github.com/CleverRaven/Cataclysm-DDA/pull/88767)：dobbry-vechur。Responsible human: LYHGLYTX。
