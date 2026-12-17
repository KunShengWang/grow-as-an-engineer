---
name: code-review
description: "Review uncommitted task changes or a Git range against project standards and the spec. Report findings with evidence."
---

On first use in a task, read [answer-clearly](../answer-clearly/SKILL.md) from this installation. Apply it throughout the task. Don't reload it or invoke it recursively. If it's missing, mention the limitation and continue in the user's requested format.

Read only. Never fix, stage, commit, publish or change tickets as part of review.

## 1. Bound the change

Prefer the supplied task-start snapshot (including staged, unstaged and untracked contents) and change list. Compare actual before/after contents including deletions and new tests. Exclude unrelated edits, even in the same file. Check engineering notes separately against evidence. Report uncertain ownership and concurrent edits, never attribute them silently.

For a requested Git range verify the ref, inspect git log <ref>..HEAD and git diff --merge-base <ref> plus git ls-files --others --exclude-standard. HEAD alone works for task attribution only with a clean start and unchanged HEAD. Without a reliable baseline, identify limitations, inspect only verifiable changes and request missing context as needed. Report empty changes honestly.

## 2. Identify the spec

Prefer the supplied spec, task, conversation or local reference. Only if missing, look for matching project docs and commit references. Follow configured tracker guidance for authorized reads. If needed suggest this package’s setup-grow-as-an-engineer. If still missing, ask or mark Spec unavailable and continue Standards.

### 3. Identify the standards sources

Search the repo for every file that documents how code should be written. When `CODING_STANDARDS.md` or `CONTRIBUTING.md` exists, it must be on the list.

On top of whatever the repo documents, the Standards axis always carries the **smell baseline** below: a fixed set of Fowler code smells (_Refactoring_, ch.3) that applies even when a repo documents nothing. Two rules bind it:

- **The repo overrides.** A documented repo standard always wins; where it endorses something the baseline would flag, suppress the smell.
- **Always a judgement call.** Each smell is a labelled heuristic ("possible Feature Envy"), never a hard violation. Like any standard here, skip anything tooling already enforces.

Each smell reads *what it is* → *how to fix*; match it against the diff:

- **Mysterious Name**: a function, variable, or type whose name doesn't reveal what it does or holds. → rename it; if no honest name comes, the design's murky.
- **Duplicated Code**: the same logic shape appears in more than one hunk or file in the change. → extract the shared shape, call it from both.
- **Feature Envy**: a method that reaches into another object's data more than its own. → move the method onto the data it envies.
- **Data Clumps**: the same few fields or params keep travelling together (a type wanting to be born). → bundle them into one type, pass that.
- **Primitive Obsession**: a primitive or string standing in for a domain concept that deserves its own type. → give the concept its own small type.
- **Repeated Switches**: the same `switch`/`if`-cascade on the same type recurs across the change. → replace with polymorphism, or one map both sites share.
- **Shotgun Surgery**: one logical change forces scattered edits across many files in the diff. → gather what changes together into one module.
- **Divergent Change**: one file or module is edited for several unrelated reasons. → split so each module changes for one reason.
- **Speculative Generality**: abstraction, parameters, or hooks added for needs the spec doesn't have. → delete it; inline back until a real need shows.
- **Message Chains**: long `a.b().c().d()` navigation the caller shouldn't depend on. → hide the walk behind one method on the first object.
- **Middle Man**: a class or function that mostly just delegates onward. → cut it, call the real target direct.
- **Refused Bequest**: a subclass or implementer that ignores or overrides most of what it inherits. → drop the inheritance, use composition.

## 4. Review independently

When permitted and supported, use two parallel fresh reviewers, each given the same bounded delta, exclusions, context and uncertainty. Otherwise disclose single-reviewer limits and make two separate passes.

- Standards receives the documented sources and full smell baseline above. Cite each rule and file/hunk. Separate hard breaches from possible smells.
- Spec receives the source requirements. For each, check omissions, partial or incorrect behavior and unrequested scope. Cite the corresponding requirement and location. Check untested paths even if the suite passes.

## 5. Aggregate

Report all findings with evidence and impact under separate Standards and Spec headings or equivalent requested fields. Keep independent counts and highest risk per axis. Note coverage limits and record discrepancies separately. Never collapse the two verdicts.
