---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: operations.releases
title: 发布操作
language: zh_CN
status: active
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
- .github/workflows/release-android-bundle.yaml
- build-scripts/generate-release-notes.js
source_symbols: []
source_queries:
- workflow_dispatch
source_fingerprint: f6493023d5b9b72bc226f1eba8dd2b8000a74bef09091168a4622f596702c993
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 3a455b87acbc8bdcd81934278963c069a3202ee55f7b5f151e15222db858d599
prerequisites:
- operations.packaging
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/operations/releases/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/operations/releases/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/operations/releases/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/operations/releases/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: .github/workflows/release.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/release.yml
- path: .github/workflows/release-android-bundle.yaml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/release-android-bundle.yaml
- path: build-scripts/generate-release-notes.js
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/build-scripts/generate-release-notes.js
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28operations.releases%29%3A+&body=Document+ID%3A+operations.releases%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 发版当天执行清单

本页是**实际动手发版时**按顺序执行的检查清单。如果你想了解版本制度、谁有资格审批、什么时候冻结分支以及稳定版和实验版的划分规则，请先看 [发布维护政策](../maintenance/releases.md)。

## 权威工作流

CCB 的发布由 `.github/workflows/release.yml`（推送到 `master` 的相关路径会自动触发实验版，也支持手动选择 `experimental`、`candidate` 或 `stable` 渠道）以及 `.github/workflows/release-android-bundle.yaml`（手动触发生成 Android AAB 预发布包）定义。旧文档 `doc/RELEASE_PROCESS.md` 已不在当前 CCB 源码树中，操作前请直接核对目标提交上的工作流文件。

## 发版执行顺序

1. **确认目标提交与主干状态**：核对本次发版的准确提交哈希和默认分支 CI 结果，确认没有未解决的构建红灯。
2. **确认前置资源作业**：检查 `compile-shaders`、`compose-tilesets` 与 `build-translations` 三个前置作业配置无误；其中 `build-translations` 产物为空或着色器文件缺失时，构建作业必须中止。
3. **只触发需要的渠道与事件**：通过 `workflow_dispatch` 手动发版时核对 `channel` 与 `version` 参数（`candidate` 和 `stable` 必填 `version`）；不要顺手重跑无关的旧提交。
4. **盯紧所有下游作业与发布说明**：
   - `release` 作业会调用 `node build-scripts/generate-release-notes.js` 根据上一标签与目标提交自动生成发布说明，并创建 GitHub Release（`stable` 标为最新，`experimental` / `candidate` 标为预发布版本）。
   - `publish-translations` 会把 `translations` 产物打包成 `ccb-translations-<timestamp>.tar.gz` 上传到对应标签。
   - 监视 `builds` 矩阵里的全部平台任务（Windows、Linux、macOS、Android），并保存运行链接与日志。
5. **发布公告前做最终核对**：逐项比对目标提交哈希、发布说明区间、标签名、校验和、完整产物列表、签名状态以及各平台冒烟测试结果。

## 作业失败或回滚怎么处理

- **创建了发布页面不等于全部安装包成功**：只要有任意下游平台失败，就在说明里明确写出缺失或受影响的包名；通过 PR 修好工作流或输入后重新触发，**不要**在正式版本名下手动上传本机临时打的替代包。
- **需要撤回或修复时优先发新版本**：不要在同一标签下静默替换已发布文件。保留出问题的运行记录、校验和、决策说明与人类责任人（`Responsible human`），再发布一个修正或替代版本。

## 权限与安全红线

- 发布令牌与 Android 签名材料只存放在 GitHub 密钥或受保护环境中，绝不写入仓库或日志。
- 修改工作流、权限范围、签名配置或上传目标前必须经过人工审查。目前部分作业仍带有较宽的 `contents: write` 权限，在仓库设置和实际权限范围核实收紧前，文档不得宣称已实现最小权限原则。

## 发布后核对与归档

从已公开的下载页面拉取最终安装包，分平台做一次冒烟测试（数据、Mod、Lua、翻译、画面与声音、存档读写与升级），并归档配套调试符号表以及与该提交对应的文档和接口快照。
