"""Create a fresh local-only project for desktop trials and integration tests."""
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/grow-as-an-engineer"
SKILL = Path("skills/review-before-delivery/scripts/delivery.py")


def isolated_env():
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    return dict(env, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
                GIT_ALLOW_PROTOCOL="file")


def fixture(base, helper):
    base.mkdir(parents=True, exist_ok=False)
    repo = base / "project"
    repo.mkdir()

    def git(*args):
        subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True,
                       env=isolated_env())

    git("init", "-b", "main")
    git("config", "user.name", "Review Trial")
    git("config", "user.email", "trial@example.invalid")
    git("init", "--bare", "-b", "main", str(base / "remote.git"))
    git("remote", "add", "origin", str(base / "remote.git"))
    source = repo / "favorites.py"
    source.write_text("def save(items, item):\n    items.append(item)\n")
    git("add", "favorites.py")
    git("commit", "-m", "Add favorites")
    git("push", "-u", "origin", "main")
    (repo / "README.md").write_text("Saving the same item twice should keep one favorite.\n")
    git("add", "README.md")
    git("commit", "-m", "Document duplicate saves")
    staged = "def save(items, item):\n    if item not in items:\n        items.append(item)\n"
    source.write_text(staged)
    git("add", "favorites.py")
    source.write_text(staged + "    return len(items)\n")
    (repo / "notes.txt").write_text("Should the caller see the count?\n")
    config = json.loads((PLUGIN / "hooks/hooks.json").read_text())
    for groups in config["hooks"].values():
        groups[0]["hooks"][0]["command"] = "python3 " + shlex.quote(str(helper)) + " hook"
    settings = repo / ".codex"
    settings.mkdir()
    (settings / "hooks.json").write_text(json.dumps(config, indent=2) + "\n")
    with (repo / ".git/info/exclude").open("a") as exclude:
        exclude.write("\n/.codex/\n")
    return repo


if __name__ == "__main__":
    home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
    print(fixture(Path(sys.argv[1]).resolve(), (home / SKILL).resolve(strict=True)))
