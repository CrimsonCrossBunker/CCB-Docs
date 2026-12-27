---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: build.overview
title: 构建 CCB（CMake + Ninja + CMakePresets）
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
last_human_reviewer: LYHGLYTX
source_paths:
- CMakeLists.txt
- CMakePresets.json
- src/CMakeLists.txt
- tests/CMakeLists.txt
- tests/standalone/CMakeLists.txt
- android/gradlew
- android/build.gradle
- .github/workflows/matrix.yml
source_symbols:
- ccb_sim
- ccb_headless
- linux-tiles-sounds-x64
source_queries:
- CATA_ENABLE_LUA_PLATFORM
source_fingerprint: 033f1b701a1f254431b382bad8fe0b6f13b3844370fa50e9271bdfd285bb55da
authority: build-config
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 1d5aa950f523a4ac1bccebe75beda897090ab4c2e044d7d28542caf84c8ee2cb
prerequisites:
- architecture.project-map
depends_on:
- platforms.matrix
- validation.quickstart
redirect_from: []
supersedes:
- build-overview
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cmake-configure
- cpp-format
- cpp-tests
- json-load
- android-unit
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: build
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/build/overview/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/build/overview/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/build/overview/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/build/overview/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CMakeLists.txt
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CMakePresets.json
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/CMakeLists.txt
- path: tests/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/CMakeLists.txt
- path: tests/standalone/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/standalone/CMakeLists.txt
- path: android/gradlew
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/android/gradlew
- path: android/build.gradle
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/android/build.gradle
- path: .github/workflows/matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/.github/workflows/matrix.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28build.overview%29%3A+&body=Document+ID%3A+build.overview%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 构建 CCB（CMake + Ninja + CMakePresets）

**`CMake + Ninja + CMakePresets.json` 是 CCB 的主权威构建系统（覆盖本地、无头与 Android）。** 传统 `Makefile` 仅保留用于既有 Linux/macOS/MSYS2 CI 矩阵（`matrix.yml`），Windows `.vcxproj` 工程通过 `tools/agent/sync_msvc_vcxproj.py` 同步（`msvc-full-features.yml`）；终端 `CURSES` / `ImTui` 前端已冻结/退役。桌面图形版统一基于 **SDL3 >= 3.4.0** 构建，纯模拟与自动化验证统一构建 **`ccb_sim`**、**`ccb_headless`** 与 **`tests/standalone`**。

## 构建目标分层

`src/CMakeLists.txt` 与 `tests/standalone/CMakeLists.txt` 按四层架构划分编译目标，编译期即拦截反向依赖：

| CMake 目标 | 层级范围 | 产物说明 |
| --- | --- | --- |
| `ccb_core` / `ccb_protocol` | L0 | `src/core/`、`src/protocol/` C++17 接口目标，零模拟状态与 UI 依赖 |
| `ccb_sim` | L0 + L1 | 静态库，打包 `core`、`protocol`、`sim`、`domains`、`activities`（零 SDL3/ImGui/curses） |
| `ccb_headless` | L0 + L1 + L2 | 纯无头可执行程序（`src/session/headless_main.cpp` + `scripting` + `session`），链接 `ccb_sim` |
| `cataclysm-tiles` | L0–L3 | 桌面 SDL3 + ImGui 图形客户端（含 `compile_shaders` 生成 `.spv`/`.dxil`/`.msl`） |
| `tests/standalone` | Tier 1 | 31 个纯 L0/L1 独立 CTest 目标（含 `sim_link_probe_test`），无需链接 UI 或 Lua |
| `cata_test-tiles` | Tier 3 | Catch2 核心集成测试，支持 `CATA_TEST_SUITE=all\|lua\|focused` 与 `CATA_TEST_FILES` |

## 权威 Preset 一览（`CMakePresets.json`）

| 平台与场景 | Preset 名称 | 生成器 / 说明 |
| --- | --- | --- |
| Linux 日常图形开发 | `dev-fast` | `Ninja`，`cataclysm-tiles`（`TILES=ON SOUND=ON` + PCH + Fast Linker） |
| Linux 日常纯模拟与单测 | `dev-headless` | `Ninja`，`ccb_headless` + `tests/standalone`（零 UI） |
| Linux 日常 Catch2 测试 | `dev-tests` | `Ninja`，`cata_test-tiles`（`TILES=ON TESTS=ON`） |
| Linux（SDL3 + 音频 + 测试） | `linux-tiles-sounds-x64` | `Ninja Multi-Config`，`TILES=True SOUND=True CURSES=False TESTS=True` |
| Linux + vcpkg | `linux-tiles-sounds-x64-vcpkg` | 继承 `linux-tiles-sounds-x64`，接入 `$VCPKG_ROOT` |
| macOS / Windows 日常开发 | `macos-dev-fast` / `windows-dev-fast` | `Ninja`，`cataclysm-tiles`（`TILES=ON SOUND=ON` + PCH） |
| Windows MSYS2（SDL3 + 音频） | `windows-tiles-sounds-x64` | `Ninja Multi-Config`，静态链接 MinGW64 |
| Windows MSVC / ClangCL | `windows-tiles-sounds-x64-msvc` / `windows-tiles-sounds-x64-clang-cl` | Visual Studio / ClangCL + `vcpkg` |
| Android | `android/gradlew` + `android/app/jni/CMakeLists.txt` | Android SDK/NDK Gradle 构建 |

> 传统终端 `linux-x64` / `CURSES` preset 已冻结/退役，不推荐用于日常开发。

## 常用构建与验证命令

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset linux-tiles-sounds-x64
```

按层级构建核心产物与运行门禁：

```sh
# validation: cpp-format
python3 tools/agent/check_arch_boundaries.py --check --strict-target

# validation: cpp-tests
cmake -S tests/standalone -B out/standalone -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build out/standalone --parallel 2
ctest --test-dir out/standalone --output-on-failure
cmake --build --preset linux-tiles-sounds-x64 --target ccb_headless cataclysm-tiles

# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

Android 在 `android/` 目录运行：

```sh
# validation: android-unit
./gradlew test
./gradlew assembleDebug
```

## 关键配置与安全边界

- **`CATA_ENABLE_LUA_PLATFORM` 强制开启**：根目录 `CMakeLists.txt` 要求 `CATA_ENABLE_LUA_PLATFORM=ON`；`src/lua/*.c` 必须以 `LANGUAGE C` 编译，C++ 侧通过 `src/sol/config.hpp`（`SOL_BUILD_CXX_MODE=1`）按 C linkage 调用，禁止定义 `SOL_USE_CXX_LUA`。
- **必须 Out-of-Tree 构建**：`CMakePresets.json` 将构建目录固定在 `out/build/${presetName}`；禁止在源码树内生成构建产物。
- **严禁触碰 `obj-lua/`**：本地缓存目录 `obj-lua/` 与 `tests/obj-lua/` 禁止扫描、索引、修改或写入忽略规则。
- **单一事实来源**：不得为了兼容过期教程而在独立脚本中添加与 `CMakePresets.json` 分歧的编译宏；多平台结果须在各自目标平台上实测验证。
- **运行时图形驱动切换变量**：可通过 `SDL_RENDER_DRIVER` 覆写 SDL 渲染后端驱动列表，通过 `SDL_GPU_DRIVER`（例如 `vulkan` 或 `direct3d12`）在启动时强制指定 GPU 后端（优先于图形设置选项）。

下一步请查看[平台矩阵](../platforms/matrix.md)、[验证快速入门](../validation/quickstart.md)与[三层测试金字塔](../validation/testing.md)。
