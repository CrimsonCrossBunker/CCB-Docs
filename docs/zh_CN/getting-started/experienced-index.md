---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: getting-started.experienced-index
title: 老贡献者快速索引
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
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- AGENTS.md
- ai/project-map.yml
- ai/test-matrix.yml
- CMakePresets.json
- src/CMakeLists.txt
- src/session/headless_main.cpp
source_symbols:
- --verify-only
- ccb_sim
source_queries:
- check_arch_boundaries.py
- check_ui_blocking.py
source_fingerprint: f26b1a212c3c64ed23512dac2bdf89b98613154f34dfd177af7bc7dcb6534688
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: bc91f6527f097e42b530554a0d3521bd63ac63f95926c3a139bcb14246fb5981
prerequisites:
- home
depends_on:
- architecture.project-map
- validation.quickstart
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: project-context
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/experienced-index/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/experienced-index/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/getting-started/experienced-index/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/experienced-index/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/project-map.yml
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/test-matrix.yml
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/CMakeLists.txt
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/headless_main.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28getting-started.experienced-index%29%3A+&body=Document+ID%3A+getting-started.experienced-index%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 如果你写过 CDDA / CBN：CCB 这 6 个地方不一样

已经熟悉 *Cataclysm* 系列代码？不用从头读入门教程，直接记住下面 6 条核心变化，就能马上上手写 CCB 代码。

## 1. 没有 EOC 和 Lua v5 了，统一改用 Lua Platform v1

以前写在 JSON 里的 `effect_on_condition` 和旧式 `game.*` 全局脚本已经全部删除。新玩法内容和动态行为统一使用 **`require("ccb")`**（`*.data.lua` 放静态数据，`main.lua` 放逻辑）。

## 2. 没有全局 `g->` 和 `avatar` 单例，新文件进 `src/domains/`

- `src/` 根目录已经冻结，不再新增玩法、UI 或 Lua 源文件；新代码按领域放进 `src/domains/<domain>/`、`src/sim/` 或 `src/activities/`。
- 模拟函数显式接收 `WorldRuntime&` 和 `const ContentDatabase&`，不再读全局 `g->` 或 `get_map()`。
- `class avatar` 已经移除；玩家视角和控制权状态放在 `PlayerSessionState`。
- 模拟层不能直接弹阻塞确认窗口（`uilist`/`popup`）；联机和回放会走到的路径统一返回可回放的 `ChoiceSpec`。

## 3. 编译主入口是 `CMake + Ninja + CMakePresets.json`

统一用预设编译 `cataclysm-tiles`（SDL3 + ImGui 图形版）、`ccb_headless`（无界面纯模拟版）和 `tests/standalone/`。传统 `Makefile` 只给现有的 CI 矩阵保底；MSVC 工程 `.vcxproj` 用 `tools/agent/sync_msvc_vcxproj.py` 同步。旧版 SDL2 已移除，纯终端 `CURSES`/`ImTui` 已停止维护。

## 4. 测试按“三层金字塔”从小到大跑

`tests/standalone/`（不到 3 秒的纯逻辑单测）→ `ccb_headless`（固定种子回放与 `.lua` 测试）→ `cata_test` / `cata_test-tiles`（只放关键跨系统集成与存档往返）。

## 5. 翻译走 Crowdin + `CCB-Translations`（21 个拆分文件）

旧 Transifex 已彻底停用。现在所有译文在 [Crowdin](https://crowdin.com/project/cataclysm-cleanwater-bomb) 维护，同步仓 `CCB-Translations` 把总模板拆成 21 个小 `.pot` 文件（25 种语言），主仓构建不需要任何密钥。

## 6. JSON 只用来放底层配置和测试夹具

界面布局、字体、配色、按键、地区配置和测试夹具（`TEST_DATA`）仍用 JSON；新的游戏玩法数据和触发逻辑一律写 Lua Platform v1。

---

## 按工作内容直接找文件

| 你要动哪块 | 权威路径 | 第一条验证命令 |
| --- | --- | --- |
| Lua API 与 C++ 绑定 | `data/lua/types/ccb_platform_v1.d.lua`、`src/scripting/lua_platform/` | `python3 -m unittest discover -s tools/lua_api -p 'test_*.py'` |
| 领域规则与编解码 | `src/domains/<domain>/`、`src/sim/`、`src/protocol/` | `ctest --test-dir out/standalone`、`check_arch_boundaries.py --check` |
| 非阻塞选择协议 | `src/protocol/`、`src/session/live_dialogue_session.*` | `check_ui_blocking.py --check` |
| 静态 `.data.lua` 与内置 Mod | `data/mods/dda/`、`data/mods/Lua_First_Example/` | `cataclysm-tiles --check-mods <mod>`、`ccb_headless --verify-only` |
| 多语言提取与拆分 | `lang/{update_pot.sh,validate_pot.py,split_pot.py}` | `python3 lang/validate_pot.py`、`extract_translations.py` |
| Android 构建 | `android/` | `./gradlew test`（注明 ABI 和变体） |
| CI 预设与着色器 | `CMakePresets.json`、`build-scripts/`、`.github/workflows/` | `cmake --list-presets`、`test_shader_cmake_graph.py` |

## 移植上游（CDDA / CBN）时别直接贴大文件

不要整块合并几千行的上游源文件。先按职责拆成 **`< 800` 行** 的短模块放进 `src/domains/`，去掉 `g->` / `avatar` / `uilist` / EOC，保留原作者署名和来源 commit 范围，再跑 `check_arch_boundaries.py` 和 `check_ui_blocking.py`。

> 提交前记得指定真实的 `Responsible human`，如实列出跑过的命令、平台和未运行项，填好文档影响字段，并确认没碰 `obj-lua/`。
