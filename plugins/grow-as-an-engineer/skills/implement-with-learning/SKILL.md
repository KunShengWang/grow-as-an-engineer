---
name: implement-with-learning
description: "Implement, test, and review a specified task or spec. Use explain-engineering to teach key decisions as they happen and keep engineering notes. Leave changes uncommitted."
---

On first use in a task, read [answer-clearly](../answer-clearly/SKILL.md) from this installation. Apply it throughout the task. Don't reload it or invoke it recursively. If it's missing, mention the limitation and continue in the user's requested format.

# Implement with learning

Adapted from Matt Pocock's `implement`. See the [license](THIRD_PARTY_NOTICES.txt). Use the bundled TDD and review skills directly. Never delegate to `implement` or `implement-spec`. **Don't automatically stage, commit, or push, including review fixes.** Don't close tickets or open pull requests on the user's behalf.

## Bound the change

Read the specified spec, task, and project conventions. For an issue reference, retrieve the issue and related requirements and state its title first. Local specs and tickets suffice for implementation and review. Use the project's ready-label mapping or the user's authorized scope if no mapping exists.

Verify completion evidence for every direct prerequisite, even on a ticket marked ready. If asked for one ticket, stop before its successors. Follow dependencies, explain blockers, and continue with ready work in scope. Reuse known answers. Ask only when a consequential implementation choice can't be resolved from evidence.

Record the starting Git revision and staged, unstaged, and untracked changes. Preserve enough original content or diffs to distinguish existing work, especially within a file you may edit. Without Git, capture relevant files before changes. Don't clean, reset, stash, or make a temporary commit to manufacture a clean baseline.

## Explain while working

Before planning the implementation order or editing, load [explain-engineering](../explain-engineering/SKILL.md). Keep using it through review fixes. Explain significant turns and update the notes when they occur. Don't interrupt delivery with exercises.

Read [tdd](../tdd/SKILL.md) and [code-review](../code-review/SKILL.md) at their respective stages. Check that paths resolve to this installation. A manual-only skill can still be read as a reference. Let TDD consult this package's `codebase-design` for interface design. Don't search personal copies or switch to third-party implementations.

If a dependency is missing, name it and do what you can directly using the guidance below. Report what you substituted and what remains unverified. If the explanation skill is missing, merge key choices and evidence into the existing engineering notes or `engineering-notes.md` within the user's permissions.

## Start with observable behavior

Use `tdd` to establish the test boundary. Reuse confirmed public interfaces and acceptance scenarios. Confirm unresolved boundaries with the user as the skill directs. Take one behavior at a time. Watch the test fail for the expected reason, then write enough code to pass. Let feedback determine the next step. Run relevant tests and project type checks as you go. For prose or behavior that can't be automated, use a suitable check and explain its limits.

Unless writes are restricted, persist regression cases in files the project's test runner discovers. Notes can cite tests but can't replace them. If you only ran temporary cases or the runner finds zero tests, investigate. Fix discovery or report the gap. Never count zero tests as a passing suite.

Run the full suite after implementation. Distinguish new regressions, pre-existing failures, and environmental limits. Mark untested behavior explicitly.

## Review the uncommitted changes

Give `code-review` the requirements, baseline, scope, and exclusions. Check project standards and spec compliance separately. Pass the same boundaries to any reviewer.

- With a clean start and unchanged HEAD, compare the starting commit with the working tree. Include new untracked source, tests, and configuration separately.
- If changes predate or overlap the task, compare actual before-and-after contents and untracked file lists. Supply the task delta with context. Flag uncertain ownership and leave ambiguous overlaps alone. Check engineering notes separately.
- Without a valid baseline, a way to isolate the task, or host support for the review method, compare available snapshots yourself on both axes. Explain the limits. If no code changed, say why and don't claim a review.

Verify findings. Fix issues within scope, revisit the findings, and rerun affected checks and the full suite after code corrections. Report unresolved issues and unverified behavior.

Reconcile the notes with the final evidence. Give a short account of the result, verification, review, and any notes written. Leave changes for the user to inspect and commit. Start a full retrospective only on request.
