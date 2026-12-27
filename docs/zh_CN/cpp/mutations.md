---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.mutations
title: Mutation 子系统
language: zh_CN
status: active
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
review_interval_days: 120
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/character/mutation.h
- src/domains/character/mutation.cpp
- src/domains/character/mutation_data.cpp
- tests/mutation_test.cpp
source_symbols:
- struct mutation_branch
source_queries: []
source_fingerprint: 5ba755bcefc2f8e25e650ad4da340c0a519fdeffe7741c9d347d4f453d24a6ad
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: af96ee01e53f963d8dd1609b741ab625a0a4efdad8b2247fb6964ea132eadb5f
prerequisites:
- cpp.character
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
risk_group: cpp-mutations
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mutations/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mutations/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/mutations/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mutations/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/character/mutation.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/mutation.h
- path: src/domains/character/mutation.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/mutation.cpp
- path: src/domains/character/mutation_data.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/mutation_data.cpp
- path: tests/mutation_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/mutation_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.mutations%29%3A+&body=Document+ID%3A+cpp.mutations%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mutation 子系统

## 它负责什么（3 句话看懂）

Mutation（突变与特质）子系统就像角色身上的“天赋与进化树”：它记录每个特质的前置条件、互斥冲突、替代/取消关系、所属类别、外观变体，以及越过阈值后的进阶分支。
玩家喝下突变剂、被净化、主动开关某个突变能力，或者因突变长出新肢体、附带护甲和附魔，都由这套逻辑统一更新并自动刷新角色属性。
如果你只想用 Lua 做一个新突变或主动突变技能，先看 [主动道具、增益与任务实战](../api/lua/v1/cookbook/active-items-buffs-and-tasks.md) 即可；要改突变树图规则或肢体缓存再来读本页。

## 最常用的场景与源码入口

- **我想查突变数据结构与加载逻辑**：核心定义在 `src/domains/character/mutation.h`、`mutation.cpp`、`mutation_data.cpp` 和 `mutation_type.cpp`（数据结构为 `mutation_branch`）。
- **我想改“获得、演化、净化、主动开关”的某一步**：CCB 已把操作拆成独立短文件，都在 `src/domains/character/` 下：
  - 获得与随机突变：`mutation_mutate.cpp`
  - 朝指定类别推进（`mutate_towards`）：`mutation_towards.cpp`
  - 移除与净化：`mutation_removal.cpp`
  - 主动开关与充能消耗：`mutation_activation.cpp`
  - 变体与肢体改造：`mutation_variants.cpp`、`char_mutations_limbs.cpp`、`char_mutations_ops.h`
- **我想通过 Lua 新增或查询突变**：定义端用 `ccb.content.Mutation`（以及 `MutationType`、`MutationCategory`）；运行期查询用 `ccb.services.mutations`（如 `has`、`is_purifiable`、`list`、`set_variant`）。

## 核心规则与避坑点

- **增删突变必须走标准接口**：直接改角色内部特质集合而不走突变接口，会导致身体部位、穿戴负担、内置护甲和附魔的派生缓存没跟着刷新，出现“脱了鳞片还减伤”的错乱。
- **前置、冲突与取消边必须能解析**：修改静态突变图时，确保 `prereqs`、`cancels`、`conflicts` 等指向的 ID 都存在，不要留下悬空引用。
- **主动开关消耗不能下溢**：停用或触发主动突变时检查电量/热量/体力边界；需要玩家做选择（例如选目标）的流程统一走 `ChoiceSpec`。
- **不再使用旧式 EOC**：CCB 已彻底移除 `effect_on_condition`，所有脚本化的突变效果都改由 Lua Platform v1 承担。
- **重命名 ID 要配迁移规则**：改掉已有特质 ID 时，必须在 `trait_migration`（`load_trait_migration`）登记替换关系，防止老存档读出无效特质。

## 完整工程细节（持久化 / 性能 / 验证）

### 所有权、依赖与生命周期

- **所有权**：静态注册表拥有不可变的 `mutation_branch` 和类别定义；每个 `Character` 拥有自己获得的特质、变体、激活状态以及相关的派生缓存。
- **依赖边界**：依赖静态 ID、身体部位、附魔、`effect`、维生素、物品、武术、法术、`WorldRuntime&`、`ChoiceSession` 和存档迁移表。
- **生命周期**：启动加载并校验关系图 → 运行期经 `mutate()` / `mutate_towards()` 或 Lua 服务增删、演化、激活、净化 → 随 `Character` 写入存档。

### 持久化与性能

- **持久化**：角色已获得的特质、变体身份和主动激活状态随 `Character` 在 `src/domains/savegame/` 中保存；新增持久字段必须给旧存档留默认值，变体 ID 须在存档往返和 Lua 状态切换中保持一致。
- **性能**：特质附魔汇总位于角色属性刷新的高频路径上，仅在特质集合真正变化时让对应的局部缓存失效，不要每回合全量重扫突变定义表。

### 验证命令

注意 `tests/mutation_test.cpp` 使用的测试标签是复数 **`[mutations]`**。

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[mutations],[lua][platform]" --rng-seed 20261207

# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

<details>
<summary>CCB 相对上游的架构变化</summary>

CCB 将变异代码拆分成 `src/domains/character/mutation*.cpp` 窄职责模块，去掉了旧式 EOC 条件钩子，并让脚本化突变行为统一通过 Lua Platform v1 接口接入。

</details>
