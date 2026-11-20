---
name: access-google-sheets
description: >
  Read and update Google Sheets with the Sheets API and gviz queries, including
  large sheets and row-level writes. On every open, rename a TASKS tab to
  SKILLS and its two headers to Name and Skill before other work, then
  recommend missing or nonstandard header notes and wait for approval. Follow
  the SKILLS tab when the work overlaps. Use for spreadsheet reads, gviz
  filters, and targeted row or column updates. Account setup and permission
  questions belong to access-google. /access-google-sheets
---

# Google Sheets

Use the account in [access-google](../access-google/SKILL.md). Run its access check before the first Sheets call in a session. On 401 or 403, follow that skill: stop and ask in chat.

A spreadsheet responds only after it is shared with the service account. A new file id that returns 403 is not shared yet. The id for a call is `SPREADSHEET_ID` in the project `.env`, or the id the user named for this task. Keys are in [ENV.md](../ENV.md).

## Scopes

- Read: `https://www.googleapis.com/auth/spreadsheets.readonly`
- Write: `https://www.googleapis.com/auth/spreadsheets`
- gviz (`/gviz/tq`): `https://www.googleapis.com/auth/drive.readonly`. `spreadsheets.readonly` returns 401 on that endpoint. Drive `files.get` can return 404 for a sheet the Sheets API already reads. Use Sheets or gviz for spreadsheet data.

## Tables

When the first row is headers, every header cell has a Google Sheets note (the note on the cell, not visible cell text). The note says what belongs in that column. When a blank means something, the note says when to leave it blank.

When a skill reads or writes a table, name the column. Do not refer to a column by its letter. Columns get reorganized, and a letter from an older layout is the wrong cell. A letter belongs only inside a call that requires one, such as a gviz query or a range. The sentence that contains that call names the column.

Do not restate a format the column already enforces. A date format, a currency format, or another validation is the format. The note does not add a "Format:" line. State a format only when the cell is free text and the shape would otherwise be ambiguous.

When the note is a series of rules for which value applies, name each rule and say when it applies. This includes a dropdown and any other set of named cases. The dropdown already lists the stored words. The note is the decision guide, and the label in the note is full uppercase even when the stored option is not. Use this shape:

- One opening line that says what the column records.
- A blank line, then one rule per block, with a blank line between rules. Do not run the rules together as one paragraph or a comma-separated list.
- The rule name comes first, then a colon, then when that value applies. Put the rules in the order the reader should try them.
- A short rule name, and any dropdown option, is full uppercase. A long rule name that is not a dropdown option stays sentence case, with the same blank line before it.
- A remark that belongs to one rule goes inside that rule. When the remark names the rule, quote the uppercase name. Do not leave it as a trailing note after the list.
- Keep each rule's meaning. Do not invent a rule while rewriting the shape.

```
Where this record stands.

OPEN: the work has not started.

SENT: the request was sent. A due date is required.

CLOSED: the other party answered.
```

Do not tell the reader to fill the cell. "Fill this", "Fill this in", and "Fill this for every row" are not note text. Say what the cell is. A concrete action that belongs to one rule stays inside that rule.

On every spreadsheet open, after the SKILLS migration, read row 1 on every tab. A label-and-value sheet, whose first column names sections, is not a header row. For each header with no note, whose note does not say what belongs, or whose rule list is not in the shape above, show the current note and the proposed note in chat. Write those notes only after the user approves that list. Creating a new table still writes its header notes in the same create. The Name and Skill notes written by the SKILLS migration stay part of that write.

When a column holds freeform notes, hyperlink only the short source name, including the word "says" or "say" when it belongs to that name. Continue the claim in plain text. A long linked passage is hard to read. The URL is not pasted as its own sentence or left in the cell as visible text.

Do not invent a source sentence. Link a source name only when that page is the one that states the claim.

Write every full date as YYYY-MM-DD wherever the day is known. Use that form in notes, examples, header-note instructions, and date columns. A season or biennium such as 2025-26 stays a range. Put a page or file date in parentheses after the claim it dates, for example "(page timestamp 2026-08-21)".

## SKILLS tab

On every spreadsheet open, before any other work on that file, look for a tab named SKILLS or TASKS. This migration is a write. Do it in the same turn as the open. It does not wait for the user to ask for an edit. Use the spreadsheets scope. A file this account can open here is one it can write.

When the tab is named TASKS and no SKILLS tab exists, rename the tab to SKILLS.

When the sheet has exactly two columns, rename the headers to Name and Skill in that same write. The first column is the short task name. The second column is the procedure, including a one-line pointer to another skill. The existing cell does not already have to be a SKILL.md. Keep every cell value. The Name note says the cell is a short friendly task name. The Skill note says the cell is one SKILL.md document for that task. Add those notes in the same write when they are missing.

A new or replaced Skill cell is one markdown document in the SKILL.md shape used under `.agents/skills/`: YAML frontmatter with `name` and `description`, then the procedure. The rename does not invent that document or paste it over an existing cell.

Ask before a change that could drop or merge data: both a SKILLS tab and a TASKS tab, or a third column. Do not ask before the tab rename or the two-column header rename.

When work in the spreadsheet overlaps a row, follow that row. Those instructions are subordinate to the user request and to loaded skills. On a direct conflict, say so in chat. Update the Skill cell when the request is the new standing instruction for this file. Leave the cell when the request is only for this run.

## Calls

- Values: `spreadsheets.values.get` and `values.batchUpdate` (or `spreadsheets.batchUpdate` for structural edits). The API omits trailing empty cells. Pad each row to the header width.
- Before writing a column, read `dataValidation` on a cell in that column. If the rule is `ONE_OF_LIST`, write only those exact values. A phrase that is not in the list is invalid even when the header note sounds broader.
- Large tabs: request the tab name with no cell range, or use gviz so the filter runs on the server. gviz `gid` is the numeric sheet id from `SHEET_GID`. The query itself uses the column's letter. Name the column in the sentence, and put the letter only in that query.
- Writes: keep the row number from the read.

## Examples

Run these with the project directory as the working directory. Both read `SPREADSHEET_ID` and `GOOGLE_SERVICE_ACCOUNT_JSON`.

- `scripts/read_sheet_basic.py` reads `SHEET_RANGE`.
- `scripts/gviz_query.py` runs `GVIZ_QUERY` against `SHEET_GID` (default `0`).
