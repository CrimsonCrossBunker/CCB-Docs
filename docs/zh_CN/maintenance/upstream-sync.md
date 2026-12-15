---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: maintenance.upstream-sync
title: 上游同步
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
last_human_reviewer: LYHGLYTX
source_paths:
- CONTRIBUTING.md
- GOVERNANCE.md
- AGENTS.md
- SYNC_EXCLUDED_PRS.md
- ai/project-map.yml
source_symbols: []
source_queries: []
source_fingerprint: 2e1ae46f7aabfd7e1c782a78e9bc409c0cd8037cbe40c57a12119790b4800179
authority: governance
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4cfe5388fb159aa80d7f1ff9b0147cf47288766e60ba85f88cacc1fbafd60b83
prerequisites:
- getting-started.experienced-index
depends_on:
- compatibility.save
- compatibility.mods
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
- json-load
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: upstream
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/maintenance/upstream-sync/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/maintenance/upstream-sync/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/maintenance/upstream-sync/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/maintenance/upstream-sync/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CONTRIBUTING.md
- path: GOVERNANCE.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/GOVERNANCE.md
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/AGENTS.md
- path: SYNC_EXCLUDED_PRS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/SYNC_EXCLUDED_PRS.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/project-map.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28maintenance.upstream-sync%29%3A+&body=Document+ID%3A+maintenance.upstream-sync%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 上游同步

CCB 与其他 Cataclysm 系仓库共享历史，但不是镜像。上游 commit 是证据和素材，不能
覆盖 CCB 的运行时权威。

## 修改前记录来源

- 来源仓库、PR/Issue 与精确 commit 范围（同时核对 `SYNC_EXCLUDED_PRS.md`）；
- 原作者和适用许可证；
- 移植理由以及它要解决的 CCB 问题；
- 有意省略或重写的文件与行为（例如上游 EOC 触发器必须改写为 `Lua Platform v1` 钩子或移除）；
- 已知 CCB 分歧与可能冲突区域。

在 commit message 和 PR 中保留署名，不要把多个上游变化压成无法追溯的补丁。

## 检查 CCB 边界

比较静态 JSON 注册、数据 ID、序列化、Mod 加载、`Lua Platform v1`（`require("ccb")`）
公共契约、组件化 `Character` 与平台层划分、UI/input、桌面/Android 配置与测试。
CCB 已移除 EOC 与 Lua v5 API，且源码目录按 `src/domains/`、`src/scripting/lua_platform/`
等子系统重构；切勿直接照搬上游 `avatar` 或 `effect_on_condition` 路径与符号。
查找来源修改之后的上游修复并逐项评估；上游测试通过不能证明 CCB 兼容。

## 验证与记录

先运行能证明目标行为的最小 CCB 测试；涉及共享核心、存档、数据、API 或平台风险时
再扩大。只有为防止未来错误重复移植所必需时才写源码注释；完整分歧解释放在
CCB-Docs 并链接精确来源。

只有来源可审计、最终 CCB diff 已理解、兼容影响明确且 Responsible human 负责时，
移植才达到 ready 状态。
