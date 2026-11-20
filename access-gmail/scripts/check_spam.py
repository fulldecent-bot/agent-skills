#!/usr/bin/env python3
"""Refresh each GMAIL_TOKEN_* file and print that mailbox's Spam counts."""

from __future__ import annotations

import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from project_env import with_prefix  # noqa: E402


def counts(token_path: Path) -> None:
    tok = json.loads(token_path.read_text())
    body = urllib.parse.urlencode(
        {
            "client_id": tok["client_id"],
            "client_secret": tok["client_secret"],
            "refresh_token": tok["refresh_token"],
            "grant_type": "refresh_token",
        }
    ).encode()
    with urllib.request.urlopen(
        urllib.request.Request("https://oauth2.googleapis.com/token", data=body),
        timeout=30,
    ) as resp:
        access = json.loads(resp.read().decode())["access_token"]

    def get(url: str) -> dict:
        req = urllib.request.Request(url, headers={"Authorization": "Bearer " + access})
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode())

    profile = get("https://gmail.googleapis.com/gmail/v1/users/me/profile")
    label = get("https://gmail.googleapis.com/gmail/v1/users/me/labels/SPAM")
    print(profile.get("emailAddress"))
    print("spam_messages", label.get("messagesTotal"))
    print("spam_threads", label.get("threadsTotal"))
    print("scope", tok.get("scope"))


def main() -> int:
    tokens = with_prefix("GMAIL_TOKEN_")
    if not tokens:
        sys.exit("missing GMAIL_TOKEN_* in the project .env")
    for key, path in tokens:
        print(key)
        counts(Path(path).expanduser())
    return 0


if __name__ == "__main__":
    sys.exit(main())
