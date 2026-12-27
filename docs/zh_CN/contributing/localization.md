---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: contributing.localization
title: 本地化与 Crowdin 翻译指南
language: zh_CN
status: active
doc_type: how-to
audiences:
- new-contributor
- mod-author
- experienced-contributor
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- .github/workflows/build-translations.yml
- .github/workflows/detect-translation-file-changes.yml
- lang/update_pot.sh
- lang/validate_pot.py
- lang/split_pot.py
- tools/lua_api/extract_translations.py
source_symbols:
- CCB-Translations
- Translation file changes are intended
source_queries:
- crowdin
- ccb.services.translate
source_fingerprint: c92fbe1dd3ba2d58c55a18a717ff11434abf42891669736069f32d80e532a171
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4f91c4862ca71268007964c0e175be5fda78d38dc8dba56a5b54dc446182abe4
prerequisites:
- getting-started.overview
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: localization
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/contributing/localization/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/contributing/localization/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/contributing/localization/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/contributing/localization/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: .github/workflows/build-translations.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/build-translations.yml
- path: .github/workflows/detect-translation-file-changes.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/detect-translation-file-changes.yml
- path: lang/update_pot.sh
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/lang/update_pot.sh
- path: lang/validate_pot.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/lang/validate_pot.py
- path: lang/split_pot.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/lang/split_pot.py
- path: tools/lua_api/extract_translations.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/extract_translations.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28contributing.localization%29%3A+&body=Document+ID%3A+contributing.localization%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 本地化与 Crowdin 翻译指南

CCB 的多语言工作流已完全迁移至 **Crowdin + 模块化模板仓库 `CCB-Translations`**。**旧版 Transifex（`.tx/config`）已彻底废弃**，请勿再向 Transifex 提交翻译或寻找 `tx pull`/`tx push` 命令。

