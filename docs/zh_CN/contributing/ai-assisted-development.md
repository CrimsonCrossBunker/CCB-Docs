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
translation_source_fingerprint: f092b72a0dc1c3d4e0fbeaab94329d2117df0fd16e5ebfe6222facec4d1d1ea0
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

# AI 辅助开发

CCB 接受 AI 辅助开发与自动化 PR，但代码评审的对象始终是**最终代码差异、可复现的自动化门禁证据以及人类责任归属**，而不是工具自述的把握程度。无需披露具体模型或提示词，但必须遵守反巨石架构边界与渐进式上下文规范。

## 1. `Responsible human` 责任边界

每个 PR 必须指定一名真实的 **`Responsible human`**（详见 [Responsible human 政策](responsible-human.md)）：

- 理解修改意图、四层架构影响与兼容边界，亲自审阅最终 `git diff`（含派生文件）。
- 对 PR 中声明的构建与测试结果负责，核对外部来源的许可证与署名。
- 回答审阅问题并跟进合入。AI 工具与机器人不得批准自身 PR，也不能替代人类审阅边界。

---

## 2. 三级渐进式 Agent 上下文架构

为避免在大型 C++ 仓库中盲目扫描无关旧文件、`obj-lua/` 缓存或整站全文，CCB 采用按需展开的三级上下文模型：

| 层级 | Token 预算 | 加载入口 | 禁止行为 |
| --- | --- | --- | --- |
| **Level 1：规则与路由** | `< 1k` tokens | 仓库根 `AGENTS.md` + 路径最近的嵌套 `AGENTS.md`（如 `src/AGENTS.md`）+ `ai/project-map.yml` / `ai/task-router.yml` | 禁止跳过目录规则或盲目遍历全仓 |
| **Level 2：按需契约与文档块** | `< 2k` tokens | `data/lua/types/ccb_platform_v1.d.lua`（按符号定位）或按 `doc_id` 检索 `CCB-Docs` 的 `docs/llms.txt` 与 `docs/ai/docs-chunks.jsonl` | 禁止整文件灌入 `llms-full.txt` 或引用退役 `doc/` 正文 |
| **Level 3：窄源切片与 `<3s` 门禁** | `< 800L` 文件窗口 | 用 `rg` 定位 `src/core/`、`src/protocol/`、`src/sim/`、`src/domains/<domain>/` 精确行窗，改后立即运行 `< 3s` 本地门禁与 `tests/standalone/` | 禁止整读巨石代码；严禁扫描或索引 `obj-lua/` 与 `tests/obj-lua/` |

主仓库内置 `tools/agent/build_context_pack.py` 生成受控 token 预算的上下文包：

```sh
python3 tools/agent/build_context_pack.py \
  --task-id repository-navigation \
  --file AGENTS.md \
  --token-limit 2000
```

---

## 3. 决策树：新增功能、修改代码与上游移植

