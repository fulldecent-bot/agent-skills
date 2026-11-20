---
name: goodbye
description: >
  Close a conversation when the user is done discussing. Catalog
  miscommunications and errors, say where each fix will be recorded, and ask
  the user to approve those writes and any blanket preapproval. Use when the
  user runs /goodbye, says they are ready to close, has nothing more to
  discuss, or asks whether the chat is done or whether anything is left to
  discuss. A question that points at a defect is a correction, not a request
  for a longer answer.
user-invocable: true
---

# Goodbye

The user runs this when the discussion is over. The reply is for their approval. Do not start new work.

## Which reply

- They ask only whether anything is left to discuss: first line is **Done.** or **Not done.** Then one line for a queue that belongs to someone else. Stop. Do not attach an error catalog.
- They run `/goodbye`, say they are ready to close, or say they have nothing more to discuss: short status, then the approval table, then preapprovals, then anything they will lose when the chat ends.

## Questions are corrections

The user often asks a question to point at an error. "Is this approved?", "Why is this here?", and "You forgot X" are corrections of a class of output. Do not answer with a longer explanation, and do not treat the question as permission to do the next substantive step.

Name the class. The fix is the rule that stops the class. One home: the skill or memory topic that future sessions load for that work. Do not copy the same rule into a second file. Do not write the rule into the work artifact (the doc, sheet, or ticket) unless the user approved an edit to that artifact.

## Approval table

One row per miscommunication or error in this conversation. Columns:

| What went wrong | Fix going forward | Where it is recorded | This close |
| --- | --- | --- | --- |
| the class, in the user's words when they are short | the rule | path of the one home | Already recorded, or Proposed |

Proposed rows are not written until the user approves them. Already recorded means the home already contains the rule. Do not ask the user to approve it again.

When the user approves a row, write that rule into the named home in this turn, then say it is written.

## Preapprovals

A preapproval lets a later `/goodbye` write a class of fix without asking again. Propose them in a short list. Record only the ones the user grants, under Granted preapprovals below, with the date and the class.

Until a class is listed there, show it as Proposed.

### Granted preapprovals

Granted 2026-10-19:

- On a later `/goodbye`, a fix that matches a row the user already approved is written into its named home and marked applied.
- A question that points at a defect counts as stating the correction. The general rule is written into the one owning skill that same turn.

## Before the chat ends

Say what the user may have forgotten, or what they need to know, when losing this context would leave a wrong file, a wrong approver, or a stale note. One item per bullet. Do not restate the dated log that is already in the artifact.

Do not ask the user to approve a decision the work file assigns to someone else. If the user has said what they themselves can approve, follow that limit. Asking them to grant someone else's approval is out of bounds.

## Do not ask for a dangerous act

A close note, a table row, or a "what you need to know" bullet is easy to answer with "approved" or "looks good." That reply approves writing the proposed skill text. It does not approve any other act.

Do not use an imperative for an act the agent must not perform, or that is hard to undo. Send, publish, post, delete, pay, and merge are in that class. Name the person who does it, state that the agent does not, and state that approving this close does not authorize it.

Wrong: "Send the invoice." Right: "Alex sends the invoice. The agent does not. Approving this close does not authorize a send."

## Reply shape

1. **Done.** or **Not done.** plus the one remaining item that is the user's, if any.
2. The approval table, when this is a close.
3. Preapprovals the user can grant in one reply.
4. What the user needs to know before this context is gone.

Lead with the status line. Do not make the user scroll to find out whether the chat is finished.
