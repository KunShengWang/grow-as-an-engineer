---
name: setup-grow-as-an-engineer
description: "Set up or update project conventions for local Markdown or an issue tracker, task status, domain language, and architecture decisions."
---

On first use in a task, read [answer-clearly](../answer-clearly/SKILL.md) from this installation. Apply it throughout the task. Don't reload it or invoke it recursively. If it's missing, mention the limitation and continue in the user's requested format.

# Set up project conventions

Run on explicit request. Help the next session find specs and tickets, interpret dependencies and status, and use project terminology. Stay within the named project. Don't install plugins or implement tickets.

## Inspect the project first

Find the project root. Check project instructions, `docs/agents/`, existing specs or tickets, `.scratch/`, and Git remotes. Look for `GLOSSARY.md`, `GLOSSARY-MAP.md`, legacy glossaries, and relevant `docs/adr/` entries. Read only what you need. Never echo credentials or URLs containing them.

Preserve confirmed conventions, including settings from Matt's original setup. A remote suggests a possible tracker. It doesn't establish the team's choice. When unclear, summarize what you found, recommend one option, and ask only what changes the configuration. Local Markdown often suits personal projects or projects without a remote. Reuse choices already made.

## Configure only what's needed

Read the templates that apply. Write specific, standalone project guidance that works without this plugin.

- **Specs and tickets.** Write `docs/agents/issue-tracker.md` using [local Markdown](references/issue-tracker-local.md), [GitHub](references/issue-tracker-github.md), or [GitLab](references/issue-tracker-gitlab.md). For other trackers, document the existing target, reads, publication, parent links, and blocking dependencies. Check remote ownership read-only when possible. Distinguish forks from upstream. Flag unverified connections.
- **Status.** Update `docs/agents/triage-labels.md` using the [status mapping](references/triage-labels.md). Preserve aliases. Even without triage, `to-spec` and `to-tickets` need to resolve `ready-for-agent`. Include just that role unless others are needed.
- **Domain.** Update `docs/agents/domain.md` from the [domain guide](references/domain.md). Link existing locations. Document multiple entry points only for distinct business contexts. Don't create empty glossaries, rename legacy files, or make architecture decisions for the team.

## Make the conventions discoverable

Start with the project instructions the host reads. Prefer `AGENTS.md` for Codex. Follow shared entry points and redirects. If only another host's file exists, establish how this host will find it without duplicating rules. Preview any proposed new entry point.

Under `## Agent skills` or an equivalent heading, merge one summary line and relative path per topic. Include the chosen tracker, actual ready label, and document locations. Update custom paths in place and keep the entry point in sync. Preserve other tools' configuration.

Preview the changes briefly. Stop for inspection-only requests. If the user explicitly requested writes with the specified choices, proceed. Otherwise confirm outstanding decisions. Reread before writing and preserve unrelated content and customizations. Leave equivalent wording and formatting alone. A repeat run with no semantic changes writes nothing.

Switching trackers changes future conventions only. Don't migrate history, change remotes, commit, or create or publish external issues, labels, or comments.

Trace each link from the entry point. Can the next session find a spec, its tickets, blockers, ready state, and domain documents? Use existing examples or trace paths without creating test tickets. Report written paths and unresolved checks, then stop.

Adapted from Matt Pocock's `setup-matt-pocock-skills`. See the [upstream license](THIRD_PARTY_NOTICES.txt).
