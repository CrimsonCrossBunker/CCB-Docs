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
source_fingerprint: abb27eeae3407ded61ffc27a43e0b0d7e89a34d94fad492821aedc2900dd61ce
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 061d6fa4a799cd7df4d7f7d893f94b89ce2945b363a1e326d61d47c00a5b2df6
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/activities/player_activity.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/activities/player_activity.h
- path: src/activities/activity_actor.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/activities/activity_actor.h
- path: src/activities/activity_actor.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/activities/activity_actor.cpp
- path: src/activities/activity_host_context.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/activities/activity_host_context.h
- path: src/sim/world/choice_session.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/choice_session.h
- path: tests/activity_tracker_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/activity_tracker_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.activities%29%3A+&body=Document+ID%3A+cpp.activities%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Activity 子系统

## 它负责什么（3 句话看懂）

读书、制作、砍树、搬货、修车这类事没法在一瞬间做完，Activity（持续活动）子系统就是管理它们的“进度条与暂停键”。
它把一个长动作拆成四步：**开始干活 → 每回合扣进度 → 遇到危险或需要选择时先暂停问玩家 → 玩家决定继续或取消**。
关键在于“问玩家”时不能把整个模拟线程卡死在弹窗里——所有询问都通过非阻塞的 `ChoiceSpec` / `ChoiceSession` 队列排队，单人弹窗、联机同步和无头回放共用同一套机制。

## 最常用的场景与源码入口

- **我想看活动的骨架与队列**：`src/activities/player_activity.{h,cpp}`（保存剩余移动点数、目标与多态 `activity_actor`）、`activity_actor.{h,cpp}`（定义 `start`、`do_turn`、`finish`、`canceled` 虚函数）、`activity_tracker.{h,cpp}`（挂在角色身上管当前和排队活动）与 `activity_host_context.h`。
- **我想改某个具体长动作**：各类活动拆在 `src/activities/` 的短文件里，比如 `p1_craft.cpp`（制作）、`p1_reload.cpp`（装弹）、`repair_activity*.cpp`、`chopping_activity.*`、`travel_activity.*`，数据结构定义按主题拆在 `actor_defs_*.h` 中。
- **我想查“暂停问玩家”怎么对接**：非阻塞选择队列在 `src/sim/world/choice_session.h`（通过 `WorldRuntime::activity_choices()` 访问，消费方法为 `ChoiceSession::consume_active`）。

## 核心规则与避坑点

- **严禁在 `src/activities/` 里弹阻塞窗口**：这里属于 L1 模拟层，直接调用 `uilist` 或 `popup` 会破坏联机同步与无头回放；必须改成发出 `ChoiceSpec` 并等待下一轮传入 `ChoiceAnswer`。
- **每一步都要重新验目标**：玩家在活动暂停期间可能已经把物品扔了或挪走了。每次 `do_turn` 使用目标前先校验 `item_location` 和坐标是否仍有效。
- **防住零移动点死循环**：活动在 0 移动点下不能无限重入（例如区域搬运的 `actor_defs_zone_multi.h` 里维护了 `zero_move_dispatches` 计数上限），避免卡死回合循环。
- **类型 ID 与 `clone()` 必须对齐**：`activity_actor::get_type()` 必须和外层 `player_activity` ID 一致；`clone()` 要完整复制子类状态；取消或暂停时保证资源账本一致（例如 `p1_craft` 回滚 `old_step`、`p1_reload` 保留续跑状态）。
- **挂起请求不是存档字段**：`ChoiceSession` 里尚未回答的问题只存在于运行期，不能拿它替代 `activity_actor` 自己需要落盘的真实字段。

## 完整工程细节（持久化 / 性能 / 验证）

### 所有权、依赖与新增方式

- **所有权**：同构 `Character` 通过 `activity_tracker` 持有当前与排队的 `player_activity`；`player_activity` 持有可克隆的 `activity_actor` 及目标引用（`item_location` / 坐标），但不拥有目标物品或地图瓦片本身。
- **依赖边界**：依赖 `Character`、`activity_host_context`、`WorldRuntime&`、`ChoiceSession`、`item_location`、坐标、`activity_type` 与分心打断设置（`WorldRuntime::DistractionSettings`）。
- **新增持续动作**：继承 `activity_actor` 放入 `src/activities/` 下的独立短文件（不超过 800 行），只经由 `activity_host_context` 和 `ChoiceSession` 交互，并在反序列化分发中注册。

### 持久化与性能

- **持久化**：`player_activity` 与注册的 `activity_actor` 在 `src/activities/activity_actor_deserialize.cpp` 与 `src/domains/savegame/` 完成保存和读取。
- **性能**：活动每回合都会检查分心事件，使用 `WorldRuntime` 持有的中断轮询时间戳，不要在每个微步里全量扫描周围怪物和物理场。

### 验证命令

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_prompts|world_runtime"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[activity]" --rng-seed 20261207
```

<details>
<summary>CCB 相对上游的架构变化</summary>

CCB 将所有持续活动独立迁入 L1 `src/activities/`，去除了全局 `activity_interrupt_poll_time_` 静态变量，加入了暂停/恢复和制作回滚保护，并让活动内部所有交互统一改走非阻塞 `ChoiceSpec` 通道（架构检查项 `U1=U2=U3=U5=0`）。

</details>
