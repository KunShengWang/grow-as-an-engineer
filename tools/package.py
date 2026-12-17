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
implement-with-learning
""".split()


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + chr(10), encoding="utf8")


EXTRAS = {
    "build-understanding": "references/handoff.md references/retrospective.md",
    "setup-grow-as-an-engineer": ("references/domain.md references/issue-tracker-github.md "
                                  "references/issue-tracker-gitlab.md references/issue-tracker-local.md "
                                  "references/triage-labels.md"),
    "develop-skill": "references/checks.md",
    "codebase-design": "DEEPENING.md DESIGN-IT-TWICE.md",
    "tdd": "mocking.md tests.md",
}
MATT = set(SKILLS) - {"build-understanding", "answer-clearly", "explain-engineering", "develop-skill"}


def build(target):
    target.mkdir(parents=True, exist_ok=False)
    plugin = target / NAME
    write_json(target / ".agents/plugins/marketplace.json", {
        "name": "grow-local", "interface": {"displayName": "Grow Local"},
        "plugins": [{"name": NAME, "source": {"source": "local", "path": "./" + NAME},
                     "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                     "category": "Developer Tools"}]
    })
    write_json(plugin / ".codex-plugin/plugin.json", {
        "name": NAME, "version": "0.1.0", "skills": "./skills/",
        "description": "在真实软件交付中理解工程判断，并逐步提升独立分析能力。",
        "interface": {"displayName": "Grow as an Engineer", "category": "Developer Tools"}
    })
    copyfile(ROOT / "tools/README-release.md", target / "README.md")
    copyfile(ROOT / "LICENSE", target / "LICENSE")
    for doc in ("CHANGELOG.md",):
        copyfile(ROOT / doc, target / doc)
    for file in ("licenses/Matt-Pocock.txt", "licenses/Superpowers.txt"):
        (plugin / file).parent.mkdir(exist_ok=True)
        copyfile(ROOT / file, plugin / file)
    for name in SKILLS:
        source = ROOT / "skills" / name
        files = ["SKILL.md", "agents/openai.yaml"]
        files += EXTRAS.get(name, "").split()
        if name in MATT:
            files.append("THIRD_PARTY_NOTICES.txt")
        for file in files:
            dest = plugin / "skills" / name / file
            dest.parent.mkdir(parents=True, exist_ok=True)
            copyfile(source / file, dest)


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
