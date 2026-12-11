---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: json.inheritance-copy-from
title: JSON 继承与 copy-from 边界
language: zh_CN
status: active
doc_type: explanation
audiences:
- experienced-contributor
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/systems/generic_factory.h
- src/domains/items/item_factory.cpp
- tests/json_load_test.cpp
- data/json/items/magazine/223.data.lua
- data/mods/Generic_Guns/item_blacklists.lua
- data/reference/json/ccb_json_object_types.json
source_symbols:
- handle_inheritance
- item_name_inherited_from_copy_from
- monster_special_attack_cooldown_inheritance
source_queries:
- copy-from
- generic_factory
- copy_from
source_fingerprint: 1d17bd6fd7661380cb63f721f274be13f759e0e0afd448d2827dbc4918f98075
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: fddb9b7e10891dc959de00c3cf6c673a146e5f493b295e1331b7c5a9d7aba747
prerequisites:
- json.overview
depends_on:
- reference.json-object-types
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: contract-inventory-v1
deprecated: false
deprecation_replacement: null
risk_group: json
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/json/inheritance-copy-from/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/json/inheritance-copy-from/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/json/inheritance-copy-from/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/json/inheritance-copy-from/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/systems/generic_factory.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/generic_factory.h
- path: src/domains/items/item_factory.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/items/item_factory.cpp
- path: tests/json_load_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/json_load_test.cpp
- path: data/json/items/magazine/223.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/json/items/magazine/223.data.lua
- path: data/mods/Generic_Guns/item_blacklists.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Generic_Guns/item_blacklists.lua
- path: data/reference/json/ccb_json_object_types.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/reference/json/ccb_json_object_types.json
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28json.inheritance-copy-from%29%3A+&body=Document+ID%3A+json.inheritance-copy-from%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# JSON 继承与 `copy-from` 边界

在 CCB 中，新 Mod 与新增静态数据应优先在 `*.data.lua` 里使用 [Lua Platform v1](../api/lua/v1/overview.md)（例如 `ccb.content.Item` / `Monster` / `Terrain` 等类型提供的显式 `copy_from` 字段与 Lua 函数复用）。旧版 JSON 的 `copy-from` 仅用于仍在通过 `DynamicDataLoader` 兼容加载的遗留静态 JSON 文件，不是通用语言特性，也不是每个 JSON `type` 都自动具备的能力；它只有在对应 C++ 加载器或 `generic_factory` 实现了继承时才成立，不同 `type` 的合并和校验规则也不相同。

## 源码支持的通用骨架

`generic_factory`（`src/domains/systems/generic_factory.h`）会在遗留静态加载路径中查找 `copy-from`，解析父对象，再由目标类型通过专门的 `handle_inheritance` 实现或赋值拷贝完成复制；`abstract` 可作为继承模板使用。`relative`、`proportional`、`extend` 和 `delete` 是否可用，取决于具体类型、字段的 C++ 表示以及对应的加载器实现。

这决定了三条边界：

- 注册了某个 `type` 不代表支持 `copy-from`。
- 支持 `copy-from` 不代表全部支持 `relative`、`proportional`、`extend`、`delete` 四种增量操作。
- 一个 `type` 的可加载示例不能证明另一个 `type` 有相同合并语义。

[JSON 对象类型注册表](../reference/json-object-types.md)可以定位加载器源码，但不会替你证明继承语义完整。维护遗留静态 JSON 时，仍需确认对应加载器是否接入 `generic_factory`、是否实现 `handle_inheritance`，以及是否已有回归测试覆盖。

## 安全修改步骤

1. 在[JSON 对象类型注册表](../reference/json-object-types.md)中定位目标 `type` 及其加载器。
2. 确认父 ID 或 `abstract` 模板存在，并遵循同类型继承约束。
3. 核对目标类型对 `copy-from`、`extend`、`delete`、`relative` 与 `proportional` 的实际源码实现。
4. 保持继承链浅层，避免跨 Mod 的隐式加载顺序依赖。
5. 用真实数据加载后检查解析结果，不要只比对输入 JSON 文本；同时留意对应资源是否更适合直接迁至 `*.data.lua`（对于已有 `ccb.content.*` 构造器的内容类型，可在 `*.data.lua` 中使用显式 `copy_from` 字段）。

`tests/json_load_test.cpp` 中的 `item_name_inherited_from_copy_from` 与 `monster_special_attack_cooldown_inheritance` 展示了正确的测试层级：实际加载静态数据，再检查解析后的对象状态。

## 兼容性

修改父对象会影响所有派生定义。重命名或删除父 ID、改变字段默认值、或把“替换语义”改成“扩展语义”，都可能同时波及遗留 JSON 与 `*.data.lua` 中的子定义以及玩家存档。请梳理派生对象清单、运行加载与聚焦测试，并在 PR 中按规则记录内容与文档影响。

## 恢复已移除物品时的兼容性检查

以 [CCB #1036](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/1036) 恢复的七种带游侠底板 STANAG 弹匣为例（其静态数据定义现位于 `data/json/items/magazine/223.data.lua`）：无论是从 JSON 还是从 `.data.lua` 恢复曾被移除的父物品及其 `copy-from` / `copy_from` 派生定义，都必须同步检查枪械兼容列表、转换配方、物品组与 Mod 黑名单/配置，移除核心中将其替换为普通弹匣的迁移条目，并保留 Generic Guns 自身的 `item_blacklists.lua` 规则。

尚未触发旧迁移的存档若仍保存原有 ID，恢复后即可直接识别对应物品；但一旦已被替换为普通弹匣并再次存盘，存档中就不再保留区分原型的信息，不可把现有普通弹匣批量反向猜回原物品。此规则同样适用于任何静态数据恢复：只涉及内容定义、物品组与兼容迁移，不得引入已废弃的 EOC 逻辑。
