---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: getting-started.install-and-run
title: 安装、运行与常见问题排障
language: zh_CN
status: active
doc_type: how-to
audiences:
- new-contributor
- mod-author
- experienced-contributor
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- CMakeLists.txt
- CMakePresets.json
- src/session/headless_main.cpp
source_symbols:
- cataclysm-tiles
- ccb_headless
- --verify-only
source_queries:
- SDL3
- dev-fast
source_fingerprint: 8bb659ce875400a33f228981451ab539e712ecbb77e9d3d7df18f27222230fa9
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 5db89f394f01c71e164ee8220ba14757e17d37a35e25f9739ba9e46aed207918
prerequisites:
- getting-started.overview
depends_on: []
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/install-and-run/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/install-and-run/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/getting-started/install-and-run/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/install-and-run/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakeLists.txt
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/headless_main.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28getting-started.install-and-run%29%3A+&body=Document+ID%3A+getting-started.install-and-run%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 安装、运行与常见问题排障

本页说明如何获取并运行 **CCB**、识别游戏目录结构、使用核心命令行参数（包括无界面模拟程序 `ccb_headless`），以及排查常见启动、渲染、音频与 Mod 加载问题。

## 1. 获取并运行发行版

1. 从 [GitHub Releases](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/releases) 下载对应平台的压缩包或安装包。
2. 解压到**可写且不包含特殊权限限制的独立目录**（避免直接解压进 `Program Files` 等只读目录，也不要覆盖旧版目录混放文件）。
3. 桌面端统一使用基于 **SDL3** 的 `cataclysm-tiles` 启动；Android 端安装对应 ABI 的 APK 包。

> **平台后端说明**：CCB 已移除 `SDL2`，桌面图形与音频统一使用 **SDL3**；终端 `CURSES` 与 `ImTui` 前端已冻结退役。

## 2. 目录结构速览

无论是发行版还是本地构建目录，核心子目录含义如下：

| 目录 | 作用 | 是否适合手动修改 |
| --- | --- | --- |
| `data/` | 核心定义、内置 Mod（`data/mods/`）、字体、着色器（`data/shaders/`）、贴图与音效 | 仅阅读参考，勿直接覆盖安装文件 |
| `config/` | 按键映射、图形与声音选项等用户配置 | 通过游戏内设置或按需备份 |
| `save/` | 世界与角色存档数据 | 建议在升级测试前备份 |
| `mods/`（用户目录下） | 你安装或自研的第三方 Lua Mod | 是 |
| `config/debug.log` | 运行期诊断与报错日志 | 排障必看 |

建议在测试自研 Mod 时配合 `--userdir` 使用独立测试目录，避免污染正式存档。

## 3. 常用命令行参数

### 图形客户端：`cataclysm-tiles`

```sh
# 使用独立用户目录启动，并校验指定 Mod 是否可正常加载
./cataclysm-tiles --userdir /tmp/ccb-test-user --check-mods my_mod
```

### 无头纯模拟验证器：`ccb_headless`

`ccb_headless` 链接纯净的 `ccb_sim` 模拟库与 `L2` 脚本/会话层（零 SDL3/ImGui 依赖），非常适合 CI、Mod 加载自检与确定性种子回放：

```sh
# 仅校验数据与 Lua Mod 加载（不进入交互界面）
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-test-user

# 使用固定种子推进指定回合数，便于复现模拟行为
./ccb_headless --seed 20261207 --turns 10 --verify-only
```

## 4. 常见问题与排障

| 症状 | 常见原因 | 排查步骤 |
| --- | --- | --- |
| 启动黑屏、花屏或 GPU 初始化失败 | 显卡驱动或 SDL GPU 后端不兼容、着色器产物缺失 | 启动时尝试设置环境变量 `SDL_GPU_DRIVER=vulkan`（或 `direct3d12` / 覆盖 `SDL_RENDER_DRIVER`），检查 `data/shaders/` 产物与 `config/debug.log` |
| 窗口中文显示方块或错位 | 字体回退链缺少 CJK 字形 | 检查字体配置中 `typeface`、`gui_typeface`、`map_typeface`、`overmap_typeface` 是否保留 Unifont 回退；参见 [字体参考](../resources/fonts.md) |
| 无声音或启动报错 | 缺少音效包、音频设备初始化失败或构建未启用 `SOUND` | 检查音量与 soundpack 设置；排查 `config/debug.log` 中的 SDL3 音频错误（音效失败不会阻止核心模拟运行） |
| Mod 无法加载或启动报 Lua 错误 | 仍在使用已移除的 `modinfo.json` / `game.*` / EOC 写法，或 `main.lua` 存在类型/语法错误 | 改用 `Lua Platform v1`（`require("ccb")`），先跑 `mod_sdk.py check`，再用 `--check-mods` 查看首个报错堆栈；详见 [Mod 调试与测试](../mods/debugging-and-testing.md) |
| Windows 提示缺少 DLL | 从构建目录拷走 exe 而未带上运行时 DLL，或未在干净环境打包 | 使用官方 Release 包，或检查 MSYS2/MSVC 打包步骤（见 [打包指南](../operations/packaging.md)） |
| 崩溃闪退 | 本地编译配置不匹配、损坏的第三方 Mod 或引擎缺陷 | 保留原始 `config/debug.log` 与匹配 commit 的符号信息，按 [Crash report 与 symbol](../operations/crash-reports.md) 提交反馈 |

若你准备从源码编译运行或参与开发，请继续阅读 [第一次贡献（三轨入门）](first-contribution.md)。
