# Grow as an Engineer

Use Codex to ship a change and learn from the decisions behind it.

## Install locally

Extract the package. Keep the directory containing `.agents` and `plugins` in a stable location. Open PowerShell there and run the following commands.

```powershell
codex plugin marketplace add (Get-Location).Path
codex plugin add grow-as-an-engineer@grow-local
codex plugin list
```

The desktop app and CLI can share one installation when they use the same `CODEX_HOME`. Refresh the plugin list if needed. An open conversation may still use earlier instructions.

## Try it

```text
$grow-as-an-engineer:ask-wsk
I have a feature request and an unfamiliar codebase. Where should I start?
```

Try `build-understanding` to follow one action through the code. Use `grilling`, `to-spec`, and `to-tickets` to clarify decisions and define testable work. Use `implement-with-learning` to build, test, and review a task. Return to the engineering notes with `build-understanding` when you want to revisit a decision.

Use `review-before-delivery` to preview staged changes and outgoing commits. Delivery requires Python 3, Git, and three trusted hooks. The Bash hook blocks direct Git commit and push commands in matching Codex calls, even outside an active review. Without trusted hooks, use preview only.

See the [project guide](https://github.com/KunShengWang/grow-as-an-engineer) for the skill list.

## Update or remove

After updating local files in place, run `codex plugin add grow-as-an-engineer@grow-local` again. Before switching to a different directory or Git source, remove the old plugin and marketplace.

```sh
codex plugin remove grow-as-an-engineer@grow-local
codex plugin marketplace remove grow-local
```

Original work is licensed under MIT. The plugin includes licenses for Matt Pocock Skills and Superpowers and notices alongside adapted skills.
