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
- doc/c++/COMPILING.md
- CMakeLists.txt
- .github/actions/setup-sdl3-stack/action.yml
source_symbols: []
source_queries:
- linux-x64
source_fingerprint: abe5b45a8d3024027e643dd8b0797a20967055098488185be3475fbcb377962e
authority: build-config
verified_commit: 27d8ba1776f0cda979048c562a2379d4393beb80
verified_at: '2026-11-14'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: d079243182538c5ba80e3da2f1468cedccb3bc50b093938b1434a9db3f563dae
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/27d8ba1776f0cda979048c562a2379d4393beb80
source_urls:
- path: Makefile
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/27d8ba1776f0cda979048c562a2379d4393beb80/Makefile
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/27d8ba1776f0cda979048c562a2379d4393beb80/CMakePresets.json
- path: .github/workflows/matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/27d8ba1776f0cda979048c562a2379d4393beb80/.github/workflows/matrix.yml
- path: doc/c++/COMPILING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/27d8ba1776f0cda979048c562a2379d4393beb80/doc/c++/COMPILING.md
- path: CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/27d8ba1776f0cda979048c562a2379d4393beb80/CMakeLists.txt
- path: .github/actions/setup-sdl3-stack/action.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/27d8ba1776f0cda979048c562a2379d4393beb80/.github/actions/setup-sdl3-stack/action.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28platforms.linux%29%3A+&body=Document+ID%3A+platforms.linux%0ALanguage%3A+zh_CN%0AVerified+commit%3A+27d8ba1776f0cda979048c562a2379d4393beb80%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Linux 开发

Linux 是本地和 CI 覆盖最广的平台，但构建结果只有连同 compiler、frontend、SDL 版本、
localization、sound、test、sanitizer 与 build type 才有意义。

## 权威入口

- `Makefile` 定义原生 Make feature switch 与验证 target。
- `CMakePresets.json` 定义日常 preset `dev-fast`、`dev-headless`、`dev-tests`，以及 CI 对齐的 `linux-tiles-sounds-x64` 和 vcpkg 变体（旧终端 `linux-x64` / `CURSES` 已冻结/退役）。
- `.github/workflows/matrix.yml` 记录当前 CI 实际覆盖的组合。
- `doc/c++/COMPILING.md` 可提供背景；与以上构建文件冲突时以构建文件为准。

## 受支持路径

日常开发推荐使用 `dev-fast`（SDL3 图形客户端 `cataclysm-tiles`）、`dev-headless`（零 UI 纯模拟 `ccb_headless` + `tests/standalone`）与 `dev-tests`（`cata_test-tiles`）；CI 对齐使用 `linux-tiles-sounds-x64`（`CURSES`/`ImTui` 已冻结/退役，不推荐用于新开发）。原生 Make 仅保留用于既有 `matrix.yml` CI 矩阵。

```sh
cmake --list-presets
cmake --preset dev-headless && cmake --build --preset dev-headless
cmake --preset dev-fast && cmake --build --preset dev-fast
```

聚焦原生测试遵循根 AGENTS 和 test matrix，不要复制大型 release 命令：

```sh
make -j2 tests
./tests/cata_test "<focused filter>"
```

## 验证与产物

报告 distribution、architecture、compiler/version、Make/CMake、preset/flag、tiles/headless（`CURSES` 已退役）、
SDL3 SDK 版本、sound、localization、sanitizer 和准确 test filter。build directory、
`compile_commands.json`、profiler capture 与 symbol database 是本地/CI artifact，不是要
提交的源码。

## 边界与注意事项

Linux 通过不能证明 Windows 或 Android 已验收。图形构建统一使用 SDL3，并需要
编译后的 shader artifact。`TILES=1 SDL3=0` 和 `TILES=ON USE_SDL3=OFF` 会报错；
无头模拟构建（`dev-headless`）和仅本地化目标不查询 SDL 依赖。旧包管理命令容易过时，应按 configure 输出
与已验证构建配置诊断。
