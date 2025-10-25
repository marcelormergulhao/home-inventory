# Tasks: Add Inventory Item

**Input**: Design documents from `/specs/001-add-inventory-item/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are MANDATORY per Constitution (Test-First Development) - all tasks must include test coverage.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan
- [ ] T002 Initialize Python project with click, pydantic dependencies
- [ ] T003 [P] Configure linting and formatting tools (ruff)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Setup SQLite database schema and connection utilities in src/lib/database.py
- [ ] T005 [P] Implement error handling and logging infrastructure in src/lib/errors.py and src/lib/logging.py (**Constitution: Observability**)
- [ ] T006 Create base InventoryItem model with validation in src/models/inventory_item.py
- [ ] T007 [P] Initialize pytest framework and write failing tests for core functionality in tests/unit/test_models.py (**Constitution: Test-First**)
- [ ] T008 [P] Design library boundaries and CLI interfaces in src/cli/__init__.py (**Constitution: Library-First, CLI Interface**)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Inventory Item (Priority: P1) 🎯 MVP

**Goal**: Enable CLI-based addition of inventory items with name, description, and quantity

**Independent Test**: Can be fully tested by running the CLI command with valid item data and verifying the item appears in the inventory list.

### Tests for User Story 1 (MANDATORY - Constitution: Test-First) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T009 [P] [US1] Contract test for CLI add endpoint in tests/contract/test_cli_add.py (**Constitution: Integration Testing**)
- [ ] T010 [P] [US1] Integration test for CLI-to-storage add flow in tests/integration/test_add_item.py (**Constitution: Integration Testing**)

### Implementation for User Story 1

- [ ] T011 [P] [US1] Implement InventoryItem pydantic model with business rules in src/models/inventory_item.py
- [ ] T012 [US1] Implement InventoryService add method in src/services/inventory_service.py
- [ ] T013 [US1] Implement CLI add command in src/cli/commands/add.py
- [ ] T014 [US1] Add logging for add operations in src/services/inventory_service.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Handle Invalid Input (Priority: P2)

**Goal**: Provide clear feedback when users provide invalid input and ensure data integrity

**Independent Test**: Can be tested by providing various invalid inputs and verifying appropriate error messages are displayed without corrupting existing data.

### Tests for User Story 2 (MANDATORY - Constitution: Test-First) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T015 [P] [US2] Contract test for validation error responses in tests/contract/test_validation_errors.py (**Constitution: Integration Testing**)
- [ ] T016 [P] [US2] Integration test for invalid input handling in tests/integration/test_validation.py (**Constitution: Integration Testing**)

### Implementation for User Story 2

- [ ] T017 [US2] Enhance InventoryItem model validation rules for all edge cases in src/models/inventory_item.py
- [ ] T018 [US2] Update InventoryService error handling for validation failures in src/services/inventory_service.py
- [ ] T019 [US2] Improve CLI error message formatting and display in src/cli/commands/add.py
- [ ] T020 [US2] Add validation error logging in src/services/inventory_service.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently with proper error handling

---

## Phase 5: User Story 3 - Update Existing Items (Priority: P3)

**Goal**: Enable updating quantity and description of existing inventory items

**Independent Test**: Can be tested by adding an item, then updating it with new data and verifying the changes are persisted.

### Tests for User Story 3 (MANDATORY - Constitution: Test-First) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T021 [P] [US3] Contract test for update operations in tests/contract/test_cli_update.py (**Constitution: Integration Testing**)
- [ ] T022 [P] [US3] Integration test for update functionality in tests/integration/test_update_item.py (**Constitution: Integration Testing**)

### Implementation for User Story 3

- [ ] T023 [US3] Add update methods to InventoryService in src/services/inventory_service.py
- [ ] T024 [US3] Implement CLI update command in src/cli/commands/update.py
- [ ] T025 [US3] Update InventoryItem model for proper timestamp handling on updates in src/models/inventory_item.py
- [ ] T026 [US3] Add update operation logging in src/services/inventory_service.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T027 [P] Documentation updates in README.md and docstrings
- [ ] T028 Run quickstart.md validation to ensure examples work
- [ ] T029 Code cleanup and refactoring for consistency

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Contract test for CLI add endpoint in tests/contract/test_cli_add.py"
Task: "Integration test for CLI-to-storage add flow in tests/integration/test_add_item.py"

# Launch models and CLI for User Story 1 together:
Task: "Implement InventoryItem pydantic model with business rules in src/models/inventory_item.py"
Task: "Implement CLI add command in src/cli/commands/add.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence