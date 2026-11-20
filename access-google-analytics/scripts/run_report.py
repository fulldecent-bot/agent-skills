#!/usr/bin/env python3
"""Print a short GA4 landing-page report for one property id.

Usage, from the project directory:

    python3 scripts/run_report.py PROPERTY_ID
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from project_env import require  # noqa: E402

from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.analytics.data_v1beta.types import DateRange, Dimension, Metric, RunReportRequest
from google.oauth2 import service_account


def main() -> int:
    if len(sys.argv) != 2 or not sys.argv[1].strip():
        sys.exit("usage: run_report.py PROPERTY_ID")
    property_id = sys.argv[1].strip()
    cred_path = Path(require("GOOGLE_SERVICE_ACCOUNT_JSON")).expanduser()
    info = json.loads(cred_path.read_text())
    credentials = service_account.Credentials.from_service_account_info(
        info,
        scopes=["https://www.googleapis.com/auth/analytics.readonly"],
    )
    client = BetaAnalyticsDataClient(credentials=credentials)
    request = RunReportRequest(
        property=f"properties/{property_id}",
        date_ranges=[DateRange(start_date="30daysAgo", end_date="today")],
        dimensions=[Dimension(name="landingPagePlusQueryString")],
        metrics=[Metric(name="newUsers")],
        limit=20,
    )
    response = client.run_report(request)
    for row in response.rows:
        page = row.dimension_values[0].value
        users = row.metric_values[0].value
        print(f"{users}\t{page}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
