---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: platforms.msvc
title: MSVC 与 vcpkg
language: zh_CN
status: active
doc_type: how-to
audiences:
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
- build-scripts/MSVC.cmake
- build-scripts/windows-tiles-sounds-x64-msvc.cmake
- .github/workflows/msvc-full-features.yml
- msvc-full-features/Cataclysm.Cpp.props
- msvc-full-features/vcpkg.json
- build-scripts/windist.ps1
source_symbols: []
source_queries:
- windows-tiles-sounds-x64-msvc
source_fingerprint: 88ecf49e4e326de378654c9b11ee1cbe0df0581daca2bc50c9633642400575a7
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4ec7c8ed31ee2332758a1e95e9d0b19f28a400455bbcc0e3152b125bc34f499c
prerequisites:
- platforms.windows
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/msvc/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/msvc/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/msvc/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/msvc/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: build-scripts/MSVC.cmake
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/build-scripts/MSVC.cmake
- path: build-scripts/windows-tiles-sounds-x64-msvc.cmake
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/build-scripts/windows-tiles-sounds-x64-msvc.cmake
- path: .github/workflows/msvc-full-features.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/msvc-full-features.yml
- path: msvc-full-features/Cataclysm.Cpp.props
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/msvc-full-features/Cataclysm.Cpp.props
- path: msvc-full-features/vcpkg.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/msvc-full-features/vcpkg.json
- path: build-scripts/windist.ps1
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/build-scripts/windist.ps1
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28platforms.msvc%29%3A+&body=Document+ID%3A+platforms.msvc%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# MSVC 与 `vcpkg` 编译指南

如果你用的是 Visual Studio 2022，推荐走原生 **MSVC + 静态 `vcpkg`** 路线，这和仓库默认的 Windows 自动化构建（`.github/workflows/msvc-full-features.yml`）最接近。

## 1. 三步跑通编译与测试

打开 **Developer PowerShell for VS 2022**（或对应命令行），确认环境变量 `VCPKG_ROOT` 指向你本地的 `vcpkg` 目录，然后执行：

```sh
# validation: cmake-configure
cmake --preset windows-tiles-sounds-x64-msvc
cmake --build --preset windows-tiles-sounds-x64-msvc
```

想用 ClangCL 工具集看更友好的报错时，把预设名换成 `windows-tiles-sounds-x64-clang-cl`。编完直接跑测试：

```sh
# validation: cpp-tests
ctest --preset windows-tiles-sounds-x64-msvc --output-on-failure
```

> 这个流程由 `CMakePresets.json`、`build-scripts/MSVC.cmake`、`build-scripts/windows-tiles-sounds-x64-msvc.cmake` 和 `msvc-full-features/vcpkg.json` 共同定义；旧终端 `windows-x64-msvc`（`CURSES`）已经冻结退役。

## 2. 和 GitHub 自动化构建有什么差别

`.github/workflows/msvc-full-features.yml` 定义了官方 Windows 自动化构建的 Visual Studio 版本、固定 `vcpkg` 提交号、静态三元组（`x64-windows-static`）、`msbuild` 参数（`UseSDL3=true`）以及打包步骤。本地使用不同版本的 `vcpkg` 编译通过很有参考价值，但**不等同于自动化构建 100% 一致**。

如果新增或删除了 C++ 源文件，别忘了顺手同步 `.vcxproj` 工程文件：

```sh
python3 tools/agent/sync_msvc_vcxproj.py
```

## 3. 配置区分与常见注意点

- **别混用构建配置**：`Debug`、`RelWithDebInfo` 和 `Release` 产物分开存放，测试和打包都在同一架构、同一配置下完成。
- **只支持 SDL3**：图形工程已移除 `SDL2`，必须启用 `UseSDL3=true`。
- **随包文件与符号表**：Windows 打包目录必须带上所需的 `mpg123` 动态库和对应版权声明；排查崩溃时用的 PDB 符号文件，必须与出问题的那一次编译提交号完全匹配。
- **保持仓库干净**：不要提交 `vcpkg` 目录、`.vs/`、自动生成的额外工程、PDB 或签名文件；排查失败时保留第一条编译器/链接器报错和 `vcpkg` 日志。
