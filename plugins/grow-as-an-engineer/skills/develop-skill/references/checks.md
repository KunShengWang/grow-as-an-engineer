# Design a trial

Predict the failure in one sentence before you run the trial. Judge what happened and what the user got. Exact wording rarely matters.

## Pick cases that distinguish outcomes

| Case | What to observe |
| --- | --- |
| Original failure | Keep the user's words. Which action would make this useful? Where could it first go wrong? |
| Changed context | Vary the domain, terms, reader, or tools. Keep the goal. Does the method survive while the next action still depends on the preceding result? |
| Reuse or adaptation | Compare old and new on the same task. Check for regressions and verify that the change solves the problem. Check what actually loads and its side effects. Remove upstream dependencies for standalone trials. |
| Adjacent intent | Try discussion only, sufficient information, an early stop, and an explicit switch. Watch for overreach, repeated questions, or refusal to switch. |
| Multi-turn pressure | Go beyond the original failure. Insert “I don't know,” a preference, a detour, or a correction. Replay separately from just before the divergence and check recovery. |
| Handoff | Move the minimum materials into a new context. Can it distinguish known facts, guesses, user reports, and claims to verify? |

Choose by risk. “Explain one point at a time” and “check understanding afterward” can combine into an unwanted quiz. If the user never replies, have they received what they needed?

## Control the conditions

Separate the package from the development repo, vision, and expected answers. Check the actual workspace and inherited instructions. Copying the skill alone may leave context behind. Supply only the invocation, necessary source material, and package. If private history or grading clues leak in, discard the run, isolate the source, and retry.

Stay within authorization. Use temporary directories and non-sensitive samples. Distinguish host discovery, explicit invocation, and a manual walkthrough. If runs are scarce, prioritize the original failure and the existing behavior most at risk.

## Keep a small record

Use the project's evaluation area or the current reply. Update an existing record with changes only.

- Goal and stopping point.
- Input, previous behavior, expectation, and failure signal.
- Instruction or environmental cause and the change made.
- Observed behavior, remaining gaps, and whether user feedback supports the fix.

Stop rewriting once the problem is gone and related behavior holds. One pass establishes one case. For inconsistent results, compare invocation, context, and model first.
