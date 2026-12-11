---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: compatibility.mods
title: Mod 兼容
language: zh_CN
status: active
doc_type: explanation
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
last_human_reviewer: LYHGLYTX
source_paths:
- CONTRIBUTING.md
- data/lua/LUA_FIRST_PLATFORM.md
- data/lua/types/ccb_platform_v1.d.lua
- src/domains/systems/mod_manager.cpp
- src/domains/systems/mod_manager_split_lua_io.cpp
- src/domains/game/game_io.cpp
- src/domains/game/worldfactory.h
- src/scripting/lua_platform/lua_platform_loader.cpp
- tests/lua_platform_test.cpp
- tests/worldfactory_test.cpp
source_symbols: []
source_queries: []
source_fingerprint: d7f3dc3b5a955d0efc897e826a79af8b4991a0f3cdad0866d3cff052ba2f9819
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: cb91bb4551318c0de5d9390e212f7680895bc6dd6c8d7910a86eb95d63caee56
prerequisites:
- architecture.overview
depends_on:
- compatibility.save
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- json-load
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: compatibility
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/compatibility/mods/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/compatibility/mods/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/compatibility/mods/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/compatibility/mods/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CONTRIBUTING.md
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
- path: src/domains/systems/mod_manager.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/mod_manager.cpp
- path: src/domains/systems/mod_manager_split_lua_io.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/mod_manager_split_lua_io.cpp
- path: src/domains/game/game_io.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/game/game_io.cpp
- path: src/domains/game/worldfactory.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/game/worldfactory.h
- path: src/scripting/lua_platform/lua_platform_loader.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_loader.cpp
- path: tests/lua_platform_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/lua_platform_test.cpp
- path: tests/worldfactory_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/worldfactory_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28compatibility.mods%29%3A+&body=Document+ID%3A+compatibility.mods%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mod 兼容

Mod 兼容包含标识符、依赖、加载顺序、可选交互、存档数据和 `Lua Platform v1`
公共脚本契约，不只是“JSON 能解析一次”。

## 稳定边界

- 已发布 type/object ID 应保持稳定，否则提供受支持的 migration/obsoletion 数据。
- 在 `mod.lua` 中通过 `ccb.ModDefinition` 的 `dependencies` 字段显式声明依赖，不依赖文件名字母顺序或另一个 Mod 偶然存在；`modinfo.json` 已对新 Mod 退役，仅保留给历史或测试数据兼容。
- 针对另一已加载 Mod 的条件内容放在 `mod_interactions/<other-mod-id>/`。交互内容在
  普通内容之后加载；目录 ID 区分大小写，当前实现不支持嵌套的多 Mod 组合。
- CCB 已移除 EOC（`effect_on_condition`），Lua v5 接口也已退役；所有原生脚本与
  动态行为必须通过 `Lua Platform v1`（`mod.lua` / `main.lua` 与
  `require("ccb")`）接入，并以 `ccb_platform_v1.d.lua` /
  `ccb_platform_api_v1.json` 定义的公共签名作为行为与 API 契约。
- 静态 JSON 仅用于底层引擎配置与兼容性的静态对象定义，不得再引入 EOC 字段或
  Lua v5 manifest 字段。

## 验证

先用声明的依赖单独加载 Mod，再测试每个受支持交互组合。创建世界、执行变更内容、
保存、重载并检查第一个 loader error 与 Lua Platform v1 诊断日志。完整示例 Mod
应作为整体由测试或 CI 加载，不能只逐个解析孤立 JSON 文件。

兼容性结论必须注明 CCB commit、Mod 版本、依赖集合与平台。注册表、JSON 对象定义与
`Lua Platform v1` 表面会独立演进，因此上游兼容不自动等于 CCB 兼容。
