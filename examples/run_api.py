"""Entry point for running the lightweight AI API during demos."""

from ai_project.api.server import run_server


def main() -> None:
    run_server()


if __name__ == "__main__":
    main()
