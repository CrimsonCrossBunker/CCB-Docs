---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: resources.shaders
title: SDL3 shader
language: zh_CN
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- tools/build_shaders.py
- .github/actions/build-sdl3-shaders/action.yml
- src/legacy_frontends/sdl/cata_shader.cpp
- data/shaders/nightvision.frag
source_symbols:
- shader::load_fragment
source_queries:
- spv,dxil,msl
source_fingerprint: be86ebbf8d947f8f633a380630e5f40d3e60b9345e7c723c3ce92d60e05b5b79
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: aa756206d579931b560cf6d91dd0d956fba62ee6f76a1e48a089af5792eb2db9
prerequisites:
- platforms.ui
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: resources-shaders
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/resources/shaders/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/resources/shaders/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/resources/shaders/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/resources/shaders/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: tools/build_shaders.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/build_shaders.py
- path: .github/actions/build-sdl3-shaders/action.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/actions/build-sdl3-shaders/action.yml
- path: src/legacy_frontends/sdl/cata_shader.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/sdl/cata_shader.cpp
- path: data/shaders/nightvision.frag
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/shaders/nightvision.frag
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28resources.shaders%29%3A+&body=Document+ID%3A+resources.shaders%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# SDL3 着色器

CCB 的桌面图形版统一使用 SDL3（`SDL2` 已移除）。打包前，系统会把人工编写的 GLSL 着色器源码编译成三种图形接口对应的中间文件；游戏运行时再按显卡实际支持的类型自动挑选：Vulkan 用 SPIR-V（`.spv`）、D3D12 用 DXIL（`.dxil`）、Metal 用 MSL（`.msl`）。

## 三步改完并重编着色器

### 第 1 步：编辑源文件

只改 `data/shaders/` 下的 `*.frag` 和 `*.vert`（例如片元着色器 `data/shaders/nightvision.frag`）。千万不要直接手改编译出来的 `.spv`、`.dxil`、`.msl` 二进制文件。

### 第 2 步：重编全部目标格式

确保已安装 `glslangValidator` 和 `SDL_shadercross`（`shadercross`），在仓库根目录执行：

```sh
python3 tools/build_shaders.py --shader-dir data/shaders --formats spv,dxil,msl
```

可用 `--shader <路径>` 只编单个文件，或通过环境变量 `GLSLANG`、`SDL_SHADERCROSS` 指定自定义工具路径。即使只请求 `dxil` 或 `msl`，脚本也会先生成 `.spv` 作为中间产物。

### 第 3 步：验证构建依赖图

跑下面的 Python 检查确认 CMake 着色器依赖图没有断链：

```sh
# validation: cpp-tests
python3 tools/agent/test_shader_cmake_graph.py
```

> 缺少 `glslangValidator` 或 `shadercross` 而导致脚本失败（退出码 `3`）时，不能算作着色器验证通过。

## 权威流水线与生成边界

- 人工维护源码：`data/shaders/*.frag` 与 `*.vert`（共享头文件如 `nightvision_presets.glsl`）。
- 编译脚本：`tools/build_shaders.py`，负责把 GLSL 转成三种目标格式并可选更新标记文件（`--stamp`）。
- CI 工具链：`.github/actions/build-sdl3-shaders/action.yml` 会固定版本构建 `SDL_shadercross`、生成全部三种格式和标记文件，并作为构建产物上传。
- 运行时加载：`src/legacy_frontends/sdl/cata_shader.cpp` 负责按当前图形驱动选择并持有着色器对象。

`.spv`、`.dxil`、`.msl` 与 `build-*.stamp` 都属于生成产物。除非主仓库的生成文件规则明确要求跟踪，否则它们只保存在 CI 或发布阶段的构建产物中。

## 运行时要求与验证

- 编译产物文件名和阶段（片元/顶点）必须与 GLSL 源文件严格对应，着色器变量和采样器数量也要与运行时创建时一致。
- 发布包里至少要包含当前显卡能读取的一种格式；产物缺失或损坏时应输出清晰报错日志；渲染器重置后要能安全释放并重建着色器与渲染状态。
- 涉及变量、绑定槽位或优先后端调整时，必须重新编译全部三种格式，并在代表性的 Vulkan、D3D12 或 Metal 环境下启动检查，对比受控截图和失败回退路径。
- 避免在运行时现场编译着色器，也不要在每次绘制时反复重建渲染状态。
