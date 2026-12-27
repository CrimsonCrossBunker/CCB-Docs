---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: resources.sound
title: 音效与音效包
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
last_human_reviewer: Pending human review
source_paths:
- src/legacy_frontends/audio/sound_backend.h
- src/legacy_frontends/audio/sdlsound.h
- src/domains/systems/sounds.h
- tests/sound_backend_test.cpp
source_symbols:
- namespace sounds
source_queries:
- sound_backend
source_fingerprint: 65b5cb8de8462b6a979e1070a494c6678b30c37be6492b4ce316686ef7104c37
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4bfe1579f7a2a6825fce3e2b8867b6d1daba7dafda8499e5492fc0888c92a745
prerequisites:
- platforms.ui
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
risk_group: resources-sound
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/resources/sound/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/resources/sound/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/resources/sound/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/resources/sound/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/legacy_frontends/audio/sound_backend.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/audio/sound_backend.h
- path: src/legacy_frontends/audio/sdlsound.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/audio/sdlsound.h
- path: src/domains/systems/sounds.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/sounds.h
- path: tests/sound_backend_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/sound_backend_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28resources.sound%29%3A+&body=Document+ID%3A+resources.sound%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 声音与音效包

CCB 把“玩法里的声音事件”和“真正播出来的音频”严格分开。`sounds` 命名空间只负责模拟层的听觉判定、怪物感知与提示标记；声音后端负责把编号和变体映射成音频文件、播放列表、声道、距离衰减与 SDL3 播放。

## 最小音效包怎么写

参考仓库内置的迷你示例 `data/sound/Menu_Sound_Test/`，一个最简音效包目录包含三类文件：`soundpack.txt`（声明 `NAME:` 与 `VIEW:` 显示名）、`musicset.json`（音乐播放列表）和 `soundset.json`（音效映射）。下面是一个可直接参考的 `soundset.json` 片段：

```json
[
  {
    "type": "sound_effect",
    "id": "menu_move",
    "volume": 100,
    "files": [ "menu_move.ogg" ]
  }
]
```

- `type`：固定填 `"sound_effect"`。
- `id`：对应的声音事件编号，需与游戏代码或数据发出的编号一致。
- `volume`：基础音量（示例为 `100`）。
- `files`：相对于当前音效包目录的音频文件列表；切勿写死本机绝对路径。

## 权威路径

- 玩法事件与分类：`src/domains/systems/sounds.h`。
- 唯一音频后端：`src/legacy_frontends/audio/sound_backend.h` 与基于 `SDL3` / `SDL3_mixer` 的 `src/legacy_frontends/audio/sound_backend_sdl3.cpp`（`SDL2` 已移除）。
- 初始化与音效加载协调：`src/legacy_frontends/audio/sdlsound.h`。
- 迷你测试夹具：`data/sound/Menu_Sound_Test/`。注：早期文档 `doc/SOUNDPACKS.md` 已不在当前 CCB 源码树中。

## 贡献与版权要求

代码与数据只负责发出稳定的声音编号、变体和场景上下文；就算编译时关掉了 `SOUND` 或音频设备初始化失败，玩法里的声音判定也必须照常工作，不能反过来依赖音频播放。

添加每条音频采样时，都要记录原始出处、作者、许可证、编辑处理、是否循环、格式与署名说明。音频归一化只能走有记录的处理流程，并注意补齐变体回退项。

### 角色语音与性别变体

部分角色声音事件使用 `_m` / `_f` 变体区分男女角色（例如 `deal_damage` 的 `hurt_m` /
`hurt_f`、`clean_up_at_end` 的 `death_m` / `death_f`）。角色咳嗽同样遵循这一约定：

- **角色咳嗽**：`ccb::domains::character::cough` 发出 `id = "misc"`，男性为 `variant = "cough_m"`，
  女性为 `variant = "cough_f"`。
- **优先级与通用回退**：播放时（`sounds_gameplay.cpp`）先通过 `has_exact_variant_sound`
  检查 soundpack 是否定义了对应的 `"cough_m"` 或 `"cough_f"`；若存在则**仅播放对应性别变体，不再
  使用通用 `"cough"`**；若不存在则回退到通用 `id = "misc"`、`variant = "cough"`（若连
  `"cough"` 也不存在，再按通用规则回退到 `"misc"` / `"default"`）。
- **怪物咳嗽**：不区分性别的怪物咳嗽事件仍直接发出 `id = "misc"`、`variant = "cough"`。

```json
[
  { "type": "sound_effect", "id": "misc", "variant": "cough_m", "files": [ "cough_m.ogg" ] },
  { "type": "sound_effect", "id": "misc", "variant": "cough_f", "files": [ "cough_f.ogg" ] },
  { "type": "sound_effect", "id": "misc", "variant": "cough", "files": [ "cough.ogg" ] }
]
```

## 验证方法

先检查 JSON 契约，再用带音效的构建跑音频后端测试（注意：`dev-tests` 默认关闭 `SOUND`，验证音频后端需使用开启了音效的预设，如 `linux-tiles-sounds-x64`）：

```sh
# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[sound_backend]" --rng-seed 20261207
```

发版或大改前，还应核对：JSON 引用文件是否存在、精确与回退变体、播放列表、循环与淡入淡出、声道分组、室内/夜间/季节切换、方向与音量衰减、缺文件提示、设备初始化失败以及无音效构建。

## 性能、打包与上游差异

预加载策略、解码后采样体积、同时发声的通道数和重复变体查找都会影响内存与帧耗时。打包时只带允许分发的资源，并保持文件名大小写一致；大型第三方音效包除非政策和许可证明确允许，应单独分发。

虽然 CCB 与上游保留了不少历史声音编号，但最终契约以 CCB 当前实际发出的场景和随包映射为准。搬运上游音效包时请按 CCB 事件实测，不要假设能直接全覆盖。
