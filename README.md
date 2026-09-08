# 🕷️ Spider-Sense AI

### From Scam Detection to Scam Intelligence

**Spider-Sense AI** is a multimodal scam-detection and threat-intelligence platform designed to go beyond answering **“Is this a scam?”**

The goal is to understand **how scams behave, connect, evolve, and spread**.

> **Detect. Explain. Connect. Understand.**

Built for **HackVerse: Into the Web**, conducted by the **IEEE Robotics and Automation Society VIT Chennai Student Chapter**.

---

## 🕷️ What Makes Spider-Sense Different?

Traditional scam detection often treats every suspicious message as an isolated event:

> **Input → Detection → Risk Score**

Spider-Sense takes a different approach.

> **Input → Detection → Evidence → Incident → Correlation → Campaign → Evolution**

Instead of only determining whether something is malicious, Spider-Sense builds structured intelligence around every analyzed threat.

It can identify relationships between incidents, detect recurring patterns, connect related scam activity into campaigns, and analyze how scam techniques change over time.

This forms the foundation of **Spider-Twin**, our AI-powered scam-intelligence agent designed to reason across incidents rather than treating each threat independently.

The long-term vision is to move from **detecting individual scams to understanding the intelligence behind entire scam campaigns.**

---

# 🚀 Key Features

## 1. Multimodal Scam Detection

Analyze suspicious content through a unified detection pipeline.

* 📝 **Text analysis**
* 🔗 **URL analysis**
* 🖼️ **Image / screenshot analysis**
* 🎙️ **Audio analysis**

Different modalities are processed into structured evidence that can be used by the downstream intelligence pipeline.

---

## 2. 🕷️ Spider-Twin AI Agent

Spider-Twin is the intelligence layer of Spider-Sense.

Rather than simply classifying individual inputs, it is designed to reason about:

* Scam patterns
* Related incidents
* Recurring indicators
* Threat relationships
* Campaign behavior
* Changes in scam techniques

This allows Spider-Sense to treat scam activity as a **connected system rather than a collection of isolated detections.**

---

## 3. Explainable Risk Analysis

Spider-Sense doesn't just return a risk score.

Each analysis can provide the evidence behind the assessment, including:

* Detected indicators
* Suspicious entities
* Scam tactics
* Requested actions
* URL intelligence
* Supporting evidence
* Overall risk assessment

This makes the result easier to understand and investigate.

---

## 4. Incident Intelligence

Every analysis can be transformed into a structured **Incident**.

Instead of storing only:

```text
message → scam
```

Spider-Sense maintains structured threat information such as:

```text
Incident
├── Evidence
├── Indicators
├── Tactics
├── Requested Actions
├── Scam Fingerprint
├── Related Incidents
└── Community Reports
```

This creates a foundation for deeper threat correlation and intelligence.

---

## 5. 🌐 Community Threat Intelligence

Users can optionally share analyzed threats with the community.

Shared incidents contribute to a collective intelligence layer that can help identify:

* Emerging scams
* Frequently reported threats
* Recurring indicators
* Related incidents
* Trending scam activity

Community reports are sanitized before being incorporated into the intelligence layer.

---

## 6. 🔗 Related Incident Detection

New threats can be compared against previously observed incidents.

Spider-Sense can identify similarities between reports and surface related incidents, helping investigators answer:

> **“Have we seen something like this before?”**

This allows individual detections to become part of a larger threat history.

---

## 7. 🕸️ Campaign Intelligence

Related scam incidents can be connected to identify larger campaigns.

Instead of viewing:

```text
Scam A
Scam B
Scam C
Scam D
```

as unrelated events, Spider-Sense can look for common characteristics and relationships:

```text
             Scam Campaign
                  │
        ┌─────────┼─────────┐
        │         │         │
      Scam A    Scam B    Scam C
        │         │         │
     Indicator  Indicator  Indicator
```

This helps provide a broader picture of how a scam campaign operates.

---

## 8. 📈 Scam Evolution Analysis

Scams rarely remain static.

Attackers can modify:

* Messages
* URLs
* Social-engineering techniques
* Requested actions
* Delivery methods
* Other campaign indicators

Spider-Sense analyzes these changes to help understand **how scam patterns evolve over time**.

The goal is to move beyond recognizing known scams and toward understanding how attackers adapt.

---

## 9. Multilayer Threat-Intelligence Architecture

Spider-Sense combines multiple layers into a single pipeline:

