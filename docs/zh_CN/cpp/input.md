---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.input
title: Input 子系统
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
- src/legacy_frontends/input/input.h
- src/legacy_frontends/input/input.cpp
- src/legacy_frontends/input/input_context.h
- src/legacy_frontends/input/input_context.cpp
- src/session/input_replay.h
- src/session/command_router.h
source_symbols:
- class input_manager
- class input_context
source_queries: []
source_fingerprint: dd6ac07d635c20910ce698004d15d166657ef2da0199fb38d3cec10dbb4579bc
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 3b0b9545a2f14337a14023b821ac29cf2a0828a9b1a56db167ba63a74ac527ff
prerequisites:
- architecture.overview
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
risk_group: cpp-input
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/input/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/input/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/input/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/input/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/legacy_frontends/input/input.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/input/input.h
- path: src/legacy_frontends/input/input.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/input/input.cpp
- path: src/legacy_frontends/input/input_context.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/input/input_context.h
- path: src/legacy_frontends/input/input_context.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/input/input_context.cpp
- path: src/session/input_replay.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/input_replay.h
- path: src/session/command_router.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/command_router.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.input%29%3A+&body=Document+ID%3A+cpp.input%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Input 子系统

## 它负责什么（3 句话看懂）

Input（输入与动作路由）子系统负责把玩家的一次操作翻译成游戏能听懂的命令，链路是：**按下按键或触控 → `input_context` 翻译成语义动作 → 转成可回放的 `WorldCommand` 或 `ChoiceAnswer` → 交给 `CommandDispatcher` 执行**。
这样做的好处是，模拟层根本不需要知道玩家用的是键盘、手柄、Android 触屏还是无头回放脚本，同一份回放文件就能在不同环境里复现完全一样的结果。
普通 Mod 作者不需要修改这里；只有你要新增快捷键、调整操作界面或排查回放不一致时才需要看本页。

## 最常用的场景与源码入口

- **我想改按键绑定或当前界面的可用操作**：L3 层的 `src/legacy_frontends/input/input.{h,cpp}`（`input_manager` 负责读写全局键位配置并统一平台事件）与 `input_context.{h,cpp}`（把原始事件映射成语义动作编号）。
- **我想改按键触发后的命令分发**：`src/legacy_frontends/input/action_dispatch.{h,cpp}`、`handle_action.cpp`、`action_world.cpp`、`action_menus.cpp`（通过 `dispatch_interactive_command` 把交互送入模拟会话）。
- **我想查输入录制回放或无头命令协议**：L2 层的 `src/session/input_replay.{h,cpp}`（`CATA_REPLAY 2` 格式，带 `PROFILE_SEED`）和 `src/session/command_router.{h,cpp}`；L0 层的命令定义在 `src/protocol/command.h`、`commands.h` 与 `play_commands.h`。

## 核心规则与避坑点

- **L1 模拟层禁止直接读键盘**：`src/sim/`、`src/domains/` 和 `src/activities/` 严禁包含 `input.h` 或调用 `get_input_event()`，架构检查脚本 `tools/agent/check_arch_boundaries.py` 会直接拦截。
- **新功能要封装成命令，别在按键回调里直接改状态**：新增玩法动作时，把动作登记在最窄作用域的 `input_context` 上，再把状态改动封装为 L0 的 `WorldCommand` 交给 `CommandDispatcher` 处理，不要在 `handle_action.cpp` 里直接修改世界状态。
- **动作编号保持稳定**：动作编号（action ID）是稳定的语义字符串，所有会被处理的动作都必须先在对应 `input_context` 中注册。
- **严守按序消费与取消语义**：回放与交互动作重入 `ChoiceSession` 时按先进先出顺序取答案，并严格处理取消（`is_cancelled` / `ESC`），避免上一次选择的状态残留或误扣移动点数。

## 完整工程细节（持久化 / 性能 / 验证）

### 所有权、依赖与生命周期

- **所有权**：`input_manager` 持有全局键位表；局部 `input_context` 持有当前界面接受的动作集合与临时输入模式；录制和回放状态归 L2 `input_replay` 管理。
- **生命周期**：启动读取默认键位与玩家覆盖配置 → 界面打开局部 `input_context` → 平台事件规范化为 `input_event` 并解析成语义动作或 `ChoiceAnswer` → 经 `dispatch_interactive_command` / `CommandDispatcher::dispatch` 执行 → 退出界面自动复位局部模式。
- **依赖边界**：L3 输入层依赖 SDL3/Android 事件后端、键位 JSON、本地化标签和 `live_sim_session`。

### 持久化与性能

- **持久化**：玩家的自定义键位通过 `input_manager::save` 保存在用户配置目录，不进入游戏世界存档；局部 `input_context`、待处理事件队列和超时状态都是临时对象。
- **性能**：输入延迟直接影响手感，不要在每次按键或每帧遍历整张全局动作表，也禁止在重绘回调里阻塞轮询输入。

### 验证命令

`CATA_REPLAY 2` 协议可在无图形界面下直接于独立测试中验证。

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "input_replay_protocol|command_framework"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[input]" --rng-seed 20261207
```

<details>
<summary>CCB 相对上游的架构变化</summary>

CCB 将按键与上下文代码隔离到 L3 `src/legacy_frontends/input/`，把 `input_replay` 与 `command_router` 抽到 L2 `src/session/`，并用 `dispatch_interactive_command` 和 `ChoiceSpec` 打通了单人、联机与回放三条输入路径。

</details>
