---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.lua-bridge
title: Native Lua bridge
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
- doc/VEHICLE_POWERTRAIN.md
- src/lua_platform_vehicles.cpp
- src/lua_platform_world_content.cpp
- src/veh_type.cpp
- src/veh_type.h
- src/vehicle.cpp
- data/json/vehicleparts/tires.json
- .github/workflows/lua-contract.yml
- .github/workflows/matrix.yml
- ai/test-matrix.yml
- Makefile
- android/app/build.gradle
- android/app/jni/CMakeLists.txt
- build-scripts/gha_compile_only.sh
- data/lua/LUA_FIRST_PLATFORM.md
- data/lua/types/ccb_platform_v1.d.lua
- src/CMakeLists.txt
- src/lua/CMakeLists.txt
- src/lua/lua.hpp
- src/lua_platform_loader.h
- src/lua_platform_loader.cpp
- src/lua_platform_runtime.h
- src/lua_platform_runtime.cpp
- src/sol/CMakeLists.txt
- src/sol/config.hpp
- tools/lua_api/check_cmake_contract.py
- tools/lua_api/generate_platform_native_inventory.py
- tools/lua_api/test_check_cmake_contract.py
- tests/lua_platform_test.cpp
- tools/create_lua_mod.py
- tools/lua_api/mod_sdk.py
- data/lua/LUA_FIRST_EOC_WORKFLOW.md
- src/lua_platform_runtime_services.cpp
- src/lua_platform_interaction.cpp
- src/lua_platform_runtime_lifecycle.cpp
- src/lua_platform_runtime_hooks.cpp
- src/lua_platform_state.cpp
- src/lua_platform_content_items.cpp
- src/lua_platform_content_character.cpp
- src/debug_console.cpp
- src/mod_manager.cpp
- tools/lua_api/inspect_state.py
- tools/lua_api/extract_translations.py
- tests/lua_platform_callback_diagnostic_test.cpp
- tests/lua_platform_content_translation_test.cpp
- tests/lua_platform_test_05_tasks.cpp
- tests/mod_manager_test.cpp
- tests/lua_platform_test_02_loader.cpp
- tools/lua_api/fixtures/native_probe/ccb_native_probe.c
- tests/lua_platform_tonic_lifecycle_test.cpp
- src/mod_id_compat.h
- src/lua_platform_bindings_values.cpp
- src/lua_platform_variables.cpp
- tests/lua_platform_string_variables_test.cpp
- tests/lua_platform_day_semantic_test.cpp
- tests/lua_platform_environment_predicate_test.cpp
- tests/lua_platform_random_range_test.cpp
- src/lua_platform_effects.cpp
- tests/lua_platform_effects_test.cpp
- tools/lua_api/test_mod_sdk.py
- tools/migrate_lua_first.py
- src/lua_platform_creatures.cpp
- src/game.cpp
- src/lua_platform_martial_arts.cpp
- tests/lua_platform_technique_description_test.cpp
- ai/lua-first-replacement-ledger.yml
- src/lua_platform_trade.cpp
- src/lua_platform_npc_services.cpp
- src/lua_platform_mutations.cpp
- src/flexbuffer_json.cpp
- src/flexbuffer_json.h
- tests/lua_platform_persistent_integer_test.cpp
- src/mp_inventory_activity.cpp
source_symbols:
- platform_version = 1
- initialize_state(
- install_runtime_api(
- configure_lua_platform
- validate_cmake_contract
- INSTALLER_SPECS
source_queries:
- PROPERTIES LANGUAGE C
- $(COMPILE.c)
- '#define SOL_BUILD_CXX_MODE 1'
- 'CATA_ENABLE_LUA_PLATFORM: ${{ matrix.lua_platform }}'
- 'lua_platform: 1'
- -DCATA_ENABLE_LUA_PLATFORM="${CATA_ENABLE_LUA_PLATFORM:-1}"
- -DCATA_ENABLE_LUA_PLATFORM=ON
source_fingerprint: e1fc8e13186b8fa174b58f23fcb49de104e13f51d47daeca33a1c1f1077eecff
authority: api-contract
verified_commit: 6093d0b60e8920c9f2c221203d662ea4e08c479d
verified_at: '2026-11-15'
generated: false
generated_by: null
include_in_search: false
include_in_ai_index: false
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 77c820e0d2678b8bb26c516a0f0ee690768f52abd62d06da06ac8373b492201b
prerequisites:
- cpp.mod-loading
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
pending_source_pr: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/1400
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/lua-bridge/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/lua-bridge/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/lua-bridge/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/lua-bridge/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/6093d0b60e8920c9f2c221203d662ea4e08c479d
source_urls:
- path: doc/VEHICLE_POWERTRAIN.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/doc/VEHICLE_POWERTRAIN.md
- path: src/lua_platform_vehicles.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_vehicles.cpp
- path: src/lua_platform_world_content.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_world_content.cpp
- path: src/veh_type.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/veh_type.cpp
- path: src/veh_type.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/veh_type.h
- path: src/vehicle.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/vehicle.cpp
- path: data/json/vehicleparts/tires.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/data/json/vehicleparts/tires.json
- path: .github/workflows/lua-contract.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/.github/workflows/lua-contract.yml
- path: .github/workflows/matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/.github/workflows/matrix.yml
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/ai/test-matrix.yml
- path: Makefile
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/Makefile
- path: android/app/build.gradle
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/android/app/build.gradle
- path: android/app/jni/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/android/app/jni/CMakeLists.txt
- path: build-scripts/gha_compile_only.sh
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/build-scripts/gha_compile_only.sh
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/data/lua/types/ccb_platform_v1.d.lua
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/CMakeLists.txt
- path: src/lua/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua/CMakeLists.txt
- path: src/lua/lua.hpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua/lua.hpp
- path: src/lua_platform_loader.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_loader.h
- path: src/lua_platform_loader.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_loader.cpp
- path: src/lua_platform_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_runtime.h
- path: src/lua_platform_runtime.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_runtime.cpp
- path: src/sol/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/sol/CMakeLists.txt
- path: src/sol/config.hpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/sol/config.hpp
- path: tools/lua_api/check_cmake_contract.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tools/lua_api/check_cmake_contract.py
- path: tools/lua_api/generate_platform_native_inventory.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tools/lua_api/generate_platform_native_inventory.py
- path: tools/lua_api/test_check_cmake_contract.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tools/lua_api/test_check_cmake_contract.py
- path: tests/lua_platform_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tests/lua_platform_test.cpp
- path: tools/create_lua_mod.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tools/create_lua_mod.py
- path: tools/lua_api/mod_sdk.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tools/lua_api/mod_sdk.py
- path: data/lua/LUA_FIRST_EOC_WORKFLOW.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/data/lua/LUA_FIRST_EOC_WORKFLOW.md
- path: src/lua_platform_runtime_services.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_runtime_services.cpp
- path: src/lua_platform_interaction.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_interaction.cpp
- path: src/lua_platform_runtime_lifecycle.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_runtime_lifecycle.cpp
- path: src/lua_platform_runtime_hooks.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_runtime_hooks.cpp
- path: src/lua_platform_state.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_state.cpp
- path: src/lua_platform_content_items.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_content_items.cpp
- path: src/lua_platform_content_character.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_content_character.cpp
- path: src/debug_console.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/debug_console.cpp
- path: src/mod_manager.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/mod_manager.cpp
- path: tools/lua_api/inspect_state.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tools/lua_api/inspect_state.py
- path: tools/lua_api/extract_translations.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tools/lua_api/extract_translations.py
- path: tests/lua_platform_callback_diagnostic_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tests/lua_platform_callback_diagnostic_test.cpp
- path: tests/lua_platform_content_translation_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tests/lua_platform_content_translation_test.cpp
- path: tests/lua_platform_test_05_tasks.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tests/lua_platform_test_05_tasks.cpp
- path: tests/mod_manager_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tests/mod_manager_test.cpp
- path: tests/lua_platform_test_02_loader.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tests/lua_platform_test_02_loader.cpp
- path: tools/lua_api/fixtures/native_probe/ccb_native_probe.c
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tools/lua_api/fixtures/native_probe/ccb_native_probe.c
- path: tests/lua_platform_tonic_lifecycle_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tests/lua_platform_tonic_lifecycle_test.cpp
- path: src/mod_id_compat.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/mod_id_compat.h
- path: src/lua_platform_bindings_values.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_bindings_values.cpp
- path: src/lua_platform_variables.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_variables.cpp
- path: tests/lua_platform_string_variables_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tests/lua_platform_string_variables_test.cpp
- path: tests/lua_platform_day_semantic_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tests/lua_platform_day_semantic_test.cpp
- path: tests/lua_platform_environment_predicate_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tests/lua_platform_environment_predicate_test.cpp
- path: tests/lua_platform_random_range_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tests/lua_platform_random_range_test.cpp
- path: src/lua_platform_effects.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_effects.cpp
- path: tests/lua_platform_effects_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tests/lua_platform_effects_test.cpp
- path: tools/lua_api/test_mod_sdk.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tools/lua_api/test_mod_sdk.py
- path: tools/migrate_lua_first.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tools/migrate_lua_first.py
- path: src/lua_platform_creatures.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_creatures.cpp
- path: src/game.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/game.cpp
- path: src/lua_platform_martial_arts.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_martial_arts.cpp
- path: tests/lua_platform_technique_description_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tests/lua_platform_technique_description_test.cpp
- path: ai/lua-first-replacement-ledger.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/ai/lua-first-replacement-ledger.yml
- path: src/lua_platform_trade.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_trade.cpp
- path: src/lua_platform_npc_services.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_npc_services.cpp
- path: src/lua_platform_mutations.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/lua_platform_mutations.cpp
- path: src/flexbuffer_json.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/flexbuffer_json.cpp
- path: src/flexbuffer_json.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/flexbuffer_json.h
- path: tests/lua_platform_persistent_integer_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/tests/lua_platform_persistent_integer_test.cpp
- path: src/mp_inventory_activity.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6093d0b60e8920c9f2c221203d662ea4e08c479d/src/mp_inventory_activity.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.lua-bridge%29%3A+&body=Document+ID%3A+cpp.lua-bridge%0ALanguage%3A+zh_CN%0AVerified+commit%3A+6093d0b60e8920c9f2c221203d662ea4e08c479d%0A%0ADescribe+the+documentation+problem%3A%0A
search:
  exclude: true
---

# Native Lua bridge

## 契约范围

CCB 只支持 Lua-first Platform v1。Mod 通过 `require("ccb")` 获得包内 `ccb` 表；权威公开
声明是 `data/lua/types/ccb_platform_v1.d.lua`。已删除的 Lua API v5、manifest/capability
模型以及 `game.*` 兼容入口都不属于当前 bridge，也不得作为第二套运行时恢复。

Platform 是受信任的进程内扩展边界，不是进程级沙箱。loader 为每个 Mod 创建独立 Lua
state，维护所属 Mod 的 `ccb` 入口；引擎继续拥有原生对象、registries 和生命周期。
Lua 侧只通过 Platform v1 声明的 value、snapshot 和代际检查 handle 访问这些对象。

## 公共入口与生命周期

`src/lua_platform_loader.cpp` 负责发现 `main.lua`/可选 `mod.lua`、创建 state、安装
`package.loaded["ccb"]`、解析 Mod 根目录内的模块，并管理候选 runtime 的准备、提交、回滚
与替换。`src/lua_platform_runtime_api.cpp` 及按领域拆分的 `src/lua_platform_*.cpp` 安装
`ccb.content`、`ccb.runtime`、`ccb.dialogue`、`ccb.services`、`ccb.state`、
`ccb.tasks` 和 `ccb.presentation` 的原生实现。

公共 symbol 必须同时存在于原生 registration、LuaLS 声明和生成 inventory，并由 Platform
contract/coverage tests 证明。说明性文档不能替代这些来源。

## 统一的 bundled Lua ABI

Make、桌面 CMake 和 Android 都编译仓库内同一组 `src/lua/*.c`，并统一使用 Lua 的标准 C
ABI：

| 构建入口 | ABI 约束 |
| --- | --- |
| `Makefile` | 把 bundled Lua 放入 `LUA_C_SOURCES`/`C_SOURCES`，用 `$(COMPILE.c) -x c` 编译。 |
| `src/lua/CMakeLists.txt` | 对 `LUA_SOURCES` 设置 `PROPERTIES LANGUAGE C`，再生成 `liblua`。 |
| `android/app/jni/CMakeLists.txt` | Android 工程启用 C 与 C++，并复用 `src/lua` 子目录，因此继承相同的 `LANGUAGE C` 契约。 |

`CATA_ENABLE_LUA_PLATFORM` 控制是否链接 Platform。启用时，桌面 CMake 通过
`configure_lua_platform()` 传播 `libsol`，Android 链接同一 `libsol`；Make 则把 Lua C
objects 与 Platform C++ objects 放入同一最终链接。关闭时必须走 disabled stub，而不能留下
部分 Lua runtime。

## C++ 与 sol2 linkage

Platform C++ 翻译单元对直接使用的 Lua headers 加 `extern "C"`；`src/lua/lua.hpp` 也提供
相同的 C-linkage wrapper。sol2 本身由 C++ 编译，所以 `src/sol/config.hpp` 定义
`SOL_BUILD_CXX_MODE=1`，但这不改变 Lua library 的 ABI。

不得定义 `SOL_USE_CXX_LUA`，也不得把 bundled `*.c` 改成 `LANGUAGE CXX`。这两种做法都会
让一侧期待 C++ linkage、另一侧导出 C symbols，从而在最终链接时产生 Lua API undefined
references。正确不变量是：Lua runtime 使用 C 编译；所有 C++/sol2 调用者按 C linkage 声明
Lua API。

## 扩展与变更清单

修改 bridge 时应按以下边界完成一个批次：

1. 在对应领域的 `lua_platform_*.cpp` 中实现并注册 native 操作；
2. 同步 `ccb_platform_v1.d.lua`、native inventory 和 Platform contract；
3. 保持 Make/CMake/Android 的 Lua source set 与 C ABI 一致；
4. 添加或更新聚焦 behavior、parity、coverage 和 disabled-build tests；
5. 只有在源码、声明、生成 inventory 和测试一致后才更新生成 reference。

### 变量写入结果与原生字符串范围

本批 Platform v1 的 `ccb.services.variables.set`、`remove`、`set_global`、
`remove_global` 和 `set_resolved` 接受可选 `include_before = false`。
默认仍返回旧值；关闭时省略结果中的 `before`，并跳过旧值到 Lua 的转换。
这适用于只需要写入副作用、且旧值可能超出结构化转换限额的调用；新值的校验
和回调上下文变量的键限制仍然适用。

角色、物品、载具和全局原生变量的运行时键遵循原生字符串范围；顶层原生标量
字符串保留完整字节。回调上下文及其间接查找入口仍有独立的键限制，嵌套数组
仍受结构化转换限额约束。运行时可使用含 NUL 的原生键，但持久化路径未证明
此类键能在存档后往返。迁移器仅在原生语义有依据的路径采用这些范围；
这批测试与接口存在本身不构成全部 EOC 条目已验证的证据。

## Contract 与 build gates

`Lua public contract` workflow 运行 LuaLS、native inventory、Platform contract、coverage、
CMake/ABI checker 和 `tools/lua_api` 单元测试。`check_cmake_contract.py` 明确拒绝
`LANGUAGE CXX` 和 `SOL_USE_CXX_LUA`，并检查 `libsol` 仍为可选且正确传播。

这些静态 gate 之外，PR 的正交 build matrix 还必须实际编译并链接启用 Platform 的 Make、
桌面 CMake 和 Android 配置。静态 checker 证明配置文本的不变量；真正的 build job 证明
编译器、链接器和目标平台能够消费该 ABI。任一类结果都不能由另一类结果替代。

按完整领域批次实现并集中验收，输入不变时复用已通过证据。工具、文档和模板改动不要求
默认重编译游戏；原生或构建配置改动再选择对应编译与运行验证。全量 JSON/EOC 审计用于
内容迁移、等价性声明或删除 EOC。单个检查器用于失败诊断，本地统一契约入口为：

```sh
# validation: lua-contract
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

## Mod 编辑器与升级检查

新建 Mod 时，脚手架默认附带可选的 `.luarc.json` 和 `.ccb-sdk/`：

```sh
python3 tools/create_lua_mod.py /path/MyMod --template complete
```

在启用 LuaLS 的编辑器中打开该目录即可使用补全与参数诊断。SDK 保存所选 CCB 声明的原样
副本、Platform 主版本和 SHA-256；可以用 `--declarations /path/game/data/lua/types/ccb_platform_v1.d.lua`
选择目标游戏包里的声明。配置使用相对路径，移动项目后仍可使用。快照不会自动更新，也不能
证明当前运行的可执行文件或存档兼容。`--no-editor` 可省略编辑器文件，运行时仍只用游戏提供的
`require("ccb")`；模板在注册内容前检查 Platform 主版本。

安装 LuaLS 后，可以直接检查 Mod，或比较两个项目的 SDK：

```sh
python3 tools/lua_api/mod_sdk.py check /path/MyMod
python3 tools/lua_api/mod_sdk.py compare /path/OldMod /path/NewVersionScaffold
```

`check` 可用 `--language-server /absolute/path/to/lua-language-server` 指定现有服务器。
结果包含绝对文件路径、行列、错误代码及参数类型说明；退出码 0 表示没有静态诊断，1 表示有
诊断，2 表示配置或检查器失败。检查器崩溃或未输出报告不能被当作通过。`compare` 只报告声明
的新增、删除和签名变化，不修改项目，也不保证行为或存档兼容。

现有声明仍有类型注解缺口。静态检查不审计 SDK 声明库，不执行 Mod、不验证原生内容 ID，
也不取代游戏加载和行为验证。普通运行错误仍使用 `debug.log` 中已有的 Mod/handler 上下文；
这一批没有实现游戏内调试器、状态/任务检查器或原生兼容版本协商。

CI 固定 LuaLS 3.19.1 下载包及 SHA-256，实际检查两种模板，并验证未知 API、错误参数和缺失
参数能产生诊断。本地可设置 `CCB_LUALS`，在同一个契约套件里启用这些集成测试：

```sh
CCB_LUALS=/path/lua-language-server python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
python3 tools/test_create_lua_mod.py
```

## 已采纳的信任策略与实施边界

已采纳的目标是所有来源的 Mod 均由玩家自行决定信任，并承担对系统的风险：开放完整标准库，
以及平台支持的外部 Lua 模块和原生动态库。每个 Mod 的独立 state 用于名称和 owner 管理，
不能隔离进程崩溃。默认不施加全局指令/内存配额；`ccb` 的参数、句柄、生命周期和持久数据
校验继续保留。原生模块作者负责系统、架构、Lua ABI 与依赖适配。

加载器已实现下述开放策略和发现阶段告知。整合的编译、运行结果与验证配置记录在
[源码 PR #768](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/768)；
游戏界面人工验收与各平台原生模块打包仍需要各自证据。

## PR artifacts 的边界

PR artifacts 是成功 build 的下载副本和结果导航，用于人工试用与诊断；它们不是 Lua API、
ABI、loader、生命周期或运行时行为契约。artifact 名称、压缩格式、保留期、PR comment 链接，
甚至可选上传是否成功，都不能作为 Platform 正确性的证明。契约证据来自上述源码、检查器与
build job；artifact 发布 workflow 只消费这些 job 的结果，不得反向定义运行时。

## 有界语义验收与持续药剂示例

相关源码已通过 [#751](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/751)
和 [#752](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/752) 合并。
覆盖范围以源仓库的语义账本和测试为准，不代表全部 EOC 已完成替代。

- `services.skills.offered(teacher, student)` 返回 `CcbResult`，其 `value` 包含
  `items`（最多 256 个技能 ID）、`total`、`returned` 和 `truncated`。
  教学依据学生的理论知识等级。双方必须是有效角色句柄。
- 技能教学和可见突变查询必须有明确的双方角色；无法证明另一方时保留迁移提示，
  不猜测为玩家，也不把教学条件直接替换为 `false`。
- 效果添加保留零时长和有符号强度的原生含义；负强度不是增量操作。
  士气区间迁移按原生上下界含义生成随机整数，支持反向书写的上下界。
- `Lua_First_Example` 的药剂消耗一枚净化电池，通过原生效果事件启动三次耐力脉冲，
  并保存冷却与剩余任务。原生测试验证角色文件及新 Lua 运行时的状态恢复和任务不重复。

验收测试位于源码仓库的 `tests/lua_platform_*_semantics_test.cpp`、
`tests/lua_platform_mutations_test.cpp`、`tests/lua_platform_effects_test.cpp` 和
`tests/lua_platform_tonic_lifecycle_test.cpp`。这是原生集成证据；静态引擎定义在测试中
保留缓存，不声称已完成手工 UI 验收或完整进程重启验收。

## 可信加载、诊断与作者工具

本节对应源码变更 [#755](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/755)、
[#756](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/756)、
[#757](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/757)、
[#758](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/758)、
[#759](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/759)、
[#760](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/760)、
[#761](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/761)、
[#762](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/762)、
[#763](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/763)、
[#764](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/764)、
[#765](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/765)、
[#766](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/766) 和
[#767](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/767)。
上述变更统一整合到 [#768](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/768)。
本页 `verified_commit` 固定对应的源码版本；编译配置、原生回归和共享库加载的实际结果
统一查阅该 PR 的验收记录。测试源码存在本身不代表通过。

### 加载与失败诊断

#755 的实现开放完整标准库与普通 `package` 搜索器。Mod 本地搜索器优先，其他模块保留
Lua 5.4 的缓存、预加载与 loader-data 返回语义。原生路径优先搜索 Mod 根目录的
`?.so`（Windows 为 `?.dll`），并保留原始路径；目录含 `;` 或 `?` 时改用明确的
`package.loadlib` 路径，避免 cpath 语法歧义。`require("ccb")` 始终返回该 Mod 的
Platform 表。加载原生模块要求匹配宿主的系统、架构与 Lua C ABI，不能链接另一个 Lua
运行时。配置修改不等于真实 DLL/SO 已经加载成功；Windows 打包和各平台原生库验收仍待完成。

发现 Mod 时会先告知代码执行风险，再读取可能执行 Lua 的 `mod.lua`；首次提示不依赖尚未
初始化的按键绑定，非交互检查通过标准错误输出告知。元数据模块转发应写
`return (require("metadata"))`，括号确保只返回一个 `ccb.ModDefinition`，避免 Lua 5.4
首次 `require` 的第二个返回值被误当成多份元数据。

加载错误保留 Mod、阶段、文件与 Lua 原始错误。回调错误增加事件／钩子名称；任务错误增加
任务 ID、作用域和到期回合，便于定位同一 handler 的不同调用实例。Platform 回滚不保证撤销
可信 Lua 代码对用户文件、系统或外部服务造成的副作用。

### 游戏内脚本重载

#760 提供“调试菜单 → 游戏 → 重新加载 Lua Mod 脚本”，也可通过调试动作搜索找到。
它复用已有替换后端；活动 Lua 尚未返回或另一轮替换仍在进行时拒绝重入，静态定义改变时要求重启游戏。
准备失败时保留原注册表，错误会在界面显示。成功只表示脚本注册表已替换，应继续检查
消息日志中的回调错误。菜单人工操作验收独立于后端重入回归。

缺失 handler 或 payload 迁移失败会按已有规则丢弃对应持久任务。#755 在消息日志中汇总
每个 Mod 的丢弃数量，具体任务和原因仍在 `debug.log`；应在任务处理前提供迁移。
存档加载失败也会标出作用域、Mod、任务序号与任务 ID，便于用下方工具定位。
#759 修复了保存的角色循环到期回合从浮点数转整数时的范围检查，阻止 `2^63` 越界转换；

#762 让物品指纹区分省略字段和显式默认值。例如继承物品省略 `mass_grams` 会保留来源重量，
写入 `mass_grams = 0` 则覆盖重量；现在两者不会被指纹误判为同一种静态定义。

### Lua 控制台

#761 基于 #760，提供“调试菜单 → 控制台 → Lua”页。选择一个已加载 Mod，输入普通 Lua
代码并点击“Run Lua”；继续通过 `require("ccb")` 获取 Platform，用 `return` 显示结果：

```lua
local ccb = require("ccb")
return ccb.services.turn()
```

代码使用所选 Mod 的现有状态，在绘制帧结束后显式执行，不自动重跑。调用具有该 Mod 的
回调上下文；world-ready、句柄和领域检查继续有效。全局变量、世界状态及外部副作用
不会因为后续代码报错而回滚。控制台拒绝同一状态递归执行以及重载过程中的执行。
返回展示最多 16 项，每个字符串最多读取 1024 字节；控制字节会转义，无效 UTF-8 会替换，
返回表最多展示 20 个原始字段，顺序不作保证；嵌套表和其他对象仅显示类型。
不调用 `__pairs` 或 `__tostring`；要继续查看，显式返回嵌套字段即可。这些是显示限制，不是脚本配额。
这不是断点调试器；界面人工操作验收仍需单独完成。

### 读取存档和对比目标 SDK

#757 还提供给现有 Mod 添加编辑器声明的入口：

```sh
python3 tools/lua_api/mod_sdk.py init /path/MyMod --declarations /path/game/data/lua/types/ccb_platform_v1.d.lua
```

目录必须已经存在；工具添加 `.ccb-sdk/` 和 `.luarc.json`，不改写作者的 Lua 文件。
已有这两个路径中的任意一个时会拒绝覆盖，包括符号链接；请保留或自行整合原有编辑器配置。
省略 `--declarations` 时使用当前源码树的声明，而非自动查找已安装游戏。

```sh
python3 tools/lua_api/inspect_state.py /path/world/lua_platform_world.json --mod MyMod
python3 tools/lua_api/inspect_state.py /path/world/lua_platform_world.json --mod MyMod --task 225
python3 tools/lua_api/mod_sdk.py compare-release /path/MyMod --declarations /path/game/data/lua/types/ccb_platform_v1.d.lua
```

#756 的检查器只读取指定存档文件，汇总状态键、任务、参与者、到期回合和保存的定位提示。
`--values` 才显示状态与 payload 值；`--limit` 限制每个列表的展示数量，同时保留总数。
`--mod ID --task N` 可直接查询日志中的任务 ID，包括列表显示上限之后的记录；总数和
匹配数分开报告。它不执行 Lua、不载入世界、不修改存档，也不能判断 handler 是否存在
或对象是否仍存活。
#757 可直接对比目标游戏附带的声明文件，不需要先创建第二个 Mod 项目；比较不会更新 SDK，
也不能证明原生行为或存档兼容。

### 运行时状态检查与存档边界

#763 提供 `ccb.state.world.keys(after_key?, limit?)` 及角色作用域版本，
在 `world_ready` 后返回所属 Mod 的状态键副本，不包含值。默认每页 20 项，范围 1–200；
按字节字典序排列，游标为排他的字符串键，无须仍存在于状态中。结果包含
`items`、`total`、`matched`、`returned`、`limit`、`truncated`，仅在还有下一页时提供
`next_after`。键可包含 NUL；保留游标原值传回，不要按显示文本重建。
每次调用都是新快照，分页期间键发生变化时应重新开始。修改返回表不会修改状态。

#764 保留原有 1 MiB 状态编码及 16 MiB 运行时作用域文件限制，在临时 JSON
编码过程中即拒绝超限，不再先构造完整超大输出。超限不会开始写入目标；这不承诺
多个作用域文件之间的事务，也不是 Lua 进程的总内存限制。

#765 修复 `tasks.get`、`tasks.next`、`tasks.list` 的返回值构造：在分配 Lua 表前
复制选中的任务记录，避免垃圾回收中的任务取消使借用记录失效。列表仍遵循原有排序和
数量限制；查询结果是独立快照。回归测试覆盖分配边界上的取消操作。

#764 同时让 Lua 存档临时流使用 double 往返精度，避免通用 JSON 固定 6 位小数
把很小的状态值写成零。只调整 Lua 存档写入，不改变其他 JSON 写入器；此前已损失的
数值精度无法恢复。#765 也把已有任务迁移保护延伸到参数构造和返回值解码，成功或失败
均恢复此前标记，不对无关回调副作用承诺回滚。

#766 在两个作用域的 Mod 记录中保存可选 `last_task_id`，空任务列表也保留已分配计数，
加载时合并最大值，耗尽状态和暂未加载 Mod 的计数不会在重进时重置。旧 v1 文件缺少该字段
时仍按尚存任务推导，无法追溯已完成的旧任务。#756 报告 `last_task_id` 和
`task_counter_persisted`，区分保存的计数与旧记录的推导结果。

#767 让同轮到期、尚未开始派发的任务继续可查可取消。前一个回调可以取消后一个任务；
到期回合／ID 排序不变，回调新建的任务仍留到下一次处理。

### 运行时与静态内容文本翻译

#758 提供 `ccb.services.translate(text, context?)` 和
`ccb.services.translate_plural(singular, plural, count, context?)`，在 `world_ready` 后
复用游戏当前语言的翻译目录。返回普通字符串；缺少翻译时退回源文本，数量为 1 选单数，
其他非负数量选复数。文本与上下文不接受 NUL，数量必须能由原生 `size_t` 表示。

```lua
local ccb = require("ccb")
ccb.runtime.handler("ready_text", function()
    ccb.services.message(string.format(ccb.services.translate_plural(
        "%d item is ready", "%d items are ready", 2, "MyMod status"), 2))
end)
ccb.runtime.on("world_ready", "ready_text")
```

物品名称与说明可使用静态文本值，供原生层在显示时翻译：

```lua
local ccb = require("ccb")
ccb.content.add(ccb.content.Item {
    id = "MyMod_water_bottle", mass_grams = 500, volume_ml = 500,
    name = ccb.content.plural_text("bottle of water", "bottles of water", "MyMod item"),
    description = ccb.content.text("A sealed bottle.", "MyMod description")
})
```

这些不可变 `LocalizedText` 值保留源文本，不提前绑定当前语言。普通字符串继续不翻译，
说明不接受复数值；`text` 用于名称时以相同源文本作为复数回退，不同复数使用 `plural_text`。
源文本不能为空，输入不接受 NUL。继承保留省略的翻译字段，显式普通字符串替换它；
翻译状态、上下文和复数改变都属于静态定义变化。Skill 名称、说明、SkillDisplay 分类名称及理论／实践等级说明也接收单数
`content.text`，并拒绝复数标记。普通字符串保持字面值；省略实践说明仍不改动独立的
实践映射，参数无效时不会只改写理论一侧。技能静态指纹区分文本上下文及理论／实践列表。

在 Mod 根目录运行提取工具，明确列出文件：

```sh
python3 /path/CCB/tools/lua_api/extract_translations.py main.lua --output messages.pot
python3 /path/CCB/tools/lua_api/extract_translations.py main.lua --output messages.pot --check
```

工具调用 GNU `xgettext`，不执行 Lua。保持完整的运行时翻译或 `ccb.content.text`／
`ccb.content.plural_text` 调用名与字面量文本／上下文；
别名、动态字符串或变量上下文不能可靠提取。翻译调用直接嵌在 `string.format` 中时可继承
格式检查标记。`--check` 只比较文件，不写入；退出码 1 表示模板缺失或过期，2 表示提取失败。

外部 Mod 放在游戏用户 Mod 目录时，现有扫描器识别
`MyMod/lang/mo/<language>/LC_MESSAGES/MyMod.mo`。翻译目录编译与安装属于后续发布步骤。
内置 Mod 不会自动通过用户目录扫描加载翻译；共享目录中的常见词应使用独特上下文。
除 Item／Skill／SkillDisplay 外的内容 builder、Mod 元数据翻译和目录热重载仍未实现。
真实翻译目录、复数规则与语言切换仍待专门验收；本次编译配置见 #768，不能据此宣称完整国际化已完成。

## 核心包 ID 兼容

核心包的规范 ID 改为 `ccb`。新 JSON 元数据使用 `"dependencies": [ "ccb" ]`，
Lua `ModDefinition` 使用 `dependencies = { "ccb" }`。旧 Mod 的 `dda` 依赖仍被接受；
JSON 冲突列表和用户默认 Mod 列表也解析旧 ID。它是同一核心包的别名，不注册第二个核心。

旧世界中的 `dda` 在读取时解析为 `ccb`；同时出现两者时按原顺序去重，核心只加载一次。
之后保存 Mod 列表使用规范 ID。旧来源记录、`mod_interactions/dda/` 和
`services.gameplay.mods.is_loaded("dda")`、`load_order("dda")` 继续识别该核心。
包的显示名称与 `data/mods/dda/` 目录保持原样；此变更不重命名用户存档目录。

兼容方向是旧 CCB 世界和旧 Mod 加载到新版本；不保证更新后保存的世界能退回旧版。
别名去重测试的 12 个断言已通过；真实 Mod 发现测试已编译，尚未执行。旧世界读档和 Android 设备验证尚未完成。

## 效果快照与变量查询

`ccb.services.effects.get(character, effect_id, body_part?)` 返回独立的效果快照，包含强度、持续时间、开始时间、部位以及关联效果等信息。指定效果不存在时返回 `not_found`；失效句柄等其他错误仍需处理。省略部位使用原生的未限定查询。

需要动态强度阈值时，先读取效果，确认存在后再计算阈值并比较 `snapshot.intensity`。这样保留惰性求值，也能用普通 Lua 比较超出 `effects.has` 可选强度参数范围的阈值。多项查询应保持命中即结束；长列表可使用顺序分支或循环。

`ccb.services.types.id(kind, value)` 构造 `GameId`；`id_kinds()` 列出支持的种类，`GameId:is_valid()` 检查定义是否存在。这些方法和效果快照现有的原生行为已补入 LuaLS 声明。

`ccb.services.variables.get(actor, key)` 读取明确对象的变量，`get_global(key)` 读取全局变量。读取结果的 `value` 含 `exists` 和实际变量 `value`。变量键包含 1–128 字节，不接受 ASCII 控制字符或 NUL；写入仍受回调和写阶段要求约束。

`variables.resolve(context, actor, scope, key)` 的 `u`、`npc` 作用域使用传入的同一个 `actor`，不会替调用者选择对话中的某一方。`var` 间接引用也保留该对象。调用者应明确选择变量主人；迁移器在引用指向另一方时先解析最终作用域，再传入对应句柄。直接面向角色编写玩法时，可使用 `get`、`set`、`remove` 明确表达归属。

本轮验证包含实际 LuaLS 检查、迁移器执行测试和效果原生对照。它关闭了上述范围的缺口；全部 EOC 选择器的语义验收仍按领域继续。

### 按身体结构权重抽取部位

`ccb.services.characters.random_body_part(character, main_parts_only?)` 返回 `CcbBodyPartIdResult`。成功时 `value` 是选中的 `GameId<body_part>`；角色句柄失效时返回错误。它按该角色原生身体结构的权重抽取，不是对部位列表进行均匀抽样。第二个参数默认为 `false`；传入 `true` 时，将抽中的部位映射到其主要部位。

`ccb.services.characters.avatar()` 返回游戏中实际玩家的 `GameHandle`，与对话双方的身份无关。迁移旧效果添加或移除的 `target_part: "RANDOM"` 时，需通过这个接口取得玩家并保留旧规则：从玩家身体结构抽取，即使效果操作作用于 NPC；每个待移除的效果单独抽取。新 Lua 玩法可自行指定传给该接口的角色。此处不代表动态部位变量、所有效果写入以及全部 EOC 语义均已验收。

### 完整部位列表与逐部位移除

`ccb.services.characters.body_parts(character)` 返回 `CcbBodyPartsResult`。成功时 `value` 是按原生顺序排列的完整 `GameId<body_part>` 数组，不排序、不截断，也不加入表示未限定部位的 `bp_null`。列表是独立快照，失效的角色句柄返回错误。

旧 EOC 的 `target_part: "ALL"` 会先取完整部位列表，对每个效果逐部位移除，最后再执行未限定部位的移除。迁移输出保留这个顺序，以保持移除事件的部位、次数和顺序；直接调用一次 `effects.remove(character, effect_id)` 虽然也能清除该效果，却可能产生不同的事件序列。普通非角色 Creature 对应的旧 talker 没有部位列表，其 `ALL` 仍对应一次未限定移除。

### 部位定义与当前身体结构

效果接口要求部位 ID 已注册，但不要求该部位仍在目标当前的身体结构中。这与原生引擎按部位 ID 保存、查询和移除效果的行为一致；例如，已定义的尾部不在角色当前身体结构中时，查询不存在的效果会返回 `false`（`effects.get` 返回 `not_found`），而不是因为缺少该部位报参数错误。原生添加、查询和移除仍按该 ID 执行。

部位 ID 的种类与定义检查、角色／Creature 句柄的有效性检查继续生效。`characters.body_parts` 列出的是当前实际拥有的部位，不会因为效果关联了其他已定义部位而扩大这个列表。

### 迁移效果部位和输入形状

迁移器在部位变量求值后处理 `bp_null`、`RANDOM`，以及移除专用的 `ALL`。
批量移除保留原生的变量重读和逐部位调用顺序。事件目标未证明是角色时，
会先确认实际生物类型；怪物的 `ALL` 按原生行为执行无部位移除。
这些标记属于旧内容迁移规则，手写 Lua 继续使用类型化部位接口。

`u_lose_effect` / `npc_lose_effect` 的原生值形状是字符串或数组。
变量对象必须放在数组中；单独的对象不会被自动转换为移除操作，而会保留
人工重写提示，避免激活原生忽略的动作。这些修复不代表整个效果领域已完成语义验收。

### 效果强度区间与持续时间

强度区间迁移会先向零截断端点，再排序并调用 Platform 随机接口。
查询只在效果存在时读取强度和取随机值。随机接口范围仍适用：已知超范围的
字面量区间保留人工处理提示，动态超范围值报错，不夹取为另一种分布。

`ccb.services.effects.add` 接受 `TimeDuration` 的原生有符号回合范围。
负数、零值和超过一年的持续时间交给原生效果规则处理；效果定义仍可限制最大
持续时间，非正持续时间仍先添加效果，再由原生效果处理到期。
迁移器不再把这些值强制改成零或一年，小数回合向零截断。
这不改变其他时间接口各自的输入约束，也不代表全部效果语义已经验收。

### 选项和招式文本查询

`ccb.services.gameplay.options.get(id)` 返回选项快照，未知选项返回 `nil`。
`value` 是原生保存格式，`display_value` 是面向玩家的显示文本；`has(id)` 返回布尔值，
`value(id)` 返回原生保存格式的字符串或 `nil`。迁移旧字符串选项取值时只接受
`string_select` / `string_input`，避免把数字、布尔选项的显示文本误当成原生字符串取值。

`ccb.services.martial_arts.technique_definition(id)` 接收招式类型的 `GameId`。
快照的 `name` 是本地化名称，`flavor_description` 是作者写下的简短描述，
`description` 是包含规则的完整说明。名称和描述的迁移会保留内部 ID 变量的真实归属；
没有证明参与者存在时保留人工处理提示，不自动改读玩家变量。

### 字符串迁移与交互输入

`ccb.services.interaction.input_text(title, options)` 的选项是 `default`、
`description`、`identifier` 和 `width`（10..240，默认 40）。返回表包含
`accepted`、`cancelled` 和 `value`；取消时 `value` 是默认文本。
它与 `ccb.presentation.input_text` 的 `initial` 选项和字符串／`nil` 返回值不同。
迁移旧字符串赋值时，取消输入应保留赋值前已经求出的候选字符串。

字符串来源与写入目标分别解析玩家、NPC、全局和上下文归属；间接变量前缀也必须保持该区别。
多个候选先随机选择，再只计算选中的一个。输入完成后才展开标签，标签的参与者独立于写入目标。
`i18n` 字面值及翻译对象通过 `services.translate` 保留翻译上下文；已有变量内容不重复翻译。
直接变量缺失时才计算其翻译默认值，已存储的空字符串不会触发默认值。
输入标题、默认文本、说明和历史标识可从有明确归属的变量读取。

这些修复已有迁移执行和编辑器检查证据；完整交互操作、语言切换、间接翻译默认值以及
标签中的原始对话上下文仍需验收。全部 586 项 EOC 语义尚未完成，不应据此删除旧运行路径。

### 保留类型的变量复制

`ccb.services.variables.copy(source_owner, source_key, destination_owner, destination_key)`
直接复制原生变量，任一 owner 为 `nil` 时表示全局变量存储。双方句柄和键名在修改前验证，
键名沿用 1..128 字节且不含 ASCII 控制字符的约束。该操作要求活动写入回调。
结果是 `CcbResult`，成功时 `value` 包含 `source_exists` 和 `destination_existed`。
复制不会把嵌套数组、空位或坐标先转换成 Lua 表；来源不存在时写入存在的原生空值。

角色／全局 `set(..., nil)` 同样保留空值，后续读取的 `exists` 为真；`remove` 才删除键。
上下文使用普通 Lua 表，赋 `nil` 会清除表项，无法表示“存在但为 nil”。
使用 `ccb.services.types.null` 可显式保留上下文中的空值；不能由原生存储之间的复制验收推断全部组合行为通过。

### 昼夜、季节与天气条件

旧 EOC 的 `is_day` 对应 `not ccb.services.gameplay.environment.is_night()`，
其中包含暮光时间。该无参数条目已完成原生时间边界对照及真实条件迁移验收；
这不代表所有环境条件或引用它的整段内容都已迁移。

季节与天气分别比较 `ccb.services.time_snapshot().season_id` 和
`ccb.services.weather.current().weather.value`。迁移器支持有明确归属的双方角色、
全局、上下文和间接字符串变量，缺失值默认项，以及显式 `i18n` 翻译。
空天气名称按字符串比较；数字和无效字符串对象保留 TODO。原对话 `topic_item`
等上下文形式仍需处理，因此季节／天气条目尚未声明完整验收。

### 原生整数随机范围

`ccb.services.random.int(minimum, maximum)` 接收有序、含两端的
`-2147483648..2147483647` 整数范围。`random.one_in(denominator)` 先向零取整，
再检查同一范围；结果不大于一时必定成功。非有限或取整后越界的分母会报错，
迁移器不会将动态分母静默压到十亿。数值范围的两个端点同样先向零取整再排序。

这些操作要求世界就绪且位于运行时回调中，使用 Mod 独立随机流；
不保证与旧引擎全局随机流抽出相同序列。其他随机操作的范围以各自声明为准。

### 同区合作中的角色归属

在可写对话回调中，将当前对话参与者的句柄传给支持联机的 NPC 任务和训练服务。
服务端根据活动对话校验参与者、提供者和选中的任务或课程，再按原生规则结算。
`ccb.services.characters.avatar()` 仍返回本进程的本地角色。客机发起的对话应使用
对话上下文提供的参与者，避免操作房主的任务、物品或训练进度。

给 NPC 提供物品时，客机的选择通过当前对话提交给服务端。回调在等待选择时返回
空字符串，服务端结算后的结果会写入对话原因，然后才进入下一话题。选中的任务奖励
只入账一次，远程对话可以随后打开交易界面。

`on_player_try_move` 与 `on_npc_try_move` 分别通过载荷中的 `player` 与 `npc`
确定移动者。回调中的角色作用域状态归该移动者所有。

### 2026-09 Lua 语义实现收尾

本节对应源码 PR #814、#820–#825。源码已合入主线；本文绑定该批最终合并提交，源码与测试仍是权威。
本轮补齐的是具体输入形状的实现与回归源码，不是全部 EOC 的等价替换证明。

| 领域 | 本轮变化 | 验收边界 |
| --- | --- | --- |
| 变量与持久化 | 区分不存在、空字符串和显式空值；保留间接变量参与者；支持稠密嵌套数组和绝对地图坐标存档 | 拒绝稀疏数组、循环引用和不支持的值；读取返回独立副本 |
| 突变 | 激活、停用、移除、冲突替换与变体选择调用原生行为 | 8 项由底层能力推进为限定范围实现，未标记完整 verified |
| 控制流与遍历 | 保留空条件组、短路、子上下文隔离、相邻点选择及原生定义顺序 | 动态表达式须有明确参与者；不支持的形状仍需人工迁移 |
| NPC 生命周期 | 工作、训练、跟随、守卫和交互调用原生流程；旧角色身份句柄失效 | 真实活动推进和菜单操作仍需运行验收 |
| 精确交易 | 保留具体物品身份、容器位置、报价、装备补助及失败回滚 | 支持范围不等于完整商业玩法已验收 |
| 服务与菜单 | 保留 beta NPC 提供者和患者；玩家专属交互限定当前 avatar；取消理发不修改发型 | 菜单正向交互及取消路径须在游戏中复核 |

`ccb.services.types.null` 是不可变的显式空值；它在 Lua 中为真，不能用普通真假判断代替空值判断。
`nil` 仍删除 Lua 表项。任务载荷和持久状态复制支持的数组值，不保存调用者可继续修改的表引用。
绝对地图坐标存为整数分量，恢复时重建类型值，不保存地图指针。

此前源码批次记录了 511 项迁移工具测试及 LuaLS、原生清单、公共契约和同步覆盖检查；这不是当前最终提交的原生用例数。
这些检查不替代 C++ 原生执行、真实 JSON/EOC 语料或游戏交互验收。
最终合并提交的 586 项 EOC 账本为：1 项完整验收、575 项限定范围实现但未完整验收、4 项底层能力可用但未完整验收、6 项已审查不适用。
不得将该比例解释为平台完成百分比，也不得据此删除 EOC。

## PR #937：原生能力与验收收尾（已合并）

本节跟随 [CCB PR #937](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/937)。
该 PR 已合并到 `62e69a762a00ec6197ba6a829972de8dd344e9f2`；本页绑定该提交，继续保持草稿。

`d317215` 的完整 Lua 原生回归通过：507 个用例、83,258 个断言；后续 MSVC 诊断修正在 `f63613c` 完成增量编译和 1 个原生用例、311 个断言。最终主线集成的受影响源码和生成契约检查通过，但未在本地重跑整套原生测试，远程 CI 尚未全部完成。这些证据不代表全部 586 项完整语义验收。

持久化坐标统一使用 #883 的精确整数读取：有原始 JSON 时检查原始数字，无文本 FlexBuffer 时检查存储的整数范围，拒绝越界回绕。

- 变量的 context/var 键遵循原生存储规则，保留空键、长键、控制字符和 UTF-8；
  显式空值、不存在和空字符串仍是不同状态。不要恢复旧的 128 字节兼容限制。
- NPC 活动要求对象仍由游戏管理；世界切换会使旧代际句柄失效。
  测试和 Mod 都应在世界就绪后获取参与者，不把临时脱离游戏的对象当成活动目标。
- 精确交易保留源物品身份和容器内顺序，失败时回滚。未归属物品遵循原生可取用规则；
  需要禁止取用的夹具应设置外部所有者。
- 原生回调错误需要记录上下文并允许后续回调继续执行；任务、活动和任务系统退出时
  必须先撤销引用，不能将静态清单一致性作为生命周期验收结果。

`CATA_TEST_SUITE=lua` 只缩小编译的测试源码范围，仍链接实际引擎并加载游戏数据。
它适合 Lua 原生回归；`CATA_TEST_SUITE=all` 保留完整测试源码范围，供其他领域使用。
Lua 关闭配置不能选择 `lua` 测试源码范围。两者复用游戏引擎构建缓存。

`Lua public contract` 的自动检查集中运行 Lua API 工具测试；原生编译和执行由工作流的
手动入口选择。迁移器工具改动走自己的检查范围，不作为每次 Lua API 改动的重复 gate。
本地应在完整批次结束后编译一次并运行受影响的原生用例，再复用未变化的证据。
工具检查通过、测试源码存在和原生运行通过是不同证据；这些结果均不代表全部 EOC 已替换。

生成的 JSON/EOC 清单在本批更新了源码位置、示例位置和测试数据实例计数。
对比注册内容后，JSON 类型及 EOC 条件／效果键的集合与参数契约保持一致；
清单刷新不代表新增了这些键的完整运行验收证据。


## 候选接口：载具动力系统元数据与快照

原动力系统接口已随 [CCB PR #1399](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/1399) 合入。
下文的实体传动系统扩展属于新的候选源码，等待合并及人工游戏验收；本页仍保持草稿。

仍以 `require("ccb")` 为唯一入口。在已有的内容事务中，
`content.VehiclePart(options)` 新增以下可选发动机字段：

- `displacement_ml`、`rated_rpm`、`idle_rpm`、`redline_rpm`、`continuous_rpm`、
  `peak_torque_nm`、`peak_torque_rpm`。
- `typical_acceleration = { mass_kg, zero_to_100_kmh_seconds, vehicle, transmission, source }`。
  质量必须为正整数，加速时间必须为有限正数，`transmission` 不得为空。
  `vehicle`、`source` 是可选的来源文本。核心发动机 JSON 不保存现实车型名或网址，
  参考配置、地区调校及估算成绩另列于开发文档。参考数据不覆盖实际车重，也不作为
  加速度倍率。省略该表时继承复制的定义。
- `transmission = { type, ratios, final_drive, reverse_ratio, efficiency, shift_seconds,
  cvt_min_ratio, cvt_max_ratio }` 替换继承的变速箱元数据。类型为 `MT`、`AT`、`DCT`、
  `AMT`、`CVT`。前进齿比为 1–18 个严格递减的有限正数；终传和倒档齿比必须为有限
  正数；效率范围 `(0, 1]`，换挡时间范围 `[0, 1]` 秒。CVT 的连续齿比范围要求
  0 < min <= max。省略字段采用原生默认值。

`services.vehicles.parts` 为发动机部件提供分离的 `engine` 表，包含发动机元数据、
当前 `rpm`，以及可选的 `typical_acceleration`。变速箱部件的分离快照增加
`transmission` 表，提供实际齿比与损耗。载具 `motion` 快照新增
`transmission_gear`（0 为空档）、`transmission_type` 和 `engine_load`（0..1）。
不暴露借用的原生指针，不增加另一个 Lua 运行时；现有代际安全句柄、能力检查和查询
数量边界继续适用。

手动变速箱使用原生输入：控制载具时 `-` 降档、`=` 升档，自动变速箱自行选择齿比。
联机仅发送有界的方向意图，由主机核实实际驾驶者后执行原生操作，再同步档位、负载
和换挡时间。动力系统状态随载具存档保存。实际装过的变速箱损坏或拆除后，不能借用
旧存档无变速箱数据时使用的虚拟自动变速箱继续驱动。

原生轮端力由发动机实际状态与功率、转速对应扭矩、当前齿比、终传、效率和轮胎半径
共同计算，实际加速度还取决于载重、抓地力、风阻、滚阻与坡度。百公里加速参考表不
绕过这些计算。引擎声音接口读取同一套转速和负载，支持三个转速采样层的交叉混音、
不同工况和旧声音回退。编写方法和发动机数据来源记录在 CCB 源码仓库的
`doc/VEHICLE_POWERTRAIN.md`；`data/json/vehicleparts/road_engines.json` 仅保留基准数值
和通用变速箱描述。

公开 LuaLS 声明及三份 Platform 参考清单根据候选源码重新生成。本地验证范围为
Windows 六核游戏编译；本节不声称已经运行自动化游戏或 Lua 测试套件。


### 候选接口：实体传动系统与功率基准

[候选源码 #1400](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/1400)：
`5766775a58f3d8f97af5c8e4751ced7d8903e7b1`；文档合并前须刷新到源码的最终合并提交。

在同一内容事务中，`content.Vehicle(options)` 接受 `drive_layout`（`FWD`、
`RWD`、`AWD`）、`engine_orientation`（`longitudinal`、`transverse`）和
`gear_selector`（`floor`、`column`）。省略时继承复制的原型；空驱动布局清除自动配置，
空朝向保留逐部件方向，自动配置传动系统时空换挡机构默认为地板档把。原生原型定型阶段
将这些字段展开为可拆装的差速器、传动轴、分动机构和换挡机构，仅适用于有动力的轮式
陆地载具。部件质量在整备质量配重前计入；不会按新原型重建已有存档中的车辆。

`VehiclePartPlacementOptions.direction` 是相对车体的有限角度，范围 `[0,360)`；
JSON 原型的逐部件对象接受同名字段。带 `SELECTABLE_ORIENTATION` JSON 标记的部件
安装时选择纵置（0）或横置（90），实体占地和贴图共同旋转。联机施工校验要求这类
部件选择上述两种安装方向之一。存档和原型导出保留方向；Lua 内容定义与玩家安装
意图的服务端校验是不同入口。

发动机 JSON 的 `power` 和发动机部件快照的 `engine.rated_shaft_power_watts` 表示
变速箱与传动系统损耗前的额定机头输出，应填写发动机额定功率，避免填入轮上功率后
再次扣损耗。载具 motion 快照增加 `drive_layout`（`FWD`、`RWD`、`AWD` 或
`disconnected`）、`shaft_power_watts`、`wheel_power_watts` 和包含变速箱效率的
`driveline_efficiency`。这些是可用功率估计，不是当前油门的瞬时输出。
部件快照另增 `direction_degrees`。原有代际安全句柄、能力检查和分离副本规则继续适用。

加速和道路极速计算只扣一次变速箱及传动损耗。道路变速箱或实体传动车辆不再额外
叠加旧的多发动机功率折扣。极速仍受齿比、转速、风阻、滚阻、状态和海拔影响；
加速参考表不会强制实现某个成绩。传动效率、轴荷与操控系数是游戏近似，
不代表厂商实测数据或完整轮胎仿真。

差速器连接本轴车轮；远离动力源的车轴需要传动轴，多轴或横置动力源驱动远端车轴
还需要分动机构。前后轴各有本地电机时不凭空增加传动轴。相关部件损坏或拆除会切断
驱动路径；已有存档标签 `DRIVELINE_REQUIRED` 防止拆光后恢复隐式驱动。
没有该标签的载具保留旧的轮驱兼容逻辑。地板档把或怀挡缺失、损坏后，手动和自动
变速箱均不能换挡，但已挂入的档位保留；旧存档车辆可能需要安装换挡机构。

源码指南 `doc/VEHICLE_POWERTRAIN.md` 同时记录玻璃尾门和前备箱的开启行为、
稳定贴图 ID 与回退、原型资料来源和人工验收步骤。北美地图上旧卫队沉没直升机任务
只在附近已有大地图中寻找原深水残骸地点；没有合适的已生成深湖时，立即提示探索后
重试且不收费，不再同步扩展周边区域。成功接取仍使用原来的深水残骸。


### 候选接口：精确轮胎尺寸与原厂配胎

`VehiclePartDefinitionOptions.wheel` 声明为 `VehiclePartWheelOptions`，包含已有的
滚阻、接触面积和地形字段，以及可选的 `tire` 表（`VehiclePartTireOptions`）。
必填尺寸为 `width_mm`（100–600 毫米）、`aspect_ratio`（15–100%）和
`rim_diameter_in`（10–30 整数英寸）。完整外径按轮毂直径加两侧胎壁计算并转为米。
可选字段为 `type`、`rolling_coefficient`、`dry_grip`、`wet_grip`、
`offroad_grip`、`ice_grip`；滚阻系数范围为有限 `(0,0.1]`，抓地系数为有限 `(0,2]`。
八种类型标签为 `all_season`、`summer`、`performance`、`semi_slick`、`slick`、
`winter`、`all_terrain`、`mud_terrain`。系数是作者填写的游戏近似，不代表品牌实测。
提供 `wheel` 时替换继承的整个轮组数据；JSON 中的 `tire: null` 清除继承的轮胎配置。

分离部件快照增加可选 `tire` 表，提供上述数据及 `overall_diameter_m`，不暴露原生指针。
`content.Vehicle` 与原生载具 JSON 接受 `front_tire`、`rear_tire` 车轮部件 ID；
省略时继承，空字符串保留原始车轮。定型阶段在传动部件和整备质量配重前安装实际
前后轴轮组，同时保留原始定义供后续继承和修补；不会重建已有存档中的车辆。

道路转速、轮端驱动力、阻力平衡和自动挡动力换挡共用精确滚动半径及可用档位计算。
即使到达巡航目标，维持速度所需的道路阻力仍计入负载，CVT 齿比及声音工况也读取该
负载。尺寸包围盒采用部件旋转后的实际占地。轮胎摩擦影响干地、露天雨地、松软地面和
冰面上的起步、转向操控与制动，旧轮胎故障仍然生效；没有详细模拟胎温、水滑或悬架运动。

源码指南列出 62 种总成的稳定 ID 与贴图回退、133 个代表性默认配胎、尺寸资料来源，
以及修车店和车行钢架上的轮胎库存。默认配胎和货架库存需要新刷车辆或新生成地图；
已有普通汽车轮获得代表性的完整轮胎外径。用户报告的具体极速案例仍需游戏复测，
此前的编译结果不能作为这些新源码的验证结果。
