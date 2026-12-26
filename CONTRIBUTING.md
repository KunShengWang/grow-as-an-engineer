# Contributing

## Orca panel

Keep the root manifest and Codex plugin versions aligned. Add a task in `orca/panel.js` for every public skill. Provide a standalone prompt that works without hooks. Run `python scripts/package_orca.py` to check the catalog and create the local folder and ZIP under `dist/`. Run `orca plugin validate .` and `orca plugin check .` on the public checkout and the extracted folder. Test search, both modes and clipboard denial in a narrow panel. Publish the ZIP alongside the matching Git tag. Never put private development files in the public checkout.

Start with a real task. Describe what went wrong, what should happen instead, and how to tell whether your change helped. Replay the original case and check nearby behavior.

## Local installation

Open PowerShell at the repository root or in an extracted release directory containing `.agents` and `plugins`.

```powershell
codex plugin marketplace add (Get-Location).Path
codex plugin add grow-as-an-engineer@grow-local
codex plugin list
```

Local and GitHub installations share the `grow-local` name. Choose one source. To update a local installation, refresh the files in place and rerun `codex plugin add grow-as-an-engineer@grow-local`. A marketplace upgrade doesn't fetch local files.

## Switch versions

Check `codex plugin marketplace list` and note your current source. Confirm the destination is available before changing it. If you pinned v0.1.0, a normal upgrade stays on that tag. To follow the default branch, switch sources as follows.

```sh
codex plugin remove grow-as-an-engineer@grow-local
codex plugin marketplace remove grow-local
codex plugin marketplace add KunShengWang/grow-as-an-engineer
codex plugin add grow-as-an-engineer@grow-local
codex plugin list
```

For a fixed version or rollback, append `--ref v0.1.1` or the desired published tag to the marketplace add command. To switch to local files, replace the last three steps with the local installation steps. Keep personal skills and project notes in place. If an upgrade fails, check the source and version before removing a working installation.

## Repository layout

- `.agents/plugins/marketplace.json` points Codex to the plugin.
- [plugins/grow-as-an-engineer/](plugins/grow-as-an-engineer/) is the single source for installation and packaging. Keep the manifest in `.codex-plugin/`, each skill in `skills/<name>/`, and licenses in `licenses/`.
- `scripts/` builds and verifies the package. `tests/` exercises installation and upgrades.
- `docs/README-release.md` ships with the standalone package.

Keep public instructions, metadata, and commit messages in English. Update [English](README.md) and [Simplified Chinese](README.zh-CN.md) together. Leave generated packages, private conversations, and personal notes out of commits.

## Verification

Use Python 3.11, Git, and Codex CLI. Choose a new output directory for each build.

```sh
python scripts/package.py .scratch/package-check
python scripts/verify.py .scratch/package-check
python scripts/verify.py plugins/grow-as-an-engineer
python -B -m unittest discover -s tests -v
python tests/lifecycle.py
python tests/git_marketplace.py
```

Update the package file list when adding files. Check all entry points, references, descriptions, and invocation policies. Both lifecycle tests run with a temporary `CODEX_HOME`. The first checks local installation, hook discovery and user file preservation. The second maps the Git URL to a temporary repository to test CLI and app-server upgrades, repeated updates, rollback, and removal. A forced refresh should find every skill in the package list. Ordinary reads may return cached results.

Test delivery in a disposable repository with a local bare remote. Include an outgoing commit and a partially staged file. Verify that the preview distinguishes them and excludes unstaged work. Review the three plugin hooks before trusting them. Use only one hook source. Check that a follow-up question invalidates the approval request and that a changed snapshot stops delivery.

Discovery alone doesn't prove model behavior. Test actual calls on sanitized examples. Record the input, expected behavior, observations, and limitations. Before a release, update the plugin version, changelog, and release notes. After publishing, check the real Git source.

## Commits

Use Conventional Commits. Keep each commit focused and explain why the change matters. For example, `fix(tdd): distinguish duplicate saves from database failures`. Mark incompatible changes with `BREAKING CHANGE:` in the body or footer.

## Attribution

Preserve source information, license terms, and required notices. Keep directly reused material intact. Document adaptations and rerun the affected checks. Publish examples only with authorization and sensitive details removed.

The [MIT License](LICENSE) covers original work. See the [upstream licenses](plugins/grow-as-an-engineer/licenses/) and individual `THIRD_PARTY_NOTICES.txt` files for third-party material.
