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
source_fingerprint: 96512f0a6aa435da8283f78229c63cac9b8d12f72b5622331e8ca95a9a2bc427
authority: governance
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 5020453daaafbbaacea38c18351967f23e2cbc5c06aa7338069d1e2db8a419bf
prerequisites:
- getting-started.experienced-index
depends_on: []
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CONTRIBUTING.md
- path: GOVERNANCE.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/GOVERNANCE.md
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: SYNC_EXCLUDED_PRS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/SYNC_EXCLUDED_PRS.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/project-map.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28maintenance.upstream-sync%29%3A+&body=Document+ID%3A+maintenance.upstream-sync%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 上游同步 5 步检查表

CCB 与其他大灾变系仓库共享历史，但**不是**镜像仓库。上游提交只能当成参考素材和证据，不能直接覆盖 CCB 自己的架构规则和运行行为。

## 1. 先查排除清单，避免重复踩坑

动手搬运前，先打开 `SYNC_EXCLUDED_PRS.md`，确认目标 PR 没有被列为“设计冲突已剔除”或“已回退”（例如与 CCB 充能与容器模型冲突的去 `charges` 系列，以及涉及已移除 `SDL2` 切换或冲突 `Limb_WIP` 结构的 PR）。

## 2. 提前记清来源与原作者

开改前在 PR 说明和提交信息里记齐：

- 来源仓库、PR 或 Issue 编号，以及准确的提交范围。
- 原作者姓名、适用许可证以及搬运理由（解决 CCB 的什么问题）。
- 哪些文件或行为被有意跳过或改写，以及已知的 CCB 差异与潜在冲突区。

不要把好几个不相关的上游改动压成一个查不到来源的大补丁。

## 3. 按 CCB 规范拆分文件并剥离禁用写法

- **控制单文件体积**：遇到上游几千行的单体大文件，先按职责拆进 `src/domains/`、`src/scripting/lua_platform/` 等对应子目录，保持每个文件低于 `800` 行，切勿整块原样搬进来。
- **剥离禁用依赖**：去掉模拟层里的 `g->`、`get_map()`、`get_avatar()` 和阻塞弹窗（如 `uilist`/`popup`）；把上游的 EOC 触发器（`effect_on_condition`）和退役的旧 Lua 接口全部去掉或改写成 `require("ccb")`（Lua Platform v1）钩子；涉及联机或回放的路径必须改用可回放的 `ChoiceSpec`。
- **检查共享边界**：逐项核对静态 JSON 注册、数据编号、存档序列化、Mod 加载、界面/输入层以及桌面和 Android 构建配置；同时顺手查一下来源提交之后上游有没有补过后续修复。

## 4. 跑 CCB 验证，别只看上游绿灯

上游测试通过不代表在 CCB 上能正常工作。先跑 JSON 契约检查和与改动直接相关的最小测试；涉及共享核心、存档、公共接口或跨平台风险时再扩大范围：

```sh
# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

```sh
# validation: cpp-tests
ctest --test-dir out/build/dev-headless --output-on-failure
./out/build/dev-tests/cata_test-tiles "<受影响的标签>" --rng-seed 20261207
```

## 5. 保留署名、说明分歧并由责任人确认

- 在提交历史与 PR 说明里保留原作者署名与来源链接。
- 源码注释只写“防止以后误重复移植”所必需的提示；完整的差异说明放在 CCB-Docs 并附上精确来源。
- 只有当来源可追溯、最终差异已看懂、兼容性影响讲清，并且有人类责任人（`Responsible human`）签字担责时，这次移植才算准备好合并。
