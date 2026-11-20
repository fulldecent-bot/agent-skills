#!/usr/bin/env python3
"""Confirm the Google service-account key works, then probe canaries from .env.

Run with the project directory as the working directory. Exit 0 when the key
refreshes a token. A DENIED line is a missing grant, not a bad key.
"""

from __future__ import annotations

import json
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", module="urllib3")

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from project_env import optional, require, with_prefix  # noqa: E402

from google.auth.transport.requests import Request
from google.oauth2 import service_account
import requests

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets.readonly",
    "https://www.googleapis.com/auth/drive.readonly",
    "https://www.googleapis.com/auth/analytics.readonly",
    "https://www.googleapis.com/auth/documents.readonly",
]


def brief_error(response: requests.Response) -> str:
    try:
        body = response.json().get("error", {})
    except ValueError:
        return f"DENIED {response.status_code}"
    reason = ""
    errors = body.get("errors") or []
    if errors:
        reason = errors[0].get("reason") or ""
    status = body.get("status") or ""
    detail = reason or status
    return f"DENIED {response.status_code} {detail}".rstrip()


def main() -> int:
    cred_path = Path(require("GOOGLE_SERVICE_ACCOUNT_JSON")).expanduser()
    if not cred_path.is_file():
        sys.exit(f"GOOGLE_SERVICE_ACCOUNT_JSON is not a file")
    info = json.loads(cred_path.read_text())
    print(f"account {info.get('client_email', '')}")
    print(f"project {info.get('project_id', '')}")

    creds = service_account.Credentials.from_service_account_info(info, scopes=SCOPES)
    try:
        creds.refresh(Request())
    except Exception as exc:
        print(f"token DENIED {type(exc).__name__}")
        return 1
    print("token OK")

    headers = {"Authorization": f"Bearer {creds.token}"}
    sheet_id = optional("GOOGLE_ACCESS_CHECK_SHEET_ID")
    if sheet_id:
        sheet = requests.get(
            f"https://sheets.googleapis.com/v4/spreadsheets/{sheet_id}",
            params={"fields": "properties.title"},
            headers=headers,
            timeout=30,
        )
        if sheet.status_code == 200:
            title = sheet.json().get("properties", {}).get("title", "")
            print(f"sheets OK {title}")
        else:
            print(f"sheets {brief_error(sheet)}")
        gviz = requests.get(
            f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq",
            params={"tq": "limit 0", "gid": "0", "tqx": "out:csv"},
            headers=headers,
            timeout=30,
        )
        if gviz.status_code == 200:
            print("gviz OK")
        else:
            print(f"gviz {brief_error(gviz)}")

    doc_id = optional("GOOGLE_ACCESS_CHECK_DOC_ID")
    if doc_id:
        doc = requests.get(
            f"https://docs.googleapis.com/v1/documents/{doc_id}",
            params={"fields": "title"},
            headers=headers,
            timeout=30,
        )
        if doc.status_code == 200:
            print(f"docs OK {doc.json().get('title', '')}")
        else:
            print(f"docs {brief_error(doc)}")

    for key, property_id in with_prefix("GA4_PROPERTY_"):
        report = requests.post(
            f"https://analyticsdata.googleapis.com/v1beta/properties/{property_id}:runReport",
            headers=headers,
            json={
                "dateRanges": [{"startDate": "yesterday", "endDate": "today"}],
                "metrics": [{"name": "sessions"}],
                "limit": 1,
            },
            timeout=30,
        )
        if report.status_code == 200:
            print(f"analytics {key} OK")
        else:
            print(f"analytics {key} {brief_error(report)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
