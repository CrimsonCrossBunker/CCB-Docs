---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.vehicles
title: Vehicle 子系统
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
- src/domains/vehicles/vehicle.h
- src/domains/vehicles/vehicle.cpp
- src/domains/savegame/savegame_json.cpp
- src/legacy_frontends/veh_interact.cpp
- tests/vehicle_test.cpp
source_symbols:
- class vehicle
source_queries: []
source_fingerprint: 9e52e4d9e4dc6221844c85481d5ca2302cd0bf4992b77eca6d4ac6ab15d7e5bb
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 8a5bb836426c6753f69d30a9b7b6de9fe5519e52f413feb930a5215f51ffe51c
prerequisites:
- cpp.map
- cpp.items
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
risk_group: cpp-vehicles
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/vehicles/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/vehicles/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/vehicles/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/vehicles/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/vehicles/vehicle.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/vehicles/vehicle.h
- path: src/domains/vehicles/vehicle.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/vehicles/vehicle.cpp
- path: src/domains/savegame/savegame_json.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/savegame/savegame_json.cpp
- path: src/legacy_frontends/veh_interact.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/legacy_frontends/veh_interact.cpp
- path: tests/vehicle_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/vehicle_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.vehicles%29%3A+&body=Document+ID%3A+cpp.vehicles%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Vehicle 子系统

## 职责

`vehicle`（`src/domains/vehicles/vehicle.h`）建模由 `vehicle_part` 构成的刚体可移动整体，涵盖安装坐标、货仓与储液罐、发动机、蓄电池、操控、故障、区域、供电网络、运动碰撞、水陆阻力与自动驾驶（`vehicle_autodrive`）；交互界面已隔离到 L3 `src/legacy_frontends/veh_interact.cpp`，而载具规则内部的确认与选择通过 `ChoiceSpec` / `ChoiceSession` 完成。

## 入口点

- 核心类与领域拆分：`src/domains/vehicles/vehicle.h`、`src/domains/vehicles/vehicle.cpp`、`src/domains/vehicles/vehicle_construct_parts.cpp`、`vehicle_aero_water.cpp`、`vehicle_cargo_tanks.cpp`、`vehicle_autodrive*.cpp`
- 原型与载具电器：`src/domains/vehicles/veh_type.{h,cpp}`、`src/domains/vehicles/veh_appliance.{h,cpp}`
- L3 交互前端：`src/legacy_frontends/veh_interact.cpp`
- 持久化：`src/domains/savegame/savegame_json.cpp`

## 数据所有权

`vehicle` 拥有部件向量 `parts` 与各货仓内物品；已加载 `submap` 拥有 `vehicle` 实例，`map` 的载具缓存仅索引占用格；`vehicle_part_location` 是受检定位器而非独立所有权。

## 依赖

依赖 `map` 坐标与载具缓存、`item_pocket`、部件与原型注册表、燃料/能量单位、`Character`、`Creature`、`clzones`、`player_activity` 与 `WorldRuntime&`，L1 领域代码中严禁直接弹出 `uilist` 或访问渲染缓存。

## 生命周期

由原型或存档加载构造 `vehicle`，经历部件拆装/损坏并刷新内部缓存（质量、重心、动力），在 `map` 中推进运动与碰撞；载具解体（split）产生独立新实例；毁坏或解体时通过 `retire_vehicle_handle_identity` 立即使旧 Lua 句柄失效。

## 不变量

- 部件安装坐标与地图占用格缓存严格一致；部件变化必须失效动力与质量缓存。
- 货仓内每个物品仅有唯一所有者；split 操作不得复制部件或标签。
- 自动驾驶路径规划与交互确认遵循非阻塞 `ChoiceSpec` / `player_activity` 边界。

## 扩展点

优先通过 **Lua Platform v1**（`ccb.content.VehiclePlacement`、`VehicleSpawn`、`ccb.services.vehicles`）或静态零件定义扩展；原生物理与部件行为放入 `src/domains/vehicles/` 聚焦模块。

## 序列化

`vehicle::serialize` / `deserialize` 与部件持久化位于 `src/domains/savegame/savegame_json.cpp`；派生物理与地图占用缓存读取后重建，新增持久部件字段需提供旧存档默认值。

## 验证

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[vehicle]" --rng-seed 20261207
```

## 性能

车辆移动每格都会重算占用瓦片与物理参数；维护精细的脏标记（dirty flag），避免每次查询都全扫所有 `parts`。

## CCB 差异

CCB 将全部载具逻辑拆入 `src/domains/vehicles/` 并把 `veh_interact.cpp` 隔离至 L3 `src/legacy_frontends/`，同时补充了安装材料预计算快照与 Lua `GameHandle` 生命周期失效边界。
