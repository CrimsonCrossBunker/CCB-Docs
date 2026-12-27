---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: platforms.msys2
title: MSYS2 与 MinGW
language: zh_CN
status: active
doc_type: how-to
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
- Makefile
- msvc-full-features/vcpkg.json
- tools/build_shaders.py
source_symbols: []
source_queries:
- windows-x64
source_fingerprint: aacb65f09e54e3b2e2d23fbd8f3ad0f5f95a661f3305e24dc4fed1d26e7daf36
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 06c4bb8111f3d5614c9f91dc4e220d6b1872bd0589246e73f2a14a682cf37197
prerequisites:
- platforms.windows
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; MSYS notes adapted from CDDA PR 88588 (Matthew Richmond) and PR 88664 (mqrause).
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/msys2/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/msys2/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/msys2/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/msys2/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: Makefile
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/Makefile
- path: msvc-full-features/vcpkg.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/msvc-full-features/vcpkg.json
- path: tools/build_shaders.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/build_shaders.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28platforms.msys2%29%3A+&body=Document+ID%3A+platforms.msys2%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# MSYS2 与 MinGW 编译指南

在 Windows 上如果你习惯 Unix 风格的命令行，可以用 **MSYS2 UCRT64** 环境配合 Ninja 编译 CCB。关键铁律只有一条：**整个过程必须用同一套 UCRT64 工具和依赖包**，千万别把 MSYS、MINGW64 和 UCRT64 的头文件或 DLL 混在一起。

## 1. 打开 UCRT64，先装齐工具与依赖

1. 从开始菜单打开 **MSYS2 UCRT64** 终端（注意标题栏必须写着 `UCRT64`）。
2. 所有依赖包都使用 `mingw-w64-ucrt-x86_64-` 前缀；开启 SDL3 图形构建时，别忘了安装编译着色器用的 `mingw-w64-ucrt-x86_64-glslang`。
3. 先确认命令行里确实找得到编译器和着色器工具：

```sh
command -v gcc g++ ninja glslangValidator
```

> 实际依赖包名和构建开关以 `CMakePresets.json` 与报错提示为准；总览见[构建 CCB](../build/overview.md)。

## 2. 三步配置、编译与跑测试

使用图形+音效完整预设 `windows-tiles-sounds-x64`（日常快速开发也可以换成 `windows-dev-fast`；旧终端 `windows-x64` 对应的 `CURSES` 界面已冻结退役）：

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset windows-tiles-sounds-x64
cmake --build --preset windows-tiles-sounds-x64
```

编译完在同一终端里跑测试：

```sh
# validation: cpp-tests
ctest --test-dir out/build/windows-tiles-sounds-x64 -C RelWithDebInfo --output-on-failure
```

## 3. 打包验证与常见坑位

- **干净环境试跑**：退出开发终端，在没有开发 `PATH` 的普通环境里双击启动打包目录，确认字体、音效、中文翻译和 SDL3 着色器都能正常加载。
- **汇报时写清**：终端类型（`UCRT64`）、编译器版本、预设名和构建配置（如 `RelWithDebInfo`）。
- **常见报错怎么分**：
  - 装错子系统的包或 `PATH` 里 MSYS 的 `gcc` 排在前面：重新核对终端是不是 `UCRT64` 并检查 `which g++`。
  - 改过依赖后仍报错：删掉对应 `out/build/<预设名>` 重配，别留旧缓存。
  - 提示缺运行时 DLL：检查打包步骤，**不要**随手把 DLL 拷进源码目录“强行修好”。
