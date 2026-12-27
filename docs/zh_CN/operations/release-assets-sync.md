---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: operations.release-assets-sync
title: Android 音效与翻译包发布草稿
language: zh_CN
status: draft
doc_type: how-to
audiences:
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 60
last_human_reviewer: Pending human review
source_paths:
- .github/workflows/release.yml
- .github/workflows/matrix.yml
source_symbols: []
source_queries:
- publish-translations
- Android x64 New UI
- clang++-22
- g++-16
source_fingerprint: 654aa06af56cd828a6c7cbe22d369d4d481f5c289b43000be487cb4abd98de06
authority: build-config
verified_commit: 34200a2ffcdaaf925cf2381bf900d2c753cd1a6c
verified_at: '2026-11-14'
generated: false
generated_by: null
include_in_search: false
include_in_ai_index: false
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 622e271468071ce1e6e6efd8312f46f0eac40b8ab5530edf0241e3a714626f87
prerequisites:
- operations.releases
- platforms.android
depends_on:
- maintenance.releases
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: release
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/operations/release-assets-sync/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/operations/release-assets-sync/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/operations/release-assets-sync/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/operations/release-assets-sync/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/34200a2ffcdaaf925cf2381bf900d2c753cd1a6c
source_urls:
- path: .github/workflows/release.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/34200a2ffcdaaf925cf2381bf900d2c753cd1a6c/.github/workflows/release.yml
- path: .github/workflows/matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/34200a2ffcdaaf925cf2381bf900d2c753cd1a6c/.github/workflows/matrix.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28operations.release-assets-sync%29%3A+&body=Document+ID%3A+operations.release-assets-sync%0ALanguage%3A+zh_CN%0AVerified+commit%3A+34200a2ffcdaaf925cf2381bf900d2c753cd1a6c%0A%0ADescribe+the+documentation+problem%3A%0A
search:
  exclude: true
---

# Android 音效与翻译包发布草稿

CCB #993 新增了独立的翻译压缩包上传步骤，并调整了 Android 音效包配置。目前本地工具检查已覆盖构建矩阵解析和打包命令；Android 实机编译、音频播放以及真实的 Release 上传仍待发版验收。

## 翻译归档如何上传

翻译构建完成后，独立步骤会把名为 `translations` 的构建产物打包为 `ccb-translations-<timestamp>.tar.gz`，再上传到创建发布步骤输出的实际 `tag_name` 上：

- **实验版（`Experimental`）**：使用时间戳标签。
- **候选版（`Candidate`）与稳定版（`Stable`）**：保留对应的版本标签。

这份翻译归档属于附加下载文件，不能替代各平台安装包。重跑流水线时不会覆盖同名归档；若目标文件已存在或上传失败，请检查确切的来源记录、日志与发布页文件状态，不要悄悄替换翻译文件。

## Android 音效包变动

后续的 Android 打包调整移除了实验版发布里 `Android x64`、`Android x64 New UI` 与 `Android x32` 的内置音效包配置。真机播放与包体签名仍需单独验收。

## 回归测试与上游来源

五项本地回归测试覆盖了新增翻译字符串、macOS 别名列占比累加、真实 `tar` 归档以及三种发布渠道的模拟上传。模拟上传只会记录要执行的命令；最终验收仍须核对源码提交哈希、工作流运行记录、全部平台安装包以及发布页上的真实文件。

相关改动适配自 CDDA #88516、#88789、#88791 与 #88836，来源提交均保留原作者与出处。人类责任人（`Responsible human`）：`LYHGLYTX`。

## 构建矩阵备注

CI 构建矩阵以 Clang 14 作为基础编译器，并在 Ubuntu 26.04 上额外检查 Clang 22 和 GCC 16，同时保留 Lua、铁路和高级物品管理专项检查以及 GCC 单编译任务的内存上限，并显式安装所需编译器包。已记录的矩阵检查范围仅覆盖配置解析。
