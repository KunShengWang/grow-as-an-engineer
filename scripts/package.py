"""Build a local Codex marketplace into a new directory."""
import json
import re
from pathlib import Path
from shutil import copyfile
import sys

ROOT = Path(__file__).resolve().parents[1]
NAME = "grow-as-an-engineer"
SKILLS = """
ask-wsk setup-grow-as-an-engineer build-understanding grilling to-spec to-tickets
codebase-design tdd code-review explain-engineering answer-clearly develop-skill
implement-with-learning review-before-delivery
""".split()


SOURCE = ROOT / "plugins" / NAME


EXTRAS = {
    "review-before-delivery": "scripts/delivery.py scripts/panel.py",
    "build-understanding": "references/handoff.md references/retrospective.md",
    "setup-grow-as-an-engineer": ("references/domain.md references/issue-tracker-github.md "
                                  "references/issue-tracker-gitlab.md references/issue-tracker-local.md "
                                  "references/triage-labels.md"),
    "develop-skill": "references/checks.md",
    "codebase-design": "DEEPENING.md DESIGN-IT-TWICE.md",
    "tdd": "mocking.md tests.md",
}
MATT = set(SKILLS) - {"build-understanding", "answer-clearly", "explain-engineering",
                      "develop-skill", "review-before-delivery"}


def build(target):
    target.mkdir(parents=True, exist_ok=False)
    plugin = target / "plugins" / NAME
    market = Path(".agents/plugins/marketplace.json")
    manifest = Path(".codex-plugin/plugin.json")
    (target / market).parent.mkdir(parents=True)
    (plugin / manifest).parent.mkdir(parents=True)
    copyfile(ROOT / market, target / market)
    copyfile(SOURCE / manifest, plugin / manifest)
    entry = json.loads((target / market).read_bytes())["plugins"][0]
    metadata = json.loads((plugin / manifest).read_bytes())
    if (entry["name"] != NAME or entry["source"] != {"source": "local", "path": "./plugins/" + NAME}
            or metadata["name"] != NAME or metadata["skills"] != "./skills/"
            or metadata.get("hooks") != "./hooks/hooks.json"):
        raise ValueError("Plugin identity or path mismatch")
    copyfile(ROOT / "docs/README-release.md", target / "README.md")
    copyfile(ROOT / "LICENSE", target / "LICENSE")
    copyfile(ROOT / "CHANGELOG.md", target / "CHANGELOG.md")
    for file in ("licenses/Matt-Pocock.txt", "licenses/Superpowers.txt", "hooks/hooks.json"):
        (plugin / file).parent.mkdir(exist_ok=True)
        copyfile(SOURCE / file, plugin / file)
    for name in SKILLS:
        source = SOURCE / "skills" / name
        files = ["SKILL.md", "agents/openai.yaml"]
        files += EXTRAS.get(name, "").split()
        if name in MATT:
            files.append("THIRD_PARTY_NOTICES.txt")
        for file in files:
            dest = plugin / "skills" / name / file
            dest.parent.mkdir(parents=True, exist_ok=True)
            copyfile(source / file, dest)


    hooks = json.loads((plugin / metadata["hooks"]).read_bytes())["hooks"]
    helper = "skills/review-before-delivery/scripts/delivery.py"
    if set(hooks) != {"UserPromptSubmit", "Stop", "PreToolUse"} or not (plugin / helper).is_file():
        raise ValueError("Missing delivery helper or unexpected hook events")
    for event, groups in hooks.items():
        group, = groups
        command, = group["hooks"]
        matcher = "^Bash$" if event == "PreToolUse" else None
        if (group.get("matcher") != matcher or command["type"] != "command"
                or command["command"] != f'python3 "$PLUGIN_ROOT/{helper}" hook'):
            raise ValueError(f"Unexpected delivery hook for {event}")

    for path in (plugin / "skills").rglob("*.md"):
        content = path.read_text(encoding="utf8")
        if path.name == "SKILL.md" and not content.startswith("---\nname: " + path.parent.name + "\n"):
            raise ValueError(path)
        for link in re.findall(r"\]\(([^)]+)\)", content):
            if "://" not in link and not link.startswith("#"):
                ref = (path.parent / link.split("#")[0]).resolve()
                if not ref.is_relative_to(plugin.resolve()) or not ref.is_file():
                    raise ValueError((path, link))


if __name__ == "__main__":
    build(Path(sys.argv[1]).resolve())