```text
┌─────────────────────────────────────┐
│          User Input                  │
│ Text / URL / Image / Audio           │
└──────────────────┬──────────────────┘
                   ↓
┌─────────────────────────────────────┐
│       Multimodal Processing          │
│ OCR / STT / URL Analysis / Parsing   │
└──────────────────┬──────────────────┘
                   ↓
┌─────────────────────────────────────┐
│        Evidence Extraction           │
│ Indicators / Tactics / Actions       │
└──────────────────┬──────────────────┘
                   ↓
┌─────────────────────────────────────┐
│         AI Analysis                  │
│ Reasoning + Threat Classification    │
└──────────────────┬──────────────────┘
                   ↓
┌─────────────────────────────────────┐
│       Deterministic Risk Layer       │
│          Explainable Scoring         │
└──────────────────┬──────────────────┘
                   ↓
┌─────────────────────────────────────┐
│        Incident Intelligence         │
│ Fingerprints / Relationships / Data  │
└──────────────────┬──────────────────┘
                   ↓
┌─────────────────────────────────────┐
│      Spider-Twin Intelligence        │
│ Related Incidents / Campaigns        │
│ Evolution / Threat Correlation       │
└──────────────────┬──────────────────┘
                   ↓
┌─────────────────────────────────────┐
│     Community Threat Intelligence    │
└─────────────────────────────────────┘
```

---

# 🛠️ Tech Stack

### Frontend

* React
* TypeScript
* Vite
* Modern responsive UI

### Backend

* Python
* FastAPI
* SQLAlchemy
* PostgreSQL

### AI & Analysis

* LLM-powered analysis
* Multimodal processing
* OCR
* Speech-to-text
* URL reputation analysis
* Structured threat extraction
* Threat correlation

### Architecture

* REST APIs
* Structured incident model
* Evidence and indicator relationships
* Community threat-intelligence layer
* Deterministic risk assessment

---

# 📁 Project Structure

```text
spider-sense/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   └── services/
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── data/
│   └── synthetic sample data
│
└── docs/
    ├── ARCHITECTURE.md
    └── FUTURE_INTELLIGENCE.md
```

---

# ⚡ Quick Start

## 1. Database

Any PostgreSQL instance can be used locally, through Docker, or through a hosted PostgreSQL provider.

Create a database:

```bash
createdb spidersense
```

Set the database connection in:

```text
backend/.env
```

---

## 2. Backend

```bash
cd backend

python -m venv .venv
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure environment variables:

```bash
cp .env.example .env
```

Then start the server:

```bash
uvicorn app.main:app --reload
```

Backend:

```text
http://localhost:8000
```

API documentation:

```text
http://localhost:8000/docs
```

---

## 3. Frontend

```bash
cd frontend

npm install
cp .env.example .env
npm run dev
```

Frontend:

```text
http://localhost:5173
```

---

# 🔌 API Overview

```text
POST   /api/analyze/text
POST   /api/analyze/url
POST   /api/analyze/image
POST   /api/analyze/audio

GET    /api/incidents/{id}

POST   /api/incidents/{id}/community-report

GET    /api/community/reports
GET    /api/community/stats
GET    /api/community/related/{incident_id}

GET    /api/health
```

Interactive API documentation is available at:

```text
http://localhost:8000/docs
```

---

# 🗄️ Data Model

The threat-intelligence layer is built around structured entities including:

* `User`
* `Incident`
* `Evidence`
* `Indicator`
* `IncidentIndicator`
* `Tactic`
* `IncidentTactic`
* `IncidentRequestedAction`
* `ScamFingerprint`
* `IncidentReport`
* `CommunityReport`

This structure allows Spider-Sense to maintain relationships between individual analyses and larger threat patterns.

---

# 🎯 Current Capabilities

Spider-Sense currently supports:

* ✅ Multimodal scam detection
* ✅ Text analysis
* ✅ URL analysis
* ✅ Image / screenshot analysis
* ✅ Audio analysis
* ✅ Explainable risk scoring
* ✅ Structured incident generation
* ✅ Scam fingerprints
* ✅ Indicator and tactic extraction
* ✅ Related incident detection
* ✅ Community threat intelligence
* ✅ Trending threat intelligence
* ✅ Campaign intelligence
* ✅ Scam evolution analysis
* ✅ Spider-Twin AI intelligence layer

---

# 🔭 What's Next?

Spider-Sense is actively being improved.

Future development is focused on:

* Improving AI reasoning and accuracy
* Strengthening threat correlation
* Improving campaign-level intelligence
* Making Spider-Twin more capable
* Improving scam evolution analysis
* Building stronger predictive capabilities
* Expanding the community intelligence layer
* Improving the overall user experience

The broader goal is to create a system that doesn't just recognize today's scams, but **learns from the relationships and evolution of threats to better understand what comes next.**

---

# 🎥 Working Demo

[Watch the Spider-Sense Demo](https://youtu.be/9SDbwBE58ZQ)

---

# 🕷️ Vision

Scams evolve.

A detection system that only recognizes previously seen patterns will always be playing catch-up.

**Spider-Sense is being built around a different idea:**

> **Don't just ask whether a message is a scam. Understand the threat behind it.**

Connect incidents.
Identify campaigns.
Track evolution.
Build collective intelligence.

**From scam detection to scam intelligence.** 🕷️

---

## 👥 Team

Built by:

* **Madhusudhanan Balaji**
* **Advaith SJ**
* **Kavya S**
* **Linus Rayar Manickam**

Built for **HackVerse: Into the Web** by the **IEEE Robotics and Automation Society VIT Chennai Student Chapter**.
