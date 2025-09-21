# MoM Generator

A web application that converts meeting recordings (audio/video) into structured **Minutes of Meeting (MoM)** using OpenAI GPT and Whisper for transcription.

---

## Features

- Upload audio or video recordings of meetings.
- Automatic transcription using OpenAI Whisper.
- Generate structured MoM including:
  - Summary
  - Decisions Made
  - Action Items
  - Open Questions
- Download MoM as TXT or JSON.
- Modern React + Tailwind frontend.
- Backend powered by FastAPI.
- Dockerized for easy deployment.

---

## Tech Stack

- **Backend:** FastAPI, Whisper, OpenAI API
- **Frontend:** React, Vite, Tailwind CSS
- **Deployment:** Docker, Docker Compose

---

## Setup

1. Clone the repository:

```bash
git clone <repo_url>
cd mom-generator
