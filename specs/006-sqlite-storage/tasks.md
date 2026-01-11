---

description: "Task list for SQLite persistent storage feature"
---

# Tasks: SQLite Persistent Storage

**Input**: Design documents from `/specs/006-sqlite-storage/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Install SQLAlchemy ORM dependency via pyproject.toml
- [X] T002 [P] Create src/models/__init__.py file
- [X] T003 [P] Create src/services/__init__.py file
- [X] T004 [P] Create src/storage/__init__.py file
- [X] T005 [P] Create src/cli/__init__.py file
- [X] T006 [P] Create src/commands/__init__.py file
- [X] T007 [P] Create src/utils/__init__.py file

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T008 Setup database schema and migrations framework in src/models/database.py
- [X] T009 [P] Create base database connection utilities in src/models/database.py
- [X] T010 Create Task SQLAlchemy model in src/models/task.py
- [X] T011 Create database session management with context managers in src/models/database.py
- [X] T012 Create base storage interface in src/storage/database.py
- [X] T013 Create error handling utilities for database operations in src/utils/helpers.py
- [X] T014 Setup database configuration to use todo.db in project root

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Persistent Task Storage (Priority: P1) 🎯 MVP

**Goal**: Implement the core functionality to store tasks persistently in SQLite database so they remain after app restart

**Independent Test**: The application can be closed and reopened, and all tasks that were created, updated, or deleted remain in the same state as before the application was closed.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T015 [P] [US1] Contract test for database connection in tests/contract/test_database_connection.py
- [ ] T016 [P] [US1] Integration test for task persistence across app restarts in tests/integration/test_task_persistence.py

### Implementation for User Story 1

- [X] T017 [P] [US1] Create Task model with all required fields in src/models/task.py
- [X] T018 [US1] Implement database storage layer in src/storage/database.py
- [X] T019 [US1] Implement task creation function in src/storage/database.py
- [X] T020 [US1] Implement task retrieval function in src/storage/database.py
- [X] T021 [US1] Implement task loading on app startup in src/cli/main.py
- [X] T022 [US1] Add database initialization to application startup in src/cli/main.py
- [X] T023 [US1] Add database auto-save functionality for task modifications in src/storage/database.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Task CRUD Operations with Persistent Storage (Priority: P2)

**Goal**: Update all existing CLI commands to use the database instead of in-memory storage while maintaining the same interface

**Independent Test**: All existing CLI commands work exactly as before, but changes are now persisted to the database instead of being lost when the application closes.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T024 [P] [US2] Contract test for CRUD operations in tests/contract/test_crud_operations.py
- [ ] T025 [P] [US2] Integration test for CLI commands with database persistence in tests/integration/test_cli_integration.py

### Implementation for User Story 2

- [X] T026 [P] [US2] Update add command to use database storage in src/commands/add.py
- [X] T027 [P] [US2] Update list command to retrieve from database in src/commands/list.py
- [X] T028 [US2] Update update command to modify database records in src/commands/update.py
- [X] T029 [US2] Update delete command to remove from database in src/commands/delete.py
- [X] T030 [US2] Update toggle command to modify status in database in src/commands/toggle.py
- [ ] T031 [US2] Implement proper transaction handling for all operations in src/storage/database.py
- [ ] T032 [US2] Add validation for all task fields according to data model in src/models/task.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Data Migration from Legacy Format (Priority: P3)

**Goal**: Implement automatic migration of existing tasks from todos.json to the new database format

**Independent Test**: When upgrading from the in-memory version to the database version, all previously created tasks are available in the new database.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T033 [P] [US3] Contract test for migration functionality in tests/contract/test_migration.py
- [ ] T034 [P] [US3] Integration test for data migration in tests/integration/test_migration.py

### Implementation for User Story 3

- [X] T035 [P] [US3] Create migration service in src/services/migration_service.py
- [X] T036 [US3] Implement JSON to database migration logic in src/storage/migration.py
- [X] T037 [US3] Add migration check to application startup in src/cli/main.py
- [X] T038 [US3] Implement backup of legacy data before migration in src/storage/migration.py
- [X] T039 [US3] Add migration status tracking to prevent duplicate migrations in src/storage/migration.py

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T040 [P] Update README with database setup instructions in README.md
- [ ] T041 [P] Write unit tests for database operations in tests/unit/test_storage/
- [ ] T042 [P] Write unit tests for task model in tests/unit/test_models/
- [ ] T043 [P] Write unit tests for migration service in tests/unit/test_services/
- [ ] T044 Update error handling to provide user-friendly messages in src/utils/helpers.py
- [ ] T045 Performance optimization for large numbers of tasks in src/storage/database.py
- [ ] T046 Run quickstart.md validation to ensure documentation is accurate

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
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for database connection in tests/contract/test_database_connection.py"
Task: "Integration test for task persistence across app restarts in tests/integration/test_task_persistence.py"

# Launch all models for User Story 1 together:
Task: "Create Task model with all required fields in src/models/task.py"
Task: "Implement database storage layer in src/storage/database.py"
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

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Add User Story 1 → Test independently → Deploy/Demo (MVP!)
   - Add User Story 2 → Test independently → Deploy/Demo
   - Add User Story 3 → Test independently → Deploy/Demo
3. Each story adds value without breaking previous stories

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