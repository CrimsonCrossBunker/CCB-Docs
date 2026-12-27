---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: architecture.project-map
title: 项目地图与权威边界
language: zh_CN
status: active
doc_type: explanation
audiences:
- experienced-contributor
- maintainer
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- AGENTS.md
- ai/project-map.yml
- ai/test-matrix.yml
- ai/generated-files.yml
- CMakePresets.json
source_symbols: []
source_queries:
- 'kind: project_map'
- 'kind: test_matrix'
source_fingerprint: 9af7f6cb1b7ed6017fcdf63c5fec7ad9f076118b4455b0c5e89bfefa8e943ee1
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: bdf567583c0f7176a9b73de5d9baf47c3f4ef7567866b54a252806f6044ec2d2
prerequisites:
- home
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- agent-context
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: project-context
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/project-map/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/project-map/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/project-map/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/project-map/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/project-map.yml
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/test-matrix.yml
- path: ai/generated-files.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/generated-files.yml
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.project-map%29%3A+&body=Document+ID%3A+architecture.project-map%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 项目地图与仓库寻路指南

把这页当成仓库的“楼层索引牌”。它只回答三个最实际的问题：**你要改的东西放在哪、哪些目录不要乱动、改完先跑哪组检查。**

如果你只想看最精简的离线说明，直接打开仓库根目录的 `AGENTS.md`；机器读取的路由与测试清单位于 `ai/project-map.yml` 和 `ai/test-matrix.yml`。

## 1. 按“我想做什么”快速找目录

| 你要做的事 | 去哪个目录 | 注意事项 |
| --- | --- | --- |
| 修角色、物品、战斗、地图、载具、合成等玩法 | `src/domains/<领域名>/`（共 19 个领域） | 显式传入 `WorldRuntime&` 或上下文，别用全局变量或弹窗 |
| 改持续多回合的活动（制作、修理、转移物品） | `src/activities/` | 需要玩家确认时走 `ChoiceSession`，别直接弹窗口 |
| 改世界运行时、回合推进或命令分发 | `src/sim/` | 不能引用画面库头文件，需能独立编进测试程序 |
| 改通用状态码或跨层消息格式 | `src/core/`、`src/protocol/` | 保持最底层纯洁，不依赖具体玩法 |
| 给 Lua 增加新接口或修复脚本加载 | `src/scripting/lua_platform/` | 同步更新 `data/lua/types/ccb_platform_v1.d.lua` |
| 改联机同步、输入回放、调试桥接或无头入口 | `src/session/` | 负责连接纯规则层与界面/外部工具 |
| 改窗口绘制、菜单、着色器、输入与音效 | `src/legacy_frontends/` | 传统终端文字界面已冻结退役 |
| 写 Mod 或查 Lua 类型提示 | `data/lua/`、`data/mods/`、`tools/lua_api/` | 新玩法统一写 `require("ccb")`，不再使用 EOC |
| 查引擎底层配置或内置静态 JSON | `data/core/`、`data/json/` | 字体、颜色、键位和兼容静态数据放这里 |
| 写快速单元测试或集成测试 | `tests/standalone/`、`tests/` | 先跑 `< 3` 秒的独立测试，再按需扩大范围 |
| 查构建预设与安卓工程 | `CMakeLists.txt`、`CMakePresets.json`、`android/` | 日常开发以 CMake + Ninja 为准 |
| 查架构检查脚本与项目元数据 | `tools/agent/`、`ai/` | 不要绕过检查，也别手改自动生成的文件 |

## 2. 两条必须守住的禁区

1. **不要往 `src/` 根目录加新文件**：根目录只留入口和构建公共文件（如 `main.cpp`、`item.h`、`version.cpp`、`resource.rc`、`lang_stats.inc`、`prefix.h.in`、`version.cmake`）。新功能一律按职责放进 `src/domains/` 或对应分层目录。
2. **绝对禁止扫描或提交 `obj-lua/` 与 `tests/obj-lua/`**：它们是历史本地编译残留目录，任何搜索、索引、修改或提交操作都必须避开。

## 3. 遇到陌生问题时，4 步找到代码

1. 先记下你看到的现象、Lua 函数名、命令类型或测试名。
2. 用 `rg` 在 `src/domains/<领域名>/`、`src/sim/` 或 `src/scripting/lua_platform/` 里做小范围搜索，不要通读上千行的大文件，也不要扫 `obj-lua/`。
3. 改之前查一下 `ai/generated-files.yml`，确认目标是不是生成器输出；如果是，改源文件再重新生成。
4. 按“独立小测 → 无头校验/Lua 契约 → 完整集成测试”的顺序验证，并跑下面的元数据检查。

## 4. 哪份文件说了算？

本页是导航图，遇到冲突时以源码为准：

- **实际运行行为**：看 `src/` 和 `tests/`。
- **构建与打包规则**：看 `CMakeLists.txt`、`src/CMakeLists.txt`、`CMakePresets.json` 和 `.github/workflows/`（旧 `Makefile` 与 `.vcxproj` 仍用于现有 CI 矩阵任务，见[构建总览](../build/overview.md)）。
- **Lua 与消息格式**：看 `data/lua/types/ccb_platform_v1.d.lua`、`data/lua/reference/ccb_platform_api_v1.json` 和 `src/protocol/`。

## 5. 检查索引和脚本本身是否正常

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 -m unittest discover -s tools/agent -p 'test_*.py'
```

- 第一条检查目录清单、测试矩阵和文档路由是否自洽。
- 第二条运行检查工具自己的单元测试，确保门禁脚本没有被改坏。

<details>
<summary>19 个 `src/domains/` 子目录完整名单</summary>

`camp/`、`character/`、`combat/`、`computer/`、`crafting/`、`creatures/`、`dialogue/`、`game/`、`iexamine/`、`items/`、`iuse/`、`map/`、`missions/`、`movement/`、`npc/`、`savegame/`、`systems/`、`vehicles/`、`worldgen/`。

</details>
