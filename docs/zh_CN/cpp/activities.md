---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.activities
title: Activity 子系统
language: zh_CN
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: LYHGLYTX
source_paths:
- src/activities/player_activity.h
- src/activities/activity_actor.h
- src/activities/activity_actor.cpp
- src/activities/activity_host_context.h
- src/sim/world/choice_session.h
- tests/activity_tracker_test.cpp
source_symbols:
- class activity_actor
- class ChoiceSession
source_queries: []
source_fingerprint: 229219f0ad1880522a601385b42cfb5676edf4e05d47fa59b07a1908557d7b7d
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 429a313eb019409f9461a26528c9f51fea3d0d9b044faf346084c75127896d26
prerequisites:
- cpp.character
depends_on: []
redirect_from: []
supersedes:
- cpp-activities
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: cpp-activities
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/activities/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/activities/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/activities/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/activities/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/activities/player_activity.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/activities/player_activity.h
- path: src/activities/activity_actor.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/activities/activity_actor.h
- path: src/activities/activity_actor.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/activities/activity_actor.cpp
- path: src/activities/activity_host_context.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/activities/activity_host_context.h
- path: src/sim/world/choice_session.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/choice_session.h
- path: tests/activity_tracker_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/activity_tracker_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.activities%29%3A+&body=Document+ID%3A+cpp.activities%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Activity 子系统

## 职责

activity（`src/activities/`）建模跨越多个移动点或回合的持续动作。`player_activity` 保存调度进度、目标、数值、恢复信息与多态 `activity_actor`；各分片 actor 实现拥有 `start`、每回合步进（`do_turn`）、中断暂停/恢复（`pause`/`resume`）、`finish`、`cancel` 与序列化逻辑。**所有活动内部交互已迁移为非阻塞 `ChoiceSpec` / `ChoiceSession`**。

## 入口点

- 核心抽象与跟踪器：`src/activities/player_activity.{h,cpp}`、`src/activities/activity_actor.{h,cpp}`、`src/activities/activity_tracker.{h,cpp}`、`src/activities/activity_host_context.h`
- Actor 定义与拆分实现：`src/activities/actor_defs_*.h`、`src/activities/p1_*.cpp`、`src/activities/p2_*.cpp`、`src/activities/repair_*.cpp`、`chopping_activity.*`、`travel_activity.*`
- 非阻塞决策队列：`src/sim/world/choice_session.h`（`WorldRuntime::activity_choices()`）

## 数据所有权

同构 `Character` 通过 `activity_tracker` 拥有当前与排队的 `player_activity`。`player_activity` 拥有可克隆的 `activity_actor` 与稳定的 `item_location` / 目标坐标，但并不拥有目标物品或地图瓦片本身。

## 依赖

依赖 `Character`、`activity_host_context`、`WorldRuntime&`、`ChoiceSession`、`item_location`、坐标、`activity_type`、分心打断规则（`WorldRuntime::DistractionSettings`）与存档序列化；**严禁在 `src/activities/` 中直接调用阻塞 `uilist` 或 `popup`**。

## 生命周期

构造并分配至 `Character`；`start` 初始化一次；`TurnScheduler` 推进 `do_turn`；遇到分心事件或缺失交互决策时安全暂停或通过 `ChoiceSession::consume_active` 弹出 `ChoiceSpec` 等待回复；最终执行 `finish` 或 `cancel` 清理并移交 `activity_tracker` 下一项。

## 不变量

- `activity_actor::get_type()` 与所在 `player_activity` ID 严格一致；`clone()` 完整复制子状态。
- 每步使用目标前验证 `item_location` 与目标坐标有效性，且不允许零移动点死循环。
- 活动中断、暂停恢复与取消必须保持资源/材料账本一致（如 `p1_craft` 回滚保护、`p1_reload` 续跑）。

## 扩展点

新长耗时动作应继承 `activity_actor` 放入 `src/activities/` 独立小文件（`<= 800` 行），通过 `activity_host_context` 与 `ChoiceSession` 交互，并注册反序列化器。

## 序列化

`player_activity` 与注册的 `activity_actor` 在 `src/activities/activity_actor_split_deserialize.cpp` 与 `src/domains/savegame/` 序列化；`ChoiceSession` 中的挂起请求不代替真实持久化字段。

## 验证

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_prompts|world_runtime"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[activity]" --rng-seed 20261207
```

## 性能

每回合都会推进活跃活动并检查分心条件；使用 `WorldRuntime` 持有的中断轮询时间戳，避免每微步重复全扫描周围怪物与物理场。

## CCB 差异

CCB 将全部活动迁入独立的 L1 `src/activities/` 目录，移除了全局 `activity_interrupt_poll_time_` 静态变量，启用了零移动点安全完成/暂停恢复，并实现 `ChoiceSpec` 全覆盖（`U1=U2=U3=U5=0`）。
