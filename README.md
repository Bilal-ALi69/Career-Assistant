# Career Assistant

An AI-powered web app that helps students figure out which careers suit them. You fill in a short survey about your interests, skills, and preferences, and the app suggests careers and roles that match — with reasons, tags, and next steps.

## Why I Built It

Picking a career path as a student is confusing, and generic aptitude quizzes don't say much. I wanted a tool that takes a student's actual traits and gives specific, explainable recommendations they can save and come back to.

## Features

- **Account system** — register/login with bcrypt-hashed passwords and JWT sessions, password-strength meter, account settings and deletion
- **Signup survey** — collects interests, skills, education level, preferred work environment, location, and more
- **AI career recommendations** — semantic matching with local embeddings (Ollama `all-minilm`) plus generated suggestions from Groq (`llama-3.1-8b-instant`)
- **Personalized & regenerate** — refresh recommendations or tailor them to your saved profile
- **Saved jobs & history** — bookmark recommendations and revisit past results
- **Spellcheck** on free-text inputs
- **Rate limiting** on all API endpoints (slowapi)
- Mobile-friendly UI with custom accent colours

## Tech Stack

| Layer | Tech |
|---|---|
| Frontend | React 19, Vite, Tailwind CSS 4, lucide-react |
| Backend | Python, FastAPI, Uvicorn, SQLite, PyJWT, bcrypt, slowapi |
| AI | Ollama (embeddings), Groq API (generation) |
| Deploy | Docker / Railway (backend), Vercel (frontend) |

## Getting Started

### Prerequisites

- Python 3.11+
- Node.js 20+
- [Ollama](https://ollama.com) running locally, with the embedding model pulled: `ollama pull all-minilm`
- A free [Groq API key](https://console.groq.com/keys) for AI generation

### Backend

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env          # then set JWT_SECRET and GROQ_API_KEY
uvicorn api:app --reload      # http://127.0.0.1:8000  (docs at /docs)
```

### Frontend

```bash
cd frontend
npm install
cp .env.example .env          # optional: point VITE_API_BASE at your backend
npm run dev                   # http://localhost:5173
```

### Docker (backend)

```bash
docker build -t career-assistant .
docker run -p 8000:8000 -e JWT_SECRET=... -e GROQ_API_KEY=... career-assistant
```

### Tests

```bash
cd backend
pip install -r requirements-dev.txt
pytest
```

## Environment Variables

| Variable | Where | Required | Purpose |
|---|---|---|---|
| `JWT_SECRET` | backend | yes | Signs login tokens |
| `GROQ_API_KEY` | backend | for AI generation | Groq API access |
| `FRONTEND_ORIGINS` | backend | no | Comma-separated CORS origins |
| `OLLAMA_HOST` | backend | no | Defaults to `http://127.0.0.1:11434` |
| `DATA_DIR` | backend | no | Where SQLite DBs are stored (default `backend/data`) |
| `VITE_API_BASE` | frontend | no | Backend URL (default `http://127.0.0.1:8000`) |

Never commit `.env` files or the `backend/data/` databases — they're git-ignored.

## Screenshots

> _Screenshots coming soon._

| Survey | Recommendations | Account |
|---|---|---|
| ![Survey](docs/screenshots/survey.png) | ![Recommendations](docs/screenshots/recommendations.png) | ![Account](docs/screenshots/account.png) |

## Project Structure

```
backend/     FastAPI app (api.py), recommendation engine (core.py), accounts (accounts.py), tests/
frontend/    React + Vite single-page app
_archive/    Earlier prototypes (Flask app, browser extension) kept for reference
Dockerfile   Backend container (bundles Ollama)
```

## Project Status

**Work in progress** — core flow (accounts, survey, recommendations, saved jobs) works; UI and recommendation quality are still being improved.

## License

[MIT](LICENSE)
