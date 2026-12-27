---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.items
title: Item 子系统
language: zh_CN
status: active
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
review_interval_days: 120
last_human_reviewer: LYHGLYTX
source_paths:
- src/item.h
- src/domains/items/item.cpp
- src/domains/items/item_contents.cpp
- src/domains/savegame/savegame_item_io.cpp
- tests/item_test.cpp
source_symbols:
- 'class item : public visitable'
source_queries: []
source_fingerprint: e5d92cfca9ebe0e3dd031e64b0269308d260c9634e7415718c9a96ec0f3df8dd
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: d617f8e440aca480a5166781ef7ae0a1e35dbbe7bfb0a9378b1db887f4d7152b
prerequisites:
- architecture.overview
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: cpp-items
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/items/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/items/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/items/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/items/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/item.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/item.h
- path: src/domains/items/item.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/items/item.cpp
- path: src/domains/items/item_contents.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/items/item_contents.cpp
- path: src/domains/savegame/savegame_item_io.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/savegame/savegame_item_io.cpp
- path: tests/item_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/item_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.items%29%3A+&body=Document+ID%3A+cpp.items%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Item 子系统

## 它负责什么（3 句话看懂）

在 CCB 里，物品分三个角色看最容易懂：`itype` 是不可变的“物品图纸”，`item` 是背包或地上那一件具体的“实物实例”（耐久、数量、标记、口袋内容和唯一编号 `item_uid` 都在它身上），`item_location` 则是“能跟着物体移动的寻址签”，负责定位它而不是拥有它。静态图纸只存一份在 `Item_factory`（只读 `ContentDatabase::items`）里，不会复制到每件实例。需要做新物品或改物品行为时，通常从 Lua 的 `ccb.content.Item` 和 `on_use` 开始就够了。

## 最常用的场景与源码入口

| 你想改什么 | 先看哪个文件 |
| --- | --- |
| 物品实例数据结构（仍保留在冻结根目录） | `src/item.h` |
| 物品行为、内容物管理与分片实现 | `src/domains/items/item.cpp`、`src/domains/items/item_contents.cpp`、`item_core_*.cpp`、`item_gun_tool_ammo.cpp` |
| 图纸创建与读档后唤醒 | `src/domains/items/item_factory.cpp`、`src/domains/items/item_wakeup.cpp` |
| 物品定位引用（非所有权） | `src/domains/items/item_location.h` |
| 存档读写 | `src/domains/savegame/savegame_item_io.cpp`、`src/domains/savegame/savegame_json.cpp` |

- `item` 继承了 `visitable`（可遍历接口），意思是可以统一用访问器递归扫描它口袋里的子物品。想看更偏向 Mod 和玩法的讲解，请跳到 [Items 子系统导读](../subsystems/items.md)。

## 核心规则与避坑点

- **原地变形必须让旧 Lua 句柄失效**：例如打开罐头变成空罐头这类原地直接变形，必须调用 `retire_item_handle_identity`，让指向旧状态的 Lua `game_handle` 立刻作废，避免脚本误操作新物品。
- **跨容器移动别留悬空引用**：每个子物品只能被一个 `item_pocket`（口袋）拥有；移走或删除时必须维护好 `item_location` 和唯一 `item_uid`，不能出现重复编号。
- **堆叠判定要完整**：合并堆叠前必须覆盖影响外观或状态的关键字段；按充能计数（charges）的物品还要遵守数量上下限。
- **高频判断条件别递归全扫**：像“检查角色身上有没有某工具”这种每帧/每回合反复调用的判断条件，不要递归扫完整棵容器树或重复查工厂，只在有清晰失效时机的地方用缓存。

## 完整工程细节（持久化 / 性能 / 验证）

- **依赖与边界**：依赖类型注册表、`item_pocket`、单位系统、标记位（flag）、使用动作（`use_actor`）、配方、效果以及显式传入的 `WorldRuntime&` / 宿主容器（角色、地图或载具）；严禁包含界面弹窗或全局 `g->`。需要用户确认时通过 `ChoiceSpec` / `ChoiceSession` 返回。
- **持久化**：`item::serialize` / `deserialize` 和 `item_contents` 位于 `src/domains/savegame/savegame_item_io.cpp` 与 `savegame_json.cpp`。新增持久字段时必须提供旧存档默认值；派生缓存和 `safe_reference`（安全弱引用，运行期重建的防悬空指针包装）不会写入存档。
- **性能**：名字拼接、嵌套重量和体积查询在大背包里会被成倍放大，改动时注意避免重复遍历和无意义的字符串分配。
- **验证命令**：

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_items|item_finalize_pipeline|inventory_transaction"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[item]" --rng-seed 20261207
```
