---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: platforms.windows
title: Windows 开发
language: zh_CN
status: active
doc_type: explanation
audiences:
- new-contributor
- experienced-contributor
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- CMakePresets.json
- .github/workflows/msvc-full-features.yml
- build-scripts/MSVC.cmake
source_symbols: []
source_queries:
- windows-x64
source_fingerprint: ffbf246786edcda085acda6c36408821cb44a3e885f46ac647452037252ba151
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 1d3cfa1bc4072ac40999852e6e64dacff93bde03bcdf01b28a828708d4f35429
prerequisites:
- platforms.matrix
- build.overview
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cmake-configure
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: platforms-windows
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/windows/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/windows/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/windows/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/windows/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: .github/workflows/msvc-full-features.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/msvc-full-features.yml
- path: build-scripts/MSVC.cmake
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/build-scripts/MSVC.cmake
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28platforms.windows%29%3A+&body=Document+ID%3A+platforms.windows%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Windows 开发总览：先选对环境，再开始编译

在 Windows 上编译 CCB 有三条路线：原生 **MSVC + `vcpkg`**、**MSYS2 / MinGW**，以及用来跑 Linux 验证的 **WSL2**。它们的命令行环境、依赖库和运行库完全不同，报错之前一定要先确认自己走的是哪条路线。

## 1. 一张表决定走哪条路线

| 路线 | 对应预设 | 适合谁 | 需要注意什么 |
| --- | --- | --- | --- |
| [MSVC + `vcpkg`](msvc.md) | `windows-tiles-sounds-x64-msvc` | 想跟 Windows 官方自动化构建对齐 | 需要 Visual Studio 2022、`vcpkg` 静态依赖 |
| ClangCL（MSVC 变体） | `windows-tiles-sounds-x64-clang-cl` | 想看 Clang 报错提示或编译耗时分析 | 沿用 MSVC/`vcpkg` 同一套依赖 |
| [MSYS2 / UCRT64](msys2.md) | `windows-dev-fast` / `windows-tiles-sounds-x64` | 习惯类 Unix 命令行和 Ninja | 依赖和 DLL 都来自 UCRT64 包集合 |
| [WSL2](wsl.md) | Linux 预设（如 `dev-headless`） | 只想在 Windows 上跑 Linux 模拟和测试 | 产出的是 Linux 程序，验不了原生 Windows |

> 旧终端预设 `windows-x64` 和 `windows-x64-msvc` 对应的 `CURSES` 界面已经冻结退役，不要再用来做日常开发。权威规则以 `CMakePresets.json` 和 `.github/workflows/msvc-full-features.yml` 为准。

## 2. 快速自检预设与测试

在选好的命令行环境里，先看仓库支持哪些预设（具体环境安装步骤点上面的子页）：

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset windows-tiles-sounds-x64-msvc
```

编译完成并准备验证时，在**同一个环境**里运行测试（示例为 `ctest` 预设）：

```sh
# validation: cpp-tests
ctest --preset windows-tiles-sounds-x64-msvc --output-on-failure
```

## 3. 五条通用避坑清单

1. **写明你在用哪个命令行**：PowerShell、`cmd` 还是 MSYS2 UCRT64。
2. **全程在同一环境完成**：不要在普通 PowerShell 里配置、又跑到 MSYS2 里编译。
3. **路径别太深，空格要加引号**：尽量把代码仓库放在短路径下（如 `C:\dev\CCB`），带空格的路径务必加双引号。
4. **测试整包目录，别只双击开发环境里的程序**：把程序拷到干净目录再试，才能发现漏打的 DLL 或着色器。
5. **汇报问题写全信息**：注明架构、编译器、预设、构建类型（`Debug` / `RelWithDebInfo` / `Release`）、SDL3 / 音效 / 本地化以及静态或动态链接状态。

## 4. 不要提交的本地文件与跨平台提醒

不要把 Visual Studio 输出目录、`vcpkg` 安装目录、本地 CMake 用户预设、临时 DLL、PDB 符号文件、崩溃转储或密钥提交到 Git。确实需要排查崩溃时，只作为受限附件或自动化产物上传，并确保 PDB 与崩溃时的提交号一致。

Windows 的路径编码、控制台与 SDL 输入、DLL 查找和图形恢复都和 Linux 不一样；WSL 里编译通过不能证明原生 Windows 打包没问题。
