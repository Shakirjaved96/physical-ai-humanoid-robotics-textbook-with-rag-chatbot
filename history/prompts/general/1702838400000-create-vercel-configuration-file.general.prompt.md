---
id: 1702838400000
title: Create Vercel configuration file
stage: general
date_iso: 2025-12-17
surface: agent
model: claude
feature: none
branch: main
user: 
command: make a vercel file i want to deploy on vercel
labels: ["vercel", "deployment", "configuration"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - vercel.json
tests_yaml: []
---
## PROMPT_TEXT

make a vercel file i want to deploy on vercel

## RESPONSE_TEXT

```json
{
  "buildCommand": "npm run build --prefix frontend",
  "outputDirectory": "frontend/build",
  "rewrites": [
    {
      "source": "/api/(.*)",
      "destination": "/api"
    }
  ],
  "functions": {
    "backend/src/main.py": {
      "runtime": "python3.9",
      "handler": "main.app"
    }
  },
  "routes": [
    {
      "src": "/api/(.*)",
      "dest": "backend/src/main.py"
    },
    {
      "src": "/(.*)",
      "dest": "frontend/$1"
    }
  ]
}
```
