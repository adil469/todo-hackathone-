---
description: "Task list for In-Memory Python Console Todo App implementation"
---

# Tasks: In-Memory Python Console Todo App

**Input**: Design documents from `/specs/1-todo-console-app/`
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

- [x] T001 Create project structure per implementation plan in todo-app/
- [x] T002 Initialize Python project with pyproject.toml for UV environment
- [x] T003 [P] Create src/ directory structure with __init__.py files

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create Todo data model in todo-app/src/todo.py
- [x] T005 Create TodoList in-memory store in todo-app/src/todo.py
- [x] T006 Create CLI interface structure in todo-app/src/cli.py
- [x] T007 Create main.py entry point for the application
- [x] T008 Create basic input validation and error handling utilities

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Add Todo (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todo items to their list via CLI commands with unique ID assignment and default incomplete status

**Independent Test**: Can be fully tested by running the add command with a title and verifying the todo appears in the list with a unique ID and completed status as false

### Implementation for User Story 1

- [x] T009 [P] [US1] Implement Todo creation with unique ID and title in todo-app/src/todo.py
- [x] T010 [US1] Implement add_todo method in TodoList class in todo-app/src/todo.py
- [x] T011 [US1] Implement add command handler in todo-app/src/cli.py
- [x] T012 [US1] Add input validation for add command in todo-app/src/cli.py
- [x] T013 [US1] Add error handling for duplicate/invalid inputs in todo-app/src/cli.py
- [x] T014 [US1] Create test for adding todo in todo-app/tests/test_todo.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - View Todos (Priority: P1)

**Goal**: Enable users to see all their todo items with ID, title, and completion status via CLI commands

**Independent Test**: Can be fully tested by adding some todos and then listing them to verify they appear correctly formatted with ID, title, and completion status

### Implementation for User Story 2

- [x] T015 [P] [US2] Implement list_all method in TodoList class in todo-app/src/todo.py
- [x] T016 [US2] Implement view command handler in todo-app/src/cli.py
- [x] T017 [US2] Add formatting for todo display in todo-app/src/cli.py
- [x] T018 [US2] Handle empty list case with appropriate message in todo-app/src/cli.py
- [x] T019 [US2] Create test for viewing todos in todo-app/tests/test_todo.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Mark Todo Complete (Priority: P2)

**Goal**: Enable users to mark a specific todo as completed using its ID via CLI commands

**Independent Test**: Can be fully tested by adding a todo, marking it complete, and then verifying its status has changed to completed

### Implementation for User Story 3

- [x] T020 [P] [US3] Implement mark_complete method in TodoList class in todo-app/src/todo.py
- [x] T021 [US3] Implement complete command handler in todo-app/src/cli.py
- [x] T022 [US3] Add validation for todo ID existence in todo-app/src/cli.py
- [x] T023 [US3] Add error handling for invalid todo IDs in todo-app/src/cli.py
- [x] T024 [US3] Create test for marking todo complete in todo-app/tests/test_todo.py

**Checkpoint**: All user stories should now be independently functional

---
## Phase 6: User Story 4 - Update Todo (Priority: P2)

**Goal**: Enable users to modify the title of an existing todo using its ID via CLI commands

**Independent Test**: Can be fully tested by adding a todo, updating its title, and then verifying the title has changed while other properties remain the same

### Implementation for User Story 4

- [x] T025 [P] [US4] Implement update_title method in TodoList class in todo-app/src/todo.py
- [x] T026 [US4] Implement update command handler in todo-app/src/cli.py
- [x] T027 [US4] Add validation for todo ID existence and new title in todo-app/src/cli.py
- [x] T028 [US4] Add error handling for invalid inputs in todo-app/src/cli.py
- [x] T029 [US4] Create test for updating todo in todo-app/tests/test_todo.py

**Checkpoint**: All user stories should now be independently functional

---
## Phase 7: User Story 5 - Delete Todo (Priority: P2)

**Goal**: Enable users to remove a todo from their list using its ID via CLI commands

**Independent Test**: Can be fully tested by adding a todo, deleting it, and then verifying it no longer appears in the list

### Implementation for User Story 5

- [x] T030 [P] [US5] Implement delete_todo method in TodoList class in todo-app/src/todo.py
- [x] T031 [US5] Implement delete command handler in todo-app/src/cli.py
- [x] T032 [US5] Add validation for todo ID existence in todo-app/src/cli.py
- [x] T033 [US5] Add error handling for invalid todo IDs in todo-app/src/cli.py
- [x] T034 [US5] Create test for deleting todo in todo-app/tests/test_todo.py

**Checkpoint**: All user stories should now be independently functional

---
## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T035 [P] Implement comprehensive error handling across all commands in todo-app/src/cli.py
- [x] T036 Add input validation for all commands in todo-app/src/cli.py
- [x] T037 [P] Create comprehensive tests for edge cases in todo-app/tests/test_todo.py
- [x] T038 Implement graceful error messages for invalid operations in todo-app/src/cli.py
- [x] T039 [P] Add help and usage documentation in todo-app/src/cli.py
- [x] T040 Create quickstart documentation in todo-app/README.md
- [x] T041 Run complete application validation with all features working together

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
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Models before services
- Services before CLI commands
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Different user stories can be worked on in parallel by different team members

---
## Parallel Example: User Story 1

```bash
# Launch all implementation tasks for User Story 1 together:
Task: "Implement Todo creation with unique ID and title in todo-app/src/todo.py"
Task: "Create test for adding todo in todo-app/tests/test_todo.py"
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
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---
## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence