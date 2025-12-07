"""Minimal HTTP API that wraps the AI helper to demonstrate integration."""

from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from typing import Tuple
from urllib.parse import parse_qs, urlparse

from ..ai_engine import generate_response


def compose_payload(prompt: str, style: str) -> dict[str, str]:
    """Create the JSON payload that the API will return."""

    return {
        "prompt": prompt,
        "style": style,
        "response": generate_response(prompt, style),
    }


class AIAssistantHandler(BaseHTTPRequestHandler):
    """Simple GET handler that proxies prompts to the AI helper."""

    def do_GET(self) -> None:
        path, params = self._parse_request(self.path)
        if path != "/generate":
            self.send_error(404, "Use /generate?prompt=...")
            return

        prompt = params.get("prompt", [""])[0]
        style = params.get("style", ["helpful"])[0]
        payload = compose_payload(prompt, style)
        self._write_json(payload)

    def log_message(self, format_: str, *args: object) -> None:  # pragma: no cover
        # Silence BaseHTTPRequestHandler logging during tests and demos.
        return

    def _parse_request(self, request_path: str) -> Tuple[str, dict[str, list[str]]]:
        parsed = urlparse(request_path)
        return parsed.path, parse_qs(parsed.query)

    def _write_json(self, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def run_server(host: str = "127.0.0.1", port: int = 8000) -> None:
    """Start a blocking server for manual API experimentation."""

    with HTTPServer((host, port), AIAssistantHandler) as httpd:
        print(f"Listening on http://{host}:{port}/generate")
        httpd.serve_forever()
