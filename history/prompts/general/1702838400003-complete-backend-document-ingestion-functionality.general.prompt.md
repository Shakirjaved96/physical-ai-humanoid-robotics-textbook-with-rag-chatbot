---
id: 1702838400003
title: Complete Backend Document Ingestion Functionality
stage: general
date_iso: 2025-12-17
surface: agent
model: claude
feature: none
branch: main
user: 
command: complete the backend with full functionlty
labels: ["backend", "rag", "document-ingestion", "fastapi"]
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

Modified `backend/src/services/rag_service.py` to:
- Add a `chunk_text` utility function for character-based text chunking with overlap.

Modified `backend/src/main.py` to:
- Import `chunk_text` and `hashlib`.
- Enhance the `DocumentRequest` model to include an optional `source` field.
- Refactor the `/add-document` endpoint to:
    - Use `chunk_text` to split the input text.
    - Generate unique IDs for each chunk.
    - Store each chunk with its embedding and payload (text, source) in Qdrant.
- Add a new `/add-documents-batch` endpoint to:
    - Accept a list of `DocumentRequest` objects.
    - Process multiple documents in a batch, applying chunking, embedding, and upsert logic.
    - Return a summary of the ingestion.
This significantly enhances the document ingestion functionality of the backend.
