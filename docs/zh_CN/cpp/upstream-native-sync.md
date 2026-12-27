---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.upstream-native-sync
title: 原生行为同步草稿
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
- src/activity_actor.cpp
- src/activity_actor_definitions.h
- src/event.h
- src/regional_settings.h
- src/weather.cpp
- src/main.cpp
- src/lua_platform_runtime_services.cpp
- src/veh_type.cpp
- src/character_inventory.cpp
- src/recipe_dictionary.cpp
- tests/lua_platform_environment_predicate_test.cpp
- tests/lua_platform_effects_test.cpp
source_symbols: []
source_queries: []
source_fingerprint: a80d78267dc97036358b0302ad889a4043deaf8d31273adcb26ecbb070591d10
authority: api-contract
verified_commit: 2c73fb184dc65321ffd1a10c8359949ac63e1205
verified_at: '2026-11-14'
generated: false
generated_by: null
include_in_search: false
include_in_ai_index: false
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 8462610813bca704840dbdf667819e27b7dc35e84fc946b59e4ef58268a0a6ca
prerequisites: []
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/upstream-native-sync/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/upstream-native-sync/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/upstream-native-sync/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/upstream-native-sync/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/2c73fb184dc65321ffd1a10c8359949ac63e1205
source_urls:
- path: src/activity_actor.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/activity_actor.cpp
- path: src/activity_actor_definitions.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/activity_actor_definitions.h
- path: src/event.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/event.h
- path: src/regional_settings.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/regional_settings.h
- path: src/weather.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/weather.cpp
- path: src/main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/main.cpp
- path: src/lua_platform_runtime_services.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/lua_platform_runtime_services.cpp
- path: src/veh_type.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/veh_type.cpp
- path: src/character_inventory.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/character_inventory.cpp
- path: src/recipe_dictionary.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/recipe_dictionary.cpp
- path: tests/lua_platform_environment_predicate_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/tests/lua_platform_environment_predicate_test.cpp
- path: tests/lua_platform_effects_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/tests/lua_platform_effects_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.upstream-native-sync%29%3A+&body=Document+ID%3A+cpp.upstream-native-sync%0ALanguage%3A+zh_CN%0AVerified+commit%3A+2c73fb184dc65321ffd1a10c8359949ac63e1205%0A%0ADescribe+the+documentation+problem%3A%0A
search:
  exclude: true
---

# 原生行为同步草稿

> 本页为草稿记录，对应 CCB #996 的原生行为同步（尚未加入正式导航）。以下记录了该分支在组合验收时完成的有限检查范围；当前模块路径与规则请以正式页面为准。

## CCB 适配要点

开关门等操作改用可保存的持续活动，右键场景菜单也走同一入口。联机预测和服务器确认需要立即得到结果时，会同步执行同一个活动的检查与完成逻辑，并把耗时扣在实际操作者头上——既不会顶替对方原有活动，也不会把远端角色的耗时错扣到本地玩家身上。开门位置和载具归属检查同样以实际操作者为准。

Marloss/Mycus 相关改动保留了四个已有物品回调和稳定 ID（后续已随引擎演进完全切到 Lua Platform v1，不再使用 EOC）。区域 NPC 生成倍率继续作用于 CCB 原有的频率选项；新事件统一追加在现有事件枚举末尾，避免打乱已有编号；启动流程拆分则保留了联机、回放、Android 和条件加载 Mod 的全部流程。

新增的天气、峡谷底部地形、装备容量与效果条件，均以对应版本的源码和生成清单为准。Lua Platform v1 仍然是唯一的脚本编写入口；此次同步没有增加兼容运行时，也没有把“原生层有了基础条件”宣传成“已完成全部 Lua 玩法迁移”。

## 当时的验证范围

共享依赖排序回归已确认修复前失败、修复后通过；数学前置条件的 `2` 个案例、`20` 条断言通过；士气验证只覆盖读取，不能写成赋值也已通过。清单核查也把“原生基础能力已具备”和“完整选择器已迁移”分开统计。

在 Clang 23、Release、C++17、SDL3、图块、声音、`zh_CN` 与唯一 Lua Platform v1 的配置下，组合分支 #1000 的匹配游戏程序和测试程序均编译成功。有效测试范围共 `992` 个案例：宽范围运行通过 `991` 个，另 `1` 个可见 NPC 用例暴露了测试初始化时的视距缓存假设；修正后，Lua 与视距组合的 `528` 个案例、`86,021` 条断言通过，另有 `6` 个集成回归通过 `2,567` 条断言。这些是分范围运行的结果，不能写成单次进程通过全部 `992` 个案例。

新程序通过了基础游戏及全部 `18` 个受影响且未废弃 Mod 的独立加载检查（共 `19` 个身份），覆盖 MoM 新维度和流亡族数据。但加载通过不代表全部新增玩法、旧存档、真实显卡、全部桌面平台或 Android 真机都已经验收。

此外，组合适配统一了 Lua 与原生代码在“负数陷阱半径”上的空结果行为，避免旧接口仍保留单点判定差异；载具供弹判定只排除液体燃料弹匣井，带辅助电池的弹匣井不阻止直接油箱供弹，原有加压油管的装填规则继续保留。

历史清单只排除了明确拒绝的 `20` 项；其余 `248` 项里，`233` 项已处理或确认已有等价实现，`15` 项（涉及调料、归属、旧物品集、肖像对话和帮助界面）保留待审，并非拒绝。

## 接口检查命令

在 CCB 源码根目录运行下面的命令，确认 Lua 平台接口检查脚本通过：

```sh
# validation: lua-contract
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

Responsible human: LYHGLYTX。
