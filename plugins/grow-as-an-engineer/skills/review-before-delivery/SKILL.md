---
name: review-before-delivery
description: "Use for Git commit or push requests, including both together, explicit confirmations, and on-demand previews. Explain the actual changes and wait for separate user approval before delivery."
---

# Review before delivery

Discussing Git, asking for a diff, or requesting a quality review alone gives no authority to commit or push. For a preview only, show the evidence and stop without requesting approval. For delivery, use the following flow. Never run a direct commit or push, fabricate hook input, write approval state, or bypass a missing hook.

## Establish scope

Work in the requested local repository. Check the root, branch, status, upstream, push configuration and intended destination. Identify the actual push remote and branch, which can differ from the upstream. Redact credentials. Resolve ambiguous scope with the user. This trial covers a normal staged commit and a single fast-forward or new branch push. Stop on unsupported operations.

Use `git diff --cached --no-ext-diff` for the proposed commit, `git diff` for unstaged work and `git status -uall` for new files. Respect partial staging. If staging is missing or mixed with unrelated work, propose exact paths or hunks and get permission before changing the index. Never stage everything by default.

For delivery run the [helper](scripts/delivery.py) from the repo root using its absolute path. Pick one command, replacing example values.

```sh
python3 /path/to/delivery.py review commit --message 'Explain the change'
python3 /path/to/delivery.py review push --remote origin --target main
python3 /path/to/delivery.py review both --message 'Explain the change' --remote origin --target main
```

Use both only when explicitly requested. Read every outgoing commit with `git show --no-ext-diff <id>`, including changes later undone. A new remote branch lists its whole reachable history. If the live target is unavailable or its tip is missing locally, explain the gap and stop. Never guess the range.

## Explain and wait

Before the first preview or delivery reply, automatically open the full annotated diff on the right. Do not wait for a follow-up. Keep chat short. Lead with the user impact, trace one behavior, summarize earlier commits (ID and subject), staged changes and exclusions (including staged work for push-only). Identify file statuses, flag concrete concerns with location and impact, distinguish inference, omit test status and leave decisions to the user.

From the repository root run `python3 /absolute/path/to/panel.py staged` using the [renderer](scripts/panel.py) beside delivery.py. Use each full outgoing commit ID as its own scope and staged for a proposed commit. For preview use the requested scope, including unstaged. Skip empty scopes. Keep exclusions separate. Read the first line (key) and entire patch. In private temporary storage outside the repo write JSON `{"key":"…","notes":["…"]}`. In patch order write one explanation in the user's language per @@ hunk, or one per file without hunks (rename, mode or binary). Explain what changed, previous behavior and practical consequence below each block. Avoid guessing motives. Rerun the same command with the JSON path appended. Re-read on mismatch. Never publish code or include credentials.

Use open_in_codex with placement right and browser target for the returned local file URL. Link the reports by scope with exact Git diff commands. If queued or unavailable, say so and provide local links. If rendering fails, explain the gaps and show paired diffs and notes in chat. Only expand in chat on request or fallback. Preview ends here without approval. A panel never grants permission.

Give the repository, branch, exact proposed message when applicable, and remote name, sanitized destination and target branch when pushing. Tell the user to reply with the helper's `reply` phrase alone, without the ID. Copy its `footer` value verbatim as the final plain-text line, with no quotes or Markdown. Include the ID only there. Stop for the next user message. Separate requests need separate reviews. Questions, edits or changed scope require a fresh review and ID before proceeding.

## Execute only after confirmation

Only accept the next standalone reply matching the displayed phrase, `确认提交`, `确认推送` or `确认提交并推送`. In the same conversation and repo, run only `python3 /absolute/path/to/delivery.py apply review-<id>` as a single command using the displayed ID and the helper registered by the hook. Do not rerun review first. The helper requires trusted UserPromptSubmit, Stop and Bash PreToolUse hooks. A standalone skill without hooks can preview only.

One approval expires after 30 minutes. The helper rechecks the snapshot and verifies any created commit before pushing. If blocked, changed or partially successful, inspect HEAD and the remote, explain what actually happened, and review the remaining action again. Never retry with broader permission. Report real commit IDs and verified push results. Hook coverage is limited to matching Codex calls and is not a security boundary.
