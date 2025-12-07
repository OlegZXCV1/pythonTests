"""Console UI helpers for guiding AI prompt creation."""

from __future__ import annotations

from typing import Sequence


def format_prompt_summary(prompt: str, context: Sequence[str]) -> str:
    """Combine prompt and context to send to the AI engine."""

    contextual = " ".join(context[-2:]) if context else "no context yet"
    return f"Prompt: {prompt}\nContext: {contextual}"


def display_response(response: str) -> None:
    """Show the AI response with a divider for readability."""

    separator = "-" * 40
    print(f"\n{separator}\nAI Response:\n{response}\n{separator}")
