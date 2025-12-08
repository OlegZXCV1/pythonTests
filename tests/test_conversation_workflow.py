"""Tests for the conversation workflow helpers."""

import unittest

from ai_project.workflows.conversation import conversation_summary, run_conversation


class TestConversationWorkflow(unittest.TestCase):
    def test_run_conversation_pairs_prompts_with_responses(self) -> None:
        prompts = ["First step", "Next idea"]
        entries = run_conversation(prompts, style="concise")
        self.assertEqual(len(entries), 2)
        first_prompt, first_response = entries[0]
        self.assertEqual(first_prompt, "First step")
        self.assertIn("short answer:", first_response)

    def test_conversation_summary_handles_empty_prompts(self) -> None:
        summary = conversation_summary(["", "   "])
        self.assertEqual(summary, "No prompts were provided.")


if __name__ == "__main__":
    unittest.main()
