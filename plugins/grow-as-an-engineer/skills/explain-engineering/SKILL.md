---
name: explain-engineering
description: "Explain consequential decisions during implementation, debugging, testing, or review. Keep evidence in the project’s engineering notes, or explain an existing change on request."
---

On first use in a task, read [answer-clearly](../answer-clearly/SKILL.md) from this installation. Apply it throughout the task. Don't reload it or invoke it recursively. If it's missing, mention the limitation and continue in the user's requested format.

# Explain engineering decisions as they happen

Keep the current task, permissions, and deliverables intact. Continue implementing, testing, and reviewing. If the user only asks about existing work, explain it without editing files or starting development.

## Decide what's worth explaining

Would knowing this change where the reader starts, how they choose, or what they verify next time? Consider what they already know. Favor easy mistakes, trade-offs that affect the outcome, and decisions they can reuse elsewhere. A design that worked on the first try can still qualify.

Watching a test turn green is routine. Finding out why every test passed while the user still saw an error is worth explaining. Skip routine actions, repeated symptoms, and incidental mistakes. If nothing qualifies, finish normally. Don't create empty notes.

## Explain when the evidence arrives

At the next natural progress update, explain the choice, diagnostic turning point, or review finding. Then keep working. Pause only for decisions the user already needs to make. Don't add a quiz.

Start with a concrete behavior or constraint. Show how it affects the next action. For design, compare a simpler option and its cost. For debugging, identify what the evidence ruled out. For tests, say what they catch and what they leave open. Pick whichever helps. Correct earlier explanations when the evidence changes and report only what's new.

## Leave a record for later

Update one file as soon as a decision is worth keeping. Use the user's path first. Otherwise reuse the project's existing engineering notes, including a Chinese-language file from v0.1.0. If none exist, use `engineering-notes.md` in the project root or, outside a repository, the working directory.

If writes are off limits, keep the key points in chat and say nothing was written. If a write fails, explain why and hand over the evidence and remaining checks in chat. Don't switch to an unauthorized location.

Read before editing. Find the entry by task and issue. Update the same event as it unfolds, preserving prior notes, the evidence that changed direction, and unrelated work. In a shared effort, the lead agent merges evidence and rereads the latest file before writing.

Give someone who missed the conversation enough context to understand the choice, action, and outcome. Cite a relative source location, test name, or sanitized observation nearby. Identify the signal to watch for next time and when the lesson stops applying. Separate hypotheses, verified facts, and hindsight. Never invent discarded options, failures, or personal contributions. Omit secrets and raw logs.

Check the notes against the final code, tests, and review. Keep open issues and gaps visible. Share the path if you wrote a file so the user can request a `build-understanding` retrospective. Skip the full recap.
