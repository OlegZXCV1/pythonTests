"""Tests for the console formatting helpers."""

import contextlib
import io
import unittest

from ai_project.ui.console import display_response, format_prompt_summary


class TestUIConsole(unittest.TestCase):
    def test_format_prompt_summary_includes_context(self) -> None:
        output = format_prompt_summary("Start", ["Idea one", "Idea two"])
        self.assertIn("Prompt: Start", output)
        self.assertIn("Idea one", output)
        self.assertIn("Idea two", output)

    def test_display_response_prints_separator(self) -> None:
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            display_response("Here is the answer.")
        content = buffer.getvalue()
        self.assertIn("AI Response:", content)
        self.assertIn("-" * 40, content)


if __name__ == "__main__":
    unittest.main()
