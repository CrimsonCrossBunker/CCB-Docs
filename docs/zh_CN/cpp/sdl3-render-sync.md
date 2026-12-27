---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.sdl3-render-sync
title: SDL3 渲染同步草稿
language: zh_CN
status: draft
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
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- src/cata_tiles.cpp
- src/cata_shader.cpp
- src/pixel_minimap.cpp
- src/sdl_font.cpp
- src/sdltiles.cpp
- src/level_cache.h
- src/smooth_lighting.cpp
- data/shaders/lit_sample.glsl
- src/CMakeLists.txt
- tools/agent/test_shader_cmake_graph.py
source_symbols: []
source_queries: []
source_fingerprint: b6c9fb6600de97d5f52c1ceb26a11e7b1600e5bfb16dcc237b1591e91b8b71ed
authority: api-contract
verified_commit: 2c73fb184dc65321ffd1a10c8359949ac63e1205
verified_at: '2026-11-14'
generated: false
generated_by: null
include_in_search: false
include_in_ai_index: false
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 1227bd7ca8373ade72dd61a08bddaf81ec409947e45dcd11b94d6ae7e49b26d4
prerequisites: []
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- lua-contract
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/sdl3-render-sync/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/sdl3-render-sync/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/sdl3-render-sync/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/sdl3-render-sync/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/2c73fb184dc65321ffd1a10c8359949ac63e1205
source_urls:
- path: src/cata_tiles.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/cata_tiles.cpp
- path: src/cata_shader.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/cata_shader.cpp
- path: src/pixel_minimap.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/pixel_minimap.cpp
- path: src/sdl_font.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/sdl_font.cpp
- path: src/sdltiles.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/sdltiles.cpp
- path: src/level_cache.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/level_cache.h
- path: src/smooth_lighting.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/smooth_lighting.cpp
- path: data/shaders/lit_sample.glsl
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/data/shaders/lit_sample.glsl
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/CMakeLists.txt
- path: tools/agent/test_shader_cmake_graph.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/tools/agent/test_shader_cmake_graph.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.sdl3-render-sync%29%3A+&body=Document+ID%3A+cpp.sdl3-render-sync%0ALanguage%3A+zh_CN%0AVerified+commit%3A+2c73fb184dc65321ffd1a10c8359949ac63e1205%0A%0ADescribe+the+documentation+problem%3A%0A
search:
  exclude: true
---

# SDL3 渲染同步草稿

> 本页为草稿记录，对应依赖 CCB #987 SDL3 后端的渲染同步分支（尚未加入正式导航）。同步保留了上游作者及 #88716、#88880、#88720、#88318、#88754、#88873、#88888 的来源署名。

## 保留的 CCB 行为

地图记忆仍由模拟侧写入，渲染侧只读，没有恢复逐帧全图记忆扫描。`RenderPrep` 继续沿用稀疏行缓存、图层侧表和合并动态刷新；图集重载会检查 Lua 图块生成版本；Android 的输入唤醒和屏幕缩放边界也原样保留。

小地图把变化区块的像素和生物标记打包成批量几何绘制，同时保留 CCB 的区块缓存和组合纹理缓存。文字渲染使用共享字形页、货架式分配和四边形合批，并保留软件位图回退路径。着色和平滑光照接入 SDL3 着色器，并保留设备恢复与呈现修复边界。

喷涂过或朝向对角的载具图块暂时沿用经典绘制路径，以避免覆盖 CCB 原有的喷涂效果。这是一项兼容性限制，不能写成“所有图块都已切到新光照路径”。

## 当时的验证范围

`10` 个 SPIR-V 着色器已通过生成器编译，`39` 个受影响源码和测试编译单元已通过语法检查。由于旧版玩家类（`avatar`）和 `level_cache` 的内存布局已改变，不能把新文件链接到旧引擎对象上冒充匹配构建。

在 Clang 23、Release、C++17、SDL3、图块、声音、`zh_CN` 与唯一 Lua Platform v1 的配置下，组合分支 #1000 的匹配游戏程序和测试程序均编译成功。有效测试范围共 `992` 个案例：宽范围运行通过 `991` 个，另 `1` 个可见 NPC 用例暴露了测试初始化时的视距缓存假设；修正后，Lua 与视距组合的 `528` 个案例、`86,021` 条断言通过，另有 `6` 个集成回归通过 `2,567` 条断言。这些是分范围运行的结果，不能写成单次进程通过全部 `992` 个案例。

新程序通过了基础游戏及全部 `18` 个受影响且未废弃 Mod 的独立加载检查（共 `19` 个身份），覆盖 MoM 新维度和流亡族数据。加载通过不代表全部新增玩法、旧存档、真实显卡、全部桌面平台或 Android 真机都已经验收。

软件渲染路径和模拟显卡恢复测试已进入组合回归范围，但 DXIL、MSL、真实显卡、移动设备和性能基准场景仍未验证，本页不承诺帧率提升。

Windows 的 `vcpkg` 构建使用包内自带的 `glslangValidator` 和 `shadercross`；公共 GLSL 文件改动会触发重新编译，并按请求的 `spv`、`dxil`、`msl` 格式输出片元与顶点阶段。CMake 命令图的 `4` 个测试已通过（覆盖带空格的工具路径、SPIR-V 前置依赖、格式选择与非 `vcpkg` 构建），但这不代表已在本地实际执行 Windows 的 DXIL/MSL 编译。

## 接口检查命令

在 CCB 源码根目录运行下面的命令，确认 Lua 平台接口检查脚本通过：

```sh
# validation: lua-contract
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

Responsible human: LYHGLYTX。
