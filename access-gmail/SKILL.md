---
name: access-gmail
description: >
  Read mailboxes through the Gmail API with Desktop OAuth refresh tokens named
  in the project .env. Scope is gmail.readonly. The browser is never used for
  email. Use for Gmail API, Spam, mailbox reads, or /access-gmail. Sheets,
  Drive, Docs, and GA4 stay on access-google.
---

# Gmail API access

Keys are in [ENV.md](../ENV.md). Mailbox reads use a user OAuth refresh token. They do not use the Google service-account JSON. The browser is never used for email. Do not open `mail.google.com` or any other webmail to read, search, or send these mailboxes. A missing or revoked token stops the task until the human pastes a new consent redirect.

## Credential

- Client JSON path: `GOOGLE_OAUTH_CLIENT_JSON` (mode 600). The same Desktop client is the one access-google-analytics uses for a user token.
- Consent screen scope list includes `https://www.googleapis.com/auth/gmail.readonly`. A mailbox token is granted only that scope.
- Each `GMAIL_TOKEN_*` value is a path to one mode-600 refresh-token JSON. The address is whatever that token's profile returns. Do not name the address in this skill or in chat beyond what the check prints.
- Do not copy the client secret, the refresh token, or a bearer token into chat, logs, or git.

Refresh with `grant_type=refresh_token` against `https://oauth2.googleapis.com/token`, then call `https://gmail.googleapis.com/gmail/v1/users/me/...` with the access token. Another scope needs a new consent. Do not add that scope to this token file.

A permalink is `https://mail.google.com/mail/MAILBOX/#search/SENDER/TOKEN`. `MAILBOX` is the full address, with `@` left as `@`. `SENDER` is the from address, percent-encoded. `TOKEN` is the Gmail web id for the API message `id`: base64 of `f:` plus the decimal form of that hex id, with `=` stripped, then transliterated from the standard base64 alphabet onto `BCDFGHJKLMNPQRSTVWXZbcdfghjklmnpqrstvwxz`. It looks like `FMfcgz…`. Do not use `/mail/u/`, the 16-character hex id, or `rfc822msgid`. Look up a spam message with `includeSpamTrash=true`.

## Another mailbox

Do not type a password into the browser. Build an auth URL with this Desktop client, `redirect_uri=http://127.0.0.1:8765/`, `response_type=code`, `access_type=offline`, `prompt=consent`, and only the scope being granted. Set `login_hint` to the mailbox the human named. Give the human that URL. Nothing should be listening on port 8765. After Allow, the browser fails to load and the address bar contains `code`. The human pastes that full URL back. Exchange the code once, store a mode-600 refresh token at a new `GMAIL_TOKEN_*` path, and do not repeat the code in chat.

## Check

Run `scripts/check_spam.py` beside this skill, with the project directory as the working directory. It prints the profile address and Spam counts for every `GMAIL_TOKEN_*` path. It does not print message bodies.

On 401 or `invalid_grant`, stop. Ask the human to consent again. Do not switch to the service account or widen the scope to get past the error.
