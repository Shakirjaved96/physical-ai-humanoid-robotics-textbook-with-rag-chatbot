---
id: manual_1765220772
title: Solve PowerShell not found error
stage: misc
date: 2025-12-09
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: /sp.clarify
labels: [[]]
links:
  spec: {{LINKS_SPEC}}
  ticket: {{LINKS_TICKET}}
  adr: {{LINKS_ADR}}
  pr: {{LINKS_PR}}
files:

tests:

---

## Prompt

[Request interrupted by user]solve this error

## Response snapshot

The `pwsh: No such file or directory` error indicates that PowerShell is not installed or not in your system's PATH. You need to install PowerShell or ensure it's accessible. For Windows, you can download it from Microsoft's official site. For other OS, refer to official documentation. After installation, verify it's in your system's PATH. If the issue persists, consider re-running `/sp.specify` to check for environment-specific setup requirements.

## Outcome

- ✅ Impact: {{OUTCOME_IMPACT}}
- 🧪 Tests: {{TESTS_SUMMARY}}
- 📁 Files: {{FILES_SUMMARY}}
- 🔁 Next prompts: {{NEXT_PROMPTS}}
- 🧠 Reflection: {{REFLECTION_NOTE}}

## Evaluation notes (flywheel)

- Failure modes observed: {{FAILURE_MODES}}
- Graders run and results (PASS/FAIL): {{GRADER_RESULTS}}
- Prompt variant (if applicable): {{PROMPT_VARIANT_ID}}
- Next experiment (smallest change to try): {{NEXT_EXPERIMENT}}
