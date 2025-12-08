"""Demonstrates how the conversation workflow combines prompts and responses."""

from ai_project.workflows.conversation import conversation_summary, run_conversation
from ai_project.ui.console import display_response, format_prompt_summary


def run_demo() -> None:
    prompts = ["Outline the landing page", "List the API endpoints", "Suggest validation steps"]
    history: list[str] = []
    for prompt, response in run_conversation(prompts, style="helpful"):
        print(format_prompt_summary(prompt, history))
        display_response(response)
        history.append(prompt)

    print("\nConversation summary:")
    print(conversation_summary(prompts))


if __name__ == "__main__":
    run_demo()
