---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: contributing.ai-assisted-development
title: AI-assisted development
language: en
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/contributing/ai-assisted-development/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28contributing.ai-assisted-development%29%3A+&body=Document+ID%3A+contributing.ai-assisted-development%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# AI-assisted development

CCB accepts AI-assisted contributions and automated pull requests, but review evaluates the **final diff, reproducible gate evidence, and human accountability**—never a tool's stated confidence. Model or prompt disclosure is optional; obeying anti-monolith boundaries and progressive context rules is mandatory.

## 1. The `Responsible human` Boundary

Every pull request must name a real **`Responsible human`** (see [Responsible human](responsible-human.md)):

- Understand the change, its four-layer impact, and compatibility boundaries, and review the full final `git diff` (including generated files).
- Own every reported build and test result, and verify licenses and external provenance.
- Answer review questions through merge or closure. AI agents and bots may never approve their own PRs or satisfy human review.

---

## 2. 3-Level Progressive Agent Context Architecture

To prevent wasted context on legacy files, `obj-lua/` caches, or monolithic dumps, CCB uses staged, demand-loaded context:

| Level | Token Budget | Entry Point | Prohibited Actions |
| --- | --- | --- | --- |
| **Level 1: Rules & Routing** | `< 1k` tokens | Root `AGENTS.md` + nearest nested `AGENTS.md` (`src/AGENTS.md`, etc.) + `ai/project-map.yml` / `ai/task-router.yml` | Never skip nested rules or walk the full repo blindly |
| **Level 2: Contracts & `doc_id` Chunks** | `< 2k` tokens | Targeted slices of `data/lua/types/ccb_platform_v1.d.lua`, or `CCB-Docs` `docs/llms.txt` & `docs/ai/docs-chunks.jsonl` indexed by `doc_id` | Never bulk-load `llms-full.txt` or cite retired `doc/` prose |
| **Level 3: Narrow Domain Slice & `<3s` Gates** | `< 800L` slices | `rg` lookup into modular `src/core/`, `src/protocol/`, `src/sim/`, `src/domains/<domain>/`, verified immediately via `< 3s` gates & `tests/standalone/` | Never read whole legacy monoliths; never scan or index `obj-lua/` or `tests/obj-lua/` |

The main repository ships `tools/agent/build_context_pack.py` to build token-bounded context packs from tracked metadata:

```sh
python3 tools/agent/build_context_pack.py \
  --task-id repository-navigation \
  --file AGENTS.md \
  --token-limit 2000
```

---

## 3. Decision Tree: New Features, Modifications & Upstream Ports

```text
What kind of change are you making?
├── 1. New gameplay content / scripted behaviour / Mod feature
│   └── Sole entry: Lua Platform v1 (`require("ccb")`, `*.data.lua` + `main.lua`)
│       ├── Verify symbols in `data/lua/types/ccb_platform_v1.d.lua` & Mod API Dictionary
│       └── Never add EOC (`effect_on_condition`), `game.*`, or Lua v5 surfaces
├── 2. New C++ engine mechanic / state / protocol
│   ├── Cross-layer structs, handles, or choice specs ──▶ L0 (`src/core/`, `src/protocol/`)
│   ├── Pure deterministic rules or domain logic ───────▶ L1 (`src/sim/`, `src/domains/<domain>/`, `src/activities/`)
│   │   ├── Signature: `(WorldRuntime&, const ContentDatabase&)`
│   │   ├── Player state: `Character` + `PlayerSessionState` / `player_control_registry` (no `avatar`)
│   │   ├── Interaction: `ChoiceSpec` / `ChoiceSession` / `CommandDispatcher` (zero modal UI)
│   │   └── Codec & callbacks: `component_schema` / `component_codec` + `IScriptHookRegistry`
│   └── Lua bindings / session orchestration / UI ─────▶ L2 (`src/scripting/`, `src/session/`) or L3 (SDL3/ImGui)
├── 3. Modifying an existing C++ file or function
│   └── Pre-Split Iron Law: if `.cpp > 650` lines or function `> 90` lines
│       ├── Split a cohesive sub-responsibility into a helper or `<domain>_*.cpp` FIRST
│       └── Then add branches (caps: `.cpp<=800`, `.h<=600`, func `<=120`, depth `<=4`)
└── 4. Porting an upstream feature (CDDA / CBN)
    └── Multi-thousand-line monolith merges are forbidden
        ├── Decompose into `< 800L` domain files before integrating
        ├── Strip `g->` / `get_map()` / `avatar` / blocking `uilist`/`popup` / EOC hooks
        └── Port to `WorldRuntime&`, `ChoiceSpec`, and Lua Platform v1; preserve attribution & commit range
```

---

## 4. `tools/agent/` Automated Gates

| Script | Responsibility & Hard Constraints | Key Flags |
| --- | --- | --- |
| `check_arch_boundaries.py` | Enforces `L0–L3` unidirectional includes, `src/` root freeze, modular file line caps, and bans `SDL3`/`curses`/`imgui`/`std::thread`/`g->`/`uilist` in `L0/L1` | `--check` / `--strict-target` |
| `check_sim_link_wall.py` | Checks `ccb_sim` for unresolved references into `legacy_frontends` or UI libs (`B0 = 0`) | `--obj-dir` / `--link-probe` |
| `check_ui_blocking.py` | Audits simulation/domain/activity files against `ai/ui-blocking-budget.json` (`U1=U2=U3=U5=0`) | `--check` / `--json` |
| `check_include_hygiene.py` | Wraps `clang-include-cleaner` while protecting conditional headers | `--manifest-only` / `--check` |
| `function_metrics.py` | Reports function lengths, cyclomatic complexity, `item` method counts, and callgraphs | `--files` / `--json` |
| `check_refactor_completion.py` | Unified ratchet gate | `--wp` / `--phase N` / `--final` |
| `check_docs_impact.py` | Enforces `Responsible human` and `ai/docs-impact.yml` PR fields | `--check-pr-body` |
| `check_fast_gate.py` | `<3s` changed-file modular rule check | — |

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 tools/agent/check_arch_boundaries.py --check
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_refactor_completion.py --wp
python3 -m unittest discover -s tools/agent -p 'test_*.py'
```

---

## 5. Build, Testing & Evidence Standards

- **Build authority**: `CMake + Ninja + CMakePresets.json` primary (see [Building CCB](../build/overview.md) and [Core Development Guide](core-dev-guide.md)); legacy `Makefile` remains for existing CI matrix jobs, `.vcxproj` syncs via `sync_msvc_vcxproj.py`, and `CURSES`/`ImTui` are frozen/retired.
- **3-tier testing pyramid** (see [Testing Strategy](../validation/testing.md)): `tests/standalone/` (`< 3s`) → `ccb_headless` & `.lua` → `cata_test` / `cata_test-tiles` (core integration).
- **Evidence standards**: Never fabricate APIs, paths, commands, test results, or reviewer approvals. Report exact executed commands and exit codes. Per [Documentation Policy](documentation-policy.md), new prose lives in `CCB-Docs`, never under main-repo `doc/`.
