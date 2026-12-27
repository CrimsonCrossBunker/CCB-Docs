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
source_fingerprint: ef42f51b6c3db52cd12352a4bf9d71e3c0a8d5a16216b38bbcb8d1d407fc0345
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 813637a350fa3b83e10bfb8e39c30128800801b217a97033002c54925d0abc4e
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/vehicles/vehicle.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/vehicles/vehicle.h
- path: src/domains/vehicles/vehicle.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/vehicles/vehicle.cpp
- path: src/domains/savegame/savegame_json.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/savegame/savegame_json.cpp
- path: src/legacy_frontends/veh_interact.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/veh_interact.cpp
- path: tests/vehicle_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/vehicle_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.vehicles%29%3A+&body=Document+ID%3A+cpp.vehicles%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Vehicle 子系统

## 它负责什么（3 句话看懂）

Vehicle（载具）子系统把车架、轮子、引擎、油箱、电池、货仓和电器拼成一个能开、能撞、能拆装的“移动积木车”。
你在游戏里看到的载具改装、耗油、水陆阻力、供电网络、碰撞解体和自动驾驶，背后的规则计算都归它管；交互菜单则单独放在界面层，避免规则代码和弹窗混在一起。
如果你只是想用 Lua 给地图放一辆车或查油量，先看 [载具子系统导览](../subsystems/vehicles.md) 和 [Lua API 速查表](../api/lua/v1/cheatsheet.md) 就够了，不需要直接读 C++。

## 最常用的场景与源码入口

- **我想改载具物理、部件拆装或碰撞解体**：从核心类 `vehicle`（`src/domains/vehicles/vehicle.h`、`vehicle.cpp`）入手；拆装检查看 `vehicle_construct_parts.cpp`，气动与水阻看 `vehicle_aero_water.cpp`，货仓与储液罐看 `vehicle_cargo_tanks.cpp`，损坏与维修看 `vehicle_damage_repair.cpp`。
- **我想改自动驾驶或车载电器**：自动驾驶路线与控制位于 `vehicle_autodrive.cpp`、`vehicle_autodrive_nav.cpp` 和 `vehicle_autodrive_control.cpp`；车载电器与部件原型定义位于 `veh_appliance.{h,cpp}` 和 `veh_type.{h,cpp}`。
- **我想查载具改装菜单或安装材料预检**：界面代码在 L3 层的 `src/legacy_frontends/veh_interact.cpp`，其中 `installation_requirement_availability`（声明在 `src/legacy_frontends/menus/veh_interact.h`）会先拍一份可用材料类型快照，快速筛掉明显缺料的部件，避免每次打开菜单都全量扫描背包。
- **我想通过 Lua 读写载具**：静态放置与生成用 `ccb.content.VehiclePlacement` / `VehicleSpawn`，运行期查询用 `ccb.services.vehicles`（`definitions`、`definition`、`get`、`parts`、`fuels`）。

## 核心规则与避坑点

- **改动部件必须刷新缓存**：车辆的质量、重心、动力和地图占用格都会被缓存。只改 `parts` 数组却不触发失效更新，会导致车辆“空气撞墙”或动力数据失真。
- **解体不能复制物品**：车辆撞断或拆成两辆（split）时，每个货仓物品必须只有一个主人，绝不能复制部件或标签。
- **毁坏或解体要立刻让旧 Lua 句柄失效**：销毁或拆解车辆时会调用 `retire_vehicle_handle_identity`（位于 `src/scripting/lua_platform/handle/handle_identity.cpp`），防止脚本继续拿着已经不存在的车辆引用操作内存。
- **规则层不准直接弹窗**：`src/domains/vehicles/` 属于 L1 模拟层，遇到需要玩家确认的选择（例如自动驾驶提示），只能走非阻塞的 `ChoiceSpec` / `ChoiceSession`，不能直接调用 `uilist` 或 `popup`。
- **别混淆 `vehicle_part_location`**：`src/domains/vehicles/vehicle_part_location.cpp` 里的 `vpart_location` 是安装槽位（如“车底”“车顶”）的静态类型表，不是指向某辆具体车上某个零件的实例指针。

## 完整工程细节（持久化 / 性能 / 验证）

### 所有权、依赖与生命周期

- **所有权**：已加载的 `submap`（地图子块）拥有 `vehicle` 实例，`map` 的载具缓存只记录占用坐标；`vehicle` 自己拥有 `parts` 列表和货仓内物品。
- **依赖边界**：依赖 `map` 坐标与载具缓存、`item_pocket`（物品口袋）、部件原型表、燃料能量单位、`Character`、`Creature`、`clzones`、`player_activity` 与 `WorldRuntime&`。
- **生命周期**：从原型或存档加载构造 → 拆装或损坏部件并刷新派生缓存 → 在 `map` 中推进移动与碰撞 → 解体拆分成独立新实例，或毁坏时注销 Lua 句柄。

### 持久化与性能

- **持久化**：`vehicle::serialize` / `deserialize` 和部件保存位于 `src/domains/savegame/savegame_json.cpp`。派生物理参数和地图占用缓存不在存档里落盘，读取后自动重建；新增持久字段必须给旧存档准备默认值。
- **性能**：车辆每移动一格都会更新占用瓦片和物理状态，务必保留脏标记（dirty flag），不要在每次属性查询时把整辆车的所有 `parts` 扫一遍。

### 验证命令

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[vehicle]" --rng-seed 20261207
```

<details>
<summary>CCB 相对上游的架构变化</summary>

CCB 将载具规则全部收拢进 `src/domains/vehicles/`，把交互界面 `veh_interact.cpp` 隔离到 L3 `src/legacy_frontends/`，并补上了安装材料预计算快照与 Lua `GameHandle` 生命周期失效保护。

</details>
