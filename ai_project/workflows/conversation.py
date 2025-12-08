"""Helpers that build conversation data from prompts."""

from __future__ import annotations

from typing import Sequence

from ai_project.ai_engine import generate_response, summarize_prompts


def run_conversation(prompts: Sequence[str], style: str = "helpful") -> list[tuple[str, str]]:
    """Pair each prompt with its generated response."""

    return [(prompt, generate_response(prompt, style)) for prompt in prompts]


def conversation_summary(prompts: Sequence[str]) -> str:
    """Create a short summary of the prompts provided."""

    return summarize_prompts(prompts)