```text
你的变更属于哪一类？
├── 1. 新增游戏内容 / 玩法脚本 / Mod 能力
│   └── 唯一入口：Lua Platform v1 (`require("ccb")`, `*.data.lua` + `main.lua`)
│       ├── 核对 `data/lua/types/ccb_platform_v1.d.lua` 与 Mod API 字典
│       └── 禁止新增 EOC (`effect_on_condition`)、`game.*` 或 Lua v5 兼容层
├── 2. 新增 C++ 引擎机制 / 系统状态 / 协议
│   ├── 跨层数据结构、强句柄或选择协议 ──▶ L0 (`src/core/`, `src/protocol/`)
│   ├── 纯确定性模拟规则、状态或领域逻辑 ──▶ L1 (`src/sim/`, `src/domains/<domain>/`, `src/activities/`)
│   │   ├── 状态传参：(WorldRuntime&, const ContentDatabase&)
│   │   ├── 玩家控制：Character + PlayerSessionState / player_control_registry（禁止 avatar）
│   │   ├── 交互输出：ChoiceSpec / ChoiceSession / CommandDispatcher（零 modal UI）
│   │   └── 序列化与脚本回调：component_schema / component_codec + IScriptHookRegistry
│   └── Lua 绑定 / 会话编排 / 图形前端 ────▶ L2 (`src/scripting/`, `src/session/`) 或 L3 (SDL3/ImGui)
├── 3. 修改既有 C++ 文件或函数
│   └── 预拆分铁律：目标 `.cpp > 650` 行或函数 `> 90` 行时
│       ├── 先抽离高内聚子职责到独立 helper 或 `<domain>_*.cpp`
│       └── 再新增分支（上限：.cpp<=800, .h<=600, 函数<=120, 嵌套<=4）
└── 4. 从上游 (CDDA / CBN) 移植特性
    └── 禁止整块合入数千行巨石 diff
        ├── 先按职责拆分为 `< 800` 行领域文件
        ├── 剥离 `g->` / `get_map()` / `avatar` / 阻塞 `uilist`/`popup` / EOC 钩子
        └── 改写为 `WorldRuntime&`、`ChoiceSpec` 与 Lua Platform v1，保留原作者署名与 commit 范围
```

---

## 4. `tools/agent/` 自动化门禁

| 检查脚本 | 职责与硬性约束 | 关键参数 |
| --- | --- | --- |
| `check_arch_boundaries.py` | 强制 `L0–L3` 单向依赖、`src/` 根目录冻结、模块化 `.cpp` 行数上限，禁止 `L0/L1` 出现 `SDL3`/`curses`/`imgui`/`std::thread`/`g->`/`uilist` | `--check` / `--strict-target` |
| `check_sim_link_wall.py` | 检查 `ccb_sim` 是否存在指向 `legacy_frontends` 或外部 UI 库的未解析符号（`B0 = 0`） | `--obj-dir` / `--link-probe` |
| `check_ui_blocking.py` | 依据 `ai/ui-blocking-budget.json` 审计模拟/领域/Activity 阻塞弹窗（`U1=U2=U3=U5=0`） | `--check` / `--json` |
| `check_include_hygiene.py` | 封装 `clang-include-cleaner`，保护条件编译宏头文件 | `--manifest-only` / `--check` |
| `function_metrics.py` | 统计函数长度、圈复杂度、`item` 方法配额与调用图指标 | `--files` / `--json` |
| `check_refactor_completion.py` | 统一棘轮与验收门禁 | `--wp` / `--phase N` / `--final` |
| `check_docs_impact.py` | 校验 PR `Responsible human` 与分级文档影响字段（`ai/docs-impact.yml`） | `--check-pr-body` |
| `check_fast_gate.py` | 针对改动文件的 `<3s` 模块化快检 | — |

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 tools/agent/check_arch_boundaries.py --check
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_refactor_completion.py --wp
python3 -m unittest discover -s tools/agent -p 'test_*.py'
```

---

## 5. 构建、测试与证据标准

- **构建体系**：`CMake + Ninja + CMakePresets.json` 为主（见 [构建概览](../build/overview.md) 与 [核心开发指南](core-dev-guide.md)）；`Makefile` 仅保留既有 CI 矩阵，`.vcxproj` 通过 `sync_msvc_vcxproj.py` 同步，`CURSES`/`ImTui` 已冻结退役。
- **三层测试金字塔**（见 [测试策略](../validation/testing.md)）：`tests/standalone/`（`< 3s`）→ `ccb_headless` & `.lua` → `cata_test` / `cata_test-tiles`（核心集成）。
- **证据红线**：严禁编造 API 名称、路径、命令或测试通过结论；报告必须列出实际运行的命令与退出码。依据 [文档政策](documentation-policy.md)，新开发者散文维护在 `CCB-Docs`，不得写入主仓 `doc/`。
