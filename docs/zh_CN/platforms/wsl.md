---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: platforms.wsl
title: WSL 开发
language: zh_CN
status: active
doc_type: how-to
audiences:
- new-contributor
- experienced-contributor
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: Pending human review
source_paths:
- Makefile
- CMakePresets.json
source_symbols: []
source_queries:
- linux-x64
source_fingerprint: 9a8abffbdef9f25d50bbef9af6ff6d82e4db81bb331dfdd5f13b4ec4c5c4faf7
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: d3d8a9a666004ccaad0cd25b3fff36587f75e700fc01597b04e315103e4cfca9
prerequisites:
- platforms.linux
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
risk_group: platforms-wsl
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/wsl/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/wsl/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/wsl/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/wsl/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: Makefile
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/Makefile
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28platforms.wsl%29%3A+&body=Document+ID%3A+platforms.wsl%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# WSL2 编译指南：在 Windows 上跑 Linux 开发流程

WSL2 是在 Windows 里运行 Linux 工具链的便捷方式，特别适合快速编跑 Linux 无界面模拟和测试。不过请记住：**WSL 里编出的是 Linux 程序**，它不能替代原生 Windows 的 MSVC/MSYS2 打包、DLL 查找和控制台输入测试。

## 1. 先选对代码存放位置

**把代码仓库放在 WSL 自己的 Linux 文件系统里（例如 `~/dev/CCB`），千万别放在 `/mnt/c/...` 下！**

挂载的 Windows 盘读写小文件非常慢，还容易出现大小写、文件权限位和换行符（CRLF）带来的怪问题。汇报构建结果时，请注明仓库是在 Linux 目录还是 `/mnt/c` 下。

## 2. 三步配置、编译与测试

在 WSL 里统一使用 **Linux 预设**（不要误用 `windows-*` 预设）：

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset dev-headless && cmake --build --preset dev-headless
cmake --preset dev-fast && cmake --build --preset dev-fast
```

只想跑纯逻辑测试时，直接构建并运行独立测试目录：

```sh
# validation: cpp-tests
cmake -S tests/standalone -B out/standalone -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build out/standalone && ctest --test-dir out/standalone --output-on-failure
```

## 3. 图形启动与常见问题

- **开画面和声音（WSLg）**：`ccb_headless` 通过不代表画面和声音正常。想验证图形版，需另外说明 Windows 版本、WSL 版本、WSLg 图形/音频集成状态、显卡驱动路径和 SDL3 版本。
- **汇报时写明**：Windows 与 WSL 版本、Linux 发行版、代码所在目录类型、编译器、预设名，以及“只在 WSL 里测试”。
- **常见故障**：
  - 编译奇慢：多半把代码放进了 `/mnt/c`。
  - 命令找错：Windows 的同名工具混进了 `PATH` 前面。
  - 脚本报 `\r` 错误：文件被改成了 CRLF 换行符，用 Git 检查换行符和可执行权限位。
  - 图形/音频打不开或内存不足：怀疑是 WSL 集成问题时，先在原生 Linux 自动化构建里对比复现。
