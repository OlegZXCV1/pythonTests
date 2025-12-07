"""Simple UI demo showing console formatting for AI prompts."""

from ai_project import generate_response
from ai_project.ui.console import display_response, format_prompt_summary


def run_demo() -> None:
    history: list[str] = []
    prompts = ["Launch the project", "Describe the UI flow", "Summarize next steps"]
    for prompt in prompts:
        print(format_prompt_summary(prompt, history))
        response = generate_response(prompt, style="helpful")
        display_response(response)
        history.append(prompt)


if __name__ == "__main__":
    run_demo()
