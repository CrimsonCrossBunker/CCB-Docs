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
source_fingerprint: ac4ae3978ce5847b5f9cab72c507cc60b98a84498ab15dc373407fa0c69753f0
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 8dd3f57043bb58a7f9f48c705e29d25ff7868b1b979ab61f614d06cbc476db22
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/legacy_frontends/input/input.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/legacy_frontends/input/input.h
- path: src/legacy_frontends/input/input.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/legacy_frontends/input/input.cpp
- path: src/legacy_frontends/input/input_context.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/legacy_frontends/input/input_context.h
- path: src/legacy_frontends/input/input_context.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/legacy_frontends/input/input_context.cpp
- path: src/session/input_replay.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/session/input_replay.h
- path: src/session/command_router.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/session/command_router.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.input%29%3A+&body=Document+ID%3A+cpp.input%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Input 子系统

## 职责

输入与动作路由横跨 L3（`src/legacy_frontends/input/`）、L2（`src/session/`）与 L0（`src/protocol/`）：`input_manager` 加载/保存按键绑定并规范化平台事件（键盘、鼠标、手柄、Android 触控）；`input_context` 把事件映射为语义 action；L2 `command_router` 与 `input_replay` 将用户动作或重放序列转为强类型 `WorldCommand` / `ChoiceAnswer`，经 `CommandDispatcher` 驱动 L1 模拟。

## 入口点

- L3 输入与上下文：`src/legacy_frontends/input/input.{h,cpp}`、`src/legacy_frontends/input/input_context.{h,cpp}`、`action_dispatch.{h,cpp}`、`handle_action.cpp`
- L2 录制回放与命令路由：`src/session/input_replay.{h,cpp}`、`src/session/command_router.{h,cpp}`
- L0 协议契约：`src/protocol/command.h`、`src/protocol/commands.h`、`src/protocol/play_commands.h`

## 数据所有权

`input_manager` 拥有全局键位映射；局部 `input_context` 拥有当前界面注册的语义 action 集与临时输入模式；输入录制与回放状态由 `input_replay`（使用 `CATA_REPLAY 2` 与 `PROFILE_SEED`）拥有，模拟核心不直接持有底层按键事件。

## 依赖

L3 `input` 依赖 SDL3/Android 事件后端、键位配置 JSON、本地化 action 标签与 `live_sim_session`；反向方向上，**L1 `src/sim/`、`src/domains/` 与 `src/activities/` 严禁包含 `input.h` 或调用 `get_input_event()`**（由 `check_arch_boundaries.py` 强制禁止）。

## 生命周期

启动时加载默认与用户键位覆盖 → 前端界面创建局部 `input_context` → 规范化 `input_event` 并解析为动作或 `ChoiceAnswer` → 单人/联机分发层调用 `dispatch_interactive_command` / `CommandDispatcher::dispatch` 执行 → `input_context` 析构时复位局部模式。

## 不变量

- action ID 是稳定语义字符串，所有被处理的动作必须先在对应 `input_context` 注册。
- 交互动作在触发 `ChoiceSession` 重入时采用 FIFO 消费与严格取消（`is_cancelled` / ESC）语义，防止前序状态残留或错误扣减移动点。
- `CATA_REPLAY 2` 重放协议可在无图形界面下在 `tests/standalone/` 与 `ccb_headless` 中独立验证。

## 扩展点

新增语义动作应注册在最窄作用域的 `input_context` 并同步默认键位；把真实玩法状态变更封装为 L0 `WorldCommand`（在 `CommandDispatcher` 处理），严禁直接在 `handle_action.cpp` 或 `action_*.cpp` 中写裸模拟状态（`g->`）。

## 序列化

键位覆盖通过 `input_manager::save` 写入用户配置目录，不进入游戏世界存档；局部 `input_context`、队列事件与超时状态均为临时对象。

## 验证

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "input_replay_protocol|command_framework"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[input]" --rng-seed 20261207
```

## 性能

输入处理对延迟高度敏感；避免在每帧或每次按键遍历全部全局动作表，禁止在重绘回调中阻塞轮询输入。

## CCB 差异

CCB 将 `input` 隔离至 L3 `src/legacy_frontends/input/`，将 `input_replay` 与 `command_router` 独立到 L2 `src/session/`，通过 `dispatch_interactive_command` 与 `ChoiceSpec` 打通单人、联机与回放输入路径，并淘汰了终端 `CURSES` 输入路径。
