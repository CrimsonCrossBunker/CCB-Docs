---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: validation.debugging
title: 调试与故障定位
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
- CONTRIBUTING.md
- tests/standalone/README.md
- src/session/headless_main.cpp
- tools/lua_api/inspect_state.py
- tools/agent/check_arch_boundaries.py
source_symbols:
- execute_headless_simulation
source_queries: []
source_fingerprint: e7ff7621bf71b3272d319032ceb50219bd3b7a644fa13f2c00237f250873107b
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 7f416420a494e1fa4ed9091c7a72984cf4c972ee5925f9235f94c2dd8e86b6bc
prerequisites:
- validation.testing
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: testing
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/validation/debugging/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/validation/debugging/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/validation/debugging/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/validation/debugging/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CONTRIBUTING.md
- path: tests/standalone/README.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/standalone/README.md
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/headless_main.cpp
- path: tools/lua_api/inspect_state.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/inspect_state.py
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_arch_boundaries.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28validation.debugging%29%3A+&body=Document+ID%3A+validation.debugging%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 调试与故障定位：一步步把问题缩到最小

遇到构建报错、测试失败或游戏闪退时，别一上来就盲改代码。先确认问题属于**哪一层**（依赖/配置、模拟逻辑、Lua 脚本、存档还是图形界面），再用下面 3 个现成的小技巧把复现范围缩到最小。

## 1. 三个最常用的定位小技巧

### 技巧 A：用固定种子在无界面模式下稳定复现

不需要一遍遍开图形窗口点鼠标，直接让 `ccb_headless` 用同一颗随机种子跑指定回合数（参数见 `src/session/headless_main.cpp`）：

```sh
./out/build/dev-headless/ccb_headless   --seed 424242   --turns 20   --datadir data   --user-dir /tmp/ccb_debug
```

- `--seed`：固定随机数，确保每次跑出来的世界和事件完全一致。
- `--turns`：推进的回合数；如果只是检查启动和 Mod 加载，换成 `--verify-only` 或 `--check-mods <mod名>`。
- `--user-dir`：指向临时目录，避免污染你平时的真实存档。

### 技巧 B：只读查看存档里的 Lua 状态文件

怀疑 Mod 写坏了持久化数据时，用仓库自带的 `inspect_state.py` 安全查看，它**不会执行 Lua，也不会修改原存档**：

```sh
python3 tools/lua_api/inspect_state.py /tmp/ccb_debug/save/世界名/state.json --limit 20
python3 tools/lua_api/inspect_state.py /tmp/ccb_debug/save/世界名/state.json --mod my_mod --values
```

- `--mod`：只看某一个 Mod 保存的键值。
- `--values`：展开具体数值（注意排查文件过大时，它会自动检查 16 MiB 上限）。

### 技巧 C：单独跑一个崩溃用例，或给纯逻辑加内存检测器

Catch2 集成测试支持只跑单个用例并固定种子：

```sh
./out/build/dev-tests/cata_test-tiles "[playable_mvp]" --rng-seed 424242
```

如果是 `tests/standalone/` 里怀疑有越界或未定义行为，给它单独加上 ASan/UBSan 编跑（参考 `tests/standalone/README.md`）：

```sh
cmake -S tests/standalone -B out/standalone-asan -G Ninja   -DCMAKE_CXX_FLAGS="-fsanitize=address,undefined -fno-omit-frame-pointer"
cmake --build out/standalone-asan && ctest --test-dir out/standalone-asan --output-on-failure
```

## 2. 按故障类型去哪查

| 你看到的现象 | 最可能的原因 | 先看哪里 |
| --- | --- | --- |
| 配置阶段报找不到包或宏错误 | 预设选错、缺少 SDL3/工具链、缓存过旧 | `CMakePresets.json` 与第一个 CMake 报错 |
| `sim_link_probe` 或架构检查报错 | 模拟层误连界面库、头文件越层 | `python3 tools/agent/check_arch_boundaries.py --check` |
| 游戏里出现 Lua 报错弹窗或日志 | 参数拼错、旧句柄失效、字段类型不对 | 游戏内调试控制台的 **Lua Errors** 页签与 `config/debug.log` |
| 读档崩溃或数据对不上 | 存档字段变动、状态文件超限 | `inspect_state.py` 与 `config/debug.log` |
| 黑屏、花屏或着色器报错 | 图形后端驱动不兼容、着色器未编译 | 换 `SDL_GPU_DRIVER=vulkan` 重试，检查着色器文件 |

## 3. 提交 Bug 或求助时带上什么

只要贴齐这 6 项，别人通常一眼就能复现：

1. 当前 Git 提交号、操作系统与使用的预设/编译器；
2. 引发问题的**第一条**原始报错（别只贴最后一行“构建失败”）；
3. 最小复现命令、测试筛选标签与随机种子；
4. 是否启用了图形版、音效、本地化或内存检查器；
5. 如果是 Mod 问题，附带 `mod.lua` / 报错的最小 Lua 片段和 `config/debug.log` 相关段落；
6. 如果是画面或崩溃，先参考[崩溃报告指南](../operations/crash-reports.md)脱敏个人路径后再上传。

## 4. 排查时的两个好习惯

- **先隔离再改**：每次只改一个变量（比如先关第三方 Mod、先切回临时 `--user-dir`），别同时改代码、数据和参数。
- **别把临时调试文件提交进仓库**：`/tmp/ccb_debug`、性能采样、核心转储、临时存档都留在 Git 之外，也**绝对不要**扫描或修改 `obj-lua/`。

相关阅读：[验证快速入门](quickstart.md)、[三层测试金字塔](testing.md)、[Lua 调试与测试](../mods/debugging-and-testing.md)。
