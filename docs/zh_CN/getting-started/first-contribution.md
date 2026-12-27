---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: getting-started.first-contribution
title: 第一次贡献（三轨新人导航）
language: zh_CN
status: active
doc_type: tutorial
audiences:
- new-contributor
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- AGENTS.md
- CONTRIBUTING.md
- CMakePresets.json
- src/CMakeLists.txt
- tools/create_lua_mod.py
- tools/lua_api/mod_sdk.py
- ai/test-matrix.yml
source_symbols:
- Responsible human
- cataclysm-tiles
- ccb_headless
source_queries:
- dev-fast
- dev-headless
- ccb_platform_v1.d.lua
source_fingerprint: 4e1259b7690ee6846a12809e85f6cfe4481f708ef217affded1a941f2458e2ed
authority: governance
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 695082213e6b31a7144a8628c4796bdb78614c2730c156638c771036cd0dc7da
prerequisites: []
depends_on:
- contributing.responsible-human
redirect_from: []
supersedes:
- getting-started.how-you-can-help
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cmake-configure
- agent-context
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: governance
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/first-contribution/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/first-contribution/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/getting-started/first-contribution/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/first-contribution/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CONTRIBUTING.md
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/CMakeLists.txt
- path: tools/create_lua_mod.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/create_lua_mod.py
- path: tools/lua_api/mod_sdk.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/mod_sdk.py
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/test-matrix.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28getting-started.first-contribution%29%3A+&body=Document+ID%3A+getting-started.first-contribution%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 第一次贡献（三轨新人导航）

CCB 将新人贡献清晰划分为三条独立赛道。你无需先读懂整个 C++ 仓库，也不需要为编写 Lua Mod 或参与翻译而编译游戏本体；先选定赛道，再运行对应的最小验证。

---

## 赛道 A：Lua Mod 创作者（零 C++ 编译）

**适用人群**：新增物品、配方、怪物、法术、突变、任务、NPC 对话、事件逻辑或世界生成。

CCB 使用 **Lua Platform v1**（`require("ccb")`）作为唯一原生内容与脚本语言。不再使用 `modinfo.json`、Lua v5、`game.*` 或 `effect_on_condition`（EOC）。

### 1. 创建 Mod 与配置编辑器补全

使用仓库脚手架生成标准 Mod 目录，并自动创建 `.luarc.json` 与 `.ccb-sdk/ccb.lua`（来自 `data/lua/types/ccb_platform_v1.d.lua` 的只读快照）：

```sh
python3 tools/create_lua_mod.py /path/to/my_mod --template complete
```

为已有目录补装编辑器 SDK 与声明快照：

```sh
python3 tools/lua_api/mod_sdk.py init /path/to/my_mod \
  --declarations /path/to/ccb/data/lua/types/ccb_platform_v1.d.lua
```

### 2. 静态诊断与运行验证

```sh
python3 tools/lua_api/mod_sdk.py check /path/to/my_mod
./cataclysm-tiles --userdir /tmp/ccb-mod-check/ --check-mods my_mod
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-mod-check/
```

进阶步骤请走完整教程线：[Mod 教程总览](../mods/index.md) → [快速上手](../mods/quickstart.md)；查签名请用 [Mod API 字典](../api/lua/v1/overview.md)。

---

## 赛道 B：C++ 引擎贡献者

**适用人群**：修改仿真规则、引擎架构、Native Lua 绑定、前端 UI 或修复 C++ Bug。

### 1. 主构建体系：`CMake + Ninja + CMakePresets.json`

`CMakePresets.json` 是本地、无头与 Android 的权威构建入口（传统 `Makefile` 仅保留用于既有 `matrix.yml` CI 矩阵；终端 `CURSES`/`ImTui` 已冻结退役）。日常推荐以下快速 preset：

