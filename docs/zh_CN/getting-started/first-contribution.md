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
translation_source_fingerprint: 8ab12cb4e183b996cfbdcc35aeecaceed0189d0227f22c1faabbab2ca18f09fc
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

# 第一次贡献（选对赛道，少走弯路）

给 CCB 提贡献**不用先把整个 C++ 仓库读懂**。按你想做的事选一条赛道，跟着对应的 2–3 条命令跑通就行。

---

## 赛道 A：做 Lua Mod（不用编译 C++）

想加新物品、配方、怪物、法术、对话或地图生成？用 **Lua Platform v1**（`require("ccb")`）直接写就行（旧的 EOC、`game.*` 和 Lua v5 已退役）。

1. **生成标准 Mod 骨架**（会自动配置好编辑器自动补全 `.luarc.json` 和 `.ccb-sdk/`）：

```sh
python3 tools/create_lua_mod.py /path/to/my_mod --template complete
```

2. **如果已有 Mod 目录，补装补全声明**：

```sh
python3 tools/lua_api/mod_sdk.py init /path/to/my_mod \
  --declarations /path/to/ccb/data/lua/types/ccb_platform_v1.d.lua
```

3. **写完先做静态检查，再让游戏试加载**：

```sh
python3 tools/lua_api/mod_sdk.py check /path/to/my_mod
./cataclysm-tiles --userdir /tmp/ccb-mod-check/ --check-mods my_mod
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-mod-check/
```

接下来直接看 [Mod 教程](../mods/index.md) → [快速上手](../mods/quickstart.md)；查函数参数去 [Mod API 字典](../api/lua/v1/index.md)。

---

## 赛道 B：改游戏源码（C++）

想修 Bug、改游戏规则、加新的 Lua 绑定或改界面？

### 第 1 步：用 CMake 预设把游戏编出来

CCB 统一用 **CMake + Ninja** 和 `CMakePresets.json` 管理编译（旧版终端界面 `CURSES`/`ImTui` 已停止维护）。按你的目标挑一个预设：

| 你想做什么 | 预设名 | 编出什么 |
| --- | --- | --- |
| Linux 日常玩图形版、改界面 | `dev-fast` | `cataclysm-tiles`（带 SDL3 画面与音效） |
| 只改规则或 Lua，想编得最快 | `dev-headless` | `ccb_headless` + 独立单元测试（不查显卡和窗口库） |
| 跑完整的 C++ 集成测试 | `dev-tests` | `cata_test-tiles` |
| macOS / Windows 日常开发 | `macos-dev-fast` / `windows-dev-fast` | `cataclysm-tiles` |
| 对齐 GitHub CI 完整包 | `linux-tiles-sounds-x64` | 带音效、本地化与测试的完整包 |

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset dev-headless && cmake --build --preset dev-headless
cmake --preset dev-fast && cmake --build --preset dev-fast
```

### 第 2 步：按“由快到慢”三层跑测试

改完代码不用每次等全量测试编完，先跑最快的一层：

| 层级 | 工具 | 速度 | 检查什么 |
| --- | --- | --- | --- |
| **第 1 层** | `tests/standalone/` | `< 3` 秒，不读游戏数据 | 纯基础协议、数据编解码和模拟层边界 |
| **第 2 层** | `ccb_headless` + `.lua` 测试 | 改 Lua **0 秒重编** | 固定种子自动跑回合、回放检查与 Lua 功能测试 |
| **第 3 层** | `cata_test` / `cata_test-tiles` | 完整链接，较慢 | 跨子系统集成与存档读写测试（平时用聚焦测试） |

```sh
# 第 1 层：独立纯逻辑单测
cmake -S tests/standalone -B out/standalone -G Ninja
cmake --build out/standalone && ctest --test-dir out/standalone --output-on-failure

# 第 2 层：不弹窗自动跑 10 个回合
./out/build/dev-headless/ccb_headless --seed 20261207 --turns 10 --verify-only
```

### 第 3 步：记住两条底线，并跑一遍提交前检查

- **规则只往下依赖，模拟层不碰窗口**：画面外壳（`src/legacy_frontends/`）可以调用脚本和模拟层，反过来不行。模拟代码（`src/sim/`、`src/domains/`、`src/activities/`）里不要写全局 `g->`、`get_map()`、`get_avatar()`、阻塞弹窗 `uilist`/`popup` 或 `std::thread`。
- **别碰禁区目录**：绝对不要扫描、修改或提交 `obj-lua/` 与 `tests/obj-lua/`。

```sh
# validation: agent-context
python3 tools/agent/check_arch_boundaries.py --check
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_refactor_completion.py --wp
python3 tools/agent/check_project_metadata.py
```

### 第 4 步：提 PR 别忘了写负责人

每个 PR 都要写上一个真实的 **`Responsible human`**（人类 GitHub 账号，AI 不能背锅），并填好文档影响字段。详见 [Responsible human 与贡献责任](../contributing/responsible-human.md) 和 [核心开发指南](../contributing/core-dev-guide.md)。

---

## 赛道 C：翻译与美术音效（零代码）

- **翻译游戏文本**：直接去 Crowdin 在线翻译（同步仓库 `CCB-Translations` 把模板拆成了 21 个小文件，覆盖 25 种语言；旧 Transifex 已停用）。详见 [本地化与 Crowdin 指南](../contributing/localization.md)。
- **贴图、音效、字体与着色器**：[贴图集](../resources/tiles.md) · [音效包](../resources/sound.md) · [字体](../resources/fonts.md) · [SDL3 着色器](../resources/shaders.md)。
