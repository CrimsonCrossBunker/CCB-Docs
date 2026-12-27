---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: contributing.ai-assisted-development
title: AI 辅助开发
language: zh_CN
status: active
doc_type: explanation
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
- AGENTS.md
- CONTRIBUTING.md
- GOVERNANCE.md
- .github/pull_request_template.md
- ai/project-map.yml
- ai/test-matrix.yml
- ai/task-router.yml
- ai/docs-impact.yml
- tools/agent/check_arch_boundaries.py
- tools/agent/check_ui_blocking.py
- tools/agent/check_refactor_completion.py
- tools/agent/build_context_pack.py
- tools/agent/check_docs_impact.py
- tools/agent/check_fast_gate.py
source_symbols:
- Responsible human
- check_arch_boundaries
- check_ui_blocking
- check_refactor_completion
- build_context_pack
source_queries:
- L1
- Responsible human
source_fingerprint: 3a7d83b62af4d758d567ab5dbecbe3690d906cdfc2b89a8d1670c11fb1811612
authority: governance
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 7e424a21ddbe5963d28f577687933065d48004d47a7d803b08b8698e8e351dee
prerequisites:
- contributing.responsible-human
depends_on:
- contributing.documentation-policy
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- agent-context
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: governance
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/contributing/ai-assisted-development/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/contributing/ai-assisted-development/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/contributing/ai-assisted-development/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/contributing/ai-assisted-development/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CONTRIBUTING.md
- path: GOVERNANCE.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/GOVERNANCE.md
- path: .github/pull_request_template.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/pull_request_template.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/project-map.yml
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/test-matrix.yml
- path: ai/task-router.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/task-router.yml
- path: ai/docs-impact.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/docs-impact.yml
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_arch_boundaries.py
- path: tools/agent/check_ui_blocking.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_ui_blocking.py
- path: tools/agent/check_refactor_completion.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_refactor_completion.py
- path: tools/agent/build_context_pack.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/build_context_pack.py
- path: tools/agent/check_docs_impact.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_docs_impact.py
- path: tools/agent/check_fast_gate.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_fast_gate.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28contributing.ai-assisted-development%29%3A+&body=Document+ID%3A+contributing.ai-assisted-development%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 让 AI 辅助开发 CCB（不违规的 3+1 步）

CCB 欢迎用 AI 帮忙写代码和提 PR。评审只看三件事：**最终 diff 干不干净、自动化门禁过没过、有没有真实人类背书**。不用披露具体模型或提示词，只要让 AI 别乱扫仓库、别写超长文件就行。

---

## 1. 动手前先喂给 AI 的 3 个文件

别让 AI 一上来遍历整个仓库（既浪费上下文，又容易翻到旧代码）。每次开任务只需给它三样东西：

1. **根 `AGENTS.md` + 目标目录最近的嵌套 `AGENTS.md`**（告诉它四层边界和禁区，绝不能碰 `obj-lua/`）。
2. **`ai/project-map.yml` 或 `ai/task-router.yml`**（快速定位该去哪个目录改）。
3. **当前任务需要的窄切片**：改 Lua 就按符号查 `data/lua/types/ccb_platform_v1.d.lua`；查文档就按 `doc_id` 查 `docs/llms.txt` 与 `docs/ai/docs-chunks.jsonl`（别整份塞入 `llms-full.txt`）；改 C++ 用 `rg` 只读 `< 800` 行的相关函数窗。

也可以直接用内置脚本打包受控大小的上下文：

```sh
python3 tools/agent/build_context_pack.py \
  --task-id repository-navigation \
  --file AGENTS.md \
  --token-limit 2000
```

---

## 2. 按改动类型走哪条路？

**改玩法 / 加内容 / 写脚本** — 一律走 **Lua Platform v1**：

```text
新内容或玩法脚本
├─ 核对 data/lua/types/ccb_platform_v1.d.lua 与 Mod API 字典
└─ 禁止新增 EOC / game.* / Lua v5
```

**改 C++ 引擎 / 修 Bug / 移植上游** — 按层放好、先拆再写：

```text
C++ 改动
├─ 跨层协议/强句柄 -> L0 (src/core/, src/protocol/)
├─ 模拟规则/领域逻辑 -> L1 (src/sim/, src/domains/, src/activities/)
├─ Lua 绑定/会话 -> L2 (src/scripting/, src/session/)
└─ 窗口/音频外壳 -> L3 (src/legacy_frontends/)
```

- **预拆分**：目标 `.cpp > 650` 行或函数 `> 90` 行时，先拆 helper 再加新分支（上限 `.cpp <= 800`、`.h <= 600`、函数 `<= 120`、嵌套 `<= 4`）。
- **移植上游（CDDA / CBN）**：不要整块贴几千行文件，先拆小并剥离 `g->`、`get_map()`、`avatar`、阻塞弹窗和 EOC，保留原作者署名和来源 commit 范围。

---

## 3. 改完必跑的 1 串本地检查

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 tools/agent/check_arch_boundaries.py --check
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_refactor_completion.py --wp
python3 -m unittest discover -s tools/agent -p 'test_*.py'
```

其他常用定向脚本：`check_sim_link_wall.py --link-probe`（检查模拟库有没有误连界面库）、`check_include_hygiene.py`（检查头文件冗余）、`function_metrics.py`（检查函数长度与复杂度）、`check_docs_impact.py --check-pr-body`（检查 PR 文档影响字段）、`check_fast_gate.py`（不到 3 秒检查改动文件）。

---

## 4. 人类把关底线

- 每个 PR 必须填真实人类 **`Responsible human`**（见 [Responsible human 政策](responsible-human.md)），AI 工具不能替代审阅或自批 PR。
- 严禁编造 API 名称、路径或测试结果；只报实际跑过的命令、退出码和跳过项。
- 新说明性文档写在 `CCB-Docs`，不要写进主仓 `doc/`（见 [文档政策](documentation-policy.md)）。
- 构建主入口是 `CMake + Ninja + CMakePresets.json`，测试按三层金字塔从小到大跑（见 [核心开发指南](core-dev-guide.md) 与 [测试策略](../validation/testing.md)）。
