---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: maintenance.releases
title: 发布维护
language: zh_CN
status: active
doc_type: how-to
audiences:
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- CONTRIBUTING.md
- .github/workflows/release.yml
- .github/workflows/release-android-bundle.yaml
source_symbols: []
source_queries: []
source_fingerprint: 89da7f9720692cc84c3d5f9bdcee07cd2f93831a3973450f9c8d6112516399b5
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 063bb177f907be9bd2392a30e66d60564dfabc558387e0ca3aa51b765970c43d
prerequisites:
- platforms.matrix
- validation.testing
depends_on:
- governance.security-license
redirect_from: []
supersedes:
- legacy.doc-release-diff
- legacy.doc-release-process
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/maintenance/releases/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/maintenance/releases/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/maintenance/releases/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/maintenance/releases/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CONTRIBUTING.md
- path: .github/workflows/release.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/release.yml
- path: .github/workflows/release-android-bundle.yaml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/release-android-bundle.yaml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28maintenance.releases%29%3A+&body=Document+ID%3A+maintenance.releases%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 发布维护政策

本页规定 CCB 发版的**制度与审批边界**——也就是谁来审批、三条发布渠道怎么划分、什么时候冻结改动、哪些风险必须审查。**发版当天具体的点击和核对步骤**请直接看 [发版当天执行清单](../operations/releases.md)。

CCB 的发布规则以当前仓库的 `.github/workflows/release.yml`、`release-android-bundle.yaml` 和治理文件为准，不能照搬早期上游清单；历史发版说明在每条命令重新确认前只能当参考。

## 三条发布渠道怎么划分

| 渠道 | 触发与标签格式 | 面向谁与发布定位 |
| --- | --- | --- |
| 实验版（`experimental`） | 推送到 `master` 相关路径自动触发，或手动触发；标签为时间戳 | 跟进最新主干改动，标记为预发布版本，方便抢先测试 |
| 候选版（`candidate`） | 仅手动触发并填写基础版本号；标签为 `<版本>-Candidate-<时间戳>` | 冻结新功能后的测试版，仍标记为预发布版本，只收关键修复 |
| 稳定版（`stable`） | 仅手动触发并填写基础版本号；标签为 `<版本>` | 面向多数玩家的正式版，标记为最新发布 |

## 谁能审批与冻结规则

- **责任人审批**：每次正式发版及高风险工作流调整都必须由真实的人类责任人（`Responsible human`）审阅并确认，当前已核验的维护者记录在 `OWNERSHIP.md`；机器人和自动化脚本不能替代人类审批。
- **冻结分支**：准备候选版或稳定版时，确定准确的源码提交与版本号后不再合入无关新特性，只接收已验证的崩溃、存档损坏或安全修复。
- **凭据保护**：签名密钥和发布令牌必须留在受保护的环境中，绝不写入仓库文件或运行日志。

## 发版前的风险审查范围

发布候选版或稳定版前，维护者必须逐项确认：

- 目标平台和功能组合的默认分支检查已稳定通过。
- 存档兼容、游戏数据、Lua 公共接口、Mod 加载、翻译、打包与安全影响都已审查清楚。
- 第三方许可证、署名声明和发布说明来源核对无误。
- 文档和接口快照从**同一个源码提交**生成，避免文档和实机版本对不上。

## 产物记录与发布后责任

每个发布文件都要记录平台、架构或 ABI、构建类型、功能开关、源码提交、工作流运行记录、校验和以及签名状态。Android 包、Windows 包和 Linux 包必须分别验证，不能拿一个平台的通过代替另一个平台。

大型 Doxygen 文档、编译数据库、索引、性能采样和调试符号表统一作为 CI 或发布产物保管，不提交进源码仓库；保留与备份方案必须做过**恢复演练**，不能只看上传有没有绿灯。

发版后要同步公开说明、接口变更、已知兼容问题、文档快照与回滚或热修路径；如果某平台打包失败或部分缺失，必须如实写明，**绝不在同一版本标签下悄悄替换文件**。
