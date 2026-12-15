---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.mapgen
title: Mapgen 子系统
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
- src/domains/worldgen/mapgen.h
- src/domains/worldgen/mapgen.cpp
- src/domains/systems/mapgendata.h
- src/scripting/lua_platform/lua_platform_mapgen_dispatch.h
- tests/mapgen_function_test.cpp
source_symbols:
- class mapgen_function
- class mapgendata
source_queries: []
source_fingerprint: c8eaf18042e91d53392d9f76dcd2eb9b5696182da82ec7be39a1cc682308e6e7
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 559434b2a8f413e0d5006c81d3590f23f720bd5667ceb342f381e59631f928e1
prerequisites:
- cpp.map
- cpp.overmap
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
risk_group: cpp-mapgen
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mapgen/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mapgen/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/mapgen/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mapgen/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/worldgen/mapgen.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/worldgen/mapgen.h
- path: src/domains/worldgen/mapgen.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/worldgen/mapgen.cpp
- path: src/domains/systems/mapgendata.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/mapgendata.h
- path: src/scripting/lua_platform/lua_platform_mapgen_dispatch.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_mapgen_dispatch.h
- path: tests/mapgen_function_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/mapgen_function_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.mapgen%29%3A+&body=Document+ID%3A+cpp.mapgen%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mapgen 子系统

## 职责

`mapgen`（`src/domains/worldgen/mapgen.h`）把 `overmap` 地块与区域上下文转换为局部 `submap` 网格内容，通过 `mapgendata`（`src/domains/systems/mapgendata.h`）分派内置 C++ 生成器、静态蓝图/Lua `define_mapgen`、调色板（palette）、嵌套生成（nested mapgen）、旋转与后处理；原生脚本生成回调通过 L1 `IScriptHookRegistry::invoke_mapgen_hook` 反转进 L2 `lua_platform_mapgen_dispatch`。

## 入口点

- 核心引擎与生成器：`src/domains/worldgen/mapgen.h`、`src/domains/worldgen/mapgen.cpp`、`src/domains/worldgen/mapgen_functions.cpp`、`src/domains/worldgen/mapgen_palette.cpp`
- 生成上下文：`src/domains/systems/mapgendata.h`
- Lua Platform v1 派发桥接：`src/scripting/lua_platform/lua_platform_mapgen_dispatch.{h,cpp}`

## 数据所有权

静态注册表拥有 `mapgen_function` 与调色板定义；单次生成调用创建局部 `mapgendata` 上下文并写入目标 `map`；生成的 terrain、furniture、item、field 与 vehicle 随后由目标 `submap` 接管所有权。

## 依赖

依赖 `overmap` 地块类型、`regional_settings`、地形/家具/物品注册表、`SeededRandomSource` / RNG、坐标变换、调色板解析与 `IScriptHookRegistry`。

## 生命周期

静态定义与 `ccb.content.define_mapgen` 在数据加载阶段注册并 `finalize`；探索或请求触发具体生成器；生成填充内容并执行后处理与校验；产物交由常规 `submap` 保存路径持久化。

## 不变量

- 所有 `mapgen` ID、palette 与 nested 引用均可解析，不支持循环嵌套。
- 旋转、朝向拼接（join）与写入坐标严格保持在目标区域边界内。
- 相同 seed 下生成行为确定可复现；Lua mapgen hook 遵循 `ordered_data_session` 与回调反转契约。

## 扩展点

- 新地牢、建筑与随机变体优先通过 **Lua Platform v1**（`ccb.content.define_mapgen`、`define_mapgen_palette`、`PostProcessGenerator`）编写。
- 只有算法逻辑无法用蓝图表达时才在 `src/domains/worldgen/` 新增原生生成器，并配套带固定 seed 的测试。

## 序列化

静态 `mapgen` 定义不进存档；延迟生成参数 `mapgen_arguments` 可持久化，生成的 `submap` 内容按常规地图存档写入。

## 验证

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[mapgen]" --rng-seed 20261207

# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

## 性能

探索新区域时生成器可能阻塞当前帧步进。避免在生成器内重复全扫注册表或出现无界拒绝循环。

## CCB 差异

CCB 将世界生成全量迁入 `src/domains/worldgen/`，通过 `IScriptHookRegistry::invoke_mapgen_hook` 解耦 L1 生成与 L2 Lua 运行时，并在 `lua_platform` 中提供完整的 `define_mapgen` 与后处理声明。
