---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: platforms.android
title: Android 开发
language: zh_CN
status: active
doc_type: how-to
audiences:
- new-contributor
- experienced-contributor
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- android/AGENTS.md
- android/app/build.gradle
- android/app/jni/CMakeLists.txt
- android/app/src/main/java/com/crimsoncrossbunker/cataclysmcb/AndroidHudModel.java
- .github/workflows/release-android-bundle.yaml
source_symbols:
- final class AndroidHudModel
source_queries:
- assembleDebug
source_fingerprint: 2c86d8192917156d955978555cd6fafd82c84c20312d5128c11295c76067c7ec
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 6478ca03da14095f3029045c20e85c8081dcaf98af20d3973c01f9dd35f5b46f
prerequisites:
- platforms.matrix
- build.overview
depends_on:
- platforms.ui
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- android-unit
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: platforms-android
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/android/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/android/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/android/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/android/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: android/AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/android/AGENTS.md
- path: android/app/build.gradle
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/android/app/build.gradle
- path: android/app/jni/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/android/app/jni/CMakeLists.txt
- path: android/app/src/main/java/com/crimsoncrossbunker/cataclysmcb/AndroidHudModel.java
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/android/app/src/main/java/com/crimsoncrossbunker/cataclysmcb/AndroidHudModel.java
- path: .github/workflows/release-android-bundle.yaml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/release-android-bundle.yaml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28platforms.android%29%3A+&body=Document+ID%3A+platforms.android%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Android 开发与打包指南

CCB 的 Android 版由 **Gradle 应用层（Java）** 和 **NDK/CMake 原生游戏核心（C++）** 两部分组成，画面同样统一使用 SDL3，并按处理器架构（ABI）编译原生库、打包游戏数据和翻译资源。

## 1. 关键入口文件

- `android/gradlew`、`android/app/build.gradle`、`android/app/jni/CMakeLists.txt`：应用和原生 C++ 构建配置（并发数 `j`、是否带翻译 `localize` 和语言列表 `languages` 也可在 `android/gradle.properties` 里覆写）。
- `android/app/src/main/AndroidManifest.xml` 及 `android/app/src/main/java/`：Activity 生命周期、存储路径、触控 HUD 和对话框桥接。
- `.github/workflows/matrix.yml`：当前的 Android `arm64-v8a` 自动化构建任务（仅构建不运行真机）。
- `.github/workflows/release-android-bundle.yaml`：手动触发生成并签名的 Google Play `.aab` 安装包流程。

## 2. 两步跑通单测与调试 APK

进入 `android/` 目录，先跑最快的 JVM 单元测试（不依赖 NDK），配置好 SDK/NDK 后再打调试 APK：

```sh
# validation: android-unit
cd android && ./gradlew test
./gradlew assembleDebug
```

- **`./gradlew test`**：检查 Android HUD 模型、几何布局和配置校验等纯 Java 单元测试，速度很快。
- **`./gradlew assembleDebug`**：需要本机装齐 SDK/NDK，会把原生 C++ 库和游戏资源一起打进调试包。
- 反馈结果时，写清：构建变体（debug/release 或 `-new-ui`）、架构（ABI，如 `arm64-v8a`）、SDK/NDK 版本、Gradle/Java 版本、SDL3 版本、真机/模拟器型号及安装结果。

## 3. Java 与 C++ 的分工边界

- **Java 层负责**：应用前后台暂停与恢复、手机存储路径、触控 HUD、编辑框与系统对话框，通过约定接口调用底层。
- **原生 C++ 层负责**：游戏核心模拟与 SDL3 渲染。改动时要注意屏幕重建、输入法文本输入、触控坐标换算、存储权限，以及不要破坏桌面端行为。

## 4. 打包卫生与报错排查

- **绝对不要提交**：`local.properties`、本机 SDK 路径、签名密钥库（keystore）、密码、签名 APK/AAB、Gradle 缓存和生成的原生库。正式签名密钥只放在自动化构建密钥管理里；调试包装得上不代表正式签名或商店审核没问题。
- **报错时请收集**：提交号、构建变体/ABI、设备与 Android API 版本、具体 Gradle 任务名、第一条 Gradle/CMake 错误，以及相关的 `logcat` 崩溃片段（先分清是 Java 异常、C++ 崩溃堆栈、资源复制失败还是存储权限问题）。
