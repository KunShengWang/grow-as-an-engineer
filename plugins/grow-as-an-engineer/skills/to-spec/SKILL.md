---
name: to-spec
description: "Turn an agreement into a testable spec. Draft it in chat or save it to an authorized destination."
---

On first use in a task, read [answer-clearly](../answer-clearly/SKILL.md) from this installation. Apply it throughout the task. Don't reload it or invoke it recursively. If it's missing, mention the limitation and continue in the user's requested format.

This skill takes the current conversation context and codebase understanding and produces a spec. Do NOT interview the user; just synthesize what you already know.

Only on explicit request. Draft or preview stays in chat. Before saving, resolve the authorized destination from the request and project instructions (including linked tracker and label docs). Configuration alone grants no write permission. A specified local path needs no tracker. For missing required configuration suggest this plugin’s setup-grow-as-an-engineer and keep the draft. Never guess a remote or redirect failed writes. Verify host, project and write scope before publishing. Respect custom ready-for-agent mappings and explicit no-status instructions. Never create labels or change parent state. Report verified destinations and any partial failures.

## Process

1. Explore the repo to understand the current state of the codebase, if you haven't already. Use the project's domain glossary vocabulary throughout the spec, and respect any ADRs in the area you're touching.

2. Sketch out the seams at which you're going to test the feature. Existing seams should be preferred to new ones. Use the highest seam possible. If new seams are needed, propose them at the highest point you can. The fewer seams across the codebase, the better - the ideal number is one.

Reuse agreed public seams. Check only material unresolved choices with the user. Include observable acceptance scenarios, expected outcomes and important failure paths.

3. Write the spec using the template below, separating confirmed decisions from suggestions and open items (Further Notes). Deliver in chat unless authorized to save. For local tracking follow the project path, normally .scratch/<feature-slug>/spec.md. Preserve existing content.

<spec-template>

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

A LONG, numbered list of user stories. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

This list of user stories should be extremely extensive and cover all aspects of the feature.

## Implementation Decisions

A list of implementation decisions that were made. This can include:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions

Do NOT include specific file paths or code snippets. They may end up being outdated very quickly.

Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it within the relevant decision and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

## Testing Decisions

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior, not implementation details)
- Which modules will be tested
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature.

</spec-template>
