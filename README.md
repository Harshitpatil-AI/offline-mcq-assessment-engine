# 🧠 Offline-First Adaptive MCQ Assessment Engine

A standalone, production-oriented **FastAPI microservice** for adaptive multiple-choice question (MCQ) delivery, automated grading, spaced-repetition mastery tracking, and domain-level learner analytics.

Designed with an **offline-first architecture**, the service ships with a pre-seeded **393-question curated bank** across five technical and aptitude domains—requiring zero external API keys to run locally or in Docker, while providing a modular hook to plug in any external LLM provider (such as OpenAI, Claude, or local models) for on-demand question generation.

---

## ✨ Key Architectural Features

* **Offline-First Curated Question Bank:** Ships with an idempotent seeding pipeline (`app/seed_data.py`) backed by **393 curated MCQs** (79 inline domain questions + 250 questions ingested from Hugging Face `cais/mmlu` & `mbpp` + 64 practical code-snippet MCQs). Works out-of-the-box without external network dependencies.
* **Spaced-Repetition Quiz Engine:**
  * Dynamically reserves **35%** (`REVIEW_SLOT_RATIO=0.35`) of every quiz session for questions in the learner's active `learning` queue, ordered stalest-first (`last_reviewed_at ASC`).
  * Balances remaining slots evenly across requested domains using unseen questions.
  * Promotes questions to `mastered` after **2 consecutive correct answers** (`MASTERY_THRESHOLD=2`); any incorrect answer resets the streak and returns the item to the active learning queue.
* **Multi-Domain & Question-Type Filtering:** Supports five domains (`Aptitude`, `SoftwareEngineering`, `AIML`, `DataScience`, `CyberSecurity`) and granular filtering by `theory`, `code_snippet`, `scenario`, or `all`/`mixed`—with Markdown fenced code block support in question prompts.
* **Pluggable LLM Fallback Architecture (Optional):** Designed with a decoupled service layer (`quiz_service.py`) where any structured-JSON LLM provider (OpenAI, Anthropic Claude, Gemini, or local Ollama models) can be plugged in to dynamically generate and validate fresh MCQs whenever a domain's unseen pool is exhausted.
* **Async Database Layer:** Powered by **SQLAlchemy 2.0 Async** (`aiosqlite` for zero-config SQLite persistence and `asyncpg` support for PostgreSQL) with indexed foreign keys and lookup columns.
* **Production Docker Support:** Multi-stage `python:3.11-slim` container running as a non-root user (`appuser`), built-in `/health` check, and persistent volume mapping via Docker Compose.

---

## 📂 Project Structure

```text
offline_mcq_assessment_engine/
├── app/
│   ├── main.py                         # FastAPI app factory, lifespan DB initialization, CORS & routers
│   ├── seed_data.py                    # Idempotent async DB seeder (inline + JSON dataset caches)
│   ├── core/
│   │   ├── config.py                   # Pydantic BaseSettings environment configuration
│   │   └── database.py                 # Async SQLAlchemy engine, session factory & DB dependency
│   ├── models/
│   │   ├── question.py                 # Question ORM model & Domain/Difficulty/Type/Source enums
│   │   ├── quiz_attempt.py             # QuizAttempt & QuizAttemptDetail session history models
│   │   └── user_progress.py            # Per-user spaced-repetition mastery tracking model
│   ├── routers/
│   │   ├── health.py                   # GET /health connectivity & status probe
│   │   └── quiz.py                     # Quiz lifecycle & analytics endpoints (/domains, /start, /submit, /dashboard)
│   ├── schemas/
│   │   ├── dashboard.py                # Per-domain & overall learner analytics schemas
│   │   ├── question.py                 # Safe client-facing QuestionOut (answer key stripped)
│   │   └── quiz.py                     # Request/response payloads for quiz sessions & grading
│   └── services/
│       ├── dashboard_service.py        # Domain accuracy & mastery aggregation engine
│       ├── quiz_service.py             # Spaced-repetition selector & extensible question orchestrator
│       └── submission_service.py       # Answer grading, streak updates & explanation builder
├── scripts/
│   ├── build_hf_dataset.py             # Ingests 50 MCQs/domain from Hugging Face (MMLU & MBPP)
│   ├── add_code_snippet_mcqs.py        # Appends 64 practical code-snippet MCQs (16 per tech domain)
│   └── standardize_question_types.py   # Normalizes question type tags across SQLite & JSON caches
├── Dockerfile                          # Multi-stage non-root Python 3.11 container build
├── docker-compose.yml                  # Persistent volume deployment on port 8000
├── requirements.txt                    # Core Python runtime dependencies
├── code_snippet_questions.json         # Cached dataset of 64 practical code-snippet MCQs
├── hf_ingested_questions.json          # Cached dataset of 250 Hugging Face MMLU/MBPP MCQs
├── mcq_service.db                      # Pre-populated SQLite database (393 questions)
└── test_api.py                         # End-to-end httpx API integration test suite
```
## 🔌 API Endpoints

