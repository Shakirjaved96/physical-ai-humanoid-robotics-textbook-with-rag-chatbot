---
id: 1702838400001
title: Add RAG Chatbot Button to Main Page
stage: general
date_iso: 2025-12-17
surface: agent
model: claude
feature: none
branch: main
user: 
command: add a button on main page for rag chatbot where user chat with chatbot
labels: ["docusaurus", "rag", "chatbot", "frontend"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - frontend/src/pages/index.tsx
  - frontend/src/components/AskAIButton/index.tsx
tests_yaml: []
---
## PROMPT_TEXT

add a button on main page for rag chatbot where user chat with chatbot

## RESPONSE_TEXT

Modified `frontend/src/components/AskAIButton/index.tsx` to refactor the chat UI into a reusable `Chatbot` component and renamed the default export to `FloatingAskAIButton`.

Modified `frontend/src/pages/index.tsx` to:
- Import the `Chatbot` component.
- Add a `useState` hook for `showChatbot` to control the visibility of the chatbot.
- Pass `handleChatbotOpen` to `HomepageHeader` to open the chatbot when a new "Ask the AI" button is clicked.
- Conditionally render the `Chatbot` component in the `<main>` section of the `Home` component.
- Added a new button "Ask the AI" in `HomepageHeader` that opens the chatbot.
