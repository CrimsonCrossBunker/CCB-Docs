---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.ui
title: 原生 UI 子系统
language: zh_CN
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
- api-user
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: LYHGLYTX
source_paths:
- src/legacy_frontends/menus/ui_manager.h
- src/legacy_frontends/menus/ui_manager.cpp
- src/legacy_frontends/menus/ui_helpers.cpp
- src/legacy_frontends/ui_prompt_hook.h
- src/sim/session/sim_session.h
- src/session/live_sim_session.h
- tests/ui_profile_test.cpp
source_symbols:
- class ui_adaptor
- class sim_session
- class live_sim_session
source_queries: []
source_fingerprint: 42df713e65e8f1d50c1069908a2f01c86f343964a5d6bba3fd87876bdeac96b4
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: f4df8feece32591d7955645ab816fa46d835fc86c387a4ee3480aef8f3b3ff45
prerequisites:
- architecture.overview
depends_on:
- cpp.input
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: cpp-ui
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/ui/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/ui/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/ui/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/ui/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/legacy_frontends/menus/ui_manager.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/menus/ui_manager.h
- path: src/legacy_frontends/menus/ui_manager.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/menus/ui_manager.cpp
- path: src/legacy_frontends/menus/ui_helpers.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/menus/ui_helpers.cpp
- path: src/legacy_frontends/ui_prompt_hook.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/ui_prompt_hook.h
- path: src/sim/session/sim_session.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/session/sim_session.h
- path: src/session/live_sim_session.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/live_sim_session.h
- path: tests/ui_profile_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/ui_profile_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.ui%29%3A+&body=Document+ID%3A+cpp.ui%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 原生 UI 子系统

## 它负责什么（3 句话看懂）

在 CCB 里，游戏规则和画画面是严格分开的：模拟层（L1）只管发出“我想让玩家从这三个选项里挑一个”的需求（`ChoiceSpec`），原生 UI 层（L3，`src/legacy_frontends/`）才负责用 **SDL3 (>= 3.4.0) 和 ImGui** 把窗口、菜单、画面和声音画出来。
中间由 L1 的 `sim_session` / `IViewportPresentationPort` 和 L2 的 `live_sim_session` / `ui_prompt_hook` 充当传话筒，因此同一套规则既能接桌面图形窗口，也能在无头测试和回放模式下运行。
终端 `CURSES` 与 `ImTui` 界面已经冻结并退役，不再是受支持的构建目标。

## 最常用的场景与源码入口

- **我想改屏幕区域重绘栈或基础弹窗**：`src/legacy_frontends/menus/ui_manager.{h,cpp}`（`ui_adaptor` 负责管理重绘回调和窗口叠层）、`ui_helpers.cpp`、`uilist.{h,cpp}`、`popup.{h,cpp}`。
- **我想看非阻塞选择框和无头提示挂钩**：`src/legacy_frontends/menus/choice_spec_ui.cpp`（把 `ChoiceSpec` 画成真实窗口）和 `src/legacy_frontends/ui_prompt_hook.{h,cpp}`（供无头、测试或自动化工具接管提问）。
- **我想做新的现代界面、3D 视口或 Zeus 工具**：不要再往旧前端堆业务逻辑，请直接绑定 L0 `src/protocol/ui_model.h`、L1 `src/sim/session/sim_session.h`（及 `viewport_presentation_port.h`）和 L2 `src/session/live_sim_session.h`（及 `live_dialogue_session.h`）。
- **我想在 Lua Mod 里发提示或对话**：用 Lua Platform v1 的 `ccb.services.message`、`ccb.presentation` 和 `ccb.dialogue`。

## 核心规则与避坑点

- **规则层绝不能引用 UI 头文件**：`src/core/`、`src/protocol/`、`src/sim/` 和 `src/session/` 严禁包含旧前端头文件，模拟层和持续活动也不准直接调用阻塞弹窗。
- **保留 5 处全局弹窗分发入口**：`tools/agent/check_ui_blocking.py` 会强制检查下面 5 个文件，必须保留 `ccb::core::` 的 `ui_prompt_hook` 转发，防止无头运行被意外弹窗卡死：
  - `src/legacy_frontends/output_modals.cpp`
  - `src/legacy_frontends/menus/popup.cpp`
  - `src/legacy_frontends/menus/uilist.cpp`
  - `src/legacy_frontends/menus/string_input_popup.cpp`
  - `src/legacy_frontends/menus/input_popup.cpp`
- **重绘回调里不准改窗口栈**：`ui_adaptor` 声明的矩形区域必须包住全部绘制内容；在 `on_redraw` 回调中增删 `ui_adaptor` 会破坏遍历秩序。
- **震动和冲击波走表现端口**：`src/legacy_frontends/sdl/shockwave.{h,cpp}` 和 `screen_shake.{h,cpp}` 留在 L3，通过 `IViewportPresentationPort` 接收触发信号，不要让模拟层直接碰渲染对象。

## 完整工程细节（持久化 / 性能 / 验证）

### 所有权、依赖与生命周期

- **所有权**：栈上的 `ui_adaptor` 自动托管自己的回调和窗口栈成员资格；渲染后端持有纹理与 GPU 缓冲；`sim_session` 持有 `ui_panel_state` 只读快照，L3 只负责读取并回传 `ChoiceAnswer` 或 `WorldCommand`。
- **生命周期**：`ui_adaptor` 入栈注册重绘回调 → `IViewportPresentationPort` / `WorldMutationLog` 标记脏区域 → 帧循环执行 `on_redraw` → 收到 `ChoiceSpec` 时交由 `choice_spec_ui` 或 `ui_prompt_hook` 生成 `ChoiceAnswer` → 离开作用域自动出栈。
- **依赖目录**：SDL3、ImGui 和 3D 壳代码分别放在 `src/legacy_frontends/sdl/`、`src/legacy_frontends/imgui/` 和 `src/legacy_frontends/render3d/`。

### 持久化与性能

- **持久化**：`ui_adaptor`、窗口句柄和 GPU 纹理全是运行期临时对象，只有用户明确保存的界面偏好（`src/legacy_frontends/uistate_serialization.cpp`）会写入配置。
- **性能**：不要在 `on_redraw` 回调里每帧重建庞大的视图模型；尽量复用稀疏行缓存、图集批处理和 SDL3 GPU 着色器管线。

### 验证命令

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "ui_prompt_hook|sim_prompts|sim_session"
python3 tools/agent/check_ui_blocking.py --check
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[ui]" --rng-seed 20261207
```

<details>
<summary>CCB 相对上游的架构变化</summary>

CCB 把遗留 UI 全面隔离到 L3 `src/legacy_frontends/`，冻结并退役了 `CURSES` 与 `ImTui`，统一采用 SDL3 >= 3.4.0，并建立了 `ui_prompt_hook`、`live_dialogue_session` 和全链路非阻塞 `ChoiceSpec` 通信机制。

</details>
