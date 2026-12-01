---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.lua-bridge
title: Native Lua bridge
language: en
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/lua-bridge/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.lua-bridge%29%3A+&body=Document+ID%3A+cpp.lua-bridge%0ALanguage%3A+en%0AVerified+commit%3A+6093d0b60e8920c9f2c221203d662ea4e08c479d%0A%0ADescribe+the+documentation+problem%3A%0A
search:
  exclude: true
---

# Native Lua bridge

## Contract boundary

CCB supports only Lua-first Platform v1. A Mod obtains its package-local `ccb` table through
`require("ccb")`; the authoritative public declaration is
`data/lua/types/ccb_platform_v1.d.lua`. The removed Lua API v5, its manifest/capability model,
and the `game.*` compatibility entry are not part of this bridge and must not return as a second
runtime.

Platform is a trusted in-process extension boundary, not a process-level sandbox. The loader
creates a separate Lua state and owner-specific `ccb` entry for each Mod. The engine continues to own native objects, registries, and lifetimes; Lua reaches them
only through the values, snapshots, and generation-checked handles declared by Platform v1.

## Public entry and lifecycle

`src/lua_platform_loader.cpp` discovers `main.lua` and optional `mod.lua`, creates states,
installs `package.loaded["ccb"]`, resolves modules within the Mod root, and manages candidate
runtime preparation, commit, rollback, and replacement. `src/lua_platform_runtime_api.cpp` and the
domain-specific `src/lua_platform_*.cpp` files install the native implementations of
`ccb.content`, `ccb.runtime`, `ccb.dialogue`, `ccb.services`, `ccb.state`,
`ccb.tasks`, and `ccb.presentation`.

Every public symbol must agree across native registration, the LuaLS declaration, and the
generated inventory, with Platform contract and coverage tests proving parity. Explanatory prose
cannot replace those sources.

## One bundled Lua ABI

Make, desktop CMake, and Android compile the same repository-owned `src/lua/*.c` sources and use
Lua's standard C ABI throughout:

| Build entry | ABI constraint |
| --- | --- |
| `Makefile` | Places bundled Lua in `LUA_C_SOURCES`/`C_SOURCES` and compiles it with `$(COMPILE.c) -x c`. |
| `src/lua/CMakeLists.txt` | Sets `PROPERTIES LANGUAGE C` on `LUA_SOURCES` before creating `liblua`. |
| `android/app/jni/CMakeLists.txt` | Enables C and C++, then reuses the `src/lua` subdirectory and therefore the same `LANGUAGE C` contract. |

`CATA_ENABLE_LUA_PLATFORM` controls whether Platform is linked. When enabled, desktop CMake
propagates `libsol` through `configure_lua_platform()`, Android links the same `libsol`, and Make
places the Lua C objects and Platform C++ objects in the same final link. A disabled build must
use the disabled stub rather than retain a partial Lua runtime.

## C++ and sol2 linkage

Platform C++ translation units wrap directly included Lua headers in `extern "C"`;
`src/lua/lua.hpp` provides the same C-linkage wrapper. sol2 itself is consumed as C++, so
`src/sol/config.hpp` defines `SOL_BUILD_CXX_MODE=1`, but that setting does not change the Lua
library ABI.

Do not define `SOL_USE_CXX_LUA`, and do not change the bundled `*.c` files to `LANGUAGE CXX`.
Either change makes one side expect C++ linkage while the other exports C symbols, producing Lua
API undefined references at final link. The invariant is: compile the Lua runtime as C, and have
every C++/sol2 caller declare the Lua API with C linkage.

## Extension and change checklist

Complete a bridge change as one coherent batch:

1. Implement and register the native operation in the matching domain `lua_platform_*.cpp`;
2. update `ccb_platform_v1.d.lua`, the native inventory, and the Platform contract together;
3. keep the Make, CMake, and Android Lua source sets and C ABI aligned;
4. add or update focused behavior, parity, coverage, and disabled-build tests;
5. update generated reference material only after source, declaration, inventory, and tests agree.

### Variable mutation results and native string ranges

In this Platform v1 batch, `ccb.services.variables.set`, `remove`,
`set_global`, `remove_global`, and `set_resolved` accept optional
`include_before = false`. The default still returns the prior value.
Setting it to false omits `before` from the result and skips converting the
prior value to Lua. This supports writes that only need their side effect when
the old value exceeds structured conversion limits. Validation of the new
value and callback-context key limits still apply.

Runtime keys for native actor, item, vehicle, and global variables follow
native string ranges; top-level native scalar strings preserve all bytes.
Callback-context and indirect lookup entry keys retain their separate
limits, and nested arrays remain subject to structured conversion limits.
A native key containing NUL can work at runtime, but persistence across a
save/load round trip is not established. The migrator uses these ranges only
where native semantics support them. Passing these tests or exposing the API
does not prove that every EOC entry has been semantically verified.

## Contract and build gates

The `Lua public contract` workflow runs the LuaLS, native-inventory, Platform-contract, coverage,
CMake/ABI, and `tools/lua_api` unit checks. `check_cmake_contract.py` explicitly rejects
`LANGUAGE CXX` and `SOL_USE_CXX_LUA`, while verifying that `libsol` stays optional and propagates
correctly.

In addition to those static gates, the orthogonal PR build matrix must actually compile and link
Platform-enabled Make, desktop CMake, and Android configurations. The static checker proves
configuration-text invariants; the build jobs prove that compilers, linkers, and target platforms
can consume the ABI. Neither result substitutes for the other.

