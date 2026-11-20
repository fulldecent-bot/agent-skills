"""Load the working project's .env. Never print values."""

from __future__ import annotations

import os
import sys
from pathlib import Path


def find_env() -> Path | None:
    current = Path.cwd()
    for parent in [current, *current.parents]:
        candidate = parent / ".env"
        if candidate.is_file():
            return candidate
        if (parent / ".git").exists():
            return None
    return None


def load() -> None:
    path = find_env()
    if path is None:
        return
    for raw in path.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        if not key:
            continue
        os.environ.setdefault(key, value.strip().strip('"').strip("'"))


def require(key: str) -> str:
    load()
    value = os.environ.get(key, "").strip()
    if not value:
        sys.exit(f"missing {key} in the project .env")
    return value


def optional(key: str) -> str:
    load()
    return os.environ.get(key, "").strip()


def with_prefix(prefix: str) -> list[tuple[str, str]]:
    load()
    found = []
    for key, value in os.environ.items():
        if key.startswith(prefix) and value.strip():
            found.append((key, value.strip()))
    return sorted(found)
