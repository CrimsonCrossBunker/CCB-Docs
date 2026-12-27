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
source_fingerprint: 34aa81ae81de31adebc1385db154e9d9de14bccb8413986e0a4399ab80b6f7ab
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: a74f73f0849918bd881d25307078ac5f364c9b0366f6ac0de77e696322581785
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/systems/translations.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/translations.h
- path: src/domains/systems/translations.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/translations.cpp
- path: src/domains/systems/translation_plural_evaluator.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/translation_plural_evaluator.cpp
- path: tools/lua_api/extract_translations.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/extract_translations.py
- path: tests/translations_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/translations_test.cpp
- path: tests/translation_system_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/translation_system_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.localization%29%3A+&body=Document+ID%3A+cpp.localization%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 本地化运行时

## 它负责什么（3 句话看懂）

本地化运行时就像游戏里的“实时翻译窗口”：启动或切换语言时读取对应的 gettext `.mo` 译文包，然后在界面绘制或脚本调用时按原文、上下文和复数规则查出当前语言的文字。
如果你只是想帮忙翻译游戏文本，请直接去读简单直观的 [参与翻译指南](../contributing/localization.md)；如果你想了解自动提取与翻译文件构建流水线，看 [本地化资源流程](../resources/translation.md)。
本页专供需要维护 C++ 翻译缓存、复数规则求值器或 Lua 静态文本提取脚本的开发者阅读。

## 最常用的场景与源码入口

- **我想查 C++ 翻译接口和语言切换**：`src/domains/systems/translations.h`、`translations.cpp`、`translation.h` 与 `translation_manager.{h,cpp}`（切换语言调用 `void set_language( const std::string &lang );` 或 `set_language_from_options()`）。
- **我想改复数规则或翻译缓存**：复数求值器位于 `src/domains/systems/translation_plural_evaluator.cpp`，带语言代际计数器的缓存在 `src/domains/systems/translation_cache.h`。
- **我想给 Lua Mod 提取可翻译字符串**：脚本 `tools/lua_api/extract_translations.py`（配合 `extract_translations_rules.py`）直接用 GNU `xgettext` 静态扫描字面量，**不会执行 Mod 的 Lua 代码**。它识别下面两类调用：
  - 静态延迟翻译：`ccb.content.text(...)`、`ccb.content.plural_text(...)`（保留源英文与上下文，显示时再按当前语言求值）
  - 运行期翻译：`ccb.services.translate(...)`、`ccb.services.translate_plural(...)`

## 核心规则与避坑点

- **`translate_marker` 不会真的翻译文字**：它只用来告诉提取脚本“这句英文要收进词条表”，原样返回英文。要直接给玩家看，必须调用 `_`、`pgettext`、`ngettext` 或 Lua 翻译函数。
- **不要把译文当成存档键值**：存档只保存稳定 ID 或源语言标识，切换语言后译文自然跟着变；否则玩家一换语言就会找不到原来的对象或设置。
- **保持占位符类型一致，不要手工拼句子**：不同语言的语序和单复数规则不一样，手工拼接翻译片段极易出现语法错误或格式崩溃。
- **缓存必须绑定语言代际**：每次调用 `set_language` 切换语言都会递增代际计数，避免界面继续读到旧语言的缓存译文。

## 完整工程细节（持久化 / 性能 / 验证）

### 所有权、依赖与构建开关

- **所有权**：翻译管理器持有当前 `.mo` 目录与缓存；C++ 源码、静态 JSON 与 Lua Mod 拥有源英文词条和上下文；调用方拥有格式化后的结果字符串。
- **依赖边界**：依赖 gettext 目录、语言包发现逻辑、提取与编译脚本、`fmt` 格式检查、字体回退表，以及挂在 `WorldRuntime` 上的次语言选项 `RuntimeTransientState::secondary_lang`（位于 `src/sim/world/world_runtime_services.h`）。不依赖 L3 界面布局。
- **生命周期**：从源码和 Mod 提取 `.pot` 模板 → 翻译成 `.po` 并编译成 `.mo`（由 CMake 的 `LOCALIZE=ON` 开关控制） → 启动或切换语言时加载并递增代际计数 → 界面绘制或 `ccb.services.translate` 按需查表。

### 性能

界面和日志每秒会频繁查译文；复用绑定代际计数的局部缓存，避免每帧重新解析翻译目录。

### 验证命令

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[translations]" --rng-seed 20261207
```

<details>
<summary>CCB 相对上游的架构变化</summary>

CCB 将翻译运行时移入 `src/domains/systems/`，把次语言字段 `secondary_lang` 迁到 `WorldRuntime`，并新增了兼容内置与第三方 Mod 的 Lua Platform v1 翻译接口和 `extract_translations.py` 静态提取脚本。

</details>
