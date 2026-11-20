---
name: access-google-analytics
description: >
  Query GA4 with the Google Analytics Data API v1beta and the project service
  account. Use for Analytics reports, landing-page traffic, property access,
  and Data API filter or OrderBy shape errors. Account setup and permission
  questions belong to access-google. /access-google-analytics
---

# Google Analytics Data API

Keys are in [ENV.md](../ENV.md). Use the Data API v1beta through `google.analytics.data_v1beta` or the REST `properties/{id}:runReport` method. Use the account in [access-google](../access-google/SKILL.md). Run its access check before the first Analytics call in a session. On 401 or 403, follow that skill: stop and ask in chat.

Scope: `https://www.googleapis.com/auth/analytics.readonly`

The service account is added per property. A property that is not shared returns 403 even when the key is valid.

## Properties

Each `GA4_PROPERTY_*` value in the project `.env` is one GA4 property id. Pass that id into the report call. The access check reports which of those keys currently respond. Do not hard-code an id in a script.

A 403 on one property means that property is not shared with the service account. Do not open the Analytics web UI and do not drive a browser. Request `analytics.readonly` on the Desktop OAuth client at `GOOGLE_OAUTH_CLIENT_JSON`. Follow the consent steps in [access-gmail](../access-gmail/SKILL.md): build the auth URL, `redirect_uri=http://127.0.0.1:8765/`, `access_type=offline`, `prompt=consent`, `login_hint` from `GOOGLE_OAUTH_LOGIN_HINT`, and only this scope. Nothing should listen on port 8765. The human pastes the redirect URL. Exchange the code once and store a mode-600 refresh token at the path in `GA4_USER_TOKEN_JSON`. Do not add this scope to a Gmail token file. Use that user token for the property the service account cannot read. Keep using the service account for properties it can already read.

## Report shape

- Metric for people is `newUsers`. There is no `users` metric.
- `Filter` and `OrderBy` are proto sub-messages (`Filter.StringFilter`, not a loose dict). When a filter shape is rejected, pull the broader report and filter in Python.

## Example

Run `scripts/run_report.py` beside this skill, with the project directory as the working directory. The first argument is the property id.
