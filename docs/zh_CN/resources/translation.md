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
translation_source_fingerprint: 61ecc9a9bda96ae9bd37ec8cce863c537cfd22b0588a3d9b8c116306003f7a23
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

本页记录 CCB 生产级翻译资产的提取、拆分、合并与 `.mo` 编译流水线。面向译者与 PR 贡献者的操作指南（含 Crowdin 入口、21 个拆分 `.pot` 明细与 PR 随附翻译政策）请见 [本地化与 Crowdin 指南](../contributing/localization.md)。

> **重要**：CCB 已彻底停用 Transifex（`.tx/config`），唯一翻译平台为 [Crowdin](https://crowdin.com/project/cataclysm-cleanwater-bomb)，同步仓为 [CrimsonCrossBunker/CCB-Translations](https://github.com/CrimsonCrossBunker/CCB-Translations)。

## 从源码到运行时

1. C++ 字符串使用标准 gettext 助手（`_()`、`pgettext()`、`n_gettext()`、`to_translation()` 等）；Lua Platform v1 字符串使用 `ccb.content.text(...)` / `plural_text(...)` 或 `ccb.services.translate(...)` / `translate_plural(...)`（由 `tools/lua_api/extract_translations.py` 静态提取）。
2. `CCB-Translations` 的 `sync-sources-to-crowdin.yml` 每日 2 次从主仓运行 `./lang/update_pot.sh` → `lang/validate_pot.py` → `lang/split_pot.py split --strip-line-numbers`，将 21 个 `.pot` 模板增量上传到 Crowdin。
3. `CCB-Translations` 的 `sync-translations-from-crowdin.yml` 每 6 小时拉取 25 个语种 `.po`，逐文件通过 `msgfmt -c` 校验后写入 `translations/` 并更新 `PROGRESS.md`。
4. 主仓的 `.github/workflows/build-translations.yml` **无需任何 Secret**，浅克隆 `CCB-Translations`，执行：
   - `python3 lang/split_pot.py merge ccb-translations --output-po-dir lang/po --min-locales 20`
   - `./lang/discard_invalid_po.sh`
   - `./lang/update_stats.sh`
   - `./lang/compile_mo.sh all`
   并上传包含 `lang/po`、`lang/mo` 与 `src/lang_stats.inc` 的 `translations` artifact。
5. 各平台构建消费该 artifact，运行时由 `src/translations.*` 选择并缓存语言。

## 本地验证入口

```sh
# 校验拆分/验证器与完整模板
python3 -m unittest lang/test_split_pot.py lang/test_validate_pot.py
python3 lang/validate_pot.py lang/po/cataclysm-dda.pot

# 编译本地翻译产物（若已准备好 lang/po）
make -C lang -j2
```

> 主仓 `.github/workflows/detect-translation-file-changes.yml` 会拦截未经声明的 `lang/po/*.po` / `*.pot` 改动；详见 [PR 随附翻译政策](../contributing/localization.md)。

## 归属与安全

保留译者署名与来源信息。所有 Crowdin 凭据仅保存在 `CCB-Translations` 仓库密钥中，主仓不需要任何翻译密钥或 Deploy Key；外部同步失败时不得用空/旧文件静默伪装成功。
