---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: json.validation
title: JSON 验证与证据分级
language: zh_CN
status: active
doc_type: how-to
audiences:
- new-contributor
- experienced-contributor
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- tools/json_api/generate_contracts.py
- tools/json_api/test_generate_contracts.py
- tools/agent/generate_lua_first_replacement_ledger.py
- tools/agent/check_lua_first_replacement_ledger.py
- Makefile
- src/domains/combat/sling.cpp
- src/domains/combat/ballistics.cpp
- src/domains/combat/ranged_gun_fire.cpp
- src/domains/combat/ranged_throwing.cpp
- tests/staff_sling_test.cpp
- tests/shotgun_tubes_test.cpp
- data/json/items/gun/shot.data.lua
source_symbols:
- json_object_types
- ksg_aux_shotgun
- SLING_LAUNCHER
source_queries:
- json-check
- STOP_ON_CONTACT
- test_effect_on_condition_object_type_retired
source_fingerprint: 128e8b5384ca11d0142580b371606512393010bf9b107dedd601fc32a7d9e291
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: a52d17d9b931e00cff2e9a154940c93e20453a657cc7e56a78b363df7d7229b8
prerequisites:
- json.overview
depends_on:
- reference.json-object-types
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- json-contract
- json-load
api_version: contract-inventory-v1
deprecated: false
deprecation_replacement: null
risk_group: json
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/json/validation/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/json/validation/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/json/validation/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/json/validation/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: tools/json_api/generate_contracts.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/json_api/generate_contracts.py
- path: tools/json_api/test_generate_contracts.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/json_api/test_generate_contracts.py
- path: tools/agent/generate_lua_first_replacement_ledger.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/generate_lua_first_replacement_ledger.py
- path: tools/agent/check_lua_first_replacement_ledger.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_lua_first_replacement_ledger.py
- path: Makefile
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/Makefile
- path: src/domains/combat/sling.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/combat/sling.cpp
- path: src/domains/combat/ballistics.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/combat/ballistics.cpp
- path: src/domains/combat/ranged_gun_fire.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/combat/ranged_gun_fire.cpp
- path: src/domains/combat/ranged_throwing.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/combat/ranged_throwing.cpp
- path: tests/staff_sling_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/staff_sling_test.cpp
- path: tests/shotgun_tubes_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/shotgun_tubes_test.cpp
- path: data/json/items/gun/shot.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/json/items/gun/shot.data.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28json.validation%29%3A+&body=Document+ID%3A+json.validation%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# JSON 验证与证据分级

对于新建的 Mod 内容、道具、怪物与玩法逻辑，请使用 [Lua Platform v1](../api/lua/v1/overview.md) 与 `--check-mods` / `ccb_headless` 进行加载和语义验收；不再为新玩法编写 JSON 或已移除的 EOC。本页记录的是底层配置 JSON 与遗留静态兼容 JSON 的校验顺序与证据等级划分。

不同检查证明的事实范围不同：不要把“语法通过解析”写成“语义完全加载”，也不要把数据中字段出现的次数当成必填契约的证明。

## 推荐验证顺序

1. 运行项目格式化工具，确认遗留 JSON 文件符合仓库标准格式。
2. 运行契约清单校验与单元测试，确认 `DynamicDataLoader` 注册统计、来源路径与已退役类型边界（包括 `effect_on_condition` 已退役的断言）保持一致。
3. 运行 `json-check`（`chkjson`）验证 `data/json` 下遗留 JSON 文件的对象/数组语法以及顶层字符串 `type`。它只检查语法与顶层分发键，并不等同于完整执行每个 C++ 加载器。
4. 构建并运行聚焦的 Catch2 测试（测试启动会同时加载静态与 `*.data.lua` 核心数据，再执行回归用例）。
5. 若仍维护包含遗留静态 JSON 的旧 Mod，请在真实 CCB 可执行文件或 `ccb_headless` 中加载世界实测，并记录版本、依赖与日志。

在 CCB 源码根目录运行：

```sh
# validation: json-contract
python3 tools/json_api/generate_contracts.py --check
python3 -m unittest discover -s tools/json_api -p 'test_*.py'
# validation: json-load
make -j2 json-check
```

## 证据等级