Implement complete domain batches and reuse passing evidence while inputs are unchanged.
Tool, documentation, and template changes do not require a game build by default; native or
build-configuration changes select the affected compile/runtime checks. Full JSON/EOC audits
belong to content migration, parity claims, or EOC removal. Individual checkers diagnose
failures; the unified local contract gate is:

```sh
# validation: lua-contract
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

## Mod editor and upgrade checks

The scaffolder now includes optional `.luarc.json` and `.ccb-sdk/` files by default:

```sh
python3 tools/create_lua_mod.py /path/MyMod --template complete
```

Open the directory in a LuaLS-enabled editor for completion and argument diagnostics. The SDK
stores the selected CCB declarations verbatim, the Platform major version, and a SHA-256 hash.
Use `--declarations /path/game/data/lua/types/ccb_platform_v1.d.lua` to select declarations from
the target game package. Relative configuration survives moving the project. Snapshots never
auto-update and do not identify the running executable or prove save compatibility. Use
`--no-editor` to omit these files. Runtime code continues to use the game's `require("ccb")`;
the templates check the Platform major version before registering content.

With LuaLS installed, check a Mod or compare two projects' SDKs:

```sh
python3 tools/lua_api/mod_sdk.py check /path/MyMod
python3 tools/lua_api/mod_sdk.py compare /path/OldMod /path/NewVersionScaffold
```

The check command accepts `--language-server /absolute/path/to/lua-language-server`. Diagnostics
include the absolute file, line, column, code, and argument type explanation. Exit 0 means no
static diagnostics, 1 means diagnostics, and 2 means configuration or checker failure. A crash
or missing report cannot count as success. The comparison reports added, removed, and changed
declarations without modifying either project or promising behavior/save compatibility.

Existing declarations still have annotation gaps. Static checks do not audit the SDK library,
execute Mods, validate native content IDs, or replace game loading and behavior acceptance.
Ordinary runtime errors retain their existing Mod/handler context in `debug.log`; this batch
adds no in-game debugger, state/task inspector, or native compatibility negotiation.

CI pins the LuaLS 3.19.1 archive and SHA-256, checks both templates, and verifies diagnostics
for unknown APIs, wrong argument types, and missing arguments. Set `CCB_LUALS` to enable these
integration tests within the same local contract suite:

```sh
CCB_LUALS=/path/lua-language-server python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
python3 tools/test_create_lua_mod.py
```

## Accepted trust policy and implementation boundary

The accepted target treats Mods from every source as executable code the player chooses to
trust at their own system risk: full standard libraries plus external Lua modules and native
dynamic libraries where supported. Per-Mod states provide naming and ownership boundaries,
not process crash containment. No mandatory global instruction/memory quota is imposed by
default; supported `ccb` argument, handle, lifecycle, and persistent-data checks remain.
Native module authors own OS, architecture, Lua ABI, and dependency compatibility.

The loader implements the open policy and discovery notice described below.
Build configurations and runtime results are recorded in [source PR #768](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/768).
Manual UI acceptance and native module packaging on each platform require separate evidence.

## PR artifact boundary

PR artifacts are downloadable copies of successful builds and result-navigation aids for manual
testing and diagnosis. They are not contracts for the Lua API, ABI, loader, lifecycle, or runtime
behavior. Artifact names, archive formats, retention, PR-comment links, and even optional upload
success cannot prove Platform correctness. Contract evidence comes from the source, checkers, and
build jobs above; the artifact-publishing workflow only consumes those results and must not define
the runtime in reverse.

## Bounded semantic acceptance and persistent tonic

The related source changes merged through [#751](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/751)
and [#752](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/752).
The source semantic ledger and tests define the covered scope; this does not establish replacement of all EOC behavior.

- `services.skills.offered(teacher, student)` returns a `CcbResult` whose `value`
  contains `items` (at most 256 skill IDs), `total`, `returned`, and `truncated`.
  Teaching uses the student's knowledge level. Both arguments require valid
  Character handles.
- Teaching and visible-mutation queries require both proven participants.
  Unknown partners remain migration TODOs; they are not inferred as the avatar,
  and teaching conditions are not replaced with a constant `false`.
- Effect addition preserves native zero-duration and signed-intensity semantics;
  a negative intensity is not a delta. Morale range migration uses the native
  integer bounds, including bounds written in reverse order.
- The `Lua_First_Example` tonic consumes a capacitor cell, starts three stamina
  pulses through a native effect event, and persists cooldown and remaining
  tasks. Native tests check avatar files, fresh Lua state restoration, and the
  absence of duplicate pulses.

Evidence lives in the source repository's `tests/lua_platform_*_semantics_test.cpp`,
`tests/lua_platform_mutations_test.cpp`, `tests/lua_platform_effects_test.cpp`, and
`tests/lua_platform_tonic_lifecycle_test.cpp`. These are native integration tests
with cached static engine definitions, not manual UI or full process-restart acceptance.

## Trusted loading, diagnostics and author tools

This section accompanies source changes [#755](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/755),
[#756](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/756),
[#757](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/757),
[#758](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/758),
[#759](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/759),
[#760](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/760),
[#761](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/761),
[#762](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/762),
[#763](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/763),
[#764](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/764),
[#765](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/765),
[#766](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/766) and
[#767](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/767).
These changes are integrated in [#768](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/768).
This page pins the corresponding source revision in `verified_commit`; consult
the PR acceptance record for build configurations, native regressions and actual
shared-library loading results. Test source alone is not passing evidence.

### Loading and failure diagnostics

#755 opens all standard libraries and retains normal `package` searchers. The
Mod-local searcher runs first; other modules retain Lua 5.4 cache, preload and
loader-data return semantics. Native paths start with the Mod root’s `?.so`
(`?.dll` on Windows), retaining original paths. Roots containing `;` or `?` use
explicit `package.loadlib` paths to avoid cpath grammar ambiguity. `require("ccb")` always returns that Mod's Platform
table. Native modules must match the host OS, architecture and Lua C ABI, without
linking another Lua runtime. Build configuration is not proof that a real DLL/SO
loads; Windows packaging and native loading on each platform still need acceptance.

Discovery presents the execution notice before evaluating possible Lua metadata
in `mod.lua`. Its first prompt does not depend on keybindings initialized later;
noninteractive checks emit the notice to stderr. Forward metadata with
`return (require("metadata"))`: parentheses retain one `ccb.ModDefinition`, avoiding
Lua 5.4's second return value on the first `require` call.

Load errors preserve owner, stage, source path and original Lua error. Callback
errors name the triggering event/hook; task errors include task ID, scope and due
turn, distinguishing uses of the same handler. Platform rollback cannot undo
trusted Lua code's side effects on user files, the OS or external services.

### Reload scripts inside the game

#760 adds **Debug menu → Game → Reload Lua Mod scripts**, also available through
debug-action search. It reuses the existing replacement backend, rejects
reentry while Lua is executing or another replacement is in progress, and requires a restart for changed static
definitions. Preparation failures retain previous registrations and show the
error. Success means registration replacement; check the message log for
callback failures. Manual UI acceptance is separate from backend reentry regressions.

Missing handlers and failed payload migrations already discard the affected
persistent tasks. #755 summarizes each Mod's discard count in the message log;
`debug.log` retains task-specific reasons. Supply migrations before task
processing. Save-load errors also identify scope, Mod, task index and task ID,
which can be inspected below. #759 corrects the floating-to-integer range check
for saved Character recurrence due turns, rejecting `2^63` before conversion.

#762 distinguishes omitted Item fields from explicit defaults in static fingerprints.
For an inherited Item, omitting `mass_grams` keeps the source mass; setting
`mass_grams = 0` overwrites it. Their fingerprints now differ.

### Lua console

#761 builds on #760 with **Debug menu → Console → Lua**. Select a loaded Mod,
enter ordinary Lua code and click **Run Lua**. Continue using `require("ccb")`
for Platform access and `return` to display values:

```lua
local ccb = require("ccb")
return ccb.services.turn()
```

Code runs explicitly in the selected Mod's existing state after the drawing frame,
without automatic reevaluation. Calls enter that Mod's callback scope; world-ready,
handle and domain checks still apply. Global, world and external changes do not
roll back if later code fails. Recursive execution in the same state and execution
during reload are rejected. Display shows up to 16 returns and reads at most 1024
bytes per string, escaping controls and replacing invalid UTF-8. Returned tables
show at most 20 raw fields in unspecified order; nested tables and other objects
appear as type labels. No `__pairs` or `__tostring` runs. Return a nested field
explicitly to inspect it. These are display
limits, not script quotas. This is not a breakpoint debugger; manual UI acceptance
remains separate from backend regressions.

### Inspect a save and compare the target SDK

#757 also adds an editor SDK to an existing Mod:

```sh
python3 tools/lua_api/mod_sdk.py init /path/MyMod --declarations /path/game/data/lua/types/ccb_platform_v1.d.lua
```

The directory must already exist. This adds `.ccb-sdk/` and `.luarc.json` without
rewriting author Lua files. Either destination already existing, including a
symlink, prevents installation; keep or integrate the existing editor setup yourself.
Omitting `--declarations` selects this source tree's declarations, without searching
for an installed game.

```sh
python3 tools/lua_api/inspect_state.py /path/world/lua_platform_world.json --mod MyMod
python3 tools/lua_api/inspect_state.py /path/world/lua_platform_world.json --mod MyMod --task 225
python3 tools/lua_api/mod_sdk.py compare-release /path/MyMod --declarations /path/game/data/lua/types/ccb_platform_v1.d.lua
```

#756 reads only the named save file, summarizing state keys, tasks, participants,
due turns and saved location hints. State/payload values require `--values`;
`--limit` caps each displayed list while retaining totals. `--mod ID --task N`
finds a logged task directly, including records beyond display limits, reporting
total and matched counts separately. It does not execute
Lua, load a world, edit saves or establish handler availability/object liveness.
#757 compares against the target game's declaration file directly, without a
second Mod scaffold. It neither updates the SDK nor proves native/save compatibility.

### Live state inspection and save boundaries

#763 adds `ccb.state.world.keys(after_key?, limit?)` and its character-scope
counterpart after `world_ready`. They return copied keys owned by the Mod, without
values. The default page size is 20, with a range of 1–200. Keys use bytewise
lexicographic order and an exclusive string cursor that need not still exist.
Results contain `items`, `total`, `matched`, `returned`, `limit`, and `truncated`;
`next_after` is present only when another page exists. Keys may contain NUL: pass
the original cursor back rather than reconstructing it from displayed text.
Each call takes a fresh snapshot; restart pagination if keys change between calls.
Editing a returned table does not mutate state.

#764 retains the existing 1 MiB state-codec and 16 MiB runtime-scope file limits,
but rejects excess output during temporary JSON encoding instead of constructing
the entire oversized result first. Limit failure occurs before destination writes.
This is neither a transaction across scope files nor a process-wide Lua memory
limit.

#765 fixes result construction in `tasks.get`, `tasks.next`, and `tasks.list`:
selected task records are copied before Lua table allocation, so cancellation
from garbage collection cannot invalidate borrowed records. Existing ordering
and list limits remain unchanged; query results are detached snapshots. Native
regression source models cancellation at the allocation boundary.

#764 also uses double round-trip precision on Lua save staging streams, preventing
the generic JSON writer's fixed six decimal places from rounding small state
values to zero. Other JSON writers are unchanged; earlier lost precision cannot
be recovered. #765 extends the existing task-migration guard through argument
construction and result decoding, restoring the previous flag on success or
failure without promising rollback of unrelated callback side effects.

#766 stores optional per-Mod `last_task_id` in both scopes, even with no pending
tasks. Loading takes the maximum counter and preserves exhaustion and absent-Mod
records. Older version-1 files without the field still derive a counter from
pending tasks; completed legacy IDs cannot be reconstructed. #756 reports
`last_task_id` and `task_counter_persisted` to distinguish these cases.

#767 keeps same-pass due tasks queryable and cancellable until their own dispatch
starts. An earlier callback can cancel a later task; due-turn/ID order is unchanged,
and newly scheduled tasks still wait for another processing pass.

### Runtime and static content text translation

#758 provides `ccb.services.translate(text, context?)` and
`ccb.services.translate_plural(singular, plural, count, context?)` after
`world_ready`, reusing the current native language catalog. Both return strings.
Missing entries fall back to source text: count 1 selects singular, other
nonnegative counts select plural. Text/context cannot contain NUL; counts must
fit the target's native `size_t`.

```lua
local ccb = require("ccb")
ccb.runtime.handler("ready_text", function()
    ccb.services.message(string.format(ccb.services.translate_plural(
        "%d item is ready", "%d items are ready", 2, "MyMod status"), 2))
end)
ccb.runtime.on("world_ready", "ready_text")
```

Item names and descriptions can instead retain static text for native translation
at display time:

```lua
local ccb = require("ccb")
ccb.content.add(ccb.content.Item {
    id = "MyMod_water_bottle", mass_grams = 500, volume_ml = 500,
    name = ccb.content.plural_text("bottle of water", "bottles of water", "MyMod item"),
    description = ccb.content.text("A sealed bottle.", "MyMod description")
})
```

These immutable `LocalizedText` values retain source forms without fixing the
current language. Plain strings remain untranslated; descriptions reject plural
values. A name marked with `text` uses the same plural source fallback; use
`plural_text` for distinct forms. Source forms must be nonempty and inputs must
exclude NUL. Inheritance preserves omitted translated fields; explicit strings
replace them. Translation status, context and plural changes affect the static
fingerprint. Singular `content.text` also covers Skill names/descriptions, SkillDisplay labels
and theory/practice level descriptions; those fields reject plural markers.
Plain strings remain literal. Omitting practice text leaves its independent map
alone, and invalid arguments do not partially overwrite theory text. Skill static
fingerprints distinguish text context and theory/practice collection identity.

Run extraction from the Mod root with explicit filenames:

```sh
python3 /path/CCB/tools/lua_api/extract_translations.py main.lua --output messages.pot
python3 /path/CCB/tools/lua_api/extract_translations.py main.lua --output messages.pot --check
```

The tool invokes GNU `xgettext`, never Lua. Keep full runtime translation or
`ccb.content.text`/`ccb.content.plural_text` calls and
literal messages/contexts; aliases and computed text/context cannot be reliably
extracted. Translation calls directly nested inside `string.format` inherit
format-check flags. `--check` only compares: exit 1 means a missing/stale template,
2 means extraction failure.

For external Mods under the configured user Mod directory, the existing scanner
recognizes `MyMod/lang/mo/<language>/LC_MESSAGES/MyMod.mo`. Catalog compilation and
installation are later release steps. Bundled Mods are not automatically covered
by the user-directory scan. Use distinctive contexts for common messages in the
shared catalog registry. Builders beyond Item/Skill/SkillDisplay, Mod metadata translation and
catalog hot reload remain deferred. Real catalogs, plural rules and language
changes still need dedicated acceptance; see #768 for tested build configurations.
This is not complete internationalization.

## Core package ID compatibility

The canonical core package ID becomes `ccb`. New JSON metadata uses
`"dependencies": [ "ccb" ]`, and Lua `ModDefinition` uses `dependencies = { "ccb" }`.
Existing Mods may retain `dda` dependencies. JSON conflict lists and user default
Mod lists also resolve the old ID. This aliases one core package; it does not
register a second core.

Old worlds resolve `dda` to `ccb` while reading their Mod lists. Lists containing
both IDs are deduplicated in order, loading core once; subsequent Mod-list saves
write the canonical ID. Old provenance records, `mod_interactions/dda/`, and
`services.gameplay.mods.is_loaded("dda")` / `load_order("dda")` continue to identify
that core. The display name and `data/mods/dda/` directory remain unchanged; user
save directories are not renamed.

Compatibility is forward from old CCB worlds and Mods to the new version. Worlds
saved by the new version are not guaranteed to work in older versions. The alias deduplication tests passed 12 assertions. The real Mod discovery test
was compiled but not executed. Old-world loading and Android device validation
have not been completed.

## Effect snapshots and variable queries

`ccb.services.effects.get(character, effect_id, body_part?)` returns a detached effect snapshot containing intensity, duration, start time, body part, and related effects. A missing effect returns `not_found`; other failures, including stale handles, still require handling. Omitting the body part uses the native unqualified lookup.

For a dynamic intensity threshold, read the effect first and evaluate the threshold only when it exists, then compare `snapshot.intensity`. This preserves lazy evaluation and supports ordinary Lua comparisons beyond the optional intensity argument accepted by `effects.has`. Any-of queries should stop at the first match; long lists can use sequential branches or loops.

`ccb.services.types.id(kind, value)` constructs a `GameId`; `id_kinds()` lists supported kinds, and `GameId:is_valid()` checks whether the definition exists. The LuaLS declarations now describe these existing native methods and effect snapshots.

`ccb.services.variables.get(actor, key)` reads a variable from an explicit owner; `get_global(key)` reads a global variable. The result's `value` contains `exists` and the stored `value`. Variable keys contain 1–128 bytes and reject ASCII controls and NUL; writes retain callback and write-phase requirements.

The `u` and `npc` scopes in `variables.resolve(context, actor, scope, key)` use the same supplied `actor`; they do not select a dialogue participant for the caller. Indirect `var` references retain that owner too. Select the owner explicitly. When migration references cross participants, the migrator resolves the final scope before supplying the appropriate handle. Character-focused Lua behaviour can express ownership directly with `get`, `set`, and `remove`.

Validation for this scope includes a real LuaLS check, executable migration tests, and native effect comparisons. Semantic acceptance of all EOC selectors continues by domain.

### Anatomy-weighted body-part selection

`ccb.services.characters.random_body_part(character, main_parts_only?)` returns a `CcbBodyPartIdResult`. On success, `value` is the selected `GameId<body_part>`; an invalidated character handle returns an error. Selection uses that character's native anatomy weights rather than sampling uniformly from a list of parts. The second argument defaults to `false`; `true` maps the sampled part to its main part.

`ccb.services.characters.avatar()` returns the actual game player's `GameHandle`, independently of dialogue participants. When migrating legacy effect addition or removal with `target_part: "RANDOM"`, obtain the player through this API and preserve the original rule: sample the player's anatomy even when operating on an NPC's effect, and sample separately for each effect being removed. New Lua gameplay can choose which character to pass to this API. This does not certify dynamic body-part variables, all effect writes, or all EOC semantics.

### Complete body-part lists and per-part removal

`ccb.services.characters.body_parts(character)` returns a `CcbBodyPartsResult`. On success, `value` is the complete array of `GameId<body_part>` values in native order, without sorting or truncation. It does not add `bp_null`, which represents an unqualified part. The list is a detached snapshot; an invalidated character handle returns an error.

Legacy EOC `target_part: "ALL"` first obtains the complete part list, removes each effect from every part, then performs an unqualified removal. Migration preserves that order, including the parts, count, and order of removal events. A single `effects.remove(character, effect_id)` can clear the same final state while producing a different event sequence. A non-character Creature's legacy talker has no part list, so its `ALL` still corresponds to one unqualified removal.

### Registered parts and current anatomy

Effect APIs require a registered body-part ID, but do not require the part to remain in the target's current anatomy. This matches native storage, lookup, and removal by part ID. For example, when a registered tail is absent from a character's current anatomy, querying an absent effect returns `false` (`effects.get` returns `not_found`), rather than an argument error caused by the missing part. Native addition, lookup, and removal still operate on that ID.

ID kind and definition checks, together with Character/Creature handle validity checks, remain in effect. `characters.body_parts` lists the parts currently present; effects associated with other registered parts do not expand that list.

### Migrating effect parts and input shapes

The migrator resolves `bp_null`, `RANDOM`, and the removal-only `ALL` marker
after evaluating part variables. Batch removal preserves native variable rereads
and per-part call order. When an event target is not proven to be a Character,
its actual Creature kind is checked; a monster's `ALL` uses native unqualified
removal. These markers are migration rules for old content; handwritten Lua
continues to use typed body-part APIs.

Native `u_lose_effect` / `npc_lose_effect` values are strings or arrays.
Place a variable object inside an array. A standalone object retains a manual
rewrite notice instead of becoming an active removal that native code ignored.
These fixes do not constitute complete semantic acceptance of the effect domain.

### Effect intensity ranges and durations

Intensity-range migration truncates endpoints toward zero, orders them, and
calls the Platform random API. Queries read intensity and draw randomness only
when the effect exists. Random API bounds still apply: known out-of-range literal
ranges retain a manual rewrite notice, and dynamic out-of-range values fail
instead of being clamped to a different distribution.

`ccb.services.effects.add` accepts the native signed turn range of `TimeDuration`.
Negative, zero, and longer-than-one-year durations follow native effect rules.
An effect definition may still cap its maximum duration; nonpositive durations
still add the effect before native effect processing expires it. The migrator
preserves these values and truncates fractional turns toward zero. Other time
APIs retain their own constraints. This is not complete effect-domain acceptance.

### Option and technique text queries

`ccb.services.gameplay.options.get(id)` returns an option snapshot, or `nil`
for an unknown option. `value` is the native serialized form and `display_value`
is player-facing text. `has(id)` returns a boolean; `value(id)` returns the native
serialized string or `nil`. Legacy string-option migration accepts only
`string_select` / `string_input`, avoiding numeric or boolean display text as a
substitute for native string access.

`ccb.services.martial_arts.technique_definition(id)` accepts a technique `GameId`.
Its snapshot exposes localized `name`, authored short `flavor_description`, and
complete rule `description`. Text migration preserves the actual owner of ID
variables. If the required participant is not proven, it retains a manual rewrite
notice instead of reading player variables as a fallback.

### String migration and interactive input

`ccb.services.interaction.input_text(title, options)` accepts `default`,
`description`, `identifier`, and `width` (10..240, default 40). Its result table
contains `accepted`, `cancelled`, and `value`; cancellation returns the default
text in `value`. This differs from the `initial` option and string-or-`nil` result
of `ccb.presentation.input_text`. Migrated string assignments preserve the
previously evaluated candidate when input is cancelled.

String sources and destinations resolve player, NPC, global, and context owners
independently, including indirect variable prefixes. Multiple candidates select an
index first and evaluate only that candidate. Tags expand after input, with
participants independent of the destination. Authored `i18n` literals and
translation objects use `services.translate` with their translation context;
stored variable values are not translated again. Direct variable defaults are
translated only when absent, preserving stored empty strings. Input titles,
default text, descriptions, and history identifiers may use proven variable owners.

Migration execution and editor checks cover these fixes. Complete interactive
operation, language switching, indirect translated defaults, and preservation of
the original dialogue context during tag expansion still need acceptance. The
586 EOC semantics are not fully accepted; these fixes do not justify removing the
legacy execution path.

### Preserving types when copying variables

`ccb.services.variables.copy(source_owner, source_key, destination_owner, destination_key)`
copies native values directly. A `nil` owner denotes the global variable store.
Both handles and keys are validated before mutation; keys retain the 1..128-byte
limit without ASCII controls. An active write callback is required. The operation
returns a `CcbResult`; successful `value` metadata contains `source_exists` and
`destination_existed`. Nested arrays, null slots, and coordinates are not converted
through Lua tables. A missing source writes a stored native empty value.

Actor/global `set(..., nil)` also retains an empty value with `exists=true` on
subsequent reads; `remove` deletes the key. Context data uses ordinary Lua tables,
where assigning `nil` removes an entry and cannot represent a present nil value.
Use `ccb.services.types.null` to retain an explicit empty context value.
Native-store copy acceptance does not prove every composed behavior.

### Day, season, and weather conditions

Legacy EOC `is_day` maps to `not ccb.services.gameplay.environment.is_night()`,
including twilight. This parameterless selector has passed native calendar-boundary
comparisons and migration execution using real conditions. That does not establish
acceptance of every environment condition or migration of surrounding content.

Season and weather predicates compare `ccb.services.time_snapshot().season_id`
and `ccb.services.weather.current().weather.value`. Migration supports explicit
alpha/beta, global, context, and indirect string variables, missing-value defaults,
and explicit `i18n` translation. Empty weather names use string comparison; numbers
and invalid string objects remain TODOs. Original-dialogue forms such as
`topic_item` still need handling, so season/weather selectors are not fully accepted.

### Native integer random ranges

`ccb.services.random.int(minimum, maximum)` accepts an ordered inclusive integer
range within `-2147483648..2147483647`. `random.one_in(denominator)` truncates toward
zero before checking that same range; truncated values at or below one always
succeed. Non-finite or out-of-range truncated denominators raise errors. Migration
does not silently clamp dynamic denominators to one billion. Numeric range
endpoints are likewise truncated toward zero before being ordered.

These operations require a ready world and an active runtime callback. They use
the Mod's independent random stream and do not promise the same draws as the old
engine-global stream. Other random operations retain their own declared ranges.

### Character ownership in same-region co-op

In a writable dialogue callback, pass the current participant's handle to NPC
mission and training services that support co-op. The host validates the
participant, provider, and selected mission or course against the active dialogue
before applying native gameplay rules. `ccb.services.characters.avatar()`
returns the local avatar of the running process. For guest dialogue, take the
participant from the dialogue context so missions, items and training belong to
the player who requested the action.

For an item offer to an NPC, a guest submits their selection through the current
dialogue. The callback returns an empty string while selection is pending. The
host records the outcome in the dialogue reason before entering the next topic.
A selected mission reward is credited once and remote dialogue can then open
the trade interface.

`on_player_try_move` and `on_npc_try_move` identify the mover with the payload's
`player` and `npc` fields respectively. Character-scoped state in either
callback belongs to that mover.

### September 2026 Lua semantic implementation closeout

This section accompanies source PRs #814 and #820–#825. The source changes are merged to the main branch; this page is pinned to the final batch merge, and code and tests remain authoritative.
The batch implements concrete input shapes and regression source, rather than proving complete EOC equivalence.

| Domain | Changes | Acceptance boundary |
| --- | --- | --- |
| Variables and persistence | Distinguish missing, empty strings and explicit null; retain indirect-variable participants; persist dense nested arrays and absolute map coordinates | Sparse arrays, cycles and unsupported values are rejected; reads return independent copies |
| Mutations | Activation, deactivation, removal, conflict replacement and variant selection use native behavior | Eight entries advance from primitives to bounded implementation, without full verified status |
| Control flow and iteration | Preserve empty condition groups, short circuits, child-context isolation, adjacent selection and native definition order | Dynamic expressions require proven participants; unsupported shapes still need manual migration |
| NPC lifecycle | Work, training, following, guarding and interactions use native flows; stale logical character identities invalidate handles | Real activity progression and menus still require execution evidence |
| Exact trade | Preserve specific item identity, container position, offers, equipment allowance and rollback | Supported shapes do not prove complete trading gameplay |
| Services and menus | Preserve the beta NPC provider and patient; player-only interactions require the active avatar; cancelling grooming preserves the hairstyle | Positive menu interaction and cancellation still need in-game checks |

`ccb.services.types.null` is immutable and truthy in Lua, so ordinary truthiness does not identify an empty value.
`nil` still removes Lua table entries. Task payloads and persistent state copy supported array values rather than retaining mutable caller-owned tables.
Absolute map coordinates persist integer components and restore typed values without storing map pointers.

An earlier source batch recorded 511 migration-tool tests plus LuaLS, native-inventory, public-contract and synchronization checks; this is not the native case count for the final commit.
These checks do not replace native C++ execution, real JSON/EOC corpus acceptance or in-game interaction.
The merged commit records 586 EOC entries: one fully verified entry, 575 bounded implementations awaiting complete acceptance, four available primitives awaiting complete acceptance, and six reviewed as not applicable.
This distribution is not a platform completion percentage and does not justify removing EOC.

## PR #937: native capabilities and acceptance closeout (merged)

This section follows [CCB PR #937](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/937).
The PR merged at `62e69a762a00ec6197ba6a829972de8dd344e9f2`. This page now pins that commit and remains a draft.

The complete Lua native run at `d317215` passed 507 cases and 83,258 assertions. The subsequent MSVC diagnostic fix at `f63613c` passed incremental compilation and one native case with 311 assertions. Affected source and generated-contract checks passed for the final master integration, but the complete native suite was not rerun locally after that integration and remote CI has not fully completed. This evidence does not establish complete semantic acceptance of all 586 entries.

Persistent coordinates use the exact integer reader from #883: check the original numeric token when JSON text exists, or the stored integer range for source-less FlexBuffers, rejecting out-of-range wrapping.

- Context/var keys follow native storage rules, preserving empty keys, long keys, control
  characters, and UTF-8. Explicit null, absence, and the empty string remain distinct. Do not
  restore the former 128-byte compatibility limit.
- NPC activities require an object still owned by the game. World transitions invalidate older
  handle generations. Obtain participants after world readiness; a detached temporary object
  is not an active activity target.
- Exact trades preserve source item identity and container ordering, with rollback on failure.
  Unowned items follow native availability rules; fixtures that forbid taking an item must
  assign a foreign owner.
- Native callback errors record context and allow later callbacks to continue. Tasks,
  activities, and missions must retire references during teardown. Static inventory
  consistency does not establish lifecycle acceptance.

`CATA_TEST_SUITE=lua` narrows compiled test sources while linking the actual engine and loading
game data. Use it for Lua native regressions; `CATA_TEST_SUITE=all` retains the complete test
source set for other domains. A Lua-disabled build cannot select the `lua` test source set.
Both selections reuse the engine build cache.

The automatic `Lua public contract` check runs the Lua API tool tests together; its manual
workflow entry selects native compilation and execution. Migrator changes use their own check
scope, rather than repeating that gate for each Lua API change. Compile once at the end of a
coherent batch, execute the affected native cases, and reuse unchanged evidence. Passing tool
checks, having test source, and passing native execution are separate evidence. None establishes
that every EOC has been replaced.

This batch refreshes source locations, example locations, and test-data occurrence counts in
the generated JSON/EOC inventories. Registered JSON types, EOC condition/effect keys, and
their parameter contracts remain unchanged. Refreshing an inventory does not provide new
complete runtime acceptance evidence for those keys.


## Candidate: vehicle powertrain metadata and snapshots

The original powertrain interfaces were merged in [CCB PR #1399](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/1399).
The physical driveline extensions below are a new source candidate awaiting merge
and human gameplay acceptance; this page remains a draft.

`require("ccb")` remains the sole entrypoint. Within an existing content transaction,
`content.VehiclePart(options)` accepts these optional engine fields:

- `displacement_ml`, `rated_rpm`, `idle_rpm`, `redline_rpm`, `continuous_rpm`,
  `peak_torque_nm`, `peak_torque_rpm`.
- `typical_acceleration = { mass_kg, zero_to_100_kmh_seconds, vehicle, transmission, source }`.
  Mass must be a positive integer, time must be positive and finite, and
  `transmission` must be nonempty. `vehicle` and `source` are optional provenance
  strings. Core engine JSON omits model names and URLs; reference configurations,
  regional calibrations and estimates are documented separately. This reference
  data does not replace native vehicle mass or apply an acceleration multiplier.
  An omitted table inherits a copied definition.
- `transmission = { type, ratios, final_drive, reverse_ratio, efficiency, shift_seconds,
  cvt_min_ratio, cvt_max_ratio }` replaces inherited gearbox metadata. Types are
  `MT`, `AT`, `DCT`, `AMT`, `CVT`. There must be 1–18 finite positive strictly
  descending forward ratios, positive finite final/reverse reductions, efficiency
  in `(0, 1]`, and shift duration in `[0, 1]` seconds. CVT's positive continuous
  ratio range must satisfy min <= max. Native defaults apply to omitted fields.

`services.vehicles.parts` returns detached engine metadata under each part's
`engine` table, including live `rpm` and optional `typical_acceleration`.
Transmission parts include a detached `transmission` table with their actual
ratios and losses. Vehicle `motion` snapshots add `transmission_gear` (0 is neutral),
`transmission_type`, and `engine_load` (0..1). This adds no borrowed native pointers
or alternative Lua runtime. Existing generation-safe handles, capabilities and
query bounds remain in force.

Manual gearbox control is native input: while controlling a vehicle, `-` shifts
down and `=` shifts up. Automatic types choose their own ratios. Multiplayer sends
a bounded direction intent to the host, which checks the actual operator and
applies the native operation; gear/load/shift time synchronize back to clients.
Save/load retains powertrain state. An installed gearbox that breaks or is removed
cannot exploit the virtual automatic used for older saves without gearbox data.

Native wheel torque combines engine condition/power, RPM-dependent torque, gearbox
reduction, final drive, efficiency and tyre radius. Mass, traction, air/rolling
resistance and grade determine resulting acceleration. The benchmark table never
short-circuits these calculations. Engine soundpack interfaces consume the same
RPM/load state, with three crossfaded RPM bands, operating states and legacy sound
fallbacks. CCB's `doc/VEHICLE_POWERTRAIN.md` lists authoring details and per-engine
research sources; `data/json/vehicleparts/road_engines.json` retains the numeric
benchmarks and generic gearbox descriptions.

The public LuaLS definitions and the three generated Platform reference inventories
are regenerated from the candidate. A Windows six-worker game compilation is the
local validation scope; no automated gameplay or Lua test suite is claimed here.


### Candidate: physical drivelines and power basis

[Source candidate #1400](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/1400):
`5766775a58f3d8f97af5c8e4751ced7d8903e7b1`; refresh to the final merged source
commit before merging these docs.

Within the same content transaction, `content.Vehicle(options)` accepts
`drive_layout` (`FWD`, `RWD`, `AWD`), `engine_orientation` (`longitudinal`,
`transverse`), and `gear_selector` (`floor`, `column`). Omission inherits a copied
prototype. An empty layout clears automatic configuration; empty orientation
preserves explicit part directions, and an empty selector defaults to floor when
configuring a driveline. Native finalization expands this shorthand into actual
removable differentials, propeller shafts, transfer cases and selectors on powered
wheeled land vehicles. These parts are included before curb-mass ballast. Existing
saved vehicles are not rebuilt from prototype configuration.

`VehiclePartPlacementOptions.direction` is a finite angle in `[0,360)` degrees,
relative to the chassis. Native JSON per-part objects accept the same `direction`.
Parts with the JSON flag `SELECTABLE_ORIENTATION` prompt for longitudinal (0) or
transverse (90) installation; the physical footprint and sprite rotate together.
The multiplayer work validator requires one of those two choices for tagged parts.
Save/load and prototype export retain directions. Lua content authoring is separate
from a player's validated installation intent.

Engine JSON `power` and an engine part snapshot's `engine.rated_shaft_power_watts`
mean rated shaft output before gearbox/driveline losses. Keep engine ratings in
this field; do not enter wheel power and subtract losses again. Motion snapshots
add `drive_layout` (`FWD`, `RWD`, `AWD`, `disconnected`), `shaft_power_watts`,
`wheel_power_watts`, and combined gearbox/driveline `driveline_efficiency`.
These are available-power estimates, not instantaneous throttle output. Part
snapshots add `direction_degrees`. Existing generation-safe handles, capabilities
and detached-copy rules remain unchanged.

Acceleration and road-speed calculations apply gearbox and driveline losses once.
The legacy multi-engine output penalty is not added again for road transmissions
or physical drivelines. Top speed still depends on gearing/RPM, air/rolling drag,
condition and altitude; reference acceleration never forces a benchmark result.
Driveline efficiency and axle-load/handling constants are game approximations,
not manufacturer measurements or a complete tyre simulation.

A differential drives its wheel axle. A remote axle requires a propeller shaft;
multiple driven axles or remote transverse drive require a transfer unit. Separate
local electric motors can drive separate axles without a fictitious shaft. Removed
or broken components interrupt their drive paths. The saved `DRIVELINE_REQUIRED`
tag prevents a configured car from regaining implicit drive after parts are removed.
Vehicles without the tag keep legacy wheel-drive compatibility. A missing/broken
floor or column selector prevents manual and automatic shifts; an already engaged
gear remains. Older saved cars may need a physical selector installed.

The source guide `doc/VEHICLE_POWERTRAIN.md` also records glazed tailgate/frunk
opening behavior, stable artist IDs and fallbacks, prototype research sources,
and manual acceptance steps. The North America Old Guard sunken-helicopter lookup
is bounded to existing nearby overmaps; lack of a suitable generated deep lake
causes a prompt retry message without payment instead of synchronous region
expansion. Successful missions still use the original deep-water wreck.


### Candidate: precise tires and factory wheel fitments

`VehiclePartDefinitionOptions.wheel` is declared as `VehiclePartWheelOptions`,
including the existing rolling/contact/terrain fields and an optional `tire` table
(`VehiclePartTireOptions`). The required dimensions are `width_mm` (100–600),
`aspect_ratio` (15–100 percent), and `rim_diameter_in` (10–30 integer inches).
Overall diameter is rim diameter plus two sidewalls, in metres. Optional fields
are `type`, `rolling_coefficient` and `dry_grip`, `wet_grip`, `offroad_grip`,
`ice_grip`. Rolling coefficient must be finite in `(0,0.1]`, grip in `(0,2]`.
The eight type labels are `all_season`, `summer`, `performance`, `semi_slick`,
`slick`, `winter`, `all_terrain`, `mud_terrain`. Coefficients are authored game
approximations, not measured branded-tire data. Supplying `wheel` replaces its
inherited slot; JSON wheel `tire: null` clears a copied tire profile.

Detached part snapshots add an optional `tire` table containing these fields and
`overall_diameter_m`. No native pointers are exposed. `content.Vehicle` and native
vehicle JSON accept `front_tire`/`rear_tire` wheel-part IDs. Omission inherits,
empty strings retain authored wheels, and finalization fits the actual axle parts
before driveline and curb-mass setup. Authored parts remain available for subsequent
inheritance/patching; existing saved vehicles are not rebuilt.

Road RPM, wheel force, drag balance and automatic power shifts share the precise
rolling radius and usable-gear calculation. Steady road resistance contributes to
engine load even at the cruise target, including CVT ratio and sound/load state.
Physical bounds use rotated part footprints. Tire friction affects launch, steering/handling and braking
on dry, exposed wet, loose and icy surfaces; old wheel faults remain effective.
The model has no detailed tire-temperature, hydroplaning or suspension simulation.

The source guide records 62 assembly IDs/fallbacks, 133 representative factory
fitments, primary sizing sources and tire stock on steel racks in commercial
repair shops and car dealers. New fitments and rack stock require newly spawned
vehicles/maps; existing generic automotive wheels gain representative circumference
metadata. The exact reported top-speed case awaits gameplay verification; the
previous compiled revision does not validate these new source changes.