| 场景 | Preset | 主要产物与说明 |
| --- | --- | --- |
| Linux 日常图形开发 | `dev-fast` | `cataclysm-tiles`（Ninja + `TILES=ON SOUND=ON` + PCH + Fast Linker） |
| Linux 纯模拟与单元测试 | `dev-headless` | `ccb_headless` + `tests/standalone`（零 UI，极速编译） |
| Linux Catch2 集成测试 | `dev-tests` | `cata_test-tiles`（`TILES=ON TESTS=ON`） |
| Linux 全特性 CI 对齐 | `linux-tiles-sounds-x64` | Ninja Multi-Config（含 `LOCALIZE=True TESTS=True`） |
| macOS / Windows 日常开发 | `macos-dev-fast` / `windows-dev-fast` | `cataclysm-tiles`（Ninja + PCH） |
| Windows MSVC / ClangCL | `windows-tiles-sounds-x64-msvc` / `windows-tiles-sounds-x64-clang-cl` | Visual Studio 2022 / ClangCL + `vcpkg` |

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset dev-headless && cmake --build --preset dev-headless
cmake --preset dev-fast && cmake --build --preset dev-fast
```

### 2. 三层快速测试金字塔（`ai/test-matrix.yml`）

按“由快到慢、先窄后宽”原则选择验证层级（详见 [测试策略](../validation/testing.md)）：

| 层级 | 目标 / 工具 | 耗时特征 | 适用场景 |
| --- | --- | --- | --- |
| **Tier 1** | `tests/standalone/`（`CTest`） | `< 3s`，零游戏数据加载 | 纯 `L0`/`L1` 协议、`ChoiceSpec`、`component_codec`、`sim_link_probe` |
| **Tier 2** | `ccb_headless` + `.lua` 测试 | Lua 改动 `0s` 重编 | 确定性种子推演（`--seed`/`--turns`/`--verify-only`）、回放、`CATA_TEST_SUITE=lua` |
| **Tier 3** | `cata_test` / `cata_test-tiles` | 完整引擎链接 | 仅限核心跨域集成探针与存档往返（迭代期用 `CATA_TEST_SUITE=focused`） |

```sh
# Tier 1：独立纯逻辑单元测试
cmake -S tests/standalone -B out/standalone -G Ninja
cmake --build out/standalone && ctest --test-dir out/standalone --output-on-failure

# Tier 2：纯模拟无头验证
./out/build/dev-headless/ccb_headless --seed 20261207 --turns 10 --verify-only
```

### 3. 四层架构红线与预提交门禁

修改源码前先读根 `AGENTS.md` 与路径上最近的嵌套 `AGENTS.md`（路由见 `ai/project-map.yml`）：

- **单向依赖墙**：`L3`（`src/legacy_frontends/`）→ `L2`（`src/scripting/`, `src/session/`）→ `L1`（`src/sim/`, `src/domains/`, `src/activities/`）→ `L0`（`src/core/`, `src/protocol/`）。
- **严禁事项**：`L0`/`L1` 禁止 `g->`、`get_map()`、`get_avatar()`、阻塞式 `uilist`/`popup`、`std::thread` 与 UI 头文件；**严禁扫描、修改或提交 `obj-lua/` 与 `tests/obj-lua/`**。

```sh
# validation: agent-context
python3 tools/agent/check_arch_boundaries.py --check
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_refactor_completion.py --wp
python3 tools/agent/check_project_metadata.py
```

### 4. PR 契约与 Responsible human

每个 PR 必须指定真实的 `Responsible human`（人类 GitHub 账号，AI 工具不承担责任），并如实填写 `Documentation impact`、`Related CCB-Docs PR`、`Affected documentation IDs` 与 `Generated reference impact`。详见 [Responsible human 与贡献责任](../contributing/responsible-human.md) 与 [核心开发指南](../contributing/core-dev-guide.md)。

---

## 赛道 C：资源与多语言本地化（Crowdin）

**适用人群**：Tileset 贴图集、Soundpack 音效包、字体、SDL3 GPU 着色器以及多语言翻译。

- **多语言本地化（零 C++ 编译）**：CCB 使用 **Crowdin** 与模块化模板仓 **`CCB-Translations`（21 个拆分 `.pot` 文件、25 语种）**，旧 Transifex 已完全废弃。详见 [本地化与 Crowdin 指南](../contributing/localization.md)。
- **Tileset 与贴图回退**：[Tileset 指南](../resources/tiles.md)。
- **音效与音乐包**：[Sound 与 soundpack 指南](../resources/sound.md)。
- **字体渲染与回退链**：[字体指南](../resources/fonts.md)。
- **SDL3 / SDL_GPU 着色器**：[SDL3 shader 指南](../resources/shaders.md)（`data/shaders/*.frag` 经 `tools/build_shaders.py` 编译为 `spv,dxil,msl`）。
