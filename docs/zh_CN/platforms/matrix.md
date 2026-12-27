---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: platforms.matrix
title: 平台矩阵
language: zh_CN
status: active
doc_type: reference
audiences:
- new-contributor
- experienced-contributor
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- Makefile
- CMakePresets.json
- android/app/build.gradle
- .github/workflows/matrix.yml
- .github/workflows/msvc-full-features.yml
- .github/workflows/release.yml
- .github/actions/setup-sdl3-stack-macos/action.yml
source_symbols: []
source_queries: []
source_fingerprint: 9f4bf9fe55478cbae1d97f8f4997d52d0076e6475bbeea56b7215ca10610e2ba
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ceed13f38b845e6646f1e0ad80957fc221d99eae484f4b03ac6b1454679283e6
prerequisites:
- build.overview
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cmake-configure
- android-unit
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: platforms
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/matrix/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/matrix/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/matrix/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/matrix/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: Makefile
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/Makefile
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: android/app/build.gradle
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/android/app/build.gradle
- path: .github/workflows/matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/matrix.yml
- path: .github/workflows/msvc-full-features.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/msvc-full-features.yml
- path: .github/workflows/release.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/release.yml
- path: .github/actions/setup-sdl3-stack-macos/action.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/actions/setup-sdl3-stack-macos/action.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28platforms.matrix%29%3A+&body=Document+ID%3A+platforms.matrix%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 平台矩阵：不同系统怎么选预设与看构建覆盖

每个平台用到的依赖包、命令行环境、链接方式和打包流程都不一样。先在下面的表里找准你的系统，再跳进对应的详细页面；记住：**某一个平台编过，不能替代其他平台的实测验收**。

## 1. 各平台入口一览

| 平台 | 推荐首选入口 | 和其他平台主要差在哪 | 常见验证方式 |
| --- | --- | --- | --- |
| [Linux](linux.md) | `dev-headless` / `dev-fast` / `linux-tiles-sounds-x64` | 依赖和自动化覆盖最全（`matrix.yml` 跑 Clang 18） | 预设编译 + 第 1–3 层测试 |
| macOS | `macos-dev-fast`（通用二进制打包见 `release.yml`） | 使用 Clang、通用架构与 `.dmg` 签名打包 | 预设编译 + 按目标架构实测 |
| [Windows MSYS2](msys2.md) | `windows-dev-fast` / `windows-tiles-sounds-x64` | 用 UCRT64 环境、MinGW 运行库和静态链接 | 在 UCRT64 终端里配置与编译 |
| [Windows MSVC](msvc.md) | `windows-tiles-sounds-x64-msvc` / `clang-cl` | 接入 Visual Studio 2022 与 `vcpkg`（`msvc-full-features.yml`） | MSVC 自动化任务或本地等价构建 |
| [WSL](wsl.md) | Linux 预设（如 `dev-headless` / `dev-fast`） | 运行在 Windows 上但产出 Linux 程序 | 只验证 Linux 逻辑，不顶替原生 Windows |
| [Android](android.md) | `android/gradlew` + `android/app/jni/CMakeLists.txt` | Gradle + NDK 按 ABI 打包，自动化只验 arm64 构建 | `./gradlew test` 与指定 ABI 打包 |

先用一条命令看当前仓库真实支持哪些预设（别直接抄旧教程里的名字）：

```sh
# validation: cmake-configure
cmake --list-presets
```

Android 改动可以先在 `android/` 下跑纯 JVM 单元测试：

```sh
# validation: android-unit
cd android && ./gradlew test
```

## 2. 自动化矩阵与发布包现状

核对主仓库 `.github/workflows/` 的当前配置：

- **日常构建矩阵（`matrix.yml`）**：包含 **Linux 图形+音效+SDL3+Lua（Clang 18，含原生测试）** 与 **Android arm64-v8a（仅构建）**。
- **Windows 自动构建（`msvc-full-features.yml`）**：使用 Visual Studio 2022 + `vcpkg` 静态依赖 + SDL3。
- **发布流水线（`release.yml`）**：当前矩阵产出 **6 个平台安装包**——Windows x64（无声/含声 `.zip` 共 2 个）、Linux x64（无声/含声 `.tar.gz` 共 2 个）、macOS 通用版（`.dmg` 1 个）、Android arm64（`.apk` 1 个），另附翻译压缩包；Android Google Play `.aab` 包由独立的 `release-android-bundle.yaml` 手动触发。
- **图形后端唯一标准**：所有图形版本统一使用 **SDL3（>= 3.4.0）**；SDL2 已移除，纯终端 `CURSES` / `ImTui` 已冻结退役。

## 3. 提交跨平台报告时别忘了写什么

图形版/无界面版、音效、本地化、测试开关、Lua Platform v1、编译器版本和构建类型都属于“平台身份”。在手动触发 `matrix.yml` 或 `msvc-full-features.yml` 时，`package_artifacts=true` 会生成并上传测试包（不会正式发版），`run_tests` 单独控制是否跑宽范围原生测试。

本页只列出仓库里真实存在的构建入口，**不代表文档构建时已实测所有矩阵单元**。发版必须以发布提交的默认分支检查和实际安装包为准。

更多命令见[构建 CCB](../build/overview.md)，测试分层见[三层测试金字塔](../validation/testing.md)。
