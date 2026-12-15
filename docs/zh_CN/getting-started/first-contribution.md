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
- linux-tiles-sounds-x64
- ccb_platform_v1.d.lua
source_fingerprint: 5a5bede6d0e2a97b694107fd8a7885817fd76b86f174157950a8762732e139c8
authority: governance
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 15273f5f98f3c0a9d67de6180b8f491813fb806ea8a0fac5d220bd758e6dba29
prerequisites: []
depends_on:
- contributing.responsible-human
redirect_from: []
supersedes:
- getting-started.how-you-can-help
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/AGENTS.md
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CONTRIBUTING.md
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CMakePresets.json
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/CMakeLists.txt
- path: tools/create_lua_mod.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/create_lua_mod.py
- path: tools/lua_api/mod_sdk.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/lua_api/mod_sdk.py
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/test-matrix.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28getting-started.first-contribution%29%3A+&body=Document+ID%3A+getting-started.first-contribution%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 第一次贡献（三赛道入门）

CCB 将新人贡献清晰划分为三条独立赛道。你无需先读懂整个 C++ 仓库，也不需要为编写 Lua Mod 而编译游戏本体；先选定赛道，再运行对应最小验证。

---

## 赛道 A：Lua Mod 创作者（零 C++ 编译）

**适用人群**：新增物品、配方、怪物、法术、突变、任务、NPC 对话、事件逻辑或世界生成。

CCB 使用 **Lua Platform v1**（`require("ccb")`）作为唯一原生内容与脚本语言。不再使用 `modinfo.json`、Lua v5、`game.*` 或 `effect_on_condition`（EOC）。

### 1. 创建 Mod 与配置编辑器补全

最小 Mod 只需要目录中的 `main.lua`；若使用仓库自带脚手架工具，还会自动生成 `.luarc.json` 和 `.ccb-sdk/ccb.lua`（来自 `data/lua/types/ccb_platform_v1.d.lua` 的只读快照），让 VS Code + LuaLS 获得完整类型提示：

```sh
python3 tools/create_lua_mod.py /path/to/my_mod --template complete
```

对已有目录补装编辑器 SDK 与声明快照：

```sh
python3 tools/lua_api/mod_sdk.py init /path/to/my_mod \
  --declarations /path/to/ccb/data/lua/types/ccb_platform_v1.d.lua
```

可选的 `mod.lua` 返回 `ccb.ModDefinition { id = "my_mod", name = ..., version = "0.1.0", dependencies = { "dda" } }`；若省略 `mod.lua`，目录名即为默认 Mod ID，入口默认为 `main.lua`。

### 2. 静态诊断与本地装载验证

在安装 `lua-language-server` 的环境中做静态类型诊断，并用真实可执行文件验证加载与无界面运行：

```sh
python3 tools/lua_api/mod_sdk.py check /path/to/my_mod
./cataclysm-tiles --userdir /tmp/ccb-mod-check/ --check-mods my_mod
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-mod-check/
```

进阶用法请阅读 [Lua Platform v1：从零到运行](../api/lua/v1/overview.md) 与 [两阶段生命周期与架构](../api/lua/v1/lifecycle-and-architecture.md)。

---

## 赛道 B：C++ 引擎贡献者

**适用人群**：修改仿真规则、引擎架构、Native Lua 绑定、前端 UI 或修复 C++ Bug。

### 1. 权威构建：CMake + Ninja + CMakePresets.json

`CMakePresets.json` 是唯一权威构建配置（传统 `Makefile` 与冻结终端后端不作为主推荐入口）。常用目标包括图形主程序 `cataclysm-tiles`、无界面纯净仿真可执行文件 `ccb_headless` 以及零 UI 独立测试集 `tests/standalone/`：

```sh
cmake --list-presets
cmake --preset linux-tiles-sounds-x64
cmake --build out/build/linux-tiles-sounds-x64 --target cataclysm-tiles
cmake --build out/build/linux-tiles-sounds-x64 --target ccb_headless
cmake -S tests/standalone -B out/standalone -G Ninja
cmake --build out/standalone && ctest --test-dir out/standalone --output-on-failure
```

### 2. 四层架构与修改红线

修改源码前必须读取根 `AGENTS.md` 与路径上最近的嵌套 `AGENTS.md`（使用 `ai/project-map.yml` 与 `ai/test-matrix.yml` 路由）：

- **四层单向依赖墙**：`L0`（`src/core/`, `src/protocol/`）→ `L1`（`src/sim/`, `src/domains/`, `src/activities/`，零 UI、编译为 `ccb_sim`）→ `L2`（`src/scripting/`, `src/session/`）→ `L3`（`src/legacy_frontends/`）。
- **严禁事项**：不得在 `L1` 中使用 `g->` 或阻塞式弹窗（`uilist`/`popup`）；不得向冻结的 `src/` 根目录堆放新文件；**严禁扫描、修改或提交 `obj-lua/`**。
- **架构与元数据自检**：

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 tools/agent/check_arch_boundaries.py --check
python3 tools/agent/check_ui_blocking.py --check
```

### 3. PR 契约与 Responsible human

每个 PR 必须如实填写 `Responsible human`（真实人类 GitHub 账号，AI 工具不承担责任）、`Documentation impact`、`Related CCB-Docs PR`（无则填 `None`）、`Affected documentation IDs` 以及 `Generated reference impact`。详见 [Responsible human 与贡献责任](../contributing/responsible-human.md) 与 [核心开发指南](../contributing/core-dev-guide.md)。

---

## 赛道 C：资源、音频、着色器与本地化

**适用人群**：Tileset 贴图集、Soundpack 音效包、字体、SDL_GPU 着色器以及多语言翻译。

- **Tileset 与贴图回退**：[Tileset 指南](../resources/tiles.md)（`looks_like`、`mod_tileset` 与图集结构）。
- **音效与音乐包**：[Sound 与 soundpack 指南](../resources/sound.md)（及 Lua `ccb.presentation.play_sound` 资源路径限制）。
- **字体渲染**：[字体配置指南](../resources/fonts.md)。
- **SDL3 / SDL_GPU 着色器**：[SDL3 shader 指南](../resources/shaders.md)（`data/shaders/*.frag` 经 `tools/build_shaders.py` 编译为 `spv` / `dxil` / `msl`）。
- **本地化与 Gettext `.po`**：[翻译流程](../resources/translation.md)；Lua 中需翻译文本使用 `ccb.content.text(...)` / `ccb.content.plural_text(...)` 或 `ccb.services.translate(...)` 并通过 `tools/lua_api/extract_translations.py` 提取。
