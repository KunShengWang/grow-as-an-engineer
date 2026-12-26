# Changelog

## 0.3.0

- Install from an Orca Git URL or local folder using the root manifest.
- Search 14 task prompts and copy standalone prompts or qualified Codex invocations. No host capabilities are requested.
- Keep the Codex skills and delivery hooks separate from the Orca panel.

## 0.2.0 (2026-12-18)

- Add `review-before-delivery` to preview staged changes, outgoing commits and excluded files with annotated diffs.
- Add three Codex hooks for one-time confirmation of a staged commit, a single branch push or both. A changed snapshot requires a new review.
- When trusted, the Bash hook blocks matching direct Git commit and push commands even outside a review. Without trusted hooks, use preview only.

## 0.1.2 — 2026-12-17

- Follow one example in `build-understanding` and show how each step makes the next one possible. On follow-up questions, pick up at the first missing link.
- Use the eight perspectives to check for gaps during a project walkthrough. Focus the first answer on the relationships that explain the chosen action.
- In retrospectives, connect evidence to the decisions it changed and what happened next.

## 0.1.1 — 2026-12-17

- Use English for display names, descriptions, prompts, instructions, and references. Keep all 13 invocation names and policies.
- Link the English README and the [Simplified Chinese edition](README.zh-CN.md).
- Reuse existing engineering notes. New projects default to `engineering-notes.md`.
- Read the current version from the plugin manifest in lifecycle tests and check the metadata Codex discovers.

## 0.1.0 — 2026-12-17

- Ship 13 skills in a standalone Codex plugin. Keep the original module design material and exclude the retired `define-problem` skill.
- Respect project conventions for specs, dependencies, and publishing. Review the changes made during the task and leave them uncommitted.
- Recommend skills by intent, explain decisions during implementation, and support retrospectives on request.
