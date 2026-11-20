#!/usr/bin/env python3
"""Run one gviz query. Requires drive.readonly, not spreadsheets.readonly.

SPREADSHEET_ID and GVIZ_QUERY come from the project .env. SHEET_GID defaults to 0.
"""

from __future__ import annotations

import csv
import io
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from project_env import optional, require  # noqa: E402

import requests
from google.auth.transport.requests import Request
from google.oauth2 import service_account

SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]


def main() -> int:
    creds = service_account.Credentials.from_service_account_file(
        str(Path(require("GOOGLE_SERVICE_ACCOUNT_JSON")).expanduser()),
        scopes=SCOPES,
    )
    creds.refresh(Request())
    sheet_id = require("SPREADSHEET_ID")
    gid = optional("SHEET_GID") or "0"
    query = require("GVIZ_QUERY")
    response = requests.get(
        f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq",
        params={"tq": query, "gid": gid, "tqx": "out:csv"},
        headers={"Authorization": f"Bearer {creds.token}"},
        timeout=60,
    )
    response.raise_for_status()
    reader = csv.reader(io.StringIO(response.text))
    for index, row in enumerate(reader):
        print("\t".join(row))
        if index >= 20:
            break
    return 0


if __name__ == "__main__":
    sys.exit(main())
