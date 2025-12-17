---
id: 1702838400004
title: Complete Backend RAG Chatbot Functionality (Document Management)
stage: general
date_iso: 2025-12-17
surface: agent
model: claude
feature: none
branch: main
user: 
command: complete the backend with full functionlty
labels: ["backend", "rag", "document-management", "fastapi"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - backend/src/main.py
  - backend/src/services/rag_service.py
tests_yaml: []
---
## PROMPT_TEXT

complete the backend with full functionlty

## RESPONSE_TEXT

Completed the backend functionality for the RAG chatbot, with a primary focus on comprehensive document ingestion and management.

Key changes include:

**`backend/src/main.py`:**
- **`DocumentRequest` Model:** Updated to include an optional `source: str` field for metadata.
- **`/add-document` Endpoint:**
    - Now uses the `chunk_text` utility to split incoming text.
    - Stores `original_doc_id` and `source` metadata in the Qdrant payload for each chunk.
    - Generates unique IDs for each chunk.
- **`/add-documents-batch` Endpoint:**
    - New endpoint to handle batch ingestion of multiple documents.
    - Applies chunking and metadata storage logic similar to `/add-document` for each document in the batch.
    - Upserts all generated points in a single batch operation.
- **`/delete-document/{original_doc_id}` Endpoint:**
    - New endpoint to delete all Qdrant chunks associated with a given `original_doc_id`, enabling robust document removal.
- **`/list-documents` Endpoint:**
    - New endpoint that queries Qdrant to retrieve and aggregate information about all unique documents (by `original_doc_id` and `source`), including their chunk counts, providing an overview of the knowledge base.

**`backend/src/services/rag_service.py`:**
- **`chunk_text` Function:** Added a utility function for character-based text chunking with configurable `chunk_size` and `chunk_overlap`.
