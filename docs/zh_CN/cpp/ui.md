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
source_fingerprint: 2a4b6b6c1685a1610c7e38c11a711feb7ab44bee381d3cb625e167ea923eb924
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4ae8ec67aa3f2acf4d39908ebe7869e6674bb1dce0aa9d72d6bd0bf96f880a06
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/legacy_frontends/menus/ui_manager.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/legacy_frontends/menus/ui_manager.h
- path: src/legacy_frontends/menus/ui_manager.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/legacy_frontends/menus/ui_manager.cpp
- path: src/legacy_frontends/menus/ui_helpers.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/legacy_frontends/menus/ui_helpers.cpp
- path: src/legacy_frontends/ui_prompt_hook.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/legacy_frontends/ui_prompt_hook.h
- path: src/sim/session/sim_session.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/session/sim_session.h
- path: src/session/live_sim_session.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/session/live_sim_session.h
- path: tests/ui_profile_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/ui_profile_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.ui%29%3A+&body=Document+ID%3A+cpp.ui%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 原生 UI 子系统

## 职责

原生 UI 层在四层架构中被严格隔离在 **L3（`src/legacy_frontends/`）**，协调屏幕区域栈（`ui_adaptor`）、SDL3 + ImGui 图形渲染、音频输出、菜单列表与对话框；所有模拟层交互请求均通过 L0 `ChoiceSpec`、L1 `sim_session` / `IViewportPresentationPort` 与 L2 `live_sim_session` / `ui_prompt_hook` 解耦传递，模拟与领域代码不得直接包含 UI 头文件。终端 `CURSES` 与 `ImTui` 前端已冻结/退役。

## 入口点

- L3 窗口管理与基础菜单：`src/legacy_frontends/menus/ui_manager.{h,cpp}`、`src/legacy_frontends/menus/ui_helpers.cpp`、`uilist.{h,cpp}`、`popup.{h,cpp}`
- 无头与非阻塞提示挂钩：`src/legacy_frontends/ui_prompt_hook.{h,cpp}`、`src/legacy_frontends/menus/choice_spec_ui.cpp`
- SDL3 与 3D 渲染壳：`src/legacy_frontends/sdl/`、`src/legacy_frontends/imgui/`、`src/legacy_frontends/render3d/`
- L0/L1/L2 解耦边界：`src/protocol/ui_model.h`、`src/sim/session/sim_session.h`、`src/sim/session/viewport_presentation_port.h`、`src/session/live_sim_session.h`、`src/session/live_dialogue_session.h`

## 数据所有权

栈上构造的 `ui_adaptor` 通过 RAII 持有回调与屏幕栈成员资格；渲染后端拥有纹理与 GPU 缓冲；持久显示偏好看 `uistate`；L1 会话模型与 `ui_panel_state` 快照由 `sim_session` 拥有，L3 仅只读渲染或提交 `ChoiceAnswer` / `WorldCommand`。

## 依赖

L3 UI 依赖 SDL3、ImGui、`input_context`、本地化与 L0/L1/L2 会话接口；反向方向上，**`src/core/`、`src/protocol/`、`src/sim/`、`src/session/` 严禁包含任何 `LEGACY_FRONTEND_HEADERS`**，且 `src/domains/` / `src/activities/` 严禁调用阻塞弹窗。

## 生命周期

`ui_adaptor` 入栈建立几何与重绘回调 → `IViewportPresentationPort` / `WorldMutationLog` 通知视图失效 → 渲染线程/帧循环按声明区域重绘 → 当核心产生 `ChoiceSpec` 时，由 `choice_spec_ui` 或 `ui_prompt_hook`（无头/测试/MCP 模式）生成 `ChoiceAnswer` → 析构出栈。

## 不变量

- 声明的几何区域覆盖全部绘制内容；重绘回调内部严禁修改 `ui_adaptor` 栈。
- 全局 5 处弹窗入口（`output_modals.cpp`、`popup.cpp`、`uilist.cpp`、`string_input_popup.cpp`、`input_popup.cpp`）必须保留 `ccb::core::` `ui_prompt_hook` 分发（由 `check_ui_blocking.py` 强制审计）。
- `shockwave` 与 `screen_shake` 位于 L3 `src/legacy_frontends/sdl/`，通过 `IViewportPresentationPort` 接收声音震动触发。

## 扩展点

- 新现代化 HUD、3D 视口或 Zeus ImGui 工具**必须绑定 L1 `sim_session`、L2 `live_sim_session` 与 L0 `src/protocol/`**，不得继续向 `src/legacy_frontends/` 堆砌业务逻辑。
- Lua Mod 文本、通知与简单交互使用 Platform v1 的 `ccb.services.message` / `ccb.presentation` / `ccb.dialogue`。

## 序列化

`ui_adaptor`、窗口句柄与 GPU 纹理均为临时对象；仅用户显式偏好（`uistate_serialization.cpp`）进入持久化。

## 验证

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "ui_prompt_hook|sim_prompts|sim_session"
python3 tools/agent/check_ui_blocking.py --check
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[ui]" --rng-seed 20261207
```

## 性能

避免在重绘回调中全量重建昂贵视图模型；利用稀疏行缓存、图集批处理与 SDL3 GPU 着色器管线减少每帧重绘范围。

## CCB 差异

CCB 已将遗留 UI 全面隔离至 L3 `src/legacy_frontends/`，冻结/退役 `CURSES` 与 `ImTui`，建立了 `ui_prompt_hook`、`live_dialogue_session` 与 `ChoiceSpec` 全链路非阻塞体系，并采用 SDL3 >= 3.4.0。
