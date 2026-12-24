---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: json.overview
title: JSON 契约总览（配置与旧版静态数据兼容）
language: zh_CN
status: active
doc_type: explanation
audiences:
- new-contributor
- experienced-contributor
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/game/init.cpp
- src/domains/systems/json_loader.cpp
- src/domains/systems/generic_factory.h
- src/domains/items/item_factory_slots_gear.cpp
- src/domains/combat/ranged_throwing.cpp
- doc/JSON/ITEM.md
- data/reference/json/ccb_json_object_types.json
- tools/json_api/test_generate_contracts.py
source_symbols:
- DynamicDataLoader
- thrown_recovery_chance
- throw_correction_data
source_queries:
- DynamicDataLoader
- test_effect_on_condition_object_type_retired
source_fingerprint: 792b33d81d6e8461d4f30bacc974bc538601e1cedfd310106247aa1cdd8759e0
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: d8c9737a65ae9ac290b75a69ad81f32a05af00c3dc3348961c509af395753b57
prerequisites:
- architecture.project-map
depends_on:
- reference.json-object-types
- validation.testing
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/json/overview/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/json/overview/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/json/overview/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/json/overview/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/game/init.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/game/init.cpp
- path: src/domains/systems/json_loader.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/json_loader.cpp
- path: src/domains/systems/generic_factory.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/generic_factory.h
- path: src/domains/items/item_factory_slots_gear.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/items/item_factory_slots_gear.cpp
- path: src/domains/combat/ranged_throwing.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/combat/ranged_throwing.cpp
- path: doc/JSON/ITEM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/doc/JSON/ITEM.md
- path: data/reference/json/ccb_json_object_types.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/reference/json/ccb_json_object_types.json
- path: tools/json_api/test_generate_contracts.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/json_api/test_generate_contracts.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28json.overview%29%3A+&body=Document+ID%3A+json.overview%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# JSON 契约总览（配置与旧版静态数据兼容）

**CCB 的原生内容定义与玩法脚本语言是 [Lua Platform v1](../api/lua/v1/overview.md)（`require("ccb")`、`*.data.lua` 与 `main.lua`）**。`effect_on_condition`（EOC）已彻底移除并从动态对象类型注册表退役。新 Mod、新道具、怪物、配方、对话与任务事件不应再使用 JSON 或 EOC；若要迁移来自 CDDA 的 JSON + EOC 内容，请直接查看 [CDDA JSON + EOC 迁移指南](../api/lua/v1/cookbook/cdda-eoc-migration.md)。

JSON 在当前 CCB 中退居**次要/基础设施角色**，仅保留用于两类用途：

1. **引擎配置与原始地理/样式资源**：例如 `data/json/ui`、`data/raw/keybindings.json`、`data/raw/keybindings/`、`data/raw/colors.json`、`data/raw/color_themes/`、`data/raw/imgui_styles/`、`data/raw/north_america_*` 地理剖面，以及本地字体配置等非 Mod 玩法脚本资源。
2. **遗留静态内容加载兼容**：由核心 `DynamicDataLoader` 保留的静态数据入口（如部分旧版 JSON `mapgen`、`furniture_and_terrain`、`region_settings`、`vehicles` 等仍在逐步向 `*.data.lua` 迁移的静态对象类型）。

CCB 的 JSON 契约并不由单一通用 Schema 定义：运行时加载器（如 `src/domains/game/init.cpp`）与测试决定真实行为，`DynamicDataLoader` 注册表决定顶层 `type` 分发，而契约生成器与测试记录机器可证明的当前子集。旧文档与数据示例只能作为线索，不能覆盖源码契约。

## 内容契约与存档元数据

[JSON 对象类型注册表](../reference/json-object-types.md)索引的是 `DynamicDataLoader` 的静态内容加载入口。世界存档、角色存档、设置文件与多人联机协议中的 JSON 属于对应持久化或通信格式；文件使用 `.json` 扩展名并不代表它可以作为 Mod 顶层 `type` 投放，也不表示它支持 `copy-from`。

修改此类内部持久化或配置元数据，仍需补充对应的读档、旧档迁移与联机一致性检查。判断公共 JSON 契约变化时，必须以代码注册与生成清单为准。

## 当前机器盘点范围

按 `tools/json_api/generate_contracts.py` 对当前清单的机器盘点（对照提交 `3f9787e8f742d65abf6a85a51a6e99ac7bec5f31`）：

- [JSON 对象类型注册表](../reference/json-object-types.md)索引了 **192** 个去重注册 `type` 与 **193** 处 `DynamicDataLoader` 注册调用。
- 在 **97** 个仍被追踪的 `data/` 顶层静态 JSON 文件、共 **1,136** 个顶层对象中，观测到 **73** 个已注册 `type` 仍有静态实例；其余已注册类型已经迁至 `*.data.lua` 或无顶层 JSON 实例。
- 盘点中没有观测到“未注册的顶层字符串 `type`”，且所有顶层对象均具备字符串 `type` 字段。
- `effect_on_condition` 已退役并由 `tools/json_api/test_generate_contracts.py` 明确断言不得存在于注册 `type` 中。
- 192 个类型的通用 Schema 状态均为 `none`（`schema_complete_types = 0`），注册表不能替代各 C++ 加载器的完整校验逻辑。

## 对象如何获得语义

1. JSON 解析器（`src/domains/systems/json_loader.cpp`）只证明文件语法和根容器可读。
2. 顶层对象的字符串 `type` 进入 `DynamicDataLoader` 分发。
3. 对应 C++ 加载器或 `generic_factory`（`src/domains/systems/generic_factory.h`）决定必填字段、可选字段、默认值与报错位置。
4. 工厂终结化检查与跨引用校验仍可能拒绝该对象。
5. 运行时与 Catch2 测试证明具体的游戏行为与兼容性。

