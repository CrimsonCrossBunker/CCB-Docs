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
source_fingerprint: 908d0eae882053f12c99c96b2e9c52656958848f2de199eaa9d0bf68f37741e8
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ba1fbe45348308f847ec4cab9bcc480982dc67b29fb874776cec8abbc09ca132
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/worldgen/mapgen.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/worldgen/mapgen.h
- path: src/domains/worldgen/mapgen.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/worldgen/mapgen.cpp
- path: src/domains/systems/mapgendata.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/mapgendata.h
- path: src/scripting/lua_platform/lua_platform_mapgen_dispatch.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_mapgen_dispatch.h
- path: tests/mapgen_function_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/mapgen_function_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.mapgen%29%3A+&body=Document+ID%3A+cpp.mapgen%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mapgen 子系统

## 它负责什么（3 句话看懂）

`mapgen`（地图生成）负责把大地图上的一个占位格（如“便利店”或“荒野小屋”）真正“装修”成满是墙面、地板、家具、物资和怪物的 `submap`（子图）。它通过 `mapgendata` 上下文统一调度内置 C++ 生成器、蓝图/调色板（palette）与嵌套生成，也能通过脚本桥接把主生成或后处理安全地交给 Lua（`ccb.content.define_mapgen`、`ScriptMapgenContext`）。做新建筑或随机变体时，通常用 Lua 写蓝图就够了，不需要新增 C++ 生成器。

## 最常用的场景与源码入口

| 你想改什么 | 先看哪个文件 |
| --- | --- |
| 生成器基类（`mapgen_function`）与派发主流程 | `src/domains/worldgen/mapgen.{h,cpp}`、`mapgen_functions.cpp` |
| 调色板（字符到地形/家具的映射表） | `src/domains/worldgen/mapgen_palette.cpp` |
| 单次生成上下文（传递给 C++ 和 Lua 的统一包裹） | `src/domains/systems/mapgendata.h` |
| C++ 到 Lua 生成与后处理的薄桥接 | `src/scripting/lua_platform/lua_platform_mapgen_dispatch.{h,cpp}` |
| 生成回归测试 | `tests/mapgen_function_test.cpp` |

### C++ 与 Lua 地图生成是怎么衔接的？

1. `mapgen.cpp` 执行生成时，会通过模拟层端口调用 `dispatch_mapgen_generate(dat)`；如果该地形 ID 注册了 Lua 主生成器，就交由 `lua_platform_mapgen_dispatch.cpp` 执行（含 `ScriptMapgenContext` 上下文），不再跑默认回退。
2. 静态或内置生成完成后，`mapgen.cpp` 还会调用 `dispatch_mapgen_postprocess(dat)`，让 Mod 用后处理脚本给原版建筑添家具、刷物资或做局部改造。

## 核心规则与避坑点

- **写入不能越界，嵌套不能成环**：所有蓝图 ID、调色板和嵌套生成引用都必须可解析且无循环；旋转和朝向拼接（join）后的坐标必须留在目标区域边界内。
- **相同随机种子（seed）必须产出相同结果**：不要混入未受控的全局随机源，确保回放与联机一致。
- **不要把 Lua 头文件引回 `worldgen/`**：所有脚本调用一律走 `domain_script_port` / `IScriptHookRegistry` -> `lua_platform_mapgen_dispatch` 这条单向通道。
- **静态定义失败要能提前拦下**：Lua 的 `define_mapgen` 在数据装载阶段（`ordered_data_session`）就完成注册和校验，运行期回调报错会被错误报告器捕获，避免把半成品写进世界。

## 完整工程细节（持久化 / 性能 / 验证）

- **数据所有权与持久化**：静态注册表拥有 `mapgen_function` 与调色板；单次生成建立局部 `mapgendata` 写入目标 `map`，生成的地形/家具/物品/气体场/载具随后归属目标 `submap`。静态定义本身不进存档，延迟生成参数 `mapgen_arguments` 可持久化。
- **扩展边界**：只有算法实在无法用蓝图和 Lua 后处理表达时，才在 `src/domains/worldgen/` 新增 C++ 生成器，并配上固定种子的确定性测试。
- **性能**：探索新区域时生成器可能阻塞当前帧，切忌在里面反复全量扫注册表，也不要写没有上限的随机重试循环。
- **验证命令**：

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[mapgen]" --rng-seed 20261207

# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```
