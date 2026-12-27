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
translation_source_fingerprint: 1efdd2a68e48b847e5a08f4962203a048ebef30301735bff1cd5528de65fefe9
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

不用会写代码，也不用装 Git，在浏览器里打开 **Crowdin** 就能直接帮《大灾变：净化协议》（CCB）翻游戏文本。

- **Crowdin 在线翻译平台**：[crowdin.com/project/cataclysm-cleanwater-bomb](https://crowdin.com/project/cataclysm-cleanwater-bomb)
- **看看现在翻了多少**：[CCB-Translations/PROGRESS.md](https://github.com/CrimsonCrossBunker/CCB-Translations/blob/main/PROGRESS.md)
- **翻译同步仓库**：[CrimsonCrossBunker/CCB-Translations](https://github.com/CrimsonCrossBunker/CCB-Translations)
- **主游戏仓库**：[CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb)

> 旧的 Transifex（`.tx/config`）已经彻底停用，请不要再去那里提交翻译，也不用找 `tx pull`/`tx push`。

---

## 1. 3 分钟上手帮游戏翻译

只要四步就能开始：

1. 打开 [Crowdin 项目页面](https://crowdin.com/project/cataclysm-cleanwater-bomb)，登录或注册账号。
2. 选你想翻译的语言（目前支持 **25 个** 语种，比如简体中文 `zh_CN`、繁体中文 `zh_TW`、日语 `ja` 等）。
3. **先翻 `core/engine_ui.pot`**：这里装的是主菜单、按钮、弹窗和系统提示，玩家一进游戏最先看到这些。翻得差不多了，再翻其余 `core/` 文件，最后按兴趣翻内置 Mod。
4. 在输入框里填上自然好懂的译文，点保存就好——后面会有机器人自动把你的译文同步回游戏里。

### 翻译时唯一要注意的一件事：别动占位符和标签

游戏会把变量和颜色标签直接拼进句子里，如果删掉或改错，游戏显示就会乱掉。照着这个例子看一眼就懂：

```text
原文：You pick up %s.
正确：你捡起了%s。
错误：你捡起了这个物品。   （少了 %s，游戏不知道显示什么名字）

原文：<color_red>Warning:</color> Low battery
正确：<color_red>警告：</color> 电量不足
错误：<红色>警告：</红色> 电量不足   （标签名不能翻译）
```

再顺手留意三件小事：

- `%s`、`%d`、`%1$s`、`<color_red>`、换行符和复数形式都要**原样保留**；
- 看到界面旁边有 `msgctxt` 上下文提示时先瞄一眼，它能帮你分清同一个英文单词在菜单里和战斗里是不是不同意思；
- **不要**直接去改 GitHub 上 `CCB-Translations` 里的 `sources/` 或 `translations/` 文件——所有译文都在 Crowdin 上维护。

---

## 2. 进阶：翻译是如何自动同步到游戏的

如果你好奇自己的译文是怎么从浏览器变成游戏里的文字，下面这张图就是全流程：

```mermaid
flowchart LR
    Main["Cataclysm-Cleanwater-Bomb<br/>（游戏主仓库）"] -->|"1. 每日 2 次自动提取<br/>sync-sources-to-crowdin.yml"| Trans["CCB-Translations<br/>（21 个 .pot 拆分模板）"]
    Trans -->|"Crowdin CLI --cache"| Crowdin["Crowdin 平台<br/>（译者在线翻译）"]
    Crowdin -->|"2. 每 6 小时拉回 + msgfmt -c 校验<br/>sync-translations-from-crowdin.yml"| TransPO["CCB-Translations<br/>（25 语种 .po 译文）"]
    TransPO -->|"3. 无密钥浅克隆编译<br/>build-translations.yml"| Build["主仓 .mo 与 src/lang_stats.inc"]
```

1. **主仓 → `CCB-Translations` → Crowdin**：`sync-sources-to-crowdin.yml`（UTC `04:00` 与 `16:00` 定时、`sources/` 或 `crowdin.yml` 变更或手动触发）检出公开主仓，顺序运行 `./lang/update_pot.sh` → `validate_pot.py`（挡掉异常截断的模板）→ `split_pot.py split --strip-line-numbers`，只在内容真有变化时提交 `sources/` 并增量上传到 Crowdin。
2. **Crowdin → `CCB-Translations`**：`sync-translations-from-crowdin.yml`（每 6 小时及手动触发）下载 25 个语种译文，用 `scripts/validate_translations.py` 逐文件跑 `msgfmt -c` 检查语法，通过后再更新 `translations/` 与 `PROGRESS.md`。
3. **`CCB-Translations` → 主仓构建**：主仓的 `.github/workflows/build-translations.yml` **不需要任何密钥**，直接浅克隆 `CCB-Translations`，运行 `python3 lang/split_pot.py merge ccb-translations --output-po-dir lang/po --min-locales 20`、`./lang/discard_invalid_po.sh`、`./lang/update_stats.sh`、`./lang/compile_mo.sh all`，最后上传包含 `lang/po`、`lang/mo` 与 `src/lang_stats.inc` 的 `translations` 构建产物。

所有 Crowdin 凭据只放在 `CCB-Translations` 仓库设置里，主游戏仓库不保存任何翻译密钥或 Deploy Key。

### 为什么要拆成 21 个文件？

以前一整份巨大的 `.pot`/`.po` 文件动不动十几万行，打开又卡、改一行也难看懂。现在 `lang/split_pot.py` 会把总模板（当前 `sources/manifest.json` 共 **115,152** 条词条）按类别拆成 **21 个小文件**，并去掉容易抖动的源码行号：

#### `sources/core/` — 本体核心（6 个文件，84,500 条）

| 文件 | 内容范围 | 词条数 |
| --- | --- | ---: |
| `core/engine_ui.pot` | C++ 引擎界面、`data/json/ui/`、`data/core/`（**最先翻这个**） | 14,950 |
| `core/items.pot` | 物品、书籍、装备与工具 | 23,345 |
| `core/world_and_creatures.pot` | 地形、家具、怪物、地图与载具 | 8,338 |
| `core/character_and_gameplay.pot` | 职业、变异、技能、配方与通用玩法 | 16,082 |
| `core/npcs_and_dialogue.pot` | NPC 与对话 | 12,499 |
| `core/snippets_and_lore.pot` | 文本片段、报纸、笔记与世界观 | 9,286 |

#### `sources/mods/` — 内置 Mod（14 个独立文件 + `other_mods.pot` 兜底，30,652 条）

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

译文按 `translations/<locale>/{core,mods}/*.po` 存放（跳过未翻译的空占位），覆盖以下 25 个语种：
`ar`、`cs`、`da`、`de`、`el`、`es_AR`、`es_ES`、`fr`、`hu`、`id`、`is`、`it_IT`、`ja`、`ko`、`nb`、`nl`、`pl`、`pt`、`pt_BR`、`ru`、`sr`、`tr`、`uk_UA`、`zh_CN`、`zh_TW`。

---

## 3. 进阶：开发者怎么标记要翻译的文字

### 3.1 在 C++ 和 Lua 里标记词条

- **C++**：使用 `_()`、`_fmt()`、`pgettext()`、`n_gettext()`、`npgettext()`、`translate_marker()`、`to_translation()`、`pl_translation()` 等标准宏/函数。
- **Lua**：直接用支持多语言翻译的文字助手，提取脚本 `tools/lua_api/extract_translations.py` 会静态扫描字面量参数（**不会执行你的 Lua 代码**）：
  - `ccb.content.text(...)` / `ccb.content.plural_text(...)`
  - `ccb.services.translate(...)` / `ccb.services.translate_plural(...)`
  - 也识别短写法 `content.text`、`content.plural_text`、`services.translate`、`services.translate_plural`。

### 3.2 提 PR 时不要手改 `.po`/`.pot`

日常功能 PR 只需要改 C++/Lua 源码里的英文原文；等 PR 合入后，流水线会自动把新词条抽出来推给 Crowdin，再由译者翻完回流。

- `.github/workflows/detect-translation-file-changes.yml` 会盯着 `lang/po/*.po` 和 `lang/po/*.pot`；
- 普通 PR 动了这些文件，**CI 默认会拦下来报错**；
- 如果你确实是在修提取脚本、紧急修复某条关键文本，或者维护者明确要求一起更新模板/译文，请在 **PR 正文里写上这句原话**：
  ```text
  Translation file changes are intended
  ```
  同时写清改动原因、附上本地校验命令输出，别覆盖译者署名，也别提交任何密钥。

### 3.3 本地提取与检查命令

改了提取脚本、Lua 词条或 `split_pot.py` 时，可以在本地先跑一遍自检：

```sh
# 提取完整模板（C++、Lua、JSON）并跑 msgfmt -c 与 Unicode 检查
./lang/update_pot.sh

# 单独检查一个 Lua 文件能抽出哪些词条
python3 tools/lua_api/extract_translations.py data/mods/Lua_First_Example/main.lua --output /tmp/lua-check.pot

# 检查模板完整性（防止异常截断覆盖 Crowdin）和拆分规则单测
python3 lang/validate_pot.py lang/po/cataclysm-dda.pot
python3 -m unittest lang/test_split_pot.py lang/test_validate_pot.py

# 检查单个 .po 文件语法
msgfmt -c --statistics -o /dev/null /path/to/zh_CN.po
```

> 想继续看构建流程里的翻译打包细节，可以查阅 [翻译构建参考](../resources/translation.md)。
