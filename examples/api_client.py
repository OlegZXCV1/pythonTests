"""Example client that hits the `/generate` AI endpoint."""

from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import urlopen


def main() -> None:
    params = urlencode({"prompt": "Share an AI tip", "style": "creative"})
    endpoint = f"http://127.0.0.1:8000/generate?{params}"
    print(f"Requesting {endpoint}")
    try:
        with urlopen(endpoint) as response:
            print(response.read().decode("utf-8"))
    except URLError as error:
        print(f"Could not reach API ({error}). Start the server via `python examples/run_api.py` first.")


if __name__ == "__main__":
    main()
