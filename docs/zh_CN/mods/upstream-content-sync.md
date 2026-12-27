---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.upstream-content-sync
title: 核心与随附 Mod 数据同步草稿
language: zh_CN
status: draft
doc_type: reference
audiences:
- experienced-contributor
- maintainer
- mod-author
- api-user
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- data/json/mapgen/netherum/labyrinth_earth.json
- data/json/region_settings/region_settings/regional_map_settings.json
- data/mods/MindOverMatter/dimensions/shoggothed_world/region_settings.json
- data/upstream-changelog-20260921-20260928.txt
source_symbols: []
source_queries: []
source_fingerprint: 529cab08c982dc2364c967e7c0b522069ff08879567eea35c94192ec07069d63
authority: api-contract
verified_commit: 2c73fb184dc65321ffd1a10c8359949ac63e1205
verified_at: '2026-11-14'
generated: false
generated_by: null
include_in_search: false
include_in_ai_index: false
translation_status: current
translation_stale_since: null
translation_source_fingerprint: f0135e5de710f78493320734284f16ad90950421871700282e5f547cb848f923
prerequisites: []
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- lua-contract
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/upstream-content-sync/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/upstream-content-sync/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/upstream-content-sync/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/upstream-content-sync/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/2c73fb184dc65321ffd1a10c8359949ac63e1205
source_urls:
- path: data/json/mapgen/netherum/labyrinth_earth.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/data/json/mapgen/netherum/labyrinth_earth.json
- path: data/json/region_settings/region_settings/regional_map_settings.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/data/json/region_settings/region_settings/regional_map_settings.json
- path: data/mods/MindOverMatter/dimensions/shoggothed_world/region_settings.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/data/mods/MindOverMatter/dimensions/shoggothed_world/region_settings.json
- path: data/upstream-changelog-20260921-20260928.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/data/upstream-changelog-20260921-20260928.txt
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.upstream-content-sync%29%3A+&body=Document+ID%3A+mods.upstream-content-sync%0ALanguage%3A+zh_CN%0AVerified+commit%3A+2c73fb184dc65321ffd1a10c8359949ac63e1205%0A%0ADescribe+the+documentation+problem%3A%0A
search:
  exclude: true
---

# 核心与随附 Mod 数据同步草稿

> 本页为草稿记录，对应 CCB #997（暂未加入正式导航）。它记录了来自 128 个上游 PR 的数据同步部分；历史清单仅排除被明确拒绝的条目。由于同一个 PR 可能同时改动原生代码和数据，各批次条目数不能直接相加当作去重后的 PR 总数。

## 同步范围与兼容边界

- **包含内容**：物品、配方、怪物、随附 Mod、森林掉落、流亡族迷宫以及 MoM（MindOverMatter）新维度。
- **合并原则**：按上游 PR 的实际对象差异合并，同时保留 CCB 原有的稳定 ID、堆叠规则、技能、材料和回调逻辑。
- **代码依赖（不能只合数据）**：
  - MoM 峡谷底部地形依赖 #996 的原生加载字段；
  - 数学表达式与条件 Mod 加载分别依赖 #995 和 #994。

在森林掉落采样中（固定种子 `20261014`，每种森林采样 `1000` 个区域），外层森林和浓密森林的直木棍生成次数从 `235/235` 增至 `273/886`，生成步骤耗时约 `40/141` 毫秒。注意这次采样仅覆盖掉落组、概率和迭代次数，不等同于完整地图放置、游戏帧率或长期存档表现。

上游周报仅作独立历史资料保存；某项内容出现在周报里，不代表它已经同步、测完或发布到 CCB。

## 当时的验证范围

在 Clang 23、Release、C++17、SDL3、图块、声音、`zh_CN` 与唯一 Lua Platform v1 构建配置下，组合分支 #1000 的匹配游戏程序与测试程序均编译成功：

- **有效测试集共 `992` 个用例**：宽范围测试通过 `991` 个，另 1 个可见 NPC 用例暴露了测试初始化时的视距缓存假设。修正后，Lua 与视距组合的 `528` 个用例（`86,021` 条断言）全部通过。
- **集成回归**：`6` 个集成回归用例（`2,567` 条断言）通过。以上均为分范围运行结果，不能写成“单次进程通过全部 992 个用例”。
- **独立加载检查**：新程序通过了基础游戏及全部 `18` 个受影响且未废弃 Mod（共 `19` 个身份）的加载检查，包含 MoM 新维度与流亡族数据。加载检查不代表全部新玩法、旧存档、真实 GPU、所有桌面平台或 Android 设备已完成验收。

## 接口检查命令

在 CCB 源码根目录运行下面的命令，确认 Lua 平台接口检查脚本全部通过：

```sh
# validation: lua-contract
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

Responsible human: LYHGLYTX.
