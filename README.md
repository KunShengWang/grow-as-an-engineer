# Grow as an Engineer

**English** · [简体中文](README.zh-CN.md)

**Ship faster with AI and learn from the work you ship.**

Grow as an Engineer gives you 14 engineering skills in Codex and a searchable prompt panel in [Orca](#install-in-orca). Use it to trace a feature through an unfamiliar codebase, work out what a requirement means, or understand why a particular fix works.

[Quick start](#quick-start) · [Choose a skill](#choose-a-skill) · [Update or uninstall](#update-or-uninstall)

## Why I built this

When I used to track down a bug, I'd make a guess, look for evidence, change the code, and run the tests. Getting it wrong a few times taught me where to look first next time.

Now I can hand a task to an agent and come back to a patch and “all tests passed.” The work goes faster, but the most useful part of the process can become a black box. If a teammate asks why we chose this design, or the next requirement changes slightly, I might still struggle to explain it.

I wanted to keep that speed and learn from the decisions along the way. So when a piece of evidence changes the plan, Codex explains it in a short progress update and keeps the useful details in `engineering-notes.md`. It reuses existing project notes, including the Chinese file from v0.1.0. You can keep working and come back to the decision later.

## What can one bug teach you?

Someone clicks **Save** twice. The second click reports a failure. When they reopen the app, the article is still in their saved list.

**Start with the meaning of the second click.** Does the button toggle the saved state, or does the request mean “make sure this article is saved”? The answer changes both the code and the test.

**Look at what the database tells you.** Suppose the request means “make sure it's saved.” The database prevents duplicates, so the second request inserts zero rows. The application uses the number of rows inserted to decide whether the save succeeded. That's where it goes wrong.

> Save the same article twice. Both requests should succeed, and reopening the database should show one record. Then make the database fail to open. That request should still fail. The second test catches a tempting fix that treats every error as “already saved.”

**Carry the question forward.** When someone subscribes twice, what counts as success? Creating a new subscription on this request, or leaving the user subscribed?

That's a question you can take to your next project.

## Quick start

### Install in Orca

1. In **Plugins → Install plugin → Git URL**, paste `https://github.com/KunShengWang/grow-as-an-engineer`. Orca picks the latest version tag. To pin this release, append `#v0.3.0`.
2. Review and enable **Grow as an Engineer**. For offline installation, extract the [Orca ZIP](https://github.com/KunShengWang/grow-as-an-engineer/releases/download/v0.3.0/grow-as-an-engineer-orca-v0.3.0.zip) and select the folder containing `orca-plugin.json` under **Local folder**.
3. Open the **Grow as an Engineer** sidebar panel. Search for a task, select it, then copy the text into your agent and add your question. If clipboard access is blocked, use Ctrl+C or Cmd+C on the selected text.

**Any agent** provides standalone prompts. **Codex skill** includes the qualified invocation and requires the [Codex installation](#install-in-codex) on the machine running Codex. Orca 1.4.322 [reserves the skills field](https://github.com/stablyai/orca/blob/v1.4.322/docs/reference/plugin-manifest.md). The panel does not register native skills, run Git hooks, or send commands. It requests no host capabilities. Use Orca's plugin manager to update or remove the panel separately from Codex.

### Install in Codex

**Desktop app** — If your Plugins view supports custom marketplaces, add `KunShengWang/grow-as-an-engineer` and install **Grow as an Engineer** from `grow-local`. Otherwise use the terminal commands below.

**CLI** — Run these commands once if the app and CLI share the same `CODEX_HOME`.

```sh
codex plugin marketplace add KunShengWang/grow-as-an-engineer
codex plugin add grow-as-an-engineer@grow-local
```

Pinned to a tag with `--ref`? See [Switch versions](CONTRIBUTING.md#switch-versions). You can also [install from a local checkout](CONTRIBUTING.md#local-installation).

### Try it on your project

Pick one feature you've been meaning to understand. Replace “Save” with the action your users take.

```text
$grow-as-an-engineer:build-understanding
Trace what happens from the moment I click Save to the database write
and the UI update. Show me the code and flag what needs a runtime check.
Don't change anything yet.
```

In v0.1.2, `build-understanding` follows one example and explains how each step leads to the next. If you lose the thread, ask about the exact step that puzzled you.

> The second click inserted zero rows. How can I tell whether the article was already saved or the write failed?

Already have a task? Start there.

```text
$grow-as-an-engineer:implement-with-learning
Fix the false failure on repeated saves described in spec.md.
Explain key decisions as you go and keep the evidence in the project notes.
```

Later, pick up the notes in a fresh conversation.

```text
$grow-as-an-engineer:build-understanding
Use the engineering notes and tests to walk me through the diagnosis.
If the second click were supposed to remove the article, which assumptions
and tests would need to change?
```

## Choose a skill

Start anywhere. If you're unsure, tell `$grow-as-an-engineer:ask-wsk` what you have and what you want next. It recommends a step and leaves the choice to you.

| I want to… | Use |
| --- | --- |
| Choose the next step | [ask-wsk](plugins/grow-as-an-engineer/skills/ask-wsk/SKILL.md) |
| Configure tickets, labels, and domain docs | [setup-grow-as-an-engineer](plugins/grow-as-an-engineer/skills/setup-grow-as-an-engineer/SKILL.md) |
| Understand a system, trace a change, or revisit a decision | [build-understanding](plugins/grow-as-an-engineer/skills/build-understanding/SKILL.md) |
| Resolve open questions, write a spec, and split it into testable tasks | [grilling](plugins/grow-as-an-engineer/skills/grilling/SKILL.md) · [to-spec](plugins/grow-as-an-engineer/skills/to-spec/SKILL.md) · [to-tickets](plugins/grow-as-an-engineer/skills/to-tickets/SKILL.md) |
| Build, test, and review a change while learning from it, then commit it myself | [implement-with-learning](plugins/grow-as-an-engineer/skills/implement-with-learning/SKILL.md) |
| Review staged changes, outgoing commits and exclusions before delivery | [review-before-delivery](plugins/grow-as-an-engineer/skills/review-before-delivery/SKILL.md) |
| Explore a design, drive a change with tests, or check a patch against the spec | [codebase-design](plugins/grow-as-an-engineer/skills/codebase-design/SKILL.md) · [tdd](plugins/grow-as-an-engineer/skills/tdd/SKILL.md) · [code-review](plugins/grow-as-an-engineer/skills/code-review/SKILL.md) |
| Understand an engineering trade-off or get a clearer answer | [explain-engineering](plugins/grow-as-an-engineer/skills/explain-engineering/SKILL.md) · [answer-clearly](plugins/grow-as-an-engineer/skills/answer-clearly/SKILL.md) |
| Turn a repeatable method into a skill | [develop-skill](plugins/grow-as-an-engineer/skills/develop-skill/SKILL.md) |

### Review before delivery

```text
$grow-as-an-engineer:review-before-delivery
Preview only. What would I commit, and which earlier commits would also go to origin/main?
```

If you staged only part of a file, only that part goes into the new commit. The preview lists unstaged edits and untracked files separately. Delivery requires Git, `python3` and three trusted [plugin hooks](plugins/grow-as-an-engineer/hooks/hooks.json). Without trust, use preview only.

**Before trusting the hooks**, note that the Bash hook blocks matching direct Git commit and push commands in Codex even outside a review. It covers only matching calls. To proceed, reply with the exact Chinese confirmation phrase shown in the report as your next message in the same conversation. Review again after 30 minutes or a change in repository state.

## Update or uninstall

For an installation tracking the default branch, run `codex plugin marketplace upgrade grow-local`. Check the version with `codex plugin list`. An open conversation may retain earlier instructions. Refresh the plugin list first, then start a new conversation if needed.

Run `codex plugin remove grow-as-an-engineer@grow-local` to uninstall. If you no longer need the marketplace, run `codex plugin marketplace remove grow-local`.

The skill instructions are in English. You can ask questions in your own language. We tested installation, upgrades, rollback, removal, and discovery of all 14 skills in isolated environments on macOS for v0.2.0. Earlier testing covered Windows for v0.1.1. Automatic refresh in an open desktop conversation, model selection between identically named skills, and a full project walkthrough are still open checks. See [Contributing](CONTRIBUTING.md).

## Standing on the shoulders of giants

- [Matt Pocock Skills 1.3.2](https://github.com/mattpocock/skills/tree/26fa27ad68141638ee4bc87a99b37dbca79a13da) showed us how a skill can teach a method and still leave the developer in control. We kept `codebase-design` intact, adapted the interview, spec, ticketing, TDD, and review workflows, and added explanations and notes during implementation.
- [Superpowers 7.1.0](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) inspired how we test skills. Start with a real failure, change the instructions, then replay the case.

Everything you need ships with the plugin. Original work is available under the [MIT License](LICENSE). See each skill's `THIRD_PARTY_NOTICES.txt` and the [upstream licenses](plugins/grow-as-an-engineer/licenses/) for attribution.
