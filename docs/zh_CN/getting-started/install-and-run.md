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
translation_source_fingerprint: ceba354b08b35cdc1c7553281c5c1483e74c8381de0268c746f946a478dd2cc9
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

不用会编程，也不用自己编译——按下面几步下载解压就能开玩 CCB。后面也附上装 Mod 的方法、目录说明和常见报错怎么修。

## 1. 下载并启动游戏

1. 打开 [GitHub Releases](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/releases)，下载适合你系统的压缩包或安装包。
2. 把它解压到一个**新建的、可自由读写的文件夹**里（比如桌面或游戏盘的 `CCB/`）。不要直接丢进 `Program Files` 这类系统只读目录，也**不要覆盖解压**到旧版本文件夹里，避免新旧文件混在一起。
3. 桌面端直接双击运行 `cataclysm-tiles`（Windows 上是 `cataclysm-tiles.exe`）；手机端安装对应架构的 Android APK 即可。

> 小提示：CCB 桌面版统一使用基于 SDL3 的图形窗口；旧版的 SDL2 和纯文字终端模式已经不再提供。

## 2. 安装和使用 Mod

1. 在你的用户目录下找到 `mods/` 文件夹（如果没有就新建一个）。
2. 把 Mod 的**整个文件夹**放进 `mods/` 里。一个可加载的 Lua Mod 文件夹里通常直接包含 `main.lua`（或 `mod.lua`），不需要额外配置复杂的清单文件。
3. 启动游戏，在新建世界时勾选启用这个 Mod 就行。

如果你只是想试玩测试某个 Mod，又怕弄乱平时的存档，可以在命令行加一个 `--userdir` 指定临时目录：

```sh
# 用独立目录启动游戏，不会动到你的正式存档
./cataclysm-tiles --userdir /tmp/ccb-test-user --check-mods my_mod
```

## 3. 游戏文件夹里都是什么？

| 文件夹 / 文件 | 里面放什么 | 平时需要手动改吗 |
| --- | --- | --- |
| `data/` | 游戏本体内容、内置 Mod（`data/mods/`）、字体、贴图、着色器和音效 | 不建议直接改，升级时会被覆盖 |
| `config/` | 按键设置、画面和声音选项 | 平时在游戏设置菜单里调就好 |
| `save/` | 你的世界和角色存档 | 升级版本前记得先备份一份 |
| `mods/`（用户目录下） | 你下载或自己写的第三方 Lua Mod | 可以自由增删 |
| `config/debug.log` | 游戏运行和报错日志 | 遇到闪退或报错时先看这个文件 |

## 4. 常见问题与排障

| 遇到的情况 | 常见原因 | 怎么解决 |
| --- | --- | --- |
| **Windows 提示找不到 DLL** | 只拷出了 `cataclysm-tiles.exe`，漏了旁边的运行库 DLL | 直接重新解压完整的官方 Release 压缩包；如果是自己打包，参考 [打包指南](../operations/packaging.md) |
| **启动黑屏、花屏或显卡报错** | 显卡驱动或默认渲染方式不兼容，或者少了着色器文件 | 先看 `config/debug.log`；可以试着在启动前设置环境变量 `SDL_GPU_DRIVER=vulkan`（Windows 也可试 `direct3d12`，或覆盖 `SDL_RENDER_DRIVER`），并确认 `data/shaders/` 文件夹完整 |
| **中文显示成方块或字距错位** | 当前字体缺少中文字符回退 | 检查字体设置里的 `typeface`、`gui_typeface`、`map_typeface`、`overmap_typeface` 有没有保留 Unifont 回退字体，详见 [字体参考](../resources/fonts.md) |
| **没有声音** | 没装音效包、声音设备没起来，或者构建没开音效 | 检查游戏音量和 soundpack 设置，再去 `config/debug.log` 搜音频相关报错（没声音不会影响游戏正常进行） |
| **Mod 加载失败或弹 Lua 错误** | 装了旧版写法（`modinfo.json` / `game.*` / EOC）的 Mod，或 `main.lua` 里有语法错误 | CCB 新 Mod 使用 `main.lua` + `require("ccb")`；写 Mod 时先跑 `mod_sdk.py check`，再用 `--check-mods` 看第一条报错。详见 [Mod 调试与测试](../mods/debugging-and-testing.md) |
| **游戏闪退 / 存档异常** | 某个 Mod 出错、文件损坏或游戏本身有 Bug | 先备份 `save/`，把原始的 `config/debug.log` 留好；反馈 Bug 时带上日志和版本号，详见 [崩溃报告与符号](../operations/crash-reports.md) |

## 5. 可选：用命令行检查 Mod 与本地编译（仅限进阶玩家 / 开发者）

如果你**只是玩游戏**，看到这里就够了，不需要装任何开发工具。

如果你在写 Mod 或帮我们改引擎代码，还可以用无界面程序 `ccb_headless` 快速自检（它不打开窗口，启动很快）：

```sh
# 只检查游戏数据和 Lua Mod 能不能正常加载，不弹窗
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-test-user

# 用固定种子自动跑 10 个回合，方便复现问题
./ccb_headless --seed 20261207 --turns 10 --verify-only
```

想自己从源码编译游戏（比如修改 C++ 引擎代码），请继续看 [第一次贡献](first-contribution.md)。
