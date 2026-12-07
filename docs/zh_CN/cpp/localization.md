---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.localization
title: 本地化运行时
language: zh_CN
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/systems/translations.h
- src/domains/systems/translations.cpp
- src/domains/systems/translation_plural_evaluator.cpp
- tools/lua_api/extract_translations.py
- tests/translations_test.cpp
- tests/translation_system_test.cpp
source_symbols:
- void set_language( const std::string &lang );
source_queries: []
source_fingerprint: 07e1f91c9cf25750629d6e98d12c78fe2bb790a9f47fb92c9c6dee0455fc9012
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4af9735d09737ef7d4473fc8cf5e1477fffaee6e4cd65664b120675e4de8e719
prerequisites:
- architecture.overview
depends_on:
- resources.translation
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: localization
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/localization/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/localization/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/localization/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/localization/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/systems/translations.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/translations.h
- path: src/domains/systems/translations.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/translations.cpp
- path: src/domains/systems/translation_plural_evaluator.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/translation_plural_evaluator.cpp
- path: tools/lua_api/extract_translations.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/lua_api/extract_translations.py
- path: tests/translations_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/translations_test.cpp
- path: tests/translation_system_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/translation_system_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.localization%29%3A+&body=Document+ID%3A+cpp.localization%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 本地化运行时

## 职责

本地化运行时（`src/domains/systems/translations.{h,cpp}`）管理语言选择、gettext `.mo` 目录加载、单复数与带上下文消息翻译、语言世代切换时的翻译缓存失效、类型安全格式化辅助以及静态/Lua `LocalizedText`（`ccb.content.text` / `ccb.content.plural_text`）的延迟翻译求值。

## 入口点

- 核心与复数求值：`src/domains/systems/translations.h`、`src/domains/systems/translations.cpp`、`src/domains/systems/translation.h`、`src/domains/systems/translation_plural_evaluator.cpp`
- 运行时语言切换：`void set_language( const std::string &lang );`、`set_language_from_options()`
- Lua Platform v1 翻译与提取：`src/scripting/lua_platform/`（`ccb.services.translate`、`ccb.services.translate_plural`、`ccb.content.text`、`ccb.content.plural_text`）与 `tools/lua_api/extract_translations.py`

## 数据所有权

翻译目录与管理器拥有当前语言目录与缓存状态；C++ 源码、`data/json/` 与 Lua Mod 拥有源英文 message ID 与上下文；调用方拥有格式化结果字符串；翻译缓存必须绑定语言代际计数器以防语言切换后返回旧译文。

## 依赖

依赖 gettext 目录、`locale` 路径发现、`POT`/`PO`/`MO` 提取与编译脚本、`fmt` 格式化检查、字体回退表、选项系统以及 `WorldRuntime` 次语言选项（`RuntimeTransientState::secondary_lang`），不依赖 L3 UI 布局实现。

## 生命周期

从源码与 Mod 提取 POT → 翻译为 PO 并编译为 MO（由 CMake `LOCALIZE=ON` 规则构建） → 启动或 `set_language` 切换时加载并递增代际计数 → 渲染或 `ccb.services.translate` 按当前目录惰性求值。

## 不变量

- 消息原文、上下文（context）与复数键稳定；译文占位符与源字符串类型严格匹配。
- `translate_marker` 仅用于提取标记，显示前必须经过真实翻译调用。
- `ccb.content.text` 与 `ccb.content.plural_text` 保留不可变 `LocalizedText` 源文本与上下文，不提前绑定加载期语言。

## 扩展点

用户可见字符串统一使用 `_`、带上下文 `pgettext` / `ngettext` 或 Lua `ccb.content.text` / `ccb.services.translate`，禁止手工拼接带语法变体的句子。

## 序列化

存档只保存持久 ID 或源语言标识，绝不把已翻译的 UI 显示文本写死为持久键值；语言选择属于用户选项，翻译缓存在加载时重建。

## 验证

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[translations]" --rng-seed 20261207
```

## 性能

UI 与日志高频调用翻译查询；依赖代际失效的局部缓存，避免每帧重复解析目录。

## CCB 差异

CCB 将翻译运行时迁入 `src/domains/systems/`，将 `secondary_lang` 迁至 `WorldRuntime`，并新增了兼容内置与用户 Mod 的 Lua Platform v1 翻译接口与 `extract_translations.py` 提取管线；更多资产流程见[本地化资源流程](../resources/translation.md)。
