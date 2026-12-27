---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: operations.crash-reports
title: Crash report 与 symbol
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
review_interval_days: 120
last_human_reviewer: Pending human review
source_paths:
- src/domains/systems/crash.h
- src/domains/systems/crash.cpp
- src/domains/systems/debug.cpp
- .github/workflows/msvc-full-features.yml
source_symbols:
- void init_crash_handlers();
source_queries:
- BACKTRACE
source_fingerprint: 656b227f4718ef8a27a4a86af42bdb8974a161ba0e45505c6ae57c673b7f3400
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 75bb2d8de6145bcd1085f77c2f6c94628a8c05632ddb70c2445f80753f060e9a
prerequisites:
- validation.debugging
- platforms.matrix
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: diagnostics
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/operations/crash-reports/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/operations/crash-reports/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/operations/crash-reports/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/operations/crash-reports/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/systems/crash.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/crash.h
- path: src/domains/systems/crash.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/crash.cpp
- path: src/domains/systems/debug.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/debug.cpp
- path: .github/workflows/msvc-full-features.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/msvc-full-features.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28operations.crash-reports%29%3A+&body=Document+ID%3A+operations.crash-reports%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 崩溃日志与问题上报

遇到游戏闪退或报错时，只截一张最后的画面或者说“崩了”通常没法定位问题。一份能帮开发者快速修好的崩溃报告，关键是说明**你运行的是哪一版**，并附上对应的 `debug.log` 和 `crash.log`。

## 去哪里找 `debug.log` 和 `crash.log`

由 `src/domains/systems/path_info.cpp` 和 `src/domains/systems/crash.cpp` 定义，日志统一放在用户配置目录的 `config/` 文件夹下（**便携版**则直接位于游戏解压目录里的 `config\`）：

| 平台 | 日志文件位置 | 额外说明 |
| --- | --- | --- |
| Windows | `%LOCALAPPDATA%\cataclysm-dda\config\debug.log` 与 `crash.log` | 闪退时还会在当前运行目录尝试写入一份 `.core` 内存转储文件 |
| macOS | `~/Library/Application Support/Cataclysm/config/debug.log` 与 `crash.log` | 使用标准用户数据目录 |
| Linux | `~/.cataclysm-dda/config/debug.log` 与 `crash.log` | 若构建启用了 XDG 目录规范，则位于 `$XDG_CONFIG_HOME/cataclysm-dda/`（默认 `~/.config/cataclysm-dda/`） |
| Android | 应用数据目录中的 `config/debug.log` 与 `config/crash.log` | 闪退时会生成 `config/crash.log.prompt`，以便下次启动时弹窗提醒；同时请截取包含进程启动和致命错误段的 `logcat` |

## 上传前先删掉哪些隐私信息

日志、存档和转储文件里可能混着个人隐私。发到公开 Issue 前，请用文本编辑器检查并把下列内容打码或删掉（保留报错本身、调用流程和对象编号即可）：

- 本机用户名和带有个人信息的绝对路径（例如 `C:\Users\你的名字\...` 或 `/home/你的名字/...` 可替换为 `<USER>`）。
- 不想公开的存档名、世界名或自定义笔记内容。
- 网络地址、代理地址、任何令牌或账号凭据、以及不想公开的设备标识。

> 如果必须把完整私人存档或原始内存转储发给维护者排查，请先沟通使用受限的私密渠道，不要默认直接贴进公开 Issue。

## 一份最小可用报告应写清什么

- 准确的 CCB 提交哈希或发布版本链接，以及是不是你自己本地重编的。
- 操作系统版本、处理器架构（或 Android 的 ABI、系统版本与机型）、编译器与构建类型、图形版或无头版（旧 `CURSES` 界面已冻结退役）、SDL3、音效、多语言和调试选项。
- 启用的 Mod 列表、复现步骤、你预期的结果和实际发生的结果。
- 第一条报错及其上下文的 `debug.log` 片段，以及可得的 `crash.log`、调用堆栈、转储文件或 Android `logcat`。
- 开新世界能不能稳定复现，以及是否需要附上存档。

## 开发者侧排查与符号文件

`src/domains/systems/crash.h` 与 `crash.cpp` 负责安装崩溃捕获与堆栈输出（启用 `BACKTRACE` 时生效），`src/domains/systems/debug.cpp` 负责写入 `debug.log`。

- **解析堆栈符号**必须使用与报错程序**同一提交、同一构建配置**编出来的可执行程序、共享库和符号表（如 Windows 的 PDB）；做处理前务必先留存原始地址和原始日志。
- Android 上要区分清楚是 Java 异常、原生崩溃转储、渲染设备丢失、资源复制失败、存储权限问题还是安装签名异常。
- 复现后尽量缩减 Mod 和数据范围，定位到负责的子系统，并在可行时补一条确定性的回归测试。
- PDB、调试符号、转储文件和性能采样文件属于诊断产物，不要提交进源码仓库，应记录校验和、保留期与删除规则。
