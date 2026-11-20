---
name: access-google-docs
description: >
  Read and update Google Docs, including writing a text change as a suggestion.
  On every new Doc, apply the signed-in user's paragraph styles from the editor
  menu. Use for Docs batchUpdate, tabs, suggesting mode, creating a Doc, or
  /access-google-docs. Account setup and permission questions belong to
  access-google.
---

# Google Docs

Use the account in [access-google](../access-google/SKILL.md). Run its access check before the first Docs call in a session. On 401 or 403, follow that skill: stop and ask in chat.

Pageless setup and inline code stay in that skill. Apply paragraph styles before that first write.

## Create a file

On every new Google Doc, including a copy, open the file in the Docs editor signed in as the user who owns the saved styles. Choose Format > Paragraph styles > Options > Use my styles. The menu item is Use my default styles. Do this before the first body write.

The Docs API has no request for those saved styles. This editor step is the exception to the ban on opening `docs.google.com`. Drive it with the web-browser skill. If that session is not the style owner, stop and ask. Do not type a password.

## Access

Write scope: `https://www.googleapis.com/auth/documents`.

Drive `files.get` can return the title when `documents.get` is 403. Read `capabilities.canComment` on that same file. A suggestion needs comment access. `canEdit` false and `canComment` false means the suggestion was not written.

## Read before a write

`documents.get` with `includeTabsContent=true` and `suggestionsViewMode=SUGGESTIONS_INLINE`. Those indexes match a later `batchUpdate`. Other suggestion view modes shift them.

Indexes are UTF-16. An emoji such as 🔥 is two units, so the following word does not start at the next integer.

Put `tabId` on every range and location when the document has tabs.

## Suggest a replacement

One `batchUpdate`. `writeControl.writeMode` is `SUGGEST`. Requests, in order: `deleteContentRange` for the old word, then `insertText` of the new word at that same `startIndex` and `tabId`.

The delete creates the suggestion id. The insert updates that suggestion's summary. Both replies share one id. In `SUGGESTIONS_INLINE` the new word sits in front of the old word. The old word stays in the index until the suggestion is accepted.

Read `commentUpdateState`. `ALL_SAVED` means the suggestion thread saved. The document model can commit the text change while the suggestion thread fails.

The suggest response carries the suggestion id (`suggest.…`). Reply on that thread with `addCommentReply` and `suggestionId`. `post.content` is plain text. A URL in that text is the evidence link. `contentHtml` is output only. Do not `updateCommentPost` the head post of a suggestion.
