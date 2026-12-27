---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: platforms.linux
title: Linux 开发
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
- Makefile
- CMakePresets.json
- .github/workflows/matrix.yml
- CMakeLists.txt
- .github/actions/setup-sdl3-stack/action.yml
source_symbols: []
source_queries:
- linux-x64
source_fingerprint: c8f86dc64abaf894f32e2bae5b52d35c03ad1a805fa01e4f487e8b0322e4e9dd
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 520a8489587f3f5c53abc96acef4ce1fb422cbbbeae2c19822fac27901b2b397
prerequisites:
- platforms.matrix
- build.overview
depends_on:
- validation.testing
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
risk_group: platforms-linux
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/linux/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/linux/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/linux/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/linux/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: Makefile
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/Makefile
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: .github/workflows/matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/matrix.yml
- path: CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakeLists.txt
- path: .github/actions/setup-sdl3-stack/action.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/actions/setup-sdl3-stack/action.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28platforms.linux%29%3A+&body=Document+ID%3A+platforms.linux%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Linux 编译与测试指南

在 Linux 上编译 CCB 推荐使用 **CMake + Ninja**。旧版纯终端界面（`CURSES` / `ImTui`）已经停止维护，日常开发请直接用下面对应的 SDL3 图形版或无界面模拟版预设。

## 1. 一分钟选对编译预设

- **改代码看画面**：选 `dev-fast`（编出带 SDL3 界面和音效的 `cataclysm-tiles`）。
- **只改逻辑或 Lua，想快速跑模拟**：选 `dev-headless`（编出无界面 `ccb_headless` 与 `tests/standalone`，不检查图形依赖，速度最快）。
- **跑 C++ 单元测试**：选 `dev-tests`（编出 `cata_test-tiles`）。
- **对齐 GitHub 自动化完整包**：选 `linux-tiles-sounds-x64`（使用 `vcpkg` 时改选 `linux-tiles-sounds-x64-vcpkg`）。

## 2. 三步跑通本地编译与测试

在仓库根目录执行，先查看预设并编出无界面版和图形版：

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset dev-headless && cmake --build --preset dev-headless
cmake --preset dev-fast && cmake --build --preset dev-fast
```

如果需要按兼容矩阵跑原生 Make 聚焦测试，执行：

```sh
# validation: cpp-tests
make -j2 tests
./tests/cata_test "<你要筛选的测试用例名>"
```

> **构建产物说明**：`out/build/`、`compile_commands.json`、性能采样文件和符号调试表都是本地构建产物，**不要**提交到 Git。

## 3. 常见注意点与反馈清单

- **图形版依赖与报错**：开启图形界面时必须启用 SDL3（>= 3.4.0）；传入 `TILES=1 SDL3=0` 或 `TILES=ON USE_SDL3=OFF` 会直接报错，并需要提前编好着色器文件。无界面模拟和纯翻译目标不会检查 SDL3。
- **跨平台界限**：Linux 编过不代表 Windows、macOS 或 Android 自动通过。
- **汇报构建结果时请写明**：Linux 发行版与架构、编译器版本、使用的预设或开关、图形版还是无界面版、SDL3 / 音效 / 本地化 / 内存检查器状态，以及准确的测试筛选条件（权威规则以 `CMakePresets.json`、`CMakeLists.txt`、`Makefile` 与 `.github/workflows/matrix.yml` 为准）。
