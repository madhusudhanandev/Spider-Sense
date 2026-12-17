# Spider-Sense AI

Spider-Sense is a prototype for detecting scams and tracking them over time. You submit a suspicious message, link, screenshot or voice note. It returns a risk score with the evidence behind it and stores the result as a structured incident, so related reports can be linked.

Four students built it in about a week (late August to early September 2026) for **HackVerse: Into the Web**, a hackathon run by the IEEE Robotics and Automation Society student chapter at VIT Chennai. It is a hackathon prototype, not a production system. The [Known limitations](#known-limitations) section lists what is incomplete.

[Demo video](https://youtu.be/9SDbwBE58ZQ)

## The problem

Scam messages are usually judged one at a time: is this message a scam, yes or no? That answer gives the user no reasons, and it ignores the fact that the same scam often reappears with a new link, on a new platform or in another language. Spider-Sense tries to:

1. explain *why* something looks like a scam, using signals a person can check, and
2. keep a structured record of each case, so later reports can be matched to earlier ones and grouped into campaigns.

## How it works

```text
text / URL / screenshot / audio
        │
        ▼
pre-processing        OCR (Tesseract) for images, speech-to-text (Whisper) for audio
        │
        ▼
analysis pipeline     backend/app/services/pipeline.py
  ├─ URL analysis     heuristic checks on the URL string; no outbound requests
  ├─ LLM analysis     structured JSON: category, tactics, requested actions, entities
  └─ risk engine      rule-based 0–100 score with a per-signal breakdown
        │
        ▼
PostgreSQL            incident, evidence, indicators, tactics, fingerprint, report
        │
        ▼  (only if the user chooses to share)
community report  →  related-incident matching  →  campaign grouping
```

The language model is one input to the pipeline, not the final judge. The URL facts are worked out first, without the model, and passed to it as context. Its JSON reply is checked against a Pydantic schema. The final score is calculated by the risk engine, where the model's confidence is just one capped term.

## Components

| Component | Location | Responsibility |
|---|---|---|
| API | `backend/app/api/routes/` | FastAPI routers for analysis, incidents, community reports, campaigns and health |
| Analysis pipeline | `backend/app/services/pipeline.py` | Runs URL analysis, the LLM call and risk scoring, then saves the incident and its related records |
| LLM providers | `backend/app/services/ai/` | OpenAI and Gemini implementations behind one interface, with a keyword-based mock fallback |
| OCR / speech | `backend/app/services/ocr/`, `speech/` | Tesseract OCR and OpenAI Whisper, each with a mock fallback |
| URL analysis | `backend/app/services/url_analysis/` | Checks for brand impersonation, suspicious keywords, URL shorteners and raw IP addresses |
| Risk engine | `backend/app/services/risk_engine/` | Combines tactic, URL and credential/payment-request signals into a 0–100 score |
| Related incidents | `backend/app/services/intelligence/similarity.py` | Matches on shared domains or phone numbers, then falls back to fuzzy text similarity (`difflib`) |
| Campaigns | `backend/app/services/intelligence/campaign_service.py` | Embeds each shared report (Gemini embeddings), assigns it to the campaign with the nearest centroid by cosine similarity, or starts a new one; records new platforms and languages as campaign events |
| Evolution patterns | `backend/app/services/intelligence/` | Counts how campaign events usually follow one another. The "suggested next mutation" endpoint reports the most common next event type; it is a frequency count, not a trained model |
| Data model | `backend/app/models/` | SQLAlchemy models: `Incident`, `Evidence`, `Indicator`, `Tactic`, `ScamFingerprint`, `CommunityReport`, `Campaign`, `CampaignEvent` and others |
| Frontend | `frontend/` | React and TypeScript (Vite, Tailwind) pages for analysis, incident detail, community feed and campaigns |
| Spider-Twin agent | `spider-twin-agent/` | **Separate prototype, not connected to the main app.** Tracks follow-up messages and a victim's exposure for one case, and suggests investigation questions and recovery steps. Its stage detection and "next tactic" forecast are keyword rules and fixed thresholds, and cases are kept in memory |

More detail: [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

## Tech stack

- **Backend:** Python, FastAPI, SQLAlchemy, Pydantic, PostgreSQL
- **AI services:** OpenAI or Gemini APIs for analysis, Gemini embeddings, Tesseract OCR, OpenAI Whisper
- **Frontend:** React, TypeScript, Vite, Tailwind CSS
- **Agent prototype:** Python, FastAPI

## Running it locally

You need Python 3.10+, Node.js and a PostgreSQL database. API keys are optional: without them, each AI service falls back to its mock version, so the app still runs end to end with simplified output.

**Backend**

```bash
createdb spidersense
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # set DATABASE_URL; optionally OPENAI_API_KEY or GEMINI_API_KEY
uvicorn app.main:app --reload
```

The API runs at `http://localhost:8000`, with interactive docs at `/docs`. Tables are created on startup.

To use Gemini for analysis or embeddings, also run `pip install google-genai` (it is not in `requirements.txt`) and set `AI_PROVIDER=gemini`. Set `OCR_PROVIDER=mock` if Tesseract is not installed.

**Frontend**

```bash
cd frontend
npm install
cp .env.example .env
npm run dev                 # http://localhost:5173, proxies /api to the backend
```

**Spider-Twin agent (optional, standalone)**

```bash
cd spider-twin-agent
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8001
```

**Tests**

- `backend/tests/` has a single health-check smoke test (`pytest` from `backend/`).
- `spider-twin-agent/tests/` has 14 tests for the agent prototype.

## API

All routes are under `/api`.

| Method | Path | Purpose |
|---|---|---|
| POST | `/analyze/text`, `/analyze/url`, `/analyze/image`, `/analyze/audio` | Analyse an input and store an incident |
| GET | `/incidents/{id}` | Incident with indicators, tactics and report |
| POST | `/incidents/{id}/community-report` | Share an incident and assign it to a campaign |
| GET | `/community/reports`, `/community/stats`, `/community/related/{incident_id}` | Community feed, statistics, related reports |
| GET | `/campaigns`, `/campaigns/{id}`, `/campaigns/{id}/suggested-next-mutation` | Campaigns and their events |
| GET | `/intelligence/evolution-patterns` | Event-type patterns across campaigns |
| GET | `/health` | Health check |

## Known limitations

- **Community evidence does not affect the score yet.** The risk engine has a community-evidence term, but the pipeline always passes zero related incidents.
- **Redaction is not applied.** `backend/app/utils/sanitize.py` has a redaction helper for emails and phone numbers, but the community-sharing path does not call it.
- **Speech-to-text uses the mock by default.** Set `SPEECH_PROVIDER=openai_whisper` with an OpenAI key to enable real transcription.
- **URL analysis is heuristic only.** No reputation or domain-age lookup is wired in.
- **The Spider-Twin agent is not integrated** with the main backend or frontend.
- **Migrations:** the schema is created with `create_all`; there are no Alembic migrations.
- **Testing is minimal**, and there is no evaluation of detection accuracy.

## Team and contributions

| Member | Main contributions (from commit history and the team's own account) |
|---|---|
| Kavya S | Most of the backend services and frontend, Gemini support, embeddings and campaign clustering |
| Linus Rayar Manickam | Spider-Twin agent prototype |
| Madhusudhanan Balaji | Repository setup and documentation; backend contributor <!-- TODO(Madhusudhanan): name the specific modules you worked on --> |
| Advaith SJ | <!-- TODO: confirm contribution --> |

Some of the code was written with AI coding assistants.
