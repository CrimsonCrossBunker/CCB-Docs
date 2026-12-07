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
source_symbols:
- Responsible human
- check_arch_boundaries
- check_ui_blocking
- check_refactor_completion
- build_context_pack
source_queries:
- L1
- Responsible human
source_fingerprint: de549328fb45227c53e8964a26657f17d98fbb2f5eef705ad7f2fd0d6a62e3e9
authority: governance
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: e9180171841f21166fc87a436258413f03e5678a0bd50fd03719a6153274d9dd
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/AGENTS.md
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CONTRIBUTING.md
- path: GOVERNANCE.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/GOVERNANCE.md
- path: .github/pull_request_template.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/.github/pull_request_template.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/project-map.yml
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/test-matrix.yml
- path: ai/task-router.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/task-router.yml
- path: ai/docs-impact.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/docs-impact.yml
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_arch_boundaries.py
- path: tools/agent/check_ui_blocking.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_ui_blocking.py
- path: tools/agent/check_refactor_completion.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_refactor_completion.py
- path: tools/agent/build_context_pack.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/build_context_pack.py
- path: tools/agent/check_docs_impact.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_docs_impact.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28contributing.ai-assisted-development%29%3A+&body=Document+ID%3A+contributing.ai-assisted-development%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# AI 辅助开发

CCB 接受 AI 辅助开发与自动化 PR，但代码合入的评审对象始终是**最终代码差异、可复现的自动化门禁证据以及人类责任归属**，而不是工具自我解释的自信程度。无需披露具体模型或提示词，但必须遵守反巨石架构边界与渐进式上下文规范。

## 1. Responsible human 责任边界

每个 PR 必须指定一名真实的 **Responsible human**（详见 [Responsible human 政策](responsible-human.md)）：

- 理解修改意图、四层架构影响与兼容边界，亲自审阅最终 `git diff`（包含派生文件）。
- 对 PR 中声明的构建与测试结果负责，核对外部来源的许可证与署名。
- 回答审阅问题并跟进合入。AI 工具与机器人不得批准自身 PR，也不能替代人类审阅边界。

---

## 2. 三级渐进式 Agent 上下文架构（3-Level Progressive Context）

为防止模型在大型 C++ 代码库中盲目扫描旧文件、`obj-lua/` 缓存或全量文档，CCB 采用严格分层、按需展开的上下文加载模型：

| 层级 | Token 预算 | 加载入口 | 禁止行为 |
| --- | --- | --- | --- |
| **Level 1：规则与路由** | `< 1k` tokens | 仓库根 `AGENTS.md` + 路径最近的嵌套 `AGENTS.md`（如 `src/AGENTS.md`）+ `ai/project-map.yml` / `ai/task-router.yml` | 禁止跳过目录规则或直接遍历整个仓库树 |
| **Level 2：按需契约与文档块** | `< 2k` tokens | `data/lua/types/ccb_platform_v1.d.lua`（按命名空间/符号定位）或按 `doc_id` 检索 `CCB-Docs` 的 `docs/llms.txt` 与 `docs/ai/docs-chunks.jsonl` | 禁止整文件灌入 `llms-full.txt` 或引用已退役的 `doc/` 旧正文 |
| **Level 3：窄源切片与 `<3s` 门禁** | 按文件 `< 800` 行窗口 | 用 `rg` 定位 `src/core/`、`src/protocol/`、`src/sim/`、`src/domains/<domain>/` 精确符号与行窗，改动后立刻执行 `< 3s` 本地 `tools/agent/` 静态门禁与 `tests/standalone/` | 禁止整文件读取巨石代码、禁止扫描或索引 `obj-lua/` 与 `tests/obj-lua/` |

主仓库内置 `tools/agent/build_context_pack.py`，可根据任务关键词或文件路径在固定 Token 上限内打包受控上下文：

```sh
python3 tools/agent/build_context_pack.py \
  --task-id repository-navigation \
  --file AGENTS.md \
  --token-limit 2000
```

---

## 3. 决策树：新增功能、修改代码与上游移植

在动手写第一行代码前，必须沿以下决策树确定落点与边界：

