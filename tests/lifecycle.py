"""Offline Codex CLI install/upgrade/restore checks in a NEW home only."""
from pathlib import Path
import json
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from verify import inventory, verify, NAME, SKILLS

def test(base):
    home = base / "home"
    work = base / "project"
    home.mkdir()
    work.mkdir()
    env = dict(os.environ, CODEX_HOME=str(home))
    def cli(*args):
        return subprocess.run(["codex", *args], env=env, cwd=work, capture_output=True,
                              encoding="utf8", errors="replace", check=True).stdout

    print(cli("--version").strip())
    def listed():
        server = subprocess.Popen(["codex", "app-server", "--disable", "remote_plugin", "--disable", "apps"],
                                  env=env, cwd=work, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL, encoding="utf8")
        try:
            for idx, (method, params) in enumerate([
                ("initialize", {"clientInfo": {"name": "probe", "version": "1"},
                                "capabilities": {"experimentalApi": True}}),
                ("hooks/list", {"cwds": [str(work)]}),
                ("skills/list", {"cwds": [str(work)], "forceReload": True})
            ], 1):
                print(json.dumps(dict(method=method, params=params, id=idx)), file=server.stdin, flush=True)
                for line in server.stdout:
                    msg = json.loads(line)
                    if msg.get("id") == idx:
                        result = msg["result"]
                        break
                if method == "hooks/list":
                    hooks = result["data"][0]
                    assert not hooks["errors"], hooks
                    events = [h["eventName"] for h in hooks["hooks"]
                              if h["pluginId"] == plugin and h["enabled"]]
            data = result["data"][0]
            assert not data["errors"], data["errors"]
            found = [s for s in data["skills"] if s["enabled"] and s["name"].startswith(NAME + ":")]
            assert sorted(events) == (["preToolUse", "stop", "userPromptSubmit"] if found else []), hooks
            return found
        finally:
            server.stdin.close()
            try:
                server.wait(timeout=5)
            except subprocess.TimeoutExpired:
                server.terminate()
                server.wait(timeout=5)

    release = ROOT
    previous = base / "fixture"
    from package import build
    build(previous)
    manifest = previous / "plugins" / NAME / ".codex-plugin/plugin.json"
    doc = json.loads(manifest.read_text(encoding="utf8"))
    current_version = doc["version"]
    doc["version"] = "0.0.9"
    manifest.write_text(json.dumps(doc), encoding="utf8")
    plugin = NAME + "@grow-local"
    def install(path, version):
        cli("plugin", "marketplace", "add", str(path))
        cli("plugin", "add", plugin)
        assert NAME in cli("plugin", "list")
        found = listed()
        assert sorted(s["name"] for s in found) == sorted(NAME + ":" + s for s in SKILLS)
        assert all(version in Path(s["path"]).parts for s in found)
        cache = home / "plugins/cache/grow-local" / NAME / version
        assert inventory(cache) == inventory(path / "plugins" / NAME)
        if version == current_version:
            verify(cache)
            for skill in found:
                assert skill["description"].strip()
                text = json.dumps(skill.get("interface"), ensure_ascii=False) + skill["description"]
                assert not any("\u4e00" <= c <= "\u9fff" for c in text), skill["name"]
        print(version, len(found), "discovered, cache matches")

    def remove():
        cli("plugin", "remove", plugin)
        cli("plugin", "marketplace", "remove", "grow-local")
        assert not listed()
        assert not any((home / "plugins/cache/grow-local").rglob("SKILL.md"))
        print("removed, 0 entries")

    install(release, current_version)
    personal = home / "skills/ask-wsk"
    shutil.copytree(ROOT / "plugins" / NAME / "skills/ask-wsk", personal)
    for name in ("spec.md", "engineering-notes.md"):
        (work / name).write_text("keep", encoding="utf8")
    other = base / "other"
    marketplace = other / ".agents/plugins/marketplace.json"
    marketplace.parent.mkdir(parents=True)
    info = json.loads((release / ".agents/plugins/marketplace.json").read_text())
    info["name"] = "other"
    info["plugins"][0]["name"] = "sample"
    info["plugins"][0]["source"]["path"] = "./sample"
    marketplace.write_text(json.dumps(info))
    doc["name"] = "sample"
    doc.pop("hooks", None)
    target = other / "sample/.codex-plugin/plugin.json"
    target.parent.mkdir(parents=True)
    target.write_text(json.dumps(doc))
    shutil.copytree(personal, other / "sample/skills/ask-wsk")
    cli("plugin", "marketplace", "add", str(other))
    cli("plugin", "add", "sample@other")
    def preserved():
        return [inventory(d) for d in (personal, work, home / "plugins/cache/other")]
    original = preserved()
    assert all(original)
    for path, version in [(previous, "0.0.9"), (release, current_version), (previous, "0.0.9"), (release, current_version)]:
        remove()
        assert preserved() == original and "sample" in cli("plugin", "list")
        install(path, version)
    remove()
    assert preserved() == original
    print("personal skill, separate plugin and project files unchanged")


if __name__ == "__main__":
    import time
    tmp = tempfile.TemporaryDirectory()
    try:
        test(Path(tmp.name))
    finally:
        # On Windows a child process can briefly retain the working directory.
        for attempt in range(81):
            try:
                tmp.cleanup()
                break
            except PermissionError:
                if attempt == 80:
                    raise
                time.sleep(0.25)