Interactive API documentation is automatically available at **`/docs`** (Swagger UI) and **`/redoc`** once the server is running.

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | Verifies service status and executes a live database connectivity probe (`SELECT 1`). |
| `GET` | `/api/quiz/domains` | Lists all supported assessment domains and question types (`theory`, `code_snippet`, `scenario`, `all`). |
| `POST` | `/api/quiz/start` | Starts a quiz session (`1–50` questions), mixing up to 35% spaced-repetition review items with unseen questions (correct answers omitted). |
| `POST` | `/api/quiz/submit` | Grades user answers, updates mastery streaks in `UserProgress`, logs attempt history, and returns a full answer key with explanations. |
| `GET` | `/api/quiz/dashboard/{user_id}` | Returns overall accuracy, total quizzes attempted, mastered vs. learning counts, and per-domain performance metrics. |

---

## ⚙️ Configuration

The application is configured via environment variables (or a `.env` file in the root directory):

| Variable | Default | Description |
| :--- | :--- | :--- |
| `APP_ENV` | `development` | Runtime environment (`development` or `production`). |
| `LOG_LEVEL` | `INFO` | Application logging level (`DEBUG`, `INFO`, `WARNING`, `ERROR`). |
| `DATABASE_URL` | `sqlite+aiosqlite:///./mcq_service.db` | Async SQLAlchemy database URL (supports SQLite or `postgresql+asyncpg://...`). |
| `LLM_API_KEY` | *(Optional)* | API key for an optional external LLM provider when plugging in dynamic question generation. |
| `MASTERY_THRESHOLD` | `2` | Consecutive correct answers required to promote a question to `mastered`. |
| `REVIEW_SLOT_RATIO` | `0.35` | Proportion (`0.35` = 35%) of quiz questions allocated to active `learning` items. |

---

## 🚀 Getting Started

### Option 1: Local Setup (Python 3.11+)

1. **Clone the repository and create a virtual environment:**

```bash
git clone [https://github.com/](https://github.com/)Harshitpatil-AI/offline_mcq_assessment_engine.git
cd offline_mcq_assessment_engine

# Windows (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Linux / macOS
python3 -m venv .venv
source .venv/bin/activate

 * Install dependencies:
pip install -r requirements.txt

 * Seed the database (optional—mcq_service.db is already pre-populated with 393 questions):
python -m app.seed_data

 * Run the FastAPI server:
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

Open http://localhost:8000/docs in your browser to test the endpoints via Swagger UI, or run the integration test script:
python test_api.py

Option 2: Run with Docker Compose
 * Ensure a .env file exists in the project root:
echo "APP_ENV=production" > .env

 * Build and start the container:
docker compose up --build -d

 * Check service health:
curl http://localhost:8000/health
