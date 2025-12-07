"""Unit tests for the AI helper logic using the standard library."""

import unittest

from ai_project import generate_response, summarize_prompts


class TestAIEngine(unittest.TestCase):
    def test_generate_response_includes_style(self) -> None:
        result = generate_response("build more tests", style="concise")
        self.assertIn("short answer:", result)
        self.assertNotIn("build more tests", result)

    def test_generate_response_defaults_to_helpful(self) -> None:
        result = generate_response("", style="unknown")
        self.assertTrue(result.startswith("sure! here is a thoughtful take:"))

    def test_summarize_prompts_filters_empty_values(self) -> None:
        prompts = ["first idea", "", "second idea", "   "]
        summary = summarize_prompts(prompts)
        self.assertIn("first idea", summary)
        self.assertIn("|", summary)


if __name__ == "__main__":
    unittest.main()
