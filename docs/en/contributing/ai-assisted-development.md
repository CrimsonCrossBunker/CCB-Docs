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

# AI-Assisted Development in CCB (3+1 Simple Steps)

CCB welcomes AI-assisted coding and automated PRs. Reviews judge only **the final diff, reproducible gate output, and a real human owner**—not which model or prompt you used. Just keep the AI scoped so it doesn't scan stale files or grow monoliths.

---

## 1. Feed the AI These 3 Things First

Don't let an agent crawl the whole repo (slow, noisy, and easy to pull in retired APIs). Give it:

1. **Root `AGENTS.md` + the nearest nested `AGENTS.md`** (four-layer rules and forbidden paths—never touch `obj-lua/`).
2. **`ai/project-map.yml` or `ai/task-router.yml`** (points straight to the right folder).
3. **Narrow task slices**: look up Lua symbols in `data/lua/types/ccb_platform_v1.d.lua`, pull docs by `doc_id` from `docs/llms.txt` and `docs/ai/docs-chunks.jsonl` (skip giant `llms-full.txt`), and use `rg` to read `< 800`-line C++ windows.

Or generate a budget-capped context pack:

```sh
python3 tools/agent/build_context_pack.py \
  --task-id repository-navigation \
  --file AGENTS.md \
  --token-limit 2000
```

---

## 2. Which Path Fits Your Change?

**Gameplay / content / scripts** — always use **Lua Platform v1**:

```text
New content or script
├─ Check data/lua/types/ccb_platform_v1.d.lua & Mod API Dictionary
└─ Never add EOC / game.* / Lua v5
```

**C++ engine / bug fixes / upstream ports** — pick the layer and split first:

```text
C++ change
├─ Shared types / handles -> L0 (src/core/, src/protocol/)
├─ Sim rules / domain logic -> L1 (src/sim/, src/domains/, src/activities/)
├─ Lua bindings / session -> L2 (src/scripting/, src/session/)
└─ Window / audio shell -> L3 (src/legacy_frontends/)
```

- **Split first**: before extending a `.cpp > 650L` or function `> 90L`, extract cohesive helpers (caps: `.cpp <= 800L`, `.h <= 600L`, function `<= 120L`, nesting `<= 4`).
- **Upstream ports (CDDA / CBN)**: don't drop multi-thousand-line files in whole—split them first, strip `g->`, `get_map()`, `avatar`, blocking popups, and EOC, and keep attribution + commit ranges.

---

## 3. Run This One Local Check Set After Editing

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 tools/agent/check_arch_boundaries.py --check
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_refactor_completion.py --wp
python3 -m unittest discover -s tools/agent -p 'test_*.py'
```

Handy extras: `check_sim_link_wall.py --link-probe` (sim UI-symbol check), `check_include_hygiene.py` (unused headers), `function_metrics.py` (function length/complexity), `check_docs_impact.py --check-pr-body` (PR docs fields), and `check_fast_gate.py` (`< 3s` check on touched files).

---

## 4. Human Accountability

- Every PR requires a real human **`Responsible human`** (see [Responsible Human](responsible-human.md)). AI tools cannot review or approve their own PRs.
- Never invent API names, paths, or test passes; report only commands actually run, exit codes, and skipped scopes.
- Write new prose in `CCB-Docs`, never in main-repo `doc/` (see [Documentation Policy](documentation-policy.md)).
- Use `CMake + Ninja + CMakePresets.json` and the 3-tier test pyramid (see [Core Dev Guide](core-dev-guide.md) and [Testing Strategy](../validation/testing.md)).
