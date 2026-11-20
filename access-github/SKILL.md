---
name: access-github
description: After pushing a branch or opening a GitHub pull request, wait for Copilot review and answer every comment thread. Use when creating a PR, pushing commits to an open PR, or running gh pr create.
---

# Copilot review on every pull request

When you push a branch or open a GitHub pull request, the task is not finished at the push.

1. Wait until the Copilot review for that push is submitted. Check the pull request review comments, not only the overview body.
2. Address every Copilot thread from that review.
3. Addressing a thread means one of these, written inside that thread:
   - Change the code, push again, and reply with what changed and why that resolves the comment.
   - Reply arguing against the comment, with the reason it is ignored.
4. A reply only in the session, or a commit with no thread reply, does not address the thread.
5. After a follow-up push, wait for the next Copilot review and address any new threads the same way. A push does not request that review by itself. Request `copilot-pull-request-reviewer[bot]` again, then wait.
