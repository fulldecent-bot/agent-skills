#!/usr/bin/env python3
"""Read one range with the Sheets API. Requires SPREADSHEET_ID and SHEET_RANGE."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from project_env import require  # noqa: E402

from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/spreadsheets.readonly"]


def main() -> int:
    creds = Credentials.from_service_account_file(
        str(Path(require("GOOGLE_SERVICE_ACCOUNT_JSON")).expanduser()),
        scopes=SCOPES,
    )
    service = build("sheets", "v4", credentials=creds)
    result = (
        service.spreadsheets()
        .values()
        .get(spreadsheetId=require("SPREADSHEET_ID"), range=require("SHEET_RANGE"))
        .execute()
    )
    rows = result.get("values", [])
    if not rows:
        print("rows 0")
        return 0
    header = rows[0]
    width = len(header)
    print(f"rows {len(rows)}")
    print("header " + "\t".join(header))
    for row in rows[1:6]:
        padded = list(row) + [""] * (width - len(row))
        print("\t".join(padded[:width]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
