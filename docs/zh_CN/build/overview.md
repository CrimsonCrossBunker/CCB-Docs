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
source_fingerprint: 01edb0fc291c7c970d8344efb5f521184ac047a2c9e9a18534ffc18ff4f48506
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: a3b3dd1432ea291457cebe987e247a5811a9764863aebc9d58a31cd4a020bf88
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakeLists.txt
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/CMakeLists.txt
- path: tests/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/CMakeLists.txt
- path: tests/standalone/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/standalone/CMakeLists.txt
- path: android/gradlew
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/android/gradlew
- path: android/build.gradle
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/android/build.gradle
- path: .github/workflows/matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/matrix.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28build.overview%29%3A+&body=Document+ID%3A+build.overview%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 构建 CCB：先用最简单的预设编出游戏

CCB 主力使用 **`CMake + Ninja + CMakePresets.json`** 构建（覆盖本地开发、无界面模拟和 Android）。旧版 `Makefile` 仅保留给现有的 Linux/macOS/MSYS2 自动化构建矩阵（`matrix.yml`），Windows 工程文件通过 `tools/agent/sync_msvc_vcxproj.py` 保持同步（`msvc-full-features.yml`）。旧版纯终端界面（`CURSES` / `ImTui`）已经停止维护，图形版统一使用 **SDL3（>= 3.4.0）**。

## 1. 选对预设，两条命令就能编出游戏

打开仓库根目录，按你手头的系统和目标直接抄对应的一组命令：

### Linux（推荐日常开发）

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset dev-headless && cmake --build --preset dev-headless
```

- **`dev-headless`**：编出不带画面的 `ccb_headless` 和纯逻辑单元测试，不检查图形和音频依赖，速度最快。
- **`dev-fast`**：编出带 SDL3 画面和音效的 `cataclysm-tiles`（启用预编译头和快速链接器）。
- **`dev-tests`**：编出带完整集成测试套件的 `cata_test-tiles`。

### macOS 与 Windows（日常开发）

- **macOS**：把上面的预设名换成 `macos-dev-fast`。
- **Windows**：用 `windows-dev-fast`（日常图形版）、`windows-tiles-sounds-x64`（MSYS2 完整包）、`windows-tiles-sounds-x64-msvc`（Visual Studio + `vcpkg`）或 `windows-tiles-sounds-x64-clang-cl`（ClangCL + `vcpkg`）。各环境细节见[平台矩阵](../platforms/matrix.md)。

### Android

在 `android/` 目录运行 Gradle 包装脚本（具体 SDK/NDK 设置见 [Android 开发](../platforms/android.md)）：

```sh
# validation: android-unit
cd android && ./gradlew test
./gradlew assembleDebug
```

## 2. 常用预设一览（`CMakePresets.json`）

| 使用场景 | 预设名称 | 编出什么与说明 |
| --- | --- | --- |
| Linux 日常看画面 | `dev-fast` | `cataclysm-tiles`（图形 + 音效，带 `RelWithDebInfo` 调试信息） |
| Linux 纯模拟与单测 | `dev-headless` | `ccb_headless` + `tests/standalone`（零图形依赖） |
| Linux 集成测试 | `dev-tests` | `cata_test-tiles`（图形 + 本地化 + 测试） |
| Linux 完整对齐 CI | `linux-tiles-sounds-x64` | 多配置 Ninja（图形 + 音效 + 本地化 + 测试） |
| Linux + `vcpkg` | `linux-tiles-sounds-x64-vcpkg` | 继承完整包预设，接入 `$VCPKG_ROOT` |
| macOS / Windows 图形开发 | `macos-dev-fast` / `windows-dev-fast` | `cataclysm-tiles`（图形 + 音效 + 预编译头） |
| Windows MSYS2 完整版 | `windows-tiles-sounds-x64` | 静态链接 MinGW64 运行库（多配置 Ninja） |
| Windows MSVC / ClangCL | `windows-tiles-sounds-x64-msvc` / `windows-tiles-sounds-x64-clang-cl` | Visual Studio / ClangCL + `vcpkg` 静态依赖 |

> 旧终端预设 `linux-x64`、`windows-x64`、`windows-x64-msvc` 对应的 `CURSES` 界面已经冻结退役，不要再用于新开发。

## 3. 各个编译目标负责什么

`src/CMakeLists.txt` 和 `tests/standalone/CMakeLists.txt` 把代码按四层架构拆成独立目标，编译阶段就能拦住越层引用：

| CMake 目标 | 所属层级 | 通俗说明 |
| --- | --- | --- |
| `ccb_core` / `ccb_protocol` | L0 | 基础类型和命令协议（纯头文件接口，不依赖游戏状态和界面） |
| `ccb_sim` | L0 + L1 | 纯游戏规则静态库（不含任何 SDL3、ImGui 或终端界面） |
| `ccb_lua_platform` | L2 | Lua Platform v1 脚本运行时库 |
| `ccb_headless` | L0–L2 | 不弹窗的命令行模拟程序（用来跑种子验证和 Mod 检查） |
| `cataclysm-tiles` | L0–L3 | 带 SDL3 + ImGui 界面的桌面游戏主程序（含着色器编译） |
| `tests/standalone` | 第 1 层测试 | 37 个独立纯逻辑测试项（包含 `sim_link_probe` 链接隔离检查） |
| `cata_test-tiles` | 第 3 层测试 | Catch2 全引擎集成测试（支持按范围筛选） |

## 4. 改完代码怎么快速跑检查与测试

只想检查分层规则和头文件是否干净，先跑静态检查：

```sh
# validation: cpp-format
python3 tools/agent/check_arch_boundaries.py --check --strict-target
```

想编译并运行最快的一层独立测试，以及无界面模拟程序和游戏主程序：

```sh
# validation: cpp-tests
cmake -S tests/standalone -B out/standalone -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build out/standalone --parallel 2
ctest --test-dir out/standalone --output-on-failure
cmake --build --preset linux-tiles-sounds-x64 --target ccb_headless cataclysm-tiles
```

如果改到了 JSON 配置定义或生成清单，顺手核对一致性：

```sh
# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

## 5. 必须守住的配置底线

- **Lua 平台强制开启**：根目录 `CMakeLists.txt` 要求 `CATA_ENABLE_LUA_PLATFORM=ON`；`src/lua/*.c` 必须按 C 语言编译，C++ 侧通过 `src/sol/config.hpp`（`SOL_BUILD_CXX_MODE=1`）以 C 链接方式调用，禁止定义 `SOL_USE_CXX_LUA`。
- **只支持 SDL3**：SDL2 已彻底移除；开启图形界面时如果传入 `-DUSE_SDL3=OFF`，CMake 会直接报错退出。
- **不在源码目录里直接堆构建文件**：所有预设都会把输出放进 `out/build/<预设名>`；不要把构建目录、`compile_commands.json` 或本地产物提交到 Git。
- **严禁触碰 `obj-lua/`**：不要扫描、索引、修改 `obj-lua/` 或 `tests/obj-lua/`，也不要为它们写忽略规则。
- **运行时切换 GPU 后端**：遇到显卡渲染异常或闪退时，可在启动前设置环境变量 `SDL_GPU_DRIVER`（如 `vulkan` 或 `direct3d12`），它会覆盖图形设置里的选项。

下一步：[平台矩阵](../platforms/matrix.md)、[验证快速入门](../validation/quickstart.md)、[三层测试金字塔](../validation/testing.md)。
