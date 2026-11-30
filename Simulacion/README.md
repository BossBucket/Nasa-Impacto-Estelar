# Nasa-Back

Simulador de impacto de asteroides (NEOs) con backend en Flask y visualización web.

## Requisitos

- Python 3.10+ (probado con 3.12)
- pip

## Instalación

```powershell
cd Simulacion
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

En macOS/Linux:

```bash
cd Simulacion
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Variables de entorno

Crea un archivo `Simulacion/.env`:

```dotenv
GEMINI_API_KEY=tu_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
ELEVENLABS_API_KEY=tu_elevenlabs_api_key
ELEVENLABS_VOICE_ID=pqHfZKP75CvOlQylNhV4
```

`GEMINI_MODEL` es opcional (por defecto `gemini-3.5-flash-lite`). `ELEVENLABS_VOICE_ID` es
opcional (por defecto `pqHfZKP75CvOlQylNhV4`). Sin `GEMINI_API_KEY` la app funciona, pero
el análisis de Gemini y el chat devolverán un error. Sin `ELEVENLABS_API_KEY` el asistente
funciona sin voz.

Las API keys viven solo en el servidor. El frontend consulta `GET /api/config` y llama a
`/api/ai` y `/api/tts`; nunca recibe las claves.

## Arranque

Desde la carpeta `Simulacion`:

```powershell
python app.py
```

o, equivalentemente:

```powershell
python run.py
```

El servidor queda disponible en <http://127.0.0.1:5000>.

## Rutas principales

Páginas:

- `/` — Inicio
- `/simulacion` — Redirige al visor 3D (`/visualizacion/3denv.html`)
- `/meteoritos` — Análisis de impacto (mapa)
- `/fuentes` — Fuentes

API:

- `GET /api/neos` — Lista de NEOs (desde `meteorites_data.json`)
- `POST /api/simulate` — Simula un impacto: `{ "meteorite": { "diameter", "velocity", "density" }, "location": { "lat", "lng" } }`
- `POST /api/intensity` — Energía y cráter: `{ "diameter", "velocity", "density" }`
- `GET /api/config` — Indica qué servicios están configurados: `{ "ai": bool, "tts": bool }`
- `POST /api/ai` — Proxy de Gemini: `{ "prompt": "..." }` → `{ "text": "..." }`
- `POST /api/tts` — Proxy de ElevenLabs: `{ "text": "..." }` → audio `audio/mpeg`
- `GET /lista` — Nombres de meteoritos
- `GET /infoasteroide?name=...` — Datos de un meteorito
- `GET /velocidad?name=...` — Datos (incluye `velocity`)
- `GET /todos?name=...` — Resumen de impacto
- `GET /lista_mayor_impacto` — Top 5 por energía de impacto

## Visualización 3D

El backend sirve la carpeta `Visualizacion/` en `/visualizacion/...`:

- <http://127.0.0.1:5000/simulacion> → redirige a `3denv.html`
- <http://127.0.0.1:5000/visualizacion/> → intro de la Tierra

También puedes servirla aparte:

```powershell
cd Visualizacion
python -m http.server 8000
```

Si la sirves en otro puerto, el frontend enviará las llamadas de IA/TTS a
`http://127.0.0.1:5000`, así que el backend debe estar corriendo.
