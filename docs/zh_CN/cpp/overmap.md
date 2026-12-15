---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.overmap
title: Overmap 子系统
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
- src/domains/worldgen/overmap.h
- src/domains/worldgen/overmap.cpp
- src/domains/systems/overmapbuffer.cpp
- tests/overmap_test.cpp
source_symbols:
- class overmap
source_queries: []
source_fingerprint: c6fa80968587514a3c97eb6d7d8d4ca80a9dfe31d918623c843030fb3d3ca87a
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 7685214c499901c1cd4474d08ee32d15b567817f121468f004aff259f2d18d7b
prerequisites:
- architecture.overview
depends_on:
- cpp.map
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: cpp-overmap
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/overmap/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/overmap/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/overmap/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/overmap/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/worldgen/overmap.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/worldgen/overmap.h
- path: src/domains/worldgen/overmap.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/worldgen/overmap.cpp
- path: src/domains/systems/overmapbuffer.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/overmapbuffer.cpp
- path: tests/overmap_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/overmap_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.overmap%29%3A+&body=Document+ID%3A+cpp.overmap%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Overmap 子系统

## 职责

`overmap`（`src/domains/worldgen/overmap.h`）保存大尺度世界区域（`180 × 180` 个 OMT）：大地图地形（`oter`）、城市、道路与连通网络、special 放置、延迟怪物群落（`mongroup`）、NPC/营地引用、玩家笔记与区域生成状态；多区域管理通过关联到 `WorldRuntime` 的 `overmapbuffer`（`src/domains/systems/overmapbuffer.cpp`）协调，不再使用进程全局单例。

## 入口点

- 核心声明与实现：`src/domains/worldgen/overmap.h`、`src/domains/worldgen/overmap.cpp`、`src/domains/worldgen/overmap_*.cpp`
- 跨区缓冲与管理：`src/domains/systems/overmapbuffer.h`、`src/domains/systems/overmapbuffer.cpp`
- 持久化：`src/domains/savegame/savegame.cpp`

## 数据所有权

`overmap` 拥有大尺度地形图层、特殊地点与未加载群落记录；`overmapbuffer`（通过 `WorldRuntimeServices::overmaps` 绑定到具体世界）缓存并调度已加载的 `overmap` 区域。活跃局部泡泡中的怪物由 `creature_tracker` 索引，不得与 `overmap` 延迟种群重复持有。

## 依赖

依赖绝对 `overmap` 坐标（`tripoint_abs_omt`）、`oter` / `overmap_special` 注册表、区域设置（`regional_settings`）、`mapgen`、城市生成、天气、营地与世界存档层，不依赖 L3 UI。

## 生命周期

按需生成或从存档读取指定区域，与相邻 `overmap` 拼接道路/河流，在运行期响应探索、笔记与种群查询，最终随世界保存并按缓存策略逐出。

## 不变量

- 绝对 `omt` 坐标精确映射到所属 `overmap` 分块与局部网格索引，跨界拼接保持连续。
- 唯一 special（unique special）遵守全局去重与放置状态。
- 怪物或 NPC 在大地图延迟记录与局部泡泡之间转换不得产生实体复制或丢失。

## 扩展点

优先通过 **Lua Platform v1**（`ccb.content.define_fixed_overmap_special`、`define_mutable_overmap_special`、`ccb.services.overmap`）或静态原型扩展大地图特性；原生放置算法放入 `src/domains/worldgen/` 并编写确定性放置测试。

## 序列化

区域地形层、种群、营地/NPC 引用与笔记随世界在 `src/domains/savegame/savegame.cpp` 保存；生成摘要与邻接缓存读取后重建。

## 验证

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "world_runtime"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[overmap]" --rng-seed 20261207
```

## 性能

跨大片未知区域的射线或 special 搜索可能触发新 `overmap` 生成与磁盘 IO；应限制搜索半径与每回合生成预算。

## CCB 差异

CCB 将 `overmap` 归入 `src/domains/worldgen/`，将 `overmapbuffer` 迁入 `src/domains/systems/` 并绑定至 `WorldRuntime`，消灭了全局 `overmap_buffer` 单例耦合（`G1 = 0`）。

## Atlas 高速公路服务区匝道与地基引用规则

- **Atlas 高速服务区与加速/减速匝道**：受控通行 Atlas 高速公路在服务侧布置成对出入口匝道，沿加减速渐变段接入服务区内部通道口；服务区池（`Gas Station`、`Rural Gas Station`、`Rest_Area`、`s_lot`）在铺路前预留地块并跨越规划桶查询接入几何，农村互通在确认最远 64 格纯陆路连通后方生成匝道。
- **建筑地基引用收敛**：地基参考链仅在当前 OMT 属于 `structure` 时继续沿邻接 `structure` 追踪；农田可共享特殊建筑实例参数槽，但不再向农舍跨田传递地基参照。
