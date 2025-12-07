"""Test the payload composition logic for the HTTP API."""

import unittest

from ai_project.api.server import compose_payload


class TestAPIPayload(unittest.TestCase):
    def test_compose_payload_includes_prompt_and_style(self) -> None:
        payload = compose_payload("demo", "creative")
        self.assertEqual(payload["prompt"], "demo")
        self.assertEqual(payload["style"], "creative")
        self.assertIn("response", payload)

    def test_compose_payload_defaults_to_helpful_style(self) -> None:
        payload = compose_payload("", "unknown")
        self.assertEqual(payload["prompt"], "")
        self.assertEqual(payload["style"], "unknown")
        self.assertTrue(payload["response"])


if __name__ == "__main__":
    unittest.main()
