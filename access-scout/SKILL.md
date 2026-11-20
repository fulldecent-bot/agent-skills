---
name: access-scout
description: >
  How to call a FreeScout REST API. Auth, drafts versus send, and the agent
  user id come from the project .env. Use for FreeScout API, Scout REST,
  X-FreeScout-API-Key, conversation threads, or /access-scout.
---

# FreeScout API access

Keys are in [ENV.md](../ENV.md).

- `FREESCOUT_BASE_URL` is the API origin, with no trailing slash. The UI is that host without `/api`.
- `FREESCOUT_API_KEY` is the header value. Do not print it. Do not ask the human for it in chat.
- `FREESCOUT_AGENT_USER_ID` is the numeric `byUser` for updates that should look like the agent.

Header:

```
X-FreeScout-API-Key: $FREESCOUT_API_KEY
```

What to do on a support thread stays in the project skill for that mailbox. If `.agents/access-notes/access-scout.md` exists, read it for mailbox ids and from-addresses.

## Never send

Customer-facing mail is draft-only. `POST /conversations` with a `type=message` thread in the create body publishes a live email. Preferred 2-step:

1. `POST /conversations` with an internal note thread and the customer.
2. `POST /threads` with `type=message`, `state=draft`, and `imported` false.

`imported` true belongs on the conversation create, so the internal note does not mail. An imported message thread publishes when someone clicks Send, and FreeScout does not email the customer. A published thread is not proof of a send. A send is a row in `send_logs` for that thread.

Updates that should look like the agent send `byUser` set to `FREESCOUT_AGENT_USER_ID`.

Snooze is `POST /conversation/snooze/ajax` with `action=snooze`, not `/conversation/ajax`.

## Draft body

The mailbox signature is the footer. The message ends before the person's name. The letter has no unfilled blank: no run of underscores, no empty date, and no instruction to fill a field on the send day. The email's sent time is the date of the request. A letterhead block that is only a name, title, company, address, phone, and email is left out. The request under that block stays.

Each paragraph is a `<div>`. A short heading or a postal address stays on consecutive lines, with no blank line inside that block. A line that starts with Dear is its own block. A blank line between blocks is `<div><br></div>`. A numbered or bulleted list is one `<div>` per item, with a blank line before the list and after it. Apostrophes and quotation marks stay characters.

On send, FreeScout uses `threads.from` when that address is an alias of the conversation's mailbox. The create-thread call does not set it.

Use HTTPS even when an upstream example says `http://`.