因此，某个字段出现在旧 JSON 文件或旧文档里，仅构成词法出现证据；确认字段契约时必须回到对应 C++ 加载器与测试。

## 与遗留物品/投掷字段的对照

尽管新物品应通过 `*.data.lua` 中的 `ccb.content.Item` 定义，若你仍在审计遗留静态 JSON 物品或对照 `itype` 加载逻辑，两个典型投掷字段的源码边界如下：

- `thrown_recovery_chance` 表示投掷物在命中或落点后保留而非损毁的百分比概率（范围 `0`–`100`，默认 `100`）；判定失败会销毁物品并倾洒其内容物，弹药自身的 `recovery_chance` 与玻璃碎裂等效果单独结算。
- `throw_correction_data` 描述手持特定投掷武器/容器（如投石辅助器具）时的投射物修正条件：配置选择器后，投射物需满足 `required_flag` 或 `allow_ammotype` 其一，并同时满足重量、体积与长度限制；按次数计数的物品按单次充能计算重量与体积。完整字段定义见仓库内的 [doc/JSON/ITEM.md](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/doc/JSON/ITEM.md#throw-corrections)。

## 与枪械弹膛、漏夹及空仓挂机字段的对照

在 `src/domains/items/item_factory_slots_misc.cpp`（`islot_gun`，与 `ccb.content.Item.gun` 同步）中新增以下可选字段：

- `open_bolt`（`bool`，默认 `false`）：标识开膛待击枪械，直接从弹匣供弹击发，不支持 `+1` 弹膛待发弹。
- `chamber_capacity`（`int`，取值 `-1` 自动 / `0` 禁用 / `1` 启用，默认 `-1`）：自动推导会为闭膛弹匣供弹枪启用 `+1` 弹膛，并排除 `skill_launcher`、`energy_drain > 0_kJ`、`ammo_to_fire != 1`、电池武器、`NO_RELOAD`、`RELOAD_AND_SHOOT` 与 `VEHICLE` 武器。
- `reload_fills_chamber`（`bool`，默认 `false`）：为 `true` 时单次装填可同时装满内置弹仓与弹膛（例如凸缘弹 4+1 莫辛纳甘）；为 `false` 时先装满弹仓，再次按装填才补入 `+1` 膛内弹。
- `clip_eject`（`"on_empty" | "on_last_shot"`，默认 `"on_empty"`）：控制带 `MAG_EJECT` / `MAG_DESTROY` 标志的空弹夹/漏夹何时抛出。`"on_empty"` 在枪机把最后一发子弹推入弹膛时立即从弹仓开口掉落（栓动漏夹）；`"on_last_shot"` 保持空漏夹留在枪内直至最后一发膛内弹击发，随空弹壳一并抛出（如 M1 加兰德）。
- `bolt_hold_open`（`bool`，默认 `false`，随 PR #1495）：闭膛非手动栓动枪械打空最后一发后锁定空仓挂机（物品变量 `firearm_bolt_locked_open`）；插入有弹弹匣会自动放栓上膛，插入空弹匣则保持挂机；手动释放/拉动枪机动作 ID 为 `release_bolt`（默认 `Ctrl+R`）。
- `bolt_cycle_time`（`int`，默认 `0`）、`bolt_cycle_noise`（`translation`，默认 `"chk-clack."`）、`bolt_cycle_noise_volume`（`int`，默认 `8`）、`bolt_cycle_sound`（`string`，默认 `"bolt_cycle"`）与 `bolt_release_sound`（`string`，默认 `"bolt_release"`，随 PR #1495）：配置手动拉栓/上膛与空仓挂机释放耗时和音效（均按 `"fire_gun"` 下的精确音效包变体播放，缺失时不回退播枪声）。`bolt_cycle_sound` 保留默认 `"bolt_cycle"` 时，会按枪械动作标志自动分发到 `"bolt_cycle"`（`BOLT_ACTION`）、`"pump_cycle"`（`PUMP_ACTION`）、`"lever_cycle"`（`LEVER_ACTION`）或 `"charge_handle"`（半自动/全自动闭膛枪械）。
- `open_bolt_auto`（`bool`，默认 `false`，随 PR #1495）：双模式枪机（半自动闭膛待击支持 `+1` 弹膛，点射/全自动切换为开膛待击，如 FG 42-2）。
- `clip_eject_noise`（`translation`，默认空）、`clip_eject_noise_volume`（`int`，默认 `0`）与 `clip_eject_sound`（`string`，默认空，随 PR #1495）：配置 `MAG_EJECT` 漏夹弹出时的声音文本、音量与 `"fire_gun"` 音效包变体（如 M1 加兰德 `"ping!"` / `12` / `"clip_eject_ping"`）。

## 相关页面

- 新建 Mod 内容与脚本事件：从 [Lua Platform v1 总览](../api/lua/v1/overview.md) 与 [6 篇实战 Cookbook](../api/lua/v1/overview.md) 开始。
- 从 CDDA JSON/EOC 迁入 CCB：阅读 [CDDA JSON + EOC 迁移指南](../api/lua/v1/cookbook/cdda-eoc-migration.md)。
- 确认某个 `type` 是否仍在静态加载器中注册：查阅 [JSON 对象类型注册表](../reference/json-object-types.md)。
- 维护仍以静态 JSON 存在的内容：阅读 [JSON 继承与 copy-from 边界](inheritance-copy-from.md) 与 [JSON 验证与证据分级](validation.md)。

如果本页与生成清单、源码注册或回归测试冲突，应标记过时并修正文档，不得为迎合旧文档而改动源码契约。
