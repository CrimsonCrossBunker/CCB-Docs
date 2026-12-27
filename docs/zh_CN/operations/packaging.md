---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: operations.packaging
title: 打包
language: zh_CN
status: active
doc_type: how-to
audiences:
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- .github/workflows/release.yml
- .github/workflows/release-android-bundle.yaml
- build-scripts/windist.ps1
- Makefile
source_symbols: []
source_queries:
- Experimental Release
source_fingerprint: 933c3ed0155a9c157a56a2eb8afee68a6bae92736736b8e0efccf03dcbe611e4
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 184a4bb443aa91bb98e7fd12180097c85120765c18b46b4fbdf1412f4eca19e4
prerequisites:
- platforms.matrix
- validation.testing
depends_on:
- resources.translation
- resources.tiles
- resources.fonts
- resources.sound
- resources.shaders
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: release
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/operations/packaging/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/operations/packaging/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/operations/packaging/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/operations/packaging/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: .github/workflows/release.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/release.yml
- path: .github/workflows/release-android-bundle.yaml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/release-android-bundle.yaml
- path: build-scripts/windist.ps1
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/build-scripts/windist.ps1
- path: Makefile
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/Makefile
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28operations.packaging%29%3A+&body=Document+ID%3A+operations.packaging%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 打包

打包不只是把代码编译出来：它要把可执行程序，连同脱离开发环境后运行所需的全部数据、图块、翻译、着色器、动态库、许可证、启动器与平台元数据组装在一起。**编译通过不等于打包成功。**

## 权威入口

- 发布流水线：`.github/workflows/release.yml` 与 `.github/workflows/release-android-bundle.yaml`（控制最终包名、依赖与上传）。
- Windows 打包脚本：`build-scripts/windist.ps1`（组装 `bindist/` 并压缩成 `Cataclysm-Cleanwater-Bomb.zip`）。
- Linux / macOS 打包目标：`Makefile` 中的 `bindist` 与 `install` 目标；Android 包体（APK / AAB）由 `android/` 下的 Gradle 任务生成。

## 打包前要确认的输入

不要直接从平时改代码的脏目录里随手挑文件打包。每次打包前应记录清楚：源码提交或标签、编译器与依赖版本、功能开关（图形版或无头版，旧 `CURSES` 界面已退役；SDL3、音效、多语言、Lua）、目标架构或 ABI、构建类型，以及随包使用的翻译产物、着色器产物与图块资源来源。

## 分平台检查清单

- **Windows（`build-scripts/windist.ps1`）**：
  - 确认已带上 `cataclysm-tiles.exe`、`zzip.exe`、`ccb_bevy_ecs_coop.dll`（缺此文件脚本会直接中止）。
  - 确认已收集 `mpg123` 系列 DLL（`libmpg123` / `out123` / `syn123`）以及对应的 `LICENSE-mpg123.txt`，否则缺少 MP3 播放支持或违反 LGPL 授权要求。
  - 确认已拷入 `lang/mo`、`data`、`doc`、`gfx`、`LICENSE.txt`、`LICENSE-OFL-Terminus-Font.txt`、`README.md`、`VERSION.txt`，并按脚本清理不需要随游戏分发的 `data/cache`、`data/mods/TEST_DATA`、`data/lua/reference`、`data/lua/types`、`data/reference`、`data/screenshots`。
  - 在没有开发者 `PATH` 环境变量的干净机器上启动测试，检查 DLL 与 PDB 调试符号是否配对、路径大小写和编码是否正常。
- **Linux**：
  - 核对动态库依赖（或预期的静态库集合）、数据目录位置、可执行权限、桌面图标元数据以及压缩包解压后的目录结构。
  - 确认随包带齐着色器（`.spv` / `.dxil` / `.msl`）与翻译文件 `.mo`（`release.yml` 在构建前会校验它们是否为空或缺失）。
- **macOS**：
  - 核对通用包（`x64` 与 `arm64`）架构完整性、应用包内数据/着色器/翻译路径、可执行权限以及签名或公证状态。
- **Android**：
  - 核对构建变体与 ABI、应用清单、资源与原生库、版本号与版本名、签名状态、全新安装与覆盖升级，以及真机能否正常启动。

## 打包后的冒烟测试

把打好的包解压或安装到**全新目录**后，按顺序检查：能否正常启动 -> 创建并读取一个新世界 -> JSON 与 Mod 加载正常 -> 目标版本对应的 Lua 接口可用 -> 翻译、字体、图块、声音和着色器正常 -> 存档写入位置正确 -> 正常退出无报错。任何有意省略的功能都要如实写明。

## 安全、许可证与产物政策

- 签名密钥、密码、服务令牌和本地证书绝不能放进仓库文件或日志。
- 最终包里必须带齐所需的许可证和归属声明（以及对应的源码提交参考）；上线前应直接扫描打包后的最终文件，而不只是检查源码目录，以防混入凭据或本机绝对路径。
- 除非主仓库的生成文件规则明确要求，否则不要把安装包、构建目录、调试符号或生成的着色器/翻译文件提交进 Git；安装包与配套符号表统一作为 CI 或发布阶段的构建产物保存，并记录保留期与恢复方式。
