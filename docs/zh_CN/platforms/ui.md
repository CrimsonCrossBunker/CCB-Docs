---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: platforms.ui
title: UI 平台矩阵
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
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- src/legacy_frontends/menus/ui_manager.h
- src/legacy_frontends/input/input_context.cpp
- src/legacy_frontends/sdl/sdltiles.h
- android/app/src/main/java/com/crimsoncrossbunker/cataclysmcb/AndroidUiMode.java
- src/legacy_frontends/sdltiles.cpp
- data/lua/LUA_FIRST_PLATFORM.md
source_symbols:
- class ui_adaptor
- android_ui_mode::is_new_ui_build()
source_queries: []
source_fingerprint: 5715d814da90f8e8e0d5af2a27a42679cad3ce0ab0d260f9bea7e22a457c01ed
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ddbc2524aeaeb1be461b63456e158a5f83a49d997beab2557fde3ed3dcdfce12
prerequisites:
- cpp.ui
- cpp.input
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
- android-unit
- lua-contract
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: platforms-ui
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/ui/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/ui/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/ui/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/ui/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/legacy_frontends/menus/ui_manager.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/menus/ui_manager.h
- path: src/legacy_frontends/input/input_context.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/input/input_context.cpp
- path: src/legacy_frontends/sdl/sdltiles.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/sdl/sdltiles.h
- path: android/app/src/main/java/com/crimsoncrossbunker/cataclysmcb/AndroidUiMode.java
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/android/app/src/main/java/com/crimsoncrossbunker/cataclysmcb/AndroidUiMode.java
- path: src/legacy_frontends/sdltiles.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/sdltiles.cpp
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28platforms.ui%29%3A+&body=Document+ID%3A+platforms.ui%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 多端界面说明：桌面、Android 和 Lua 怎么共用一套逻辑

CCB 的做法是：**让游戏规则只说出“想问玩家什么、要展示哪些动作”，再由不同平台的界面各自把它画出来。** 每次改界面时，必须说明自己实际测试过哪几条路径。

## 1. 目前有哪些界面路径

| 路径 | 负责什么 | 改完要验证什么 |
| --- | --- | --- |
| SDL3 图形界面 | 桌面主渲染、着色器与设备丢失后的恢复 | 显卡后端（`SDL_GPU_DRIVER`）、着色器文件、窗口恢复 |
| 桌面原生界面 | `ui_adaptor`、`input_context`（承载在 SDL3 上） | 窗口缩放重排、重绘与按键动作 |
| Lua 界面 / ImGui | Lua Platform v1 窗口与原生 ImGui 集成 | 接口检查、交互动作、禁用时的回退行为 |
| Android | Java 触控 HUD、文本输入与 SDL3 原生核心 | 机型/API 版本、界面模式、横竖屏切换、触控坐标 |
| 终端界面（已冻结/退役） | 旧 `CURSES` / `ImTui` 接口，仅作历史参考 | 不再作为活跃构建目标 |

## 2. 所有界面都要守住的 5 条规矩

1. **动作编号稳定**：不要为了改界面文案随便改语义动作 ID。
2. **坐标换算写在边界上**：格子坐标和像素坐标只在明确的函数里互转，不要到处乱乘。
3. **先算布局再重画**：窗口尺寸变化时，先重新计算布局，再执行绘制。
4. **渲染器重建要作废旧 GPU 资源**：切换分辨率、切后台或设备丢失后，别继续拿旧纹理画图。
5. **不假定文字等宽**：翻译文本和回退字体长度差异很大，窄窗口里也要能正常操作、看得见按钮。

## 3. 按改动范围跑对应的验证

桌面原生与界面测试：

```sh
# validation: cpp-tests
ctest --test-dir out/build/dev-tests --output-on-failure -R "ui_profile"
```

Android HUD 逻辑单元测试（改动触控界面或布局模型时跑）：

```sh
# validation: android-unit
cd android && ./gradlew test
```

Lua 界面与平台接口声明检查（改动 Lua UI 桥接时跑）：

```sh
# validation: lua-contract
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

## 4. 易用性与排障要留哪些证据

- **基础易用性**：保证键盘焦点看得见、动作名称通俗易懂、不能只靠颜色区分状态、对比度清楚、纯键盘也能完整操作。
- **验证要测到位**：至少覆盖键盘导航、取消/确认、窗口缩放、窄视口和中文翻译；改渲染或坐标时，分别记下软件/OpenGL/GPU 后端、缩放比例和分辨率（仅链接到 SDK 不代表真机触控或音频已验收）。
- **报错带什么**：界面路径、模式、分辨率/缩放、语言、输入设备、截图或录屏，以及出问题前后的第一段 `debug.log`。截图和录屏默认只当排查附件，不要未经审查提交个人按键配置或设备布局。
