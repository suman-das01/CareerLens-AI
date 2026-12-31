import json
import unittest
from app import app, sample
from engine import analyze


class Tests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home(self):
        self.assertIn(b"CareerLens-AI", self.client.get("/").data)

    def test_example(self):
        response = self.client.post("/api/analyze", json=sample)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json["rows"])

    def test_missing_fields(self):
        self.assertEqual(self.client.post("/api/analyze", json={}).status_code, 400)

    def test_browser_payload(self):
        response = self.client.post(
            "/api/analyze", data={"payload": json.dumps(sample)}
        )
        self.assertEqual(response.json, analyze(sample))

    def test_alias(self):
        self.assertEqual(
            analyze({"job": "SQL", "resume": "PostgreSQL"})["metrics"]["Gaps"], 0
        )

    def test_negation(self):
        self.assertEqual(
            analyze({"job": "SQL", "resume": "No experience with SQL"})["metrics"][
                "Gaps"
            ],
            1,
        )

    def test_boundaries(self):
        self.assertEqual(
            analyze({"job": "Java", "resume": "JavaScript"})["metrics"]["Gaps"], 1
        )

    def test_bengali(self):
        self.assertEqual(
            analyze({"job": "Python", "resume": "পাইথন"})["metrics"]["Gaps"], 0
        )