```text
你的变更属于哪一类？
├── 1. 新增游戏内容 / 玩法脚本 / Mod 能力
│   └── 唯一入口：Lua Platform v1 (`require("ccb")`, `*.data.lua` + `main.lua`)
│       ├── 查 `data/lua/types/ccb_platform_v1.d.lua` 与 Platform v1 参考手册
│       └── 禁止新增 EOC (`effect_on_condition`)、`game.*` 或 Lua v5 兼容层
├── 2. 新增 C++ 引擎机制 / 系统状态 / 协议
│   ├── 跨层数据结构、强句柄或选择协议 ──▶ L0 (`src/core/`, `src/protocol/`)
│   ├── 纯确定性模拟规则、状态或领域逻辑 ──▶ L1 (`src/sim/`, `src/domains/<domain>/`, `src/activities/`)
│   │   ├── 状态传参：(WorldRuntime&, const ContentDatabase&)
│   │   ├── 玩家控制：Character + PlayerSessionState / player_control_registry（禁止 avatar）
│   │   ├── 交互输出：ChoiceSpec / ChoiceSession / CommandDispatcher（零 modal UI）
│   │   ├── 序列化与脚本回调：component_schema / component_codec + IScriptHookRegistry
│   └── Lua 绑定 / 会话编排 / 图形前端 ────▶ L2 (`src/scripting/`, `src/session/`) 或 L3 (SDL3/ImGui)
├── 3. 修改既有 C++ 文件或函数
│   └── 执行【预拆分铁律】：若目标 `.cpp > 650` 行或函数 `> 90` 行
│       ├── 先抽离高内聚子职责到独立 helper 或 `<domain>_*.cpp`
│       └── 再新增分支，严禁在超大文件/函数上继续叠逻辑（硬上限：.cpp<=800, .h<=600, 函数<=120, 嵌套<=4）
└── 4. 从上游 (CDDA / CBN) 移植特性
    └── 严禁整块合入数千行巨石 diff！
        ├── 先按职责拆分为 `< 800` 行的领域模块文件
        ├── 剥离 `g->` / `get_map()` / `avatar` / 阻塞式 `uilist`/`popup` / EOC 钩子
        └── 替换为 `WorldRuntime&`、`ChoiceSpec` 与 Lua Platform v1，并保留原始作者署名与 commit 来源
```

---

## 4. `tools/agent/` 反巨石与架构门禁

CCB 主仓库在 `tools/agent/` 提供本地可执行、`<= 3s` 级快速反馈的架构与防退化门禁：

| 检查脚本 | 职责与硬性约束 | 关键参数 |
| --- | --- | --- |
| `check_arch_boundaries.py` | 强制 `L0–L3` 单向依赖、`src/` 根目录冻结、模块化 `.cpp` 行数（800 软上限 / 1000 硬上限），禁止在 `L0/L1` 出现 `SDL3`/`curses`/`imgui`/`std::thread`/`g->`/`uilist` | `--check` / `--strict-target` |
| `check_sim_link_wall.py` | 检查纯模拟静态库 `ccb_sim` 是否存在指向 `legacy_frontends` 或外部 UI 库的未解析符号（`B0 = 0` 隔离墙） | `--obj-dir` / `--link-probe` |
| `check_ui_blocking.py` | 依据 `ai/ui-blocking-budget.json` 审计核心模拟/领域/Activity 文件中的阻塞式弹窗与 `try_headless_*` 退化（目标 `U1=U2=U3=U5=0`） | `--check` / `--json` |
| `check_include_hygiene.py` | 封装 `clang-include-cleaner`，同时按 `ai/refactor/include-cleaner-protected.yml` 保护条件编译宏头文件（`TILES`、`SDL_SOUND`、`_WIN32`、`__ANDROID__`、`LOCALIZE`） | `--manifest-only` / `--check` |
| `function_metrics.py` | 统计函数体长度（`F1>=300`、`F2>=150`）、圈复杂度、`item` 类方法配额、物品类型分派链及 `U1/U4/U5/V1` 调用图 | `--files` / `--json` |
| `check_refactor_completion.py` | 统一棘轮与验收门禁，检查 `S1..S3`、`F1..F2`、`H1`、`G1..G4`、`U1..U5`、`T1..T3`、`D1..D5`、`B0..B2`、`K1`、`R1` | `--wp` / `--phase N` / `--final` |
| `check_docs_impact.py` | 校验 PR 模板中的 `Responsible human` 与分级文档影响字段（`ai/docs-impact.yml`） | `--check-pr-body` |

运行本地门禁与元数据单元测试：

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 tools/agent/check_arch_boundaries.py --check
python3 tools/agent/check_ui_blocking.py --check
python3 -m unittest discover -s tools/agent -p 'test_*.py'
```

---

## 5. 构建唯一权威、三层测试金字塔与证据标准

- **唯一构建权威**：`CMake + Ninja + CMakePresets.json`（参见 [构建概览](../build/overview.md) 与 [核心开发指南](core-dev-guide.md)），主产物为 `cataclysm-tiles`、`ccb_headless`、`ccb_sim` 与 `tests/standalone/`；旧 `Makefile` / `.vcxproj` 与 `CURSES`/`ImTui` 已冻结退役。
- **三层快速测试金字塔**（按 `ai/test-matrix.yml` 路由，详见 [测试策略](../validation/testing.md)）：
  1. **Tier 1 (`tests/standalone/`, `< 3s`)**：纯 `L0`/`L1` 逻辑、`ChoiceSpec`、`component_codec` 与 `sim_link_probe`；
  2. **Tier 2 (`ccb_headless` & `.lua`)**：无 UI 确定性种子推演（`--seed` / `--turns` / `--verify-only`）与 Lua Platform v1 契约测试（Lua 改动 `0s` C++ 重编）；
  3. **Tier 3 (`cata_test` / `cata_test-tiles`)**：仅用于核心跨域集成与存档往返验证。
- **证据红线**：不得编造 API 名称、路径、命令或测试通过结论；报告必须列出实际运行的命令与作用域。依据 [文档政策](documentation-policy.md)，新开发者文档统一维护在 `CCB-Docs` 并经单向同步脚本刷新，不得在主仓库 `doc/` 新增散文。
