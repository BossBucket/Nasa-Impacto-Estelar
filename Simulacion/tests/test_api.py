import unittest
from unittest.mock import patch

import app as app_module


class TestFlaskApp(unittest.TestCase):
    def setUp(self):
        app_module.app.config["TESTING"] = True
        self.client = app_module.app.test_client()

    def test_pages_and_static_assets(self):
        for route in (
            "/",
            "/meteoritos",
            "/fuentes",
            "/visualizacion/",
            "/visualizacion/3denv.html",
            "/Static/styles.css",
        ):
            with self.client.get(route) as resp:
                self.assertEqual(resp.status_code, 200, f"Expected 200 for {route}")

        with self.client.get("/simulacion") as redirect_resp:
            self.assertEqual(redirect_resp.status_code, 302)
            self.assertIn("/visualizacion/3denv.html", redirect_resp.location)

    def test_legacy_neo_endpoints(self):
        lista = self.client.get("/lista")
        self.assertEqual(lista.status_code, 200)
        names = lista.get_json()
        self.assertIsInstance(names, list)
        self.assertGreater(len(names), 0)

        first_name = names[0]
        self.assertEqual(self.client.get(f"/infoasteroide?name={first_name}").status_code, 200)
        self.assertEqual(self.client.get(f"/velocidad?name={first_name}").status_code, 200)

        todos = self.client.get(f"/todos?name={first_name}")
        self.assertEqual(todos.status_code, 200)
        self.assertEqual(todos.get_json()["nombreElemento"], first_name)

        self.assertEqual(self.client.get("/todos").status_code, 400)
        self.assertEqual(self.client.get("/infoasteroide?name=NO_SUCH_NEO").status_code, 404)

        top = self.client.get("/lista_mayor_impacto")
        self.assertEqual(top.status_code, 200)
        self.assertEqual(len(top.get_json()), 5)

    def test_api_neos_and_intensity(self):
        neos = self.client.get("/api/neos")
        self.assertEqual(neos.status_code, 200)
        self.assertIn("neos", neos.get_json())

        intensity = self.client.post(
            "/api/intensity",
            json={"diameter": 100, "velocity": 20, "density": 3000},
        )
        self.assertEqual(intensity.status_code, 200)
        body = intensity.get_json()
        self.assertGreater(body["energy_megatons"], 0)
        self.assertGreater(body["crater_diameter_meters"], 0)

    def test_api_config_reflects_server_keys(self):
        with patch.dict(app_module.app.config, {"GEMINI_API_KEY": None, "ELEVENLABS_API_KEY": None}):
            resp = self.client.get("/api/config")
            self.assertEqual(resp.status_code, 200)
            self.assertEqual(resp.get_json(), {"ai": False, "tts": False})

    def test_api_simulate_validation_and_mocked_ai(self):
        bad = self.client.post("/api/simulate", json={})
        self.assertEqual(bad.status_code, 400)

        with patch("routes.services.get_gemini_analysis", return_value={"text": "Impact summary"}):
            resp = self.client.post(
                "/api/simulate",
                json={
                    "meteorite": {"diameter": 500, "velocity": 20, "density": 3000},
                    "location": {"lat": 19.43, "lng": -99.13},
                },
            )
            self.assertEqual(resp.status_code, 200)
            data = resp.get_json()
            self.assertIn("impact_effects", data)
            self.assertEqual(data["gemini_analysis"], {"text": "Impact summary"})

    def test_api_ai_and_tts_validation_and_mocking(self):
        self.assertEqual(self.client.post("/api/ai", json={}).status_code, 400)
        self.assertEqual(self.client.post("/api/tts", json={}).status_code, 400)

        with patch("routes.services.get_gemini_chat", return_value={"text": "Hello from AI"}):
            ai_resp = self.client.post("/api/ai", json={"prompt": "Explain NEOs"})
            self.assertEqual(ai_resp.status_code, 200)
            self.assertEqual(ai_resp.get_json(), {"text": "Hello from AI"})

        with patch("routes.services.generate_speech", return_value=b"fake-mp3-bytes"):
            tts_resp = self.client.post("/api/tts", json={"text": "Warning"})
            self.assertEqual(tts_resp.status_code, 200)
            self.assertEqual(tts_resp.mimetype, "audio/mpeg")
            self.assertEqual(tts_resp.data, b"fake-mp3-bytes")

    def test_gemini_fallback_when_primary_model_fails(self):
        import services

        calls = []

        class FakeResponse:
            text = "Impacto en zona urbana densa. Daños graves en radio inmediato."

        class FakeModel:
            def __init__(self, name):
                self.name = name

            def generate_content(self, prompt, request_options=None):
                calls.append(self.name)
                if self.name == "gemini-3.8-flash":
                    raise RuntimeError("504 Deadline expired")
                return FakeResponse()

        with app_module.app.app_context(), patch.dict(
            app_module.app.config,
            {"GEMINI_API_KEY": "test-key", "GEMINI_MODEL": "gemini-3.8-flash"},
        ), patch("services.genai.configure"), patch(
            "services.genai.GenerativeModel", side_effect=FakeModel
        ):
            result = services.get_gemini_analysis(
                {"diameter": 500, "energy": 9000}, {"lat": 19.43, "lng": -99.13}
            )
            self.assertEqual(calls, ["gemini-3.8-flash", "gemini-3.5-flash-lite"])
            self.assertEqual(result, {"text": FakeResponse.text})


if __name__ == "__main__":
    unittest.main()
