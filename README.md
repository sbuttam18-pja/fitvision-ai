# FitVision — Smart Gym Trainer

<p align="center">
  <strong>A Streamlit-based workout companion with a computer-vision-ready technology stack.</strong>
  <br />
  Track exercise sessions, explore a focused training dashboard, and build on a stack designed for camera, AI, and voice-enabled experiences.
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" />
  <img alt="Streamlit" src="https://img.shields.io/badge/UI-Streamlit-FF4B4B?logo=streamlit&logoColor=white" />
  <img alt="Database" src="https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white" />
  <img alt="Computer Vision" src="https://img.shields.io/badge/Vision-MediaPipe%20%7C%20OpenCV-5C3EE8" />
</p>

## Overview

**FitVision** is a Python application built with Streamlit. Its main entry point prepares the app session, initializes the SQLite data layer, and displays either the login interface or the workout dashboard depending on the user's session state.

The dependency stack brings together web UI, computer vision, camera streaming, AI API, and text-to-speech packages—providing a foundation for an interactive gym-training experience.

## What’s included

- **Streamlit application flow** — a centered app interface with a gym-themed page identity.
- **Login-gated dashboard** — users are shown the login screen until a session is authenticated; the dashboard includes a sign-out action.
- **SQLite exercise records** — the database schema stores exercise name, reps, sets, elapsed time, and creation timestamp.
- **Computer-vision toolkit** — MediaPipe and OpenCV are declared dependencies for vision-related workflows.
- **Camera-streaming toolkit** — `streamlit-webrtc` is included in the project dependencies.
- **AI and voice packages** — Groq and gTTS are included in the declared dependencies for AI- and speech-related functionality.

> **Implementation note:** The supplied ZIP contains the app entry point and dependency list, but not the imported `screens/` and `services/` source packages. The vision, AI, and voice packages are therefore documented here as part of the declared stack, not as independently verified end-to-end features of this archive.

## Technology stack

| Area | Technology |
|---|---|
| Language | Python |
| User interface | Streamlit |
| Camera streaming | Streamlit WebRTC |
| Computer vision | MediaPipe, OpenCV |
| Data handling | Pandas |
| Local persistence | SQLite |
| AI API | Groq |
| Text to speech | gTTS |
| Environment configuration | python-dotenv |

## Getting started

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd <repository-folder>
```

### 2. Create and activate a virtual environment

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own Groq API key. Keep the key private and do not commit `.env` to Git.

### 5. Run the application

```bash
streamlit run main.py
```

Streamlit will print a local URL in the terminal. Open that URL in your browser.

## Data model

The SQLite schema present in the supplied database defines two main records:

| Table | Purpose | Important fields |
|---|---|---|
| `users` | Stores user records | `id`, `username`, `created_at` |
| `exercises` | Stores exercise-session records | `id`, `user_id`, `exercise_name`, `reps`, `sets`, `time`, `created_at` |

The `exercises.user_id` field links an exercise record to a user. The `time` field stores the recorded session duration.

## Project entry point

`main.py` is the application entry point. At startup, it:

1. Sets the Streamlit page configuration.
2. Initializes default session-state values.
3. Initializes the database.
4. Displays the login interface when the user is not signed in; otherwise, it opens the dashboard and provides a sign-out control.

The entry point imports the following application modules:

```text
screens/
└── dashboard.py

services/
├── auth/
│   └── login_wall.py
├── persistence/
│   └── exercise_repository.py
└── state/
    └── session_defaults.py
```

**Before running:** These imported modules must exist in the full repository. They were not included in the ZIP supplied for this README, so the supplied archive on its own is not a complete runnable copy of the application.

## Configuration and repository hygiene

- Keep API keys in environment variables; never hard-code secrets.
- Keep `.env`, local database files, virtual environments, and generated files out of version control.
- The repository's `.gitignore` already excludes `.env` files and SQLite database files (`*.db`, `*.sqlite`, and `*.sqlite3`).
- Do not publish a database containing real user records. Use a clean development database or anonymized sample data when sharing the project.

## Requirements

Install the packages listed in [`requirements.txt`](requirements.txt). The supplied dependency list includes Streamlit, Streamlit WebRTC, MediaPipe, OpenCV, Pandas, Groq, gTTS, and python-dotenv.

---

<p align="center">
  <strong>FitVision</strong><br />
  <sub>Train with focus. Track your progress. Build consistently.</sub>
</p>
