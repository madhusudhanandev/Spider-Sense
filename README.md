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

## Analysis pipeline

Every input type ends up in `run_pipeline()` (`backend/app/services/pipeline.py`), which runs these steps in order:

1. **Extract URLs, phone numbers and emails with regular expressions**, independently of the model.
2. **Analyse each URL** with heuristic checks on the string only: impersonated brand names, suspicious keywords, URL shorteners and raw IP addresses. The service never fetches the URL.
3. **Call the LLM** with the text and the URL findings. It must return JSON matching a Pydantic schema: whether it is a scam, a category, persuasion tactics with confidence and evidence, requested actions, entities, a summary and recommended actions.
4. **Compute the risk score** (below).
5. **Save** the incident, the original text as evidence, tactics, requested actions, deduplicated indicators, a fingerprint and a structured report, all in one transaction.

If no API key is configured, or the LLM call fails to initialise, a keyword-based mock analyser is used instead, so the pipeline still runs end to end.

## Risk scoring

`backend/app/services/risk_engine/service.py` adds up capped components into a 0–100 score:

| Component | Points | Source |
|---|---|---|
| Social engineering | up to 45 | each detected tactic adds up to 8 points (40 max), plus up to 20 points from the model's confidence if it flagged a scam |
| URL signals | up to 30 | the highest URL heuristic score, scaled down |
| Credential or payment request | 20 | if asked for credentials, an OTP, a money transfer, a QR scan or a link click |
| Community evidence | up to 15 | 2 points per related report; **currently always 0** (see limitations) |

Scores of 80+ are *critical*, 55+ *high* and 30+ *medium*. The response includes the breakdown, so each point can be traced to a signal. The weights were chosen by hand during the hackathon and have not been tested against labelled data.

## Campaign clustering

When a user shares an incident, `campaign_service.py`:

1. builds a short text from the report's structured fields (category, claimed organisation, tactics, requested action) and its summary;
2. embeds it with `gemini-embedding-001` (768 dimensions), or a mock embedding if no key is configured;
3. compares it by cosine similarity with the centroid of every campaign built using the same embedding provider;
4. joins the closest campaign if similarity is at least 0.82, updating that campaign's centroid as a running mean; otherwise it starts a new campaign;
5. records a campaign event whenever a new platform or language appears in the campaign.

This is single-pass nearest-centroid assignment, not a full clustering algorithm: results depend on the order reports arrive, and the 0.82 threshold was not tuned on data.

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

To use Gemini for analysis, set `AI_PROVIDER=gemini` and `GEMINI_API_KEY`; embeddings use Gemini whenever that key is set. Set `OCR_PROVIDER=mock` if Tesseract is not installed.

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

- `backend/tests/` has 4 tests: a health check, summary redaction and upload limits (`pytest` from `backend/`).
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
- **Redaction is regex-based.** Shared summaries have emails and phone-number-like digit runs masked, but names and other personal details the model writes are not detected.
- **Speech-to-text uses the mock by default.** Set `SPEECH_PROVIDER=openai_whisper` with an OpenAI key to enable real transcription.
- **URL analysis is heuristic only.** No reputation or domain-age lookup is wired in.
- **The Spider-Twin agent is not integrated** with the main backend or frontend.
- **Migrations:** the schema is created with `create_all`; there are no Alembic migrations.
- **Testing is minimal**, and there is no evaluation of detection accuracy.

## Security notes

A security review in December 2026 (a pattern-based scan of all branches and their full history, plus manual review of configuration files) found no committed secrets. This lowers the risk but does not prove there are none. API keys are read only from environment variables, and `.env` files are ignored. Fixes made in that review:

- shared summaries are now redacted;
- uploads are read in chunks and rejected once they exceed the size limit;
- the backend container runs as a non-root user, and `.env` files are kept out of the Docker image;
- dependencies with published vulnerabilities were upgraded, including a broken `uvicorn` pin.

Before deploying this anywhere public, be aware:

- **There is no authentication or rate limiting.** Anyone who can reach the API can submit analyses, and each one may make paid LLM and Whisper calls. Anyone with an incident's ID can read its original text.
- **Prompt injection:** submitted text goes to the LLM. Its output is schema-checked and the score is calculated separately, but the summary and explanation are model-written text.
- **Development tooling:** Vite 5 has advisories affecting its local development server; upgrading needs a major-version change. The committed `frontend/dist` build is older than the source.

## Team and contributions

| Member | Main contributions (from commit history and the team's own account) |
|---|---|
| Kavya S | Most of the backend services and frontend, Gemini support, embeddings and campaign clustering |
| Linus Rayar Manickam | Spider-Twin agent prototype |
| Madhusudhanan Balaji | Repository setup and documentation; backend contributor <!-- TODO(Madhusudhanan): name the specific modules you worked on --> |
| Advaith SJ | <!-- TODO: confirm contribution --> |

Some of the code was written with AI coding assistants.
