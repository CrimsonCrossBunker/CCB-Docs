---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: operations.performance-profiling
title: 性能分析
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
review_interval_days: 120
last_human_reviewer: Pending human review
source_paths:
- src/domains/systems/profiling.h
- CMakeLists.txt
- tests/cata_catch.h
source_symbols:
- CATA_PROFILE_SCOPE()
source_queries:
- option(TRACY
source_fingerprint: 9e59c103f8886419dab2299252a510089aef8d406ef067d8a177a145c4badd31
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ce8fda6b260e4a1f265b16e6f3937a1c87388294201ee94e54de01ddd5b463db
prerequisites:
- validation.testing
- validation.debugging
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
risk_group: performance
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/operations/performance-profiling/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/operations/performance-profiling/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/operations/performance-profiling/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/operations/performance-profiling/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/systems/profiling.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/profiling.h
- path: CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakeLists.txt
- path: tests/cata_catch.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/cata_catch.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28operations.performance-profiling%29%3A+&body=Document+ID%3A+operations.performance-profiling%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 性能分析

做性能优化必须从**可复现的场景**和**玩家能感知到的指标**（如回合耗时、帧时间、内存占用）出发。不要凭直觉改代码，也不要拿不同提交或不同配置的测量结果混着比。

## 为什么必须测 `RelWithDebInfo`，不能测 `Debug` 版

`Debug`（调试版）会关闭编译器优化、保留大量额外检查，函数内联和循环展开都不会生效。这样测出来的火焰图往往被小工具函数、容器下标检查和调试符号路径占满，和玩家实际跑的版本差好几倍。

日常性能分析请统一使用 `RelWithDebInfo`（带调试符号的优化版）：它既保留了接近正式版的优化速度，又能在分析器里对应回具体的函数名和源码行号。

## 在代码里加 Tracy 采样打点

`src/domains/systems/profiling.h` 提供了一组统一的 `CATA_PROFILE_*` 包装宏（关闭 `TRACY` 时会编译为空操作，零额外开销；业务代码**不要**直接调用 Tracy 原始宏）。最常用的函数作用域打点写法如下：

```cpp
#include "domains/systems/profiling.h"

void expensive_step() {
    CATA_PROFILE_SCOPE();
    // 待测量的热路径逻辑
}
```

此外还支持 `CATA_PROFILE_SCOPE_NAMED("名称")`、`CATA_PROFILE_FRAME()` 与 `CATA_PROFILE_PLOT("名称", 数值)`。

## 构建带 Tracy 的优化版并跑性能基准

安装好 Tracy 客户端库后，使用 `RelWithDebInfo` 配置并开启 `TRACY=ON`（`CMakeLists.txt` 会查找 `TracyClient` 并定义 `TRACY_ENABLE`）：

```sh
# validation: cmake-configure
cmake -S . -B build-tracy -G Ninja -DCMAKE_BUILD_TYPE=RelWithDebInfo -DTRACY=ON
cmake --build build-tracy -j
```

如果是比较单个隔离算法的快慢，可使用 `tests/cata_catch.h` 定义的 `BENCHMARK_TEST_CASE` 微型性能基准（默认不在常规测试里跑，需要显式传入 `[benchmark]` 标签）：

```sh
# validation: cpp-tests
cmake --preset dev-tests && cmake --build --preset dev-tests
./out/build/dev-tests/cata_test-tiles "[benchmark]" --rng-seed 20261207
```

注：早期文档 `doc/c++/PERFORMANCE.md` 已不在当前 CCB 源码树中，请以上述头文件与 `CMakeLists.txt` 为准。

## 怎么挑选测量工具

- **算法级对比**：Catch2 微型性能基准（`BENCHMARK_TEST_CASE`）。
- **整局体验耗时**：稳定场景下的实际墙钟时间、回合耗时或帧耗时。
- **调用热点与帧曲线**：`CATA_PROFILE_*` 搭配 Tracy。
- **内存分配、读写耗时、显卡或 Android 专项问题**：使用对应平台的原生分析工具。

## 汇报前后对比与热路径底线

- **必须记录完整实验条件**：提交哈希、编译器与优化选项（含 LTO）、内存检查器状态、界面后端、SDL3 版本、硬件与电源模式、世界存档与 Mod、随机种子、测试步骤、预热次数、采样次数、统计方式和原始数据。在完全相同的条件下比较改动前后，并先确认功能测试全部通过。
- **热路径规则**：加缓存前先写明所有权和失效边界；优先检查复杂度、多余内存分配、字符串与翻译开销、注册表查找、地图与背包遍历、渲染卡顿及跨语言调用。**绝不能为了速度牺牲确定性、存档兼容性或 Lua 句柄安全检查。**
- **产物规范与验收**：采样抓包、编译耗时追踪、火焰图、`compile_commands.json`、Doxygen、ctags、clangd 索引与大型符号表都属于生成产物，不要提交进仓库。验收时同时报告改动前后数值、波动范围、正确性验证、测试平台以及内存/启动/包体变化；结果不稳定时请如实说明，不要硬说“已优化”。
