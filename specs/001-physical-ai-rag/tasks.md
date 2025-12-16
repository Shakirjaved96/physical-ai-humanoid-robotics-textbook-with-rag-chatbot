---

description: "Task list for Physical AI & Humanoid Robotics Textbook with RAG Chatbot implementation"
---

# Tasks: Physical AI & Humanoid Robotics Textbook with RAG Chatbot

**Input**: Design documents from `/specs/001-physical-ai-rag/`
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
- **Mobile**: `api/src/`, `ios/src/` or `android/src/
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Initialize Docusaurus project in `frontend/`
- [ ] T002 Initialize FastAPI project in `backend/`
- [ ] T003 [P] Configure linting and formatting tools for `frontend/`
- [ ] T004 [P] Configure linting and formatting tools for `backend/`
- [ ] T005 Create base Docusaurus configuration in `frontend/docusaurus.config.js`
- [ ] T006 Create base FastAPI application in `backend/src/main.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T007 Configure Qdrant client in `backend/src/services/qdrant_client.py`
- [ ] T008 Implement lightweight embedding model loading in `backend/src/services/embedding_service.py`
- [ ] T009 Create abstract RAG processing logic in `backend/src/services/rag_service.py`
- [ ] T010 Configure LLM client (OpenAI/DeepSeek/Gemini) in `backend/src/services/llm_client.py`
- [ ] T011 Implement error handling and logging infrastructure for `backend/`
- [ ] T012 Setup environment configuration management for `backend/` in `.env`
- [ ] T013 Create `TextChunk` entity/Pydantic model in `backend/src/models/text_chunk.py`

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Read Textbook Chapters and Content (Priority: P1) 🎯 MVP

**Goal**: Learners can access and read structured textbook content.

**Independent Test**: Can be fully tested by navigating through all 7 chapters and viewing their content, and delivers foundational knowledge.

### Implementation for User Story 1

- [ ] T014 [US1] Create Docusaurus pages for 7 chapters in `frontend/docs/`
- [ ] T015 [US1] Configure Docusaurus sidebar navigation in `frontend/sidebars.js`
- [ ] T016 [US1] Implement clean, modern Docusaurus layout in `frontend/src/css/custom.css`
- [ ] T017 [US1] Verify Docusaurus deployment on GitHub Pages (manual check of `frontend/build/`)

---

## Phase 4: User Story 2 - Interact with RAG Chatbot for Q&A (Priority: P1)

**Goal**: Learners can ask questions about the textbook and receive accurate, book-grounded answers.

**Independent Test**: Can be fully tested by selecting text, triggering the chatbot, asking a question, and receiving a relevant, textbook-grounded answer, and delivers interactive clarification.

### Implementation for User Story 2

- [ ] T018 [P] [US2] Implement `TextChunk` generation from Docusaurus markdown files (pre-processing script) in `scripts/preprocess_docs.py`
- [ ] T019 [P] [US2] Implement Qdrant indexing logic for `TextChunk` embeddings in `backend/src/services/qdrant_service.py`
- [ ] T020 [US2] Implement text selection and "Ask AI" UI component in `frontend/src/components/AskAIButton.js`
- [ ] T021 [US2] Create FastAPI endpoint for RAG query in `backend/src/api/rag_query.py`
- [ ] T022 [US2] Implement RAG pipeline in `backend/src/services/rag_pipeline.py` (embedding query, Qdrant retrieval, LLM generation)
- [ ] T023 [US2] Integrate RAG API call from frontend in `frontend/src/services/rag_api.js`
- [ ] T024 [US2] Implement chatbot display for RAG responses in `frontend/src/components/ChatbotDisplay.js`
- [ ] T025 [US2] Add logic for handling questions outside textbook scope in `backend/src/services/rag_pipeline.py`

---

## Phase 5: User Story 3 - Navigate and Host Docusaurus Textbook (Priority: P2)

**Goal**: The textbook is fast-loading and accessible on GitHub Pages.

**Independent Test**: Can be fully tested by accessing the deployed textbook via its URL and navigating through pages, and delivers reliable access and quick loading.

### Implementation for User Story 3

- [ ] T026 [US3] Configure Docusaurus for GitHub Pages deployment in `frontend/docusaurus.config.js`
- [ ] T027 [US3] Implement GitHub Actions workflow for automated Docusaurus deployment in `.github/workflows/deploy_docs.yml`
- [ ] T028 [US3] Configure FastAPI backend for free-tier hosting (e.g., Vercel/Render)
- [ ] T029 [US3] Implement GitHub Actions workflow for automated FastAPI backend deployment in `.github/workflows/deploy_backend.yml`

---

## Phase 6: User Story 4 - Optional Urdu Language Support (Priority: P3)

**Goal**: Urdu-speaking learners have the option to view content in their native language.

**Independent Test**: Can be fully tested by activating Urdu mode and verifying content translation, and delivers localized content.

### Implementation for User Story 4

- [ ] T030 [US4] Research Docusaurus i18n (internationalization) for Urdu support in `frontend/`
- [ ] T031 [US4] Configure Docusaurus i18n for Urdu in `frontend/docusaurus.config.js`
- [ ] T032 [US4] Add placeholder Urdu content for at least one chapter in `frontend/i18n/ur/docusaurus-plugin-content-docs/current/`
- [ ] T033 [US4] Implement language toggle UI component in `frontend/src/components/LanguageToggle.js`

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T034 [P] Documentation updates for setup and deployment in `README.md`
- [ ] T035 Code cleanup and refactoring across `backend/` and `frontend/`
- [ ] T036 Performance optimization for RAG pipeline in `backend/src/services/rag_pipeline.py`
- [ ] T037 Ensure all constraints are met for free-tier compatibility
- [ ] T038 Review security hardening for FastAPI endpoints in `backend/src/api/`
- [ ] T039 Run quickstart.md validation (once created)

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
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - No dependencies on other stories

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

## Parallel Example: User Story 2

```bash
# Pre-processing and Qdrant indexing can run in parallel conceptually
Task: "Implement TextChunk generation from Docusaurus markdown files (pre-processing script) in `scripts/preprocess_docs.py`"
Task: "Implement Qdrant indexing logic for `TextChunk` embeddings in `backend/src/services/qdrant_service.py`"

# Frontend and backend components for the RAG query can be developed in parallel:
Task: "Implement text selection and 'Ask AI' UI component in `frontend/src/components/AskAIButton.js`"
Task: "Create FastAPI endpoint for RAG query in `backend/src/api/rag_query.py`"
```

---

## Implementation Strategy

### MVP First (User Story 1 & 2)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. Complete Phase 4: User Story 2
5. **STOP and VALIDATE**: Test User Story 1 and 2 independently
6. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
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
