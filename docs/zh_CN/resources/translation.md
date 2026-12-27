---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: resources.translation
title: 翻译构建与流水线参考
language: zh_CN
status: active
doc_type: how-to
audiences:
- new-contributor
- experienced-contributor
- maintainer
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- .github/workflows/build-translations.yml
- .github/workflows/detect-translation-file-changes.yml
- lang/Makefile
- lang/split_pot.py
- lang/validate_pot.py
- src/domains/systems/translations.h
source_symbols:
- void set_language( const std::string &lang );
source_queries:
- CCB-Translations
- Translation file changes are intended
source_fingerprint: a1e04d0b6c38fc81d07e9014f2bdc2d417eb7501c12908703d58bfcfafe5c349
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 7f23affd2dcaedbe2f2060ac29e9b147bc10584953a37bbb8178383506e9a9ee
prerequisites:
- cpp.localization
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/resources/translation/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/resources/translation/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/resources/translation/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/resources/translation/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: .github/workflows/build-translations.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/build-translations.yml
- path: .github/workflows/detect-translation-file-changes.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/detect-translation-file-changes.yml
- path: lang/Makefile
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/lang/Makefile
- path: lang/split_pot.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/lang/split_pot.py
- path: lang/validate_pot.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/lang/validate_pot.py
- path: src/domains/systems/translations.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/translations.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28resources.translation%29%3A+&body=Document+ID%3A+resources.translation%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 翻译构建与流水线参考

本页面向维护者和构建脚本开发者，说明 CCB 翻译文件从源码提取、拆分、合并到编译成 `.mo` 的自动化流水线。如果你只是想直接帮忙翻译游戏文本（查看 Crowdin 入口、21 个拆分模板明细或提交 PR 时的翻译规则），请前往 [本地化与 Crowdin 指南](../contributing/localization.md)。

> **重要**：CCB 已彻底停用旧平台 Transifex（`.tx/config`），唯一翻译平台为 [Crowdin](https://crowdin.com/project/cataclysm-cleanwater-bomb)，同步仓库为 [CrimsonCrossBunker/CCB-Translations](https://github.com/CrimsonCrossBunker/CCB-Translations)。

## 从源码到运行时

1. **标记可翻译文本**：C++ 代码使用标准 `gettext` 助手（`_()`、`pgettext()`、`n_gettext()`、`to_translation()` 等）；Lua 脚本使用 `ccb.content.text(...)` / `plural_text(...)` 或 `ccb.services.translate(...)` / `translate_plural(...)`，由 `tools/lua_api/extract_translations.py` 静态提取。
2. **上传源模板**：`CCB-Translations` 仓的 `sync-sources-to-crowdin.yml` 每天运行 2 次，在主仓上依次执行 `./lang/update_pot.sh`、`lang/validate_pot.py` 和 `lang/split_pot.py split --strip-line-numbers`，将拆分后的 21 个 `.pot` 模板增量上传至 Crowdin。
3. **拉回译文**：`CCB-Translations` 仓的 `sync-translations-from-crowdin.yml` 每 6 小时拉取 25 个语种的 `.po` 文件，逐个用 `msgfmt -c` 校验语法后写入 `translations/`，并刷新 `PROGRESS.md`。
4. **合成与编译**：主仓的 `.github/workflows/build-translations.yml` **无需任何密钥**，浅克隆 `CCB-Translations` 后依次执行：
   - `python3 lang/split_pot.py merge ccb-translations --output-po-dir lang/po --min-locales 20`
   - `./lang/discard_invalid_po.sh`
   - `./lang/update_stats.sh`
   - `./lang/compile_mo.sh all`
   最后把 `lang/po`、`lang/mo` 和 `src/lang_stats.inc` 打包为名为 `translations` 的构建产物上传。
5. **打包与运行时加载**：各平台构建下载并使用该产物，游戏启动时由 `src/domains/systems/translations.h` 对应的实现负责切换并缓存当前语言。

## 本地验证命令

```sh
# 校验拆分与检查脚本，并检查完整模板
python3 -m unittest lang/test_split_pot.py lang/test_validate_pot.py
python3 lang/validate_pot.py lang/po/cataclysm-dda.pot

# 编译本地翻译产物（需先准备好 lang/po）
make -C lang -j2
```

> 主仓 `.github/workflows/detect-translation-file-changes.yml` 会拦截未经声明的 `lang/po/*.po` 或 `*.pot` 改动；处理方法见 [本地化与 Crowdin 指南](../contributing/localization.md)。

## 署名与安全边界

请保留译者署名与来源记录。所有 Crowdin 凭据只保存在 `CCB-Translations` 仓库密钥中，主仓不需要任何翻译密钥或部署密钥；上游同步失败时，绝不能用空文件或过期文件悄悄顶替。
