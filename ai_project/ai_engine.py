"""Lightweight AI helpers to demonstrate api/ui/Test integration."""

from __future__ import annotations

import random
from typing import Iterable

STYLES = {
    "helpful": "sure! here is a thoughtful take:",
    "creative": "let's get imaginative:",
    "concise": "short answer:",
}

RESPONSES = [
    "I recommend tracking key metrics daily.",
    "Try breaking the problem into smaller, testable steps.",
    "Clarify your requirements before scaling the solution.",
    "Document each API contract for easier onboarding.",
]


def generate_response(prompt: str, style: str = "helpful") -> str:
    """Produce a deterministic response given a prompt and preferred style."""
    normalized_prompt = prompt.strip()
    style_header = STYLES.get(style.lower(), STYLES["helpful"])
    if not normalized_prompt:
        normalized_prompt = "I need some direction."

    seed = (normalized_prompt + style_header).encode("utf-8")
    random.seed(seed)
    return f"{style_header} {random.choice(RESPONSES)}"


def summarize_prompts(prompts: Iterable[str]) -> str:
    """Combine prompts into a short summary for reporting."""
    cleaned = [p.strip() for p in prompts if p.strip()]
    if not cleaned:
        return "No prompts were provided."
    sample = " | ".join(cleaned[:3])
    return f"Prompts preview: {sample}"