- **Crowdin 在线翻译平台**：[crowdin.com/project/cataclysm-cleanwater-bomb](https://crowdin.com/project/cataclysm-cleanwater-bomb)
- **模块化模板与译文同步仓**：[CrimsonCrossBunker/CCB-Translations](https://github.com/CrimsonCrossBunker/CCB-Translations)
- **主游戏仓库**：[CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb)
- **实时翻译进度**：[CCB-Translations/PROGRESS.md](https://github.com/CrimsonCrossBunker/CCB-Translations/blob/main/PROGRESS.md)

---

## 1. 怎么参与翻译（译者入门）

1. 打开 [Crowdin 项目页面](https://crowdin.com/project/cataclysm-cleanwater-bomb) 并选择你的目标语言（覆盖 **25 个** 引擎支持语种）。
2. **推荐优先级**：先翻译 `core/engine_ui.pot`（C++ 引擎界面、`data/json/ui/` 与 `data/core/`），再翻译其余 `core/` 文件，最后按需翻译特色 Mod 文件。
3. **格式规范**：
   - 保持 printf 占位符（如 `%s`、`%d`、`%1$s`）、颜色/格式标签（如 `<color_red>`）、换行符与复数形式完全一致；
   - 注意 `msgctxt` 上下文提示（用于区分同名不同义的英文词条）；
   - **不要**直接手改 `CCB-Translations` 中的 `sources/` 或 `translations/` 文件——所有译文统一在 Crowdin 上维护。

---

## 2. 模块化 21 文件拆分结构（`CCB-Translations`）

为避免单个巨型 `.pot`/`.po` 文件拖慢编辑器和产生无意义 diff，CCB 使用 `lang/split_pot.py` 将总模板（当前 `sources/manifest.json` 统计为 **115,152** 条词条）按职责确定性拆分为 **21 个模块文件**（并剥离源码行号）：

### `sources/core/` — 本体核心（6 个文件，84,500 条）

| 文件 | 内容范围 | 词条数 |
| --- | --- | ---: |
| `core/engine_ui.pot` | C++ 引擎界面、`data/json/ui/`、`data/core/`（**最高优先级**） | 14,950 |
| `core/items.pot` | 物品、书籍、装备与工具 | 23,345 |
| `core/world_and_creatures.pot` | 地形、家具、怪物、地图与载具 | 8,338 |
| `core/character_and_gameplay.pot` | 职业、变异、技能、配方与通用玩法 | 16,082 |
| `core/npcs_and_dialogue.pot` | NPC 与对话 | 12,499 |
| `core/snippets_and_lore.pot` | 文本片段、报纸、笔记与世界观 | 9,286 |

### `sources/mods/` — 内置 Mod（14 个独立文件 + `other_mods.pot` 兜底，30,652 条）

| 文件 | 词条数 | 文件 | 词条数 |
| --- | ---: | --- | ---: |
| `mods/Xedra_Evolved.pot` | 7,396 | `mods/BombasticPerks.pot` | 535 |
| `mods/Magiclysm.pot` | 5,095 | `mods/innawood.pot` | 501 |
| `mods/aftershock_exoplanet.pot` | 3,730 | `mods/FuturismCataclysmLegacy.pot` | 390 |
| `mods/MindOverMatter.pot` | 3,632 | `mods/Isolation-Protocol.pot` | 357 |
| `mods/other_mods.pot` | 3,495 | `mods/alt_map_key.pot` | 60 |
| `mods/DinoMod.pot` | 2,223 | `mods/Sky_Island.pot` | 1,100 |
| `mods/hunvre.pot` | 985 | `mods/XedraWood.pot` | 583 |
| `mods/Sorcerer.pot` | 570 | — | — |

译文目录位于 `translations/<locale>/{core,mods}/*.po`，跳过未翻译占位条目，覆盖 25 个语种：
`ar`、`cs`、`da`、`de`、`el`、`es_AR`、`es_ES`、`fr`、`hu`、`id`、`is`、`it_IT`、`ja`、`ko`、`nb`、`nl`、`pl`、`pt`、`pt_BR`、`ru`、`sr`、`tr`、`uk_UA`、`zh_CN`、`zh_TW`。

---

## 3. 三阶段全自动同步流水线（零跨仓密钥）

```mermaid
flowchart LR
    Main["Cataclysm-Cleanwater-Bomb"] -->|"1. sync-sources-to-crowdin.yml<br/>(每日 2 次 / 手动)"| Trans["CCB-Translations<br/>(sources/ 21 .pot)"]
    Trans -->|"Crowdin CLI --cache"| Crowdin["Crowdin 平台"]
    Crowdin -->|"2. sync-translations-from-crowdin.yml<br/>(每 6 小时 + msgfmt -c)"| TransPO["CCB-Translations<br/>(translations/ 25 语种 .po)"]
    TransPO -->|"3. build-translations.yml<br/>(零 Secret 浅克隆合并)"| Build["主仓 .mo 与 src/lang_stats.inc"]
```

1. **主仓 → `CCB-Translations` → Crowdin**：`sync-sources-to-crowdin.yml`（UTC `04:00` 与 `16:00` 定时、`sources/` 或 `crowdin.yml` 变更及手动触发）检出公开主仓，顺序运行 `./lang/update_pot.sh` → `validate_pot.py`（拒绝异常截断模板）→ `split_pot.py split --strip-line-numbers`，仅在内容变化时提交 `sources/` 并增量上传至 Crowdin。
2. **Crowdin → `CCB-Translations`**：`sync-translations-from-crowdin.yml`（每 6 小时及手动触发）下载 25 个语种译文，经 `scripts/validate_translations.py` 逐文件执行 `msgfmt -c` 校验后更新 `translations/` 与 `PROGRESS.md`。
3. **`CCB-Translations` → 主仓构建**：主仓的 `.github/workflows/build-translations.yml` **无需任何 Secret**，直接浅克隆 `CCB-Translations`，运行 `python3 lang/split_pot.py merge ccb-translations --output-po-dir lang/po --min-locales 20`、`./lang/discard_invalid_po.sh`、`./lang/update_stats.sh`、`./lang/compile_mo.sh all`，最终上传 `translations` artifact（含 `lang/po`、`lang/mo` 与 `src/lang_stats.inc`）。

所有 Crowdin 凭据仅存放在 `CCB-Translations` 仓库设置中，主游戏仓库无需存放任何翻译密钥或 Deploy Key。

---

## 4. 开发者规范：编写可翻译字符串与 PR 随附翻译

### 4.1 标记可翻译文本

- **C++**：使用 `_()`、`_fmt()`、`pgettext()`、`n_gettext()`、`npgettext()`、`translate_marker()`、`to_translation()`、`pl_translation()` 等标准宏/助手。
- **Lua Platform v1**：使用 `tools/lua_api/extract_translations.py` 静态提取的字面量调用（**从不执行 Lua**）：
  - `ccb.content.text(...)` / `ccb.content.plural_text(...)`
  - `ccb.services.translate(...)` / `ccb.services.translate_plural(...)`
  - 以及短名形式 `content.text`、`content.plural_text`、`services.translate`、`services.translate_plural`。

### 4.2 PR 随附翻译政策（重要）

**日常功能 PR 不要手动修改 `lang/po/*.po` 或 `lang/po/*.pot`**：

- 主仓的 `.github/workflows/detect-translation-file-changes.yml` 会检测所有改动 `lang/po/*.po` 或 `lang/po/*.pot` 的 PR；
- **默认会直接让 CI 失败**，并提示译文由 `CrimsonCrossBunker/CCB-Translations` 与 Crowdin 自动同步；
- 正确的常规流程是：PR 只修改 C++/Lua 源码中的英文源文案 → 合入后由 `sync-sources-to-crowdin.yml` 自动提取并推送到 Crowdin → 译者在 Crowdin 完成翻译并由流水线自动回流。
- **例外（随 PR 附带 `.po`/`.pot` 变更）**：仅在维护提取脚本、修复特定严重词条或维护者明确要求同步模板/译文时，才应在 PR 中随附 `.po`/`.pot` 改动，并且**必须在 PR 正文中写入精确短语**：
  ```text
  Translation file changes are intended
  ```
  同时说明变更原因、校验命令输出，并确保不覆盖译者署名、不提交任何密钥。

### 4.3 本地提取与校验命令

修改字符串提取规则、Lua 词条或 `split_pot.py` 时，可在本地运行：

```sh
# 提取完整模板（含 C++、Lua、JSON）并执行 msgfmt -c 与 Unicode 检查
./lang/update_pot.sh

# 仅验证 Lua 字面量词条提取
python3 tools/lua_api/extract_translations.py data/mods/Lua_First_Example/main.lua --output /tmp/lua-check.pot

# 验证模板完整性（防止截断覆盖 Crowdin）与拆分规则
python3 lang/validate_pot.py lang/po/cataclysm-dda.pot
python3 -m unittest lang/test_split_pot.py lang/test_validate_pot.py

# 校验单个 .po 语法
msgfmt -c --statistics -o /dev/null /path/to/zh_CN.po
```

> 底层构建与 `build-translations.yml` 流水线细节可配合阅读 [翻译构建参考](../resources/translation.md)。
