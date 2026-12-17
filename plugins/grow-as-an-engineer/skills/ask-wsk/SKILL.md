---
name: ask-wsk
description: "Recommend the next Grow as an Engineer skill when the user is unsure where to start, has finished a step, or wants to choose between shipping and learning."
---

On first use in a task, read [answer-clearly](../answer-clearly/SKILL.md) from this installation. Apply it throughout the task. Don't reload it or invoke it recursively. If it's missing, mention the limitation and continue in the user's requested format.

# Which skill should I use next?

Recommend one next step. Read candidate instructions to check what they do. Leave execution to the user.

## Find what's missing

Work backward from the latest goal. What has the user confirmed? What can they reuse? Inspect the specified materials, ticket state, or project settings read-only as needed. A spec might still be a draft. Passing tests don't establish that a review happened.

After an interview, the user might want to write up the agreement, learn why a question mattered, or resolve two conflicting answers. Each calls for a different next step. Skip work already done. If you still can't tell, ask one question whose answer changes the recommendation.

## Match the goal

Use this table to find candidates. It doesn't establish availability. Keep the full list out of a single recommendation.

| Goal | Candidate and useful input |
| --- | --- |
| Connect the business problem to the system | `build-understanding` with one concrete action |
| Settle a question about scope, rules, or acceptance | `grilling` with the unresolved choice |
| Turn an agreement into a spec | `to-spec` with interview decisions |
| Split a plan into verifiable tasks | `to-tickets` with scope and dependencies |
| Build, test, review, and learn | `implement-with-learning` with the spec and a ready task. Small changes can skip ticketing. |
| Explore module boundaries, interfaces, or test boundaries | `codebase-design` with a real caller |
| Drive one behavior with a test | `tdd` with the public interface |
| Check quality and spec compliance | `code-review` with a baseline, scope, and requirements |
| Explain decisions during development | `explain-engineering`. If already active, show how to continue. |
| Learn from an interview or implementation | `build-understanding` with the conversation, changes, or engineering notes |
| Revisit a confusing or long answer | `answer-clearly` with the part that didn't land |
| Set up project conventions or fill a tracking gap | `setup-grow-as-an-engineer` with existing settings |
| Create, evaluate, or improve a skill | `develop-skill` with a real case and the desired change |

## Verify the recommendation, then stop

Look beside this skill in the installed package. Prefer `grow-as-an-engineer`. Don't search parent directories for personal copies. Check the host's names, sources, and available skills. Read the matching `SKILL.md` when possible. Distinguish enabled skills, source files, and unconfirmed capabilities. Honor the user's chosen version. For duplicate names, check the specific behavior, such as retrospective support, and qualify the name.

Manual skills may be absent from automatic discovery. If this skill runs from an enabled plugin cache and the sibling `SKILL.md` exists in the same version with no explicit disablement, you can suggest a manual invocation such as `$grow-as-an-engineer:to-spec`. Don't infer global availability. If you can't tell versions apart, explain the limitation and use plain language.

Check prerequisites and side effects, especially writes, publication, and commits. Respect draft-only requests. An implementation workflow that commits automatically can't replace `implement-with-learning`. If blocked, identify the prerequisite. If a conversation or an active workflow suffices, or the skill isn't available, suggest a direct action.

Give one recommendation, why it fits, what the user will get, and a copyable request. Use host syntax only when known. Compare options or map the whole workflow only on request. Don't route the user back here, run the skill, edit files, or publish anything.
