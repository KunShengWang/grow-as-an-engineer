---
name: develop-skill
description: "Use when designing, evaluating, or improving a skill from an idea, existing workflow, or failed conversation. Also supports discussion, read-only review, and regression design."
---

On first use in a task, read [answer-clearly](../answer-clearly/SKILL.md) from this installation. Apply it throughout the task. Don't reload it or invoke it recursively. If it's missing, mention the limitation and continue in the user's requested format.

# Teach a method that works

The user owns the goal, key trade-offs, and permissions. Find a method that works, explain why it works, and leave implementation choices to the model using the skill. Give each responsibility one home. Load details on demand. Keep a reproducible case for each fix.

## Define the job

Is the user asking to discuss, diagnose, create, or iterate? Check project conventions and the examples they supplied. For discussion or read-only review, stop at advice. In an independent trial, use only the supplied input, named materials, and package. Keep maintenance context and evaluation answers out. Identify unavailable dependencies, manual substitutes, and unverified behavior separately.

If the user asked for implementation and the goal is clear, proceed. Ask only about decisions that change responsibilities, output, or authority. Reuse known answers.

Separate the symptom from the desired result. If the user says the skill interrupts them or forces a step, remove that friction. Preserve exercises they explicitly want. State your interpretation of an ambiguous request. Clarify if the alternatives reverse the goal and the evidence can't resolve it.

Before writing, briefly state who struggles with what, when it happens, what the agent does, what the user decides, and what success looks like. Identify the trigger, stopping point, and smallest useful handoff. Reuse a clear existing scope. If the goal changed, identify the criteria it supersedes.

## Find a method worth teaching

How does a skilled practitioner approach this? How does one result change the next action? Look at the user's successes, existing skills, field practice, and established methods. Start with named sources and local implementations. Follow links and dependencies as needed. Borrow a method even when you can't reuse the tool. For a small fix, check just the affected parts. Flag key sources you couldn't read.

Use real tasks to find which step the method improves and what it assumes. Treat untested ideas as hypotheses.

## Reuse what fits

- Compare inputs, behavior, results, side effects, and stopping points. Check actual host support for dependencies where relevant. If a direct answer or an existing tool suffices, recommend it. Stop here for selection requests.
- For partial matches, check whether composition is reliable or one step needs adapting. Resolve conflicting instructions against the goal. Assign responsibility for asking, deciding, handing off, and stopping. For a standalone package, remove dependencies on the original environment.
- Briefly explain what you kept, changed, or left out and why. Record key versions or paths. Distinguish copying from borrowing an idea. Check licenses and ship required notices. Keep research and evaluation material outside the runtime package.

## Write a revealing case first

Record minimal input, expected behavior, and an obvious failure before writing instructions. Compare against ordinary behavior or the closest existing skill. For an iteration, replay the original failure and find the first divergence. Mark unobserved risks as untested. Replace the example's proper nouns before turning it into a general rule. For multi-turn or composed skills, choose cases from [Trial design](references/checks.md).

## Make the smallest useful change

Use the requested platform and location. Prefer available official skill-creator guidance, scaffolding, and checks. Preserve existing directories. Match the folder to `name`. Include `name` and `description` in the YAML front matter of `SKILL.md`.

- Describe when to use the skill and how it differs from adjacent tasks. Respect manual and automatic invocation preferences. Preserve existing edits. Treat installation, publication, and global configuration as separate permissions.
- Teach the actions, why they work, and which feedback changes or ends the process. A method name or “analyze carefully” doesn't tell the model what to do next.
- Would a different approach break the method, violate an agreement, or reduce reliability? If not, leave the choice open. TDD requires seeing a test fail for the expected reason before writing the smallest passing change. The project can determine the framework and command.
- Check whether combined rules make an optional step compulsory. Repair missing decision criteria or remove misleading instructions before adding exceptions for one case.
- Put optional detail and its loading conditions in `references/`, deterministic operations in scripts, and templates in `assets/` as needed.

## Verify and hand off

Check structure, metadata, links, and actual scripts. Replay the original task, important variants, and related prior behavior. Isolate triggering, instructions, references, permissions, dependencies, and model variation before fixing a cause. Change only what the evidence supports.

Give the usable path, shortest invocation, actual results, and unverified areas. If installed, compare the source, installed copy, and path discovered by the host.
