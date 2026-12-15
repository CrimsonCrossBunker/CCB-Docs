---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.mod-loading
title: Mod 加载子系统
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
- src/domains/systems/mod_manager.h
- src/domains/systems/mod_manager.cpp
- src/domains/systems/mod_id_compat.h
- src/legacy_frontends/worldfactory.cpp
- src/scripting/lua_platform/lua_platform_loader.h
- tests/worldfactory_test.cpp
source_symbols:
- class mod_manager
- class ordered_data_session
source_queries: []
source_fingerprint: 3a9e10f2b411dcaba416d08339b29b132983564548386946e3409c452c59bc43
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: bd90ffb606f8c500310ff8f4a9e4fc72798eacc3cdc645e334dea3201ec9d1cf
prerequisites:
- compatibility.mods
depends_on:
- cpp.save
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
- json-load
- lua-contract
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: mod-loading
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mod-loading/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mod-loading/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/mod-loading/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mod-loading/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/systems/mod_manager.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/mod_manager.h
- path: src/domains/systems/mod_manager.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/mod_manager.cpp
- path: src/domains/systems/mod_id_compat.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/mod_id_compat.h
- path: src/legacy_frontends/worldfactory.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/legacy_frontends/worldfactory.cpp
- path: src/scripting/lua_platform/lua_platform_loader.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_loader.h
- path: tests/worldfactory_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/worldfactory_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.mod-loading%29%3A+&body=Document+ID%3A+cpp.mod-loading%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mod 加载子系统

## 职责

`mod_manager`（`src/domains/systems/mod_manager.h`）负责发现核心包与外部 Mod（`modinfo.json` 与可选 `mod.lua` `ccb.ModDefinition`）、解析依赖拓扑图、兼容规范核心 ID `ccb` 与遗留别名 `dda`、处理 Mod 迁移/废弃策略，并向静态数据与 **Lua Platform v1** 加载器提供有序 source set。

## 入口点

- 核心管理与兼容别名：`src/domains/systems/mod_manager.{h,cpp}`、`src/domains/systems/mod_id_compat.h`
- 发现期 Lua 风险告知与世界绑定：`src/legacy_frontends/worldfactory.cpp`、`src/domains/game/game_io.cpp`
- Lua Platform v1 加载器：`src/scripting/lua_platform/lua_platform_loader.{h,cpp}`（`ordered_data_session`、`read_mod_definition`、`prepare_mods`）

## 数据所有权

`mod_manager` 拥有已发现的 `MOD_INFORMATION`、依赖树与迁移表；`WORLD` 拥有当前世界的有序活跃 Mod ID 列表（`mods.json`）；静态 `ContentDatabase` 与各 Mod 独立 `lua_State` 各自拥有装载后的定义与脚本状态。

## 依赖

依赖文件系统路径、`modinfo.json` / `mod.lua`、依赖拓扑树、本地化、受信任代码执行风险告知回调与 `lua_platform_loader`；**EOC 已完全移除**，所有脚本 Mod 均经由 `Lua Platform v1`（`require("ccb")`）加载。

## 生命周期

构造 `mod_manager` 时注册风险告知回调 → 扫描 `data/mods/` 与用户 Mod 目录，读取 `MOD_INFO` 与可选 `mod.lua`（`read_mod_definition`） → 校验依赖无环并排序 → 静态阶段依次执行有序 `*.data.lua`（`ordered_data_session`）与被动 JSON → 事务性准备与提交各 Mod 独立 `lua_State`（失败时原子回滚）。

## 不变量

- 核心包规范 ID 为 `ccb`；历史 `dda` 依赖与世界记录在加载时规范化并去重，不重复注册第二个核心。
- Mod ID 唯一、禁止自依赖，且所有依赖项严格排在依赖方之前。
- 发现或读取可能执行任意 Lua 的 `mod.lua` 前，必须先触发执行风险告知。

## 扩展点

新 Mod 元数据、依赖、冲突与迁移使用 `mod.lua`（`ccb.ModDefinition`）或 `modinfo.json` 表达；新内容加载阶段必须保持确定性排序、来源归属与 `--check-mods` / `ccb_headless --verify-only` 验证。

## 序列化

`mods.json` 保存世界选定的有序 Mod ID 列表（保存时输出规范 ID `ccb`）；发现状态与依赖图在启动期重建。

## 验证

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[mod_manager]" --rng-seed 20261207

# validation: json-load
python3 tools/json_api/generate_contracts.py --check

# validation: lua-contract
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

## 性能

大型 Mod 组合的数据加载直接影响启动与 `--check-mods` 耗时；`ordered_data_session` 复用共享 Lua VM 与 FlexBuffer 静态缓存（`flush_static_fb_cache` / `flush_bytecode_cache`）以减少重复解析开销。

## CCB 差异

CCB 将核心包规范 ID 统一为 `ccb`（兼容 `dda` 别名），采用两阶段 `Lua Platform v1` 加载与事务回滚机制，并移除了所有 EOC Mod 加载路径。
