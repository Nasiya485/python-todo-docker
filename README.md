# ✅ Python To-Do Application with Docker Compose

A containerized task management web application built with **Python (Flask)**, **HTML/CSS**, and **Docker Compose** for creating, tracking, and completing daily tasks.

## Features
- **Task CRUD & Status Tracking:** Add tasks, toggle completed/pending states, and track overall progress (`Total`, `Completed`, `Pending`).
- **Persistent JSON Storage:** Stores tasks in `todos.json` across sessions.
- **Containerized Setup:** Includes `Dockerfile`, `Dockerfile.minimal`, and `docker-compose.yml` for reproducible multi-environment deployment.

## Quick Start
```bash
docker compose up --build
