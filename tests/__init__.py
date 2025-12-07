"""Ensure the `ai_project` package can be imported when tests run directly."""

from __future__ import annotations

import sys
import pathlib

root = pathlib.Path(__file__).resolve().parent.parent
src_path = root / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))
