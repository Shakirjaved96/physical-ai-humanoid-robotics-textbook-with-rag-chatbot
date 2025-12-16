
---
id: "2"
title: "Update Physical AI Constitution"
stage: "constitution"
date_iso: "2025-12-08"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "none"
branch: "master"
user: "user"
command: "/sp.constitution"
labels: ["constitution", "project-setup"]
links:
  spec: "null"
  ticket: "null"
  adr: "null"
  pr: "null"
files_yaml:
  - .specify/memory/constitution.md
tests_yaml: []
prompt_text: """
/sp.constitution

### **Project Name:**

**Physical AI, Humanoid Robotics & AI-Native Systems — Essentials**

### **Purpose**

To build a **short, clean, modern AI-native textbook** that explains the foundations of Physical AI and Humanoid Robotics.
The book will be delivered through a **Docusaurus-based website** integrated with a **free-tier RAG chatbot**, providing accurate, accessible, and high-speed learning for beginners and intermediate learners.

---

# **🌐 Project Vision**

A **minimal, fast, open educational toolkit** for the next generation of robotics learners—combining theory, simulation, and AI-native interactions.

---

# **📚 Scope Overview**

The textbook will contain **7 refined, modernized chapters** (new, powerful, and unique):

1. **Foundations of Physical AI**

   * Meaning of Physical AI
   * Embodied intelligence principles
   * Why AI + Robotics matters

2. **Humanoid Robotics Essentials**

   * Robot morphology
   * Actuators, sensors, balance fundamentals
   * Introduction to control loops (PID, Whole-Body Control)

3. **ROS 2 Ecosystem & Middleware**

   * ROS 2 concepts (nodes, topics, services, actions)
   * Messaging, launch files, packages
   * Navigation2 & MoveIt basics

4. **Simulation & Digital Twin Systems**

   * Gazebo Harmonic workflow
   * NVIDIA Isaac Sim basics (free-tier friendly)
   * Building a digital twin of a simple humanoid task

5. **Vision-Language-Action Systems (VLA)**

   * How VLMs “see” (perception)
   * Action generation (LLM → motion primitives)
   * Safety layers & guardrails in robotics

6. **RAG-Enabled Robotics Intelligence** *(NEW Chapter)*

   * How RAG helps robots make decisions
   * Embeddings for robotics instructions
   * Robotic memory store (actions, tasks, failures)
   * “Ask the Robot” pipeline

7. **Capstone Project — End-to-End AI-Robot Pipeline**

   * ROS 2 + Simulation + RAG + VLA
   * A simple task: “Pick and place with natural-language control”
   * Deployment on GitHub Pages + FastAPI backend

---

# **🎨 UI/UX Requirements**

* Fully responsive, clean UI
* Docusaurus v3
* Minimalistic layout
* Light & dark themes
* Side search, chapter navigation
* Highlight → Ask AI (built-in popup)

---

# **🤖 RAG Architecture (Free-Tier Optimized)**

### **Tech Stack**

* **Qdrant Cloud Free Tier** → Vector DB
* **NeonDB Free Tier** → Document storage
* **FastAPI** → Backend service
* **OpenAI / DeepSeek / Gemini free/cheap API** → LLM
* **Tiny Embeddings (All-MiniLM)** → Minimal cost & storage
* **Docusaurus** → Frontend
* **Vercel or Render free tier** → API hosting

---

## **RAG Features (UPGRADED / NEW)**

✔️ **Select text → Ask AI**
✔️ **Ask questions from entire book**
✔️ **Book-locked answers (no hallucinations)**
✔️ **Per-user personalization (Urdu/English)**
✔️ **Memory layer (local only, no login needed)**
✔️ **Citation-enabled answers**
✔️ **Offline-safe RAG mode (local embeddings optional)**
✔️ **Teacher mode / Student mode** *(NEW)*
✔️ **Task Breakdown Generator** for robotics steps *(NEW)*
✔️ **Simulation Code Extractor** for ROS 2 snippets *(NEW)*
✔️ **Robot Skills Library Interface** *(NEW)**

* The chatbot can search short "how-to" robotic skill docs
* e.g., “How to run a ROS 2 launch file?”
* e.g., “How to publish a velocity command?”

---

# **⚙️ System Principles**

1. **Simplicity First**
2. **Accuracy over creativity**
3. **Modern but lightweight**
4. **Fast builds**
5. **No GPU assumptions**
6. **RAG answers only from book text**
7. **Embeddings minimized**

---

# **🚀 Success Criteria**

### **Technical**

* Docusaurus builds under 20 seconds
* RAG search < 500 ms
* Zero hallucination rate
* Free-tier deploy stable for 30 days

### **Educational**

* Clear learning flow
* Student can complete capstone without external sources
* ROS 2 code tested in simulation

### **Experience**

* Clean UI
* Fast response
* Smooth navigation
* Attractive for presentations & portfolio

---

# **🔧 Bonus Deliverables**

* GitHub Template Repo
* Auto-deploy scripts
* Logo + Branding
* Urdu translation mode
* Dark mode optimized diagrams
* Flowcharts for each chapter
"""
response_text: "I have updated the project constitution."
