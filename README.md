# Impacto Estelar — Impactor Asteroid Simulator

> **NASA Space Apps Challenge Nominee** — Interactive 3D Near-Earth Object (NEO) orbital visualization, kinetic impact physics simulator, and AI-assisted risk briefing platform.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.x-000000?logo=flask&logoColor=white)
![Three.js](https://img.shields.io/badge/Three.js-r158-000000?logo=threedotjs&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)

---

## Overview

**Impacto Estelar** helps users explore real Near-Earth Objects (NEOs) sourced from NASA's NeoWs dataset, visualize their 3D trajectories around the Earth-Moon system, and simulate what would happen if an asteroid struck any coordinate on Earth.

### Key Features

- **3D Earth-Moon-NEO Visualization (`Three.js`):** Interactive orbital environment with hazardous vs. safe object filtering, trajectory inspection, and real-time performance telemetry.
- **Impact Physics & Crater Estimation:** Server-side kinetic energy calculation (in megatons of TNT) and transient/final crater diameter modeling from asteroid diameter, velocity, and density.
- **Interactive Impact Map (`Leaflet`):** Pick impact coordinates on Earth to inspect estimated blast effects and compare historical/cataloged NEOs.
- **AI Risk Briefings & Voice Synthesis (Server-Proxied):** Optional Gemini AI environmental/damage analysis and ElevenLabs text-to-speech briefings proxied through Flask (`/api/ai`, `/api/tts`, `/api/config`) so API keys never reach the browser.
- **Graceful Degradation:** Runs fully offline using the bundled NASA NEO catalog (`meteorites_data.json`), even when external AI/TTS keys are not configured.

---

## Architecture

```text
Browser (Three.js 3D Viewer + Leaflet Map)
   │
   ├── GET  /simulacion, /meteoritos, /visualizacion/*
   ├── GET  /api/neos, /api/config
   ├── POST /api/simulate, /api/intensity
   └── POST /api/ai, /api/tts
           │
           ▼
    Flask Backend (Simulacion/)
     ├── Physics Engine (utils.py)
     ├── NEO Catalog (Controllers/calculos.py + meteorites_data.json)
     └── External Services (services.py)
           ├── Google Gemini API (Risk Analysis & Chat)
           └── ElevenLabs API (Voice Briefings)
```

---

## Project Structure

```text
.
├── .github/workflows/ci.yml   # Automated test workflow (GitHub Actions)
├── Simulacion/                # Flask backend, templates, static assets, and tests
│   ├── app.py                 # Main Flask application entrypoint
│   ├── routes.py              # REST API blueprint (/api/*)
│   ├── services.py            # NEO loader + Gemini & ElevenLabs integrations
│   ├── utils.py               # Kinetic energy and crater diameter formulas
│   ├── Controllers/           # Catalog lookup and impact ranking helpers
│   ├── Static/                # Frontend CSS/JS/images for map & landing pages
│   ├── templates/HTML/        # Server-rendered pages
│   ├── tests/                 # Unit and API test suite
│   ├── requirements.txt       # Production dependencies
│   ├── requirements-dev.txt   # Development & testing dependencies
│   └── Procfile               # Gunicorn entrypoint for cloud deployment
└── Visualizacion/             # Three.js 3D Earth-Moon-NEO visualization
    ├── index.html             # 3D intro experience
    ├── 3denv.html             # Interactive orbital & NEO explorer
    ├── app.js                 # Three.js scene, orbits, and AI assistant UI
    └── fetch_meteorites.py    # NASA NeoWs data fetcher script
```

---

## Getting Started

### Prerequisites

- Python 3.10+ (tested on Python 3.12)
- `pip`

### Installation & Local Run

**Windows (PowerShell):**

```powershell
cd Simulacion
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

**macOS / Linux:**

```bash
cd Simulacion
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open **http://127.0.0.1:5000** in your browser (or **http://127.0.0.1:5000/simulacion** to jump straight to the 3D NEO environment).

### Environment Variables (Optional)

Create `Simulacion/.env` based on `Simulacion/.env.example`:

```dotenv
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.8-flash
ELEVENLABS_API_KEY=your_elevenlabs_api_key
ELEVENLABS_VOICE_ID=pqHfZKP75CvOlQylNhV4
```

Without `GEMINI_API_KEY` or `ELEVENLABS_API_KEY`, the 3D visualizer, map, and physics endpoints continue working normally.

---

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/neos` | Returns the catalog of Near-Earth Objects |
| `POST` | `/api/simulate` | Computes impact energy, crater diameter, and AI risk analysis |
| `POST` | `/api/intensity` | Computes impact energy and crater diameter for custom parameters |
| `GET` | `/api/config` | Reports whether server-side AI (`ai`) and voice (`tts`) are enabled |
| `POST` | `/api/ai` | Server-side proxy for Gemini prompts |
| `POST` | `/api/tts` | Server-side proxy for ElevenLabs audio (`audio/mpeg`) |
| `GET` | `/lista`, `/todos`, `/lista_mayor_impacto` | Catalog listing, NEO summary, and top-5 highest-energy impacts |

---

## Running Tests

```powershell
cd Simulacion
python -m unittest discover -s tests -v
```

Or with `pytest` (after `pip install -r requirements-dev.txt`):

```powershell
cd Simulacion
pytest -v
```

---

## Deployment

This repository includes a Render Blueprint (`render.yaml`) and `Simulacion/Procfile` (`gunicorn`):

1. Connect the repository on [Render](https://render.com/) using **New → Blueprint** (or deploy `Simulacion/` as a Python Web Service).
2. Optionally set `GEMINI_API_KEY` and `ELEVENLABS_API_KEY` in the service environment variables.

---

## Screenshots / Demo

> *Tip: Add a short screen recording GIF (`docs/demo.gif`) and screenshots of the 3D NEO explorer and impact map here before sharing on LinkedIn and your CV.*

---

## License

Licensed under the [MIT License](LICENSE).
