<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/nasa-space-apps-logo.png">
    <source media="(prefers-color-scheme: light)" srcset="docs/nasa-space-apps-logo-light.png">
    <img src="docs/nasa-space-apps-logo-light.png" alt="NASA Space Apps Challenge Logo" width="240">
  </picture>
</p>

<h1 align="center">Impacto Estelar — Impactor Asteroid Simulator</h1>

<p align="center">
  <strong> NASA International Space Apps Challenge 2025 </strong> · <em>Meteor Madness</em><br>
  Interactive 3D Near-Earth Object (NEO) orbital visualization, kinetic impact physics simulator, and AI-assisted risk briefing platform.
</p>

<p align="center">
  <a href="https://nasa-impacto-estelar.onrender.com/"><img src="https://img.shields.io/badge/Live%20Demo-Render-46E3B7?logo=render&logoColor=white" alt="Live Demo"></a>
  <a href="https://github.com/BossBucket/Nasa-Impacto-Estelar"><img src="https://img.shields.io/badge/GitHub-Repository-181717?logo=github&logoColor=white" alt="GitHub Repository"></a>
  <a href="https://github.com/diegoe-villasana/REPOSITORIONUEVO_FINAL_OFICIAL_AHORA_SI_QUE_SI"><img src="https://img.shields.io/badge/Original-Submission-6e40c9?logo=github&logoColor=white" alt="Original Submission Repository"></a>
  <a href=".github/workflows/ci.yml"><img src="https://img.shields.io/badge/CI-GitHub%20Actions-2088FF?logo=githubactions&logoColor=white" alt="CI GitHub Actions"></a>
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" alt="Python 3.12">
  <img src="https://img.shields.io/badge/Flask-3.x-000000?logo=flask&logoColor=white" alt="Flask">
  <img src="https://img.shields.io/badge/Three.js-r158-000000?logo=threedotjs&logoColor=white" alt="Three.js">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License: MIT"></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/NASA%20Space%20Apps%202025-GLOBAL%20NOMINEE-gold?style=for-the-badge" alt="NASA Space Apps 2025 Global Nominee">
</p>

> **🏅 Global Nominee — NASA International Space Apps Challenge 2025**
> Selected at the **UDEM (Universidad de Monterrey, Nuevo León)** local event to advance to the global judging stage.

---

## The Challenge

Built for the **2025 NASA International Space Apps Challenge — ["Meteor Madness"](https://www.spaceappschallenge.org/)** at the **UDEM (Universidad de Monterrey, Nuevo León)** local event, where this project earned a **Global Nominee** distinction by advancing past local judging.

- **Problem:** Data on Near-Earth Objects (NEOs), impact physics, and regional consequences is often fragmented across technical tools, making asteroid risk hard for the general public and decision-makers to explore intuitively.
- **Solution:** **Impacto Estelar** unifies real NASA NEO telemetry, a 3D Earth-Moon orbital explorer (`Three.js`), kinetic impact & crater calculations, an interactive Earth impact map (`Leaflet`), and server-proxied AI/voice risk briefings (`Gemini` + `ElevenLabs`).

> [!NOTE]
> **About this repository:** This is a cleaned-up, portfolio-ready **reconstruction** of the project originally submitted to the 2025 NASA International Space Apps Challenge. The original submission is available in [**the original submission repository**](https://github.com/diegoe-villasana/REPOSITORIONUEVO_FINAL_OFICIAL_AHORA_SI_QUE_SI). This version reorganizes the codebase, adds tests/CI, and documents deployment while preserving the original concept and behavior.

---

## Overview

**Impacto Estelar** helps users explore real Near-Earth Objects (NEOs) sourced from NASA's NeoWs dataset, visualize their 3D trajectories around the Earth-Moon system, and simulate what would happen if an asteroid struck any coordinate on Earth.

| 3D NEO Orbital Explorer (`Three.js`) | Impact Radius & AI Risk Analysis (`Leaflet` + Gemini) |
| :---: | :---: |
| ![3D NEO Orbital Explorer](docs/02-3d-neo-explorer.png) | ![Impact Map Blast Radius](docs/07-impact-map-blast-radius.png) |

### Key Features

- **3D Earth-Moon-NEO Visualization (`Three.js`):** Interactive orbital environment with hazardous vs. safe object filtering, trajectory inspection, and real-time performance telemetry.
- **Impact Physics & Crater Estimation:** Server-side kinetic energy calculation (in megatons of TNT) and transient/final crater diameter modeling from asteroid diameter, velocity, and density.
- **Interactive Impact Map (`Leaflet`):** Pick impact coordinates on Earth to inspect estimated blast effects and compare historical/cataloged NEOs.
- **AI Risk Briefings & Voice Synthesis (Server-Proxied):** Optional Gemini AI environmental/damage analysis and ElevenLabs text-to-speech briefings proxied through Flask (`/api/ai`, `/api/tts`, `/api/config`) so API keys never reach the browser.
- **Graceful Degradation:** Runs fully offline using the bundled NASA NEO catalog (`meteorites_data.json`), even when external AI/TTS keys are not configured.

---

## Screenshots

| # | Screen | Preview |
| :---: | :--- | :---: |
| **01** | **Landing Page** — Entry portal with crater showcase and navigation | ![Landing Page](docs/01-landing-page.png) |
| **02** | **3D NEO Explorer** — Earth-Moon orbital trajectories (`Three.js`) and impact energy telemetry | ![3D NEO Explorer](docs/02-3d-neo-explorer.png) |
| **03** | **AI Asteroid Analysis** — Real-time Gemini breakdown of a selected hazardous NEO (`1566 Icarus`) | ![AI Asteroid Analysis](docs/03-3d-ai-neo-analysis.png) |
| **04** | **Voice-Ready AI Assistant** — Integrated ElevenLabs speech output and voice controls | ![Voice Ready AI Assistant](docs/04-3d-voice-assistant-ready.png) |
| **05** | **Interactive AI Q&A** — Conversational assistant explaining tracked NEOs in real time | ![Interactive AI Chat](docs/05-3d-ai-chat-briefing.png) |
| **06** | **Impact Map (Target Selection)** — Coordinate selection with Gemini regional damage briefing | ![Impact Map Location](docs/06-impact-map-location.png) |
| **07** | **Impact Map (Blast Radius)** — Estimated crater scale, megaton intensity, and affected zone overlay | ![Impact Map Blast Radius](docs/07-impact-map-blast-radius.png) |
| **08** | **Data Sources** — NASA Open APIs (NeoWs), Three.js, and Leaflet attributions | ![Data Sources](docs/08-data-sources.png) |

---

## Project Structure

```text
.
├── .github/workflows/ci.yml   # Automated test workflow (GitHub Actions)
├── docs/                      # Numbered application screenshots (01–08)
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
GEMINI_MODEL=gemini-3.5-flash-lite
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

**Live instance:** https://nasa-impacto-estelar.onrender.com/

This repository includes a Render Blueprint (`render.yaml`) and `Simulacion/Procfile` (`gunicorn`):

1. Connect the repository on [Render](https://render.com/) using **New → Blueprint** (or deploy `Simulacion/` as a Python Web Service).
2. Optionally set `GEMINI_API_KEY` and `ELEVENLABS_API_KEY` in the service environment variables.

---

## License

Licensed under the [MIT License](LICENSE).
