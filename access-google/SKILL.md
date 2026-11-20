---
name: access-google
description: >
  How to use the project Google service account for Sheets, Drive, Docs, and
  GA4. Run the access check first. If a call returns 401 or 403, or the
  spreadsheet, document, or property is unclear, stop and ask in this chat
  before retrying. Use when any Google API is involved, when access is denied,
  or when the correct file or property is not yet named. /access-google
---

# Google API access

Keys are in [ENV.md](../ENV.md). Load `GOOGLE_SERVICE_ACCOUNT_JSON`, `GOOGLE_SERVICE_ACCOUNT_EMAIL`, and `GOOGLE_CLOUD_PROJECT` from the project `.env`. The JSON value is a path. Do not print the file.

One service account covers Sheets, Drive, Docs, and GA4. Product calls live in [access-google-sheets](../access-google-sheets/SKILL.md), [access-google-docs](../access-google-docs/SKILL.md), and [access-google-analytics](../access-google-analytics/SKILL.md). Google Ads uses a different credential. Do not point Ads clients at this JSON.

Gmail is not this service account. Mailbox reads use [access-gmail](../access-gmail/SKILL.md). The browser is never used for those mailboxes.

## Account

Build credentials with `google-auth`. A hand-rolled JWT posted via `requests` fails on the form encoding.

```python
from google.oauth2 import service_account
from google.auth.transport.requests import Request

creds = service_account.Credentials.from_service_account_file(
    service_account_json_path,
    scopes=["https://www.googleapis.com/auth/spreadsheets.readonly"],
)
creds.refresh(Request())
```

`service_account_json_path` is the value of `GOOGLE_SERVICE_ACCOUNT_JSON`. Pick the scope the call needs. Scopes for Sheets, gviz, and GA4 are in the product skills.

## First step

Before the first Google API call in a session, run `scripts/check_access.py` beside this skill, with the project directory as the working directory.

`token OK` means the key is valid. Each later line is one resource: `OK` or `DENIED`. A denial is the current grant on that file or property. The canaries are `GOOGLE_ACCESS_CHECK_SHEET_ID`, `GOOGLE_ACCESS_CHECK_DOC_ID`, and every `GA4_PROPERTY_*` key. A missing canary is skipped.

## Ask in this chat

Ask here before calling when any of these are unsettled:

- which spreadsheet, tab, document, or GA4 property
- read or write
- the date range or the row set

Do not reuse a file from an earlier task because it is the usual one.

On 401 or 403 for Sheets, Drive, or Docs, stop. Do not switch to the browser, another credential, or a wider scope to get past the error. Say the account email from `GOOGLE_SERVICE_ACCOUNT_EMAIL`, the API, the exact id, read or write, and the status code. Ask the human to share that file with the email (Viewer for read, Editor for write), or to name the correct id. Continue only after they confirm, then run the check again.

A 403 on a GA4 property is different. The Data API scope is `analytics.readonly`. The service account is missing that property. Request that same scope as a user consent on the Desktop client in [access-google-analytics](../access-google-analytics/SKILL.md). Do not open the Analytics admin UI to grant it.

## Secrets

Do not copy the JSON key, a bearer token, or customer rows into chat, logs, or git.

## Docs page setup

A new Google Doc is pageless. Before that write, apply paragraph styles as written in [access-google-docs](../access-google-docs/SKILL.md) under Create a file. Set pageless in the same `batchUpdate` as the first write:

```python
{
    "updateDocumentStyle": {
        "documentStyle": {
            "documentFormat": {"documentMode": "PAGELESS"}
        },
        "fields": "documentFormat.documentMode",
    }
}
```

Read it back with `includeTabsContent=true`. The mode is `tabs[].documentTab.documentStyle.documentFormat.documentMode`. The legacy top-level `documentStyle` can omit `documentFormat`. Every tab should be `PAGELESS`. One `updateDocumentStyle` without a tab id covers every tab.

Leave `PAGES` when the primary output is a printed PDF for an external customer. Engineering notes, server logs, and internal writeups are pageless.

## Docs inline code

Docs does not interpret markdown. `insertText` stores a backtick as a backtick.

Write the words with no backtick characters, then `updateTextStyle` on that range:

```python
{
    "updateTextStyle": {
        "range": {"startIndex": start, "endIndex": end},
        "textStyle": {
            "weightedFontFamily": {"fontFamily": "Courier New"},
            "backgroundColor": {
                "color": {"rgbColor": {"red": 0.95, "green": 0.95, "blue": 0.95}}
            },
            "fontSize": {"magnitude": 10, "unit": "PT"},
        },
        "fields": "weightedFontFamily,backgroundColor,fontSize",
    }
}
```

`fields` must name every property you set. `fontFamily` is not a TextStyle field. There is no code field. TextStyle is bold, italic, underline, strikethrough, smallCaps, backgroundColor, foregroundColor, fontSize, weightedFontFamily, baselineOffset, and link.

`batchUpdate` runs the requests in order. To strip existing backticks, walk spans from the end of the document. For an opening backtick at index O and a closing backtick at C, delete `[C, C+1)`, delete `[O, O+1)`, then style `[O, C-1)`.

A newline in `insertText` starts a new paragraph. A command block is one styled line per paragraph.