| 标记 | 证明了什么 | 不能证明什么 |
| --- | --- | --- |
| `mandatory` / `optional` | 在 C++ 加载器中找到了显式读取证据 | 所有条件分支与跨字段约束 |
| `partial` | 当前仅对部分契约字段完成了机器分类 | 被省略的字段一定安全或可选 |
| `unclassified` | 尚未形成可发布的源码字段分类 | 该字段不存在于运行时加载器 |
| `lexical_only` | 遗留数据或旧文档中出现过相同文本 | 最小合法示例、必填性或语义等价 |
| `schema: none` | 尚未记录通用校验器驱动的完整 Schema | 加载器本身不执行校验 |

`tools/json_api/generate_contracts.py` 只扫描 `git ls-files` 返回的受版本控制路径，生成注册记录、源码指纹与遗留静态 JSON 的观测计数。调整静态数值、载具部件或其他数据内容时，只改变指纹或观测次数，并不代表新增了对象 `type` 或修改了字段契约。

改动清单读取到的遗留静态 JSON 或 C++ 加载器源码后，应在同一修订上重新生成并执行 `--check` 与对应单元测试。若 `tools/agent/check_lua_first_replacement_ledger.py` 引用的基线指纹发生变化，也应通过其生成器同步更新替换台账；不要手改生成的清单文件或文档引用表。

```sh
python3 tools/json_api/generate_contracts.py
python3 tools/agent/generate_lua_first_replacement_ledger.py
python3 tools/json_api/generate_contracts.py --check
python3 tools/agent/check_lua_first_replacement_ledger.py
```

带有清单变化的 PR 仍需按 `ai/docs-impact.yml` 规则填写文档影响字段。源码 PR 尚未合并时，关联 CCB-Docs PR 保持草稿；源码合并后再刷新到最终提交，不能把清单生成检查通过当成游戏行为验收。

## 回归示例：投石杖专用弹药

投石杖的直接发射功能使用 `SLING_LAUNCHER` 标志；兼容弹药必须有 `SLING_AMMO`，并提供目标明确的 `transform` 使用动作。现有六种专用手雷和燃烧瓶保留物品 ID 与手动激活规则。手持投石杖使用开火操作，从身上取一发；有多个弹种时先选择。取消瞄准不会取出弹药、点燃引信或消耗行动点。

确认发射后，原有转换动作负责火源、损坏导致的激活失败和引信。只免除发射时的“弹药必须手持”要求；已激活的弹药、其他角色或地面上的弹药、弹匣内及密封口袋内的弹药不能直接使用。普通专用手雷的耗时为 200 行动点准备时间加上现有投掷与取物耗时；燃烧瓶额外保留点火动作耗时。

`STOP_ON_CONTACT` 只用于直接发射的投射物：沿实际弹道遇到首个地面生物或不可通行障碍时落下。伤害仍走投射物命中判定，闪避伤害不让弹药穿到后排。手雷由落地后的活动物品按原引信爆炸，不复制弹药定义里的即时爆炸效果；燃烧瓶保留撞击起火。普通手投不添加该标志。

验证应覆盖原生数据加载、一次只消耗一发、取消与无火源不消耗弹药、墙与前排怪物拦截、到期爆炸和保留手动激活。对应源码位于 `src/domains/combat/sling.cpp`、`src/domains/combat/ballistics.cpp`、`src/domains/combat/ranged_gun_fire.cpp` 与 `src/domains/combat/ranged_throwing.cpp`，回归测试为 `tests/staff_sling_test.cpp`。

## 回归示例：双弹仓和射击模式

KSG 的两条弹仓分别由主枪与 `ksg_aux_shotgun` 管理，每条弹仓容量为 7 发（当前静态定义位于 `data/json/items/gun/shot.data.lua`）。只调整 `clip_size` 不足以改变实际容量，需同时检查弹袋/弹仓容量限制。恢复专用弹仓时还须移除将其替换成其他枪械的迁移，并验证生成、独立装填、切换弹种、开火扣弹与保存重载。已有第二弹仓不应重复添加；旧版合并弹仓的 14 发应保留为 7＋7。

DP-12 的双发模式应通过实际 `fire_gun` 验证一次消耗两发，剩一发时只发射一发。两连发保持逐发后坐力，不应仅因存在两根枪管而默认启用同时齐射的 `VOLLEY` 标志。`tests/shotgun_tubes_test.cpp` 中的 `[shotgun_tubes]` 聚焦测试覆盖这些行为。桌面原生聚焦测试通过不代表 Android 实机交互或完整发布构建已验收；具体行为仍以实测和相应平台构建为准。
