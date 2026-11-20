---
name: access-slack
description: >
  Post to Slack with the bot token in the project .env. Do not open Slack in a
  browser. Use for Slack, chat.postMessage, or /access-slack.
---

# Slack access

Keys are in [ENV.md](../ENV.md).

- `SLACK_BOT_TOKEN` is the token for `chat.postMessage`. Do not print it. Do not copy it into chat, logs, or git.
- `SLACK_WORKSPACE_URL` and `SLACK_TEAM_ID` name the workspace.
- `SLACK_DM_USER_ID` is the user id to use as `channel` for a direct message.
- Each `SLACK_CHANNEL_*` value is one channel id. The key suffix is the project's name for that channel.

Do not open Slack in a browser, the desktop app, or local storage. Do not read Keychain.

Call `https://slack.com/api/chat.postMessage` with `Authorization: Bearer` set to `SLACK_BOT_TOKEN`. Quote `ok`, `channel`, and `ts` from the response. Do not quote the token.

If `SLACK_BOT_TOKEN` is missing, stop. Read `.agents/access-notes/access-slack.md` when that file exists. It is the only place that may say where this project stores the token. Do not invent a fetch.

`reminders.add` needs the `reminders:write` scope. If `auth.test` does not list that scope, say so. Do not substitute a channel post for a reminder.

`users.lookupByEmail` is allowed when the token has it. Do not print the lookup payload beyond the user id the task needs.
