# app/services.py (Versión con JSON local, sin NASA)

import json  # <-- Importamos la librería para manejar JSON
from pathlib import Path

import google.generativeai as genai
import requests
from flask import current_app


def get_nasa_neos():
    """
    Obtiene los datos de los meteoritos desde el archivo local meteorites_data.json.
    """
    try:
        # 'with open(...)' abre, lee y cierra el archivo de forma segura.
        json_path = Path(__file__).resolve().parent / 'meteorites_data.json'
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        print("ERROR: El archivo 'meteorites_data.json' no se encontró en la carpeta principal.")
        return {"error": "El archivo de datos de meteoritos no fue encontrado."}
    except json.JSONDecodeError:
        print("ERROR: El archivo 'meteorites_data.json' tiene un formato JSON inválido.")
        return {"error": "Error al leer el archivo de datos de meteoritos."}

DEFAULT_GEMINI_MODEL = 'gemini-3.5-flash-lite'
FALLBACK_GEMINI_MODELS = ('gemini-3.5-flash-lite', 'gemini-3.5-flash')


def _candidate_models():
    """Return ordered unique Gemini model names starting with configured GEMINI_MODEL."""
    primary = current_app.config.get('GEMINI_MODEL') or DEFAULT_GEMINI_MODEL
    candidates = [primary]
    for fallback in FALLBACK_GEMINI_MODELS:
        if fallback not in candidates:
            candidates.append(fallback)
    return candidates


def _generate_gemini_text(prompt, timeout=30):
    """Call Gemini with model fallback, returning (text, None) or (None, error_message)."""
    api_key = current_app.config.get('GEMINI_API_KEY')
    if not api_key:
        return None, 'Gemini API key not configured. Please set GEMINI_API_KEY in the environment or .env'

    genai.configure(api_key=api_key)
    last_error = 'No se obtuvo respuesta de Gemini.'

    for model_name in _candidate_models():
        try:
            model = genai.GenerativeModel(model_name)
            response = model.generate_content(prompt, request_options={'timeout': timeout})
            text = _extract_gemini_text(response)
            if text and text.strip():
                return text.strip(), None
            last_error = f'No se obtuvo respuesta de Gemini ({model_name}).'
        except Exception as e:  # noqa: BLE001 - Gemini SDK error types vary
            last_error = f'{model_name}: {e}'

    return None, last_error


def _extract_gemini_text(response):
    """Extract plain text from a Gemini generate_content response."""
    try:
        text = response.text
    except (ValueError, AttributeError):
        text = None
    if text:
        return text

    candidates = getattr(response, 'candidates', None)
    if candidates:
        content = getattr(candidates[0], 'content', None)
        parts = getattr(content, 'parts', None)
        if parts:
            return getattr(parts[0], 'text', None)
        if isinstance(content, str):
            return content
    return None


def get_gemini_analysis(meteorite_data, location):
    """
    Genera un análisis del impacto ambiental usando la API de Gemini.
    """
    prompt = f"""
    Eres un experto en astrofísica y comunicación de riesgos. Analiza el impacto de un meteorito de forma CONCISA.

    Datos del Impacto:
    - Diámetro: {meteorite_data['diameter']:.2f} metros
    - Energía: {meteorite_data['energy']:.2f} megatones de TNT
    - Ubicación (Lat/Lng): {location['lat']}, {location['lng']}

    Instrucciones para tu respuesta:
    1.  **Descripción de la Zona:** En UNA SOLA FRASE, describe el tipo de área en la ubicación.
    2.  **Análisis de Daños:** En un PÁRRAFO CORTO (máximo 4 o 5 líneas), resume los efectos inmediatos más devastadores del impacto.
    3.  **No uses listas, asteriscos ni lenguaje demasiado técnico.** Sé directo y claro.
    """

    text, err = _generate_gemini_text(prompt, timeout=30)
    if err:
        return {'error': f'Error generando el análisis de Gemini: {err}'}

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start = text.find('{')
        end = text.rfind('}')
        if start != -1 and end != -1 and end > start:
            try:
                return json.loads(text[start:end + 1])
            except json.JSONDecodeError:
                return {'text': text}

    return {'text': text}


def get_gemini_chat(prompt):
    """Envía un prompt de texto a Gemini y devuelve {'text': ...} o {'error': ...}."""
    text, err = _generate_gemini_text(prompt, timeout=30)
    if err:
        return {'error': f'Error generando respuesta de Gemini: {err}'}
    return {'text': text}


def generate_speech(text):
    """Genera audio con ElevenLabs. Devuelve los bytes del audio o lanza ValueError."""
    api_key = current_app.config.get('ELEVENLABS_API_KEY')
    if not api_key:
        raise ValueError('ElevenLabs API key not configured on the server.')

    voice_id = current_app.config.get('ELEVENLABS_VOICE_ID', 'pqHfZKP75CvOlQylNhV4')
    response = requests.post(
        f'https://api.elevenlabs.io/v1/text-to-speech/{voice_id}',
        headers={
            'Accept': 'audio/mpeg',
            'Content-Type': 'application/json',
            'xi-api-key': api_key,
        },
        json={
            'text': text,
            'model_id': 'eleven_turbo_v2',
            'voice_settings': {
                'stability': 0.75,
                'similarity_boost': 0.85,
                'style': 0.3,
                'use_speaker_boost': True,
            },
        },
        timeout=30,
    )

    if response.status_code != 200:
        raise ValueError(f'ElevenLabs error {response.status_code}: {response.text[:200]}')
    if not response.content:
        raise ValueError('ElevenLabs devolvió audio vacío.')
    return response.content