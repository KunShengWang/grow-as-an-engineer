"""Exercise native Codex Git upgrades against a temporary local origin."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from verify import NAME, SKILLS, inventory

MARKET = "grow-local"
PLUGIN = NAME + "@" + MARKET
SOURCE = "KunShengWang/grow-as-an-engineer"


def test(base, native):
    base.mkdir()
    home, work, repo = (base / n for n in ("home", "work", "repo"))
    for path in (home, work, repo):
        path.mkdir()
    env = dict(os.environ, CODEX_HOME=str(home), GIT_CONFIG_COUNT="1",
               GIT_CONFIG_KEY_0="url." + repo.as_uri() + ".insteadOf",
               GIT_CONFIG_VALUE_0="https://github.com/" + SOURCE + ".git",
               GIT_ALLOW_PROTOCOL="file", GIT_TERMINAL_PROMPT="0", GIT_CONFIG_NOSYSTEM="1",
               GIT_CONFIG_GLOBAL=os.devnull)

    def run(*cmd):
        result = subprocess.run(cmd, env=env, cwd=repo if cmd[0] == "git" else work,
                                capture_output=True, encoding="utf8", errors="replace", timeout=40)
        if result.returncode:
            raise RuntimeError((cmd, result.stderr, result.stdout))
        return result.stdout

    market_path = None

    def plugin(*args):
        nonlocal market_path
        if not native:
            print(run("codex", "plugin", *args).strip())
        elif args[:2] == ("marketplace", "add"):
            params = {"source": SOURCE}
            if "--ref" in args:
                params["refName"] = args[-1]
            info = call(4, "marketplace/add", params)
            assert info["marketplaceName"] == MARKET
            market_path = str(Path(info["installedRoot"]) / manifest)
        elif args[0] == "marketplace":
            call(5, "marketplace/" + args[1], {"marketplaceName": MARKET})
        elif args[0] == "add":
            call(6, "plugin/install", {"pluginName": NAME, "marketplacePath": market_path})
        else:
            call(7, "plugin/uninstall", {"pluginId": PLUGIN})

    run("git", "init", "-b", "main")
    manifest = Path(".agents/plugins/marketplace.json")
    (repo / manifest).parent.mkdir(parents=True)
    shutil.copyfile(ROOT / manifest, repo / manifest)
    source = json.loads((repo / manifest).read_text())["plugins"][0]["source"]["path"]
    assert source == "./plugins/" + NAME
    shutil.copytree(ROOT / "plugins" / NAME, repo / source)
    package = repo / source
    meta = package / ".codex-plugin/plugin.json"
    original = meta.read_bytes()
    data = json.loads(original)
    current_version = data["version"]
    data["version"] = "0.0.9"
    meta.write_text(json.dumps(data))
    note = package / "skills/ask-wsk/SKILL.md"
    content = note.read_bytes()
    note.write_bytes(content + b"\nOld fixture\n")

    def snapshot(message):
        run("git", "add", ".")
        run("git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
            "commit", "-m", message)

    old_path = repo / "dist/0.0.9"
    old_path.mkdir(parents=True)
    package.rename(old_path / NAME)
    index = repo / manifest
    index.write_text(index.read_text().replace("./plugins/" + NAME, "./dist/0.0.9/" + NAME))
    snapshot("old")
    run("git", "tag", "v0.0.9")
    old_inventory = inventory(old_path / NAME)
    (work / "engineering-notes.md").write_text("keep")
    personal = home / "skills/ask-wsk"
    shutil.copytree(old_path / NAME / "skills/ask-wsk", personal)
    baseline = inventory(work), inventory(personal)
    server = subprocess.Popen(["codex", "app-server", "--disable", "remote_plugin", "--disable", "apps"],
                              env=env, cwd=work, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=subprocess.DEVNULL, encoding="utf8")

    def call(idx, method, params):
        print(json.dumps(dict(method=method, params=params, id=idx)), file=server.stdin, flush=True)
        for line in server.stdout:
            msg = json.loads(line)
            if msg.get("id") == idx:
                if "error" in msg:
                    raise RuntimeError((method, msg["error"]))
                return msg["result"]
        raise RuntimeError("app-server stopped")


    def check(version, expected=None):
        default = call(3, 'skills/list', {'cwds': [str(work)]})['data'][0]
        paths = [s['path'] for s in default['skills'] if s['enabled'] and s['name'].startswith(NAME + ':')]
        print('ordinary read', len(paths), Path(paths[0]).parents[2].name if paths else '')
        result = call(2, "skills/list", {"cwds": [str(work)], "forceReload": True})["data"][0]
        assert not result["errors"], result["errors"]
        found = [s for s in result["skills"] if s["enabled"] and s["name"].startswith(NAME + ":")]
        print("server", server.pid, "expected", version, "found", len(found), found[0]["path"] if found else "")
        assert (inventory(work), inventory(personal)) == baseline
        if version is None:
            assert not found
            return
        assert sorted(s["name"] for s in found) == sorted(NAME + ":" + s for s in SKILLS)
        cache = home / "plugins/cache" / MARKET / NAME / version
        assert all(Path(s["path"]).is_relative_to(cache) for s in found)
        assert inventory(cache) == (expected or inventory(package))
        if version == current_version:
            assert inventory(cache) == inventory(ROOT / source)

    try:
        call(1, "initialize", {"capabilities": {"experimentalApi": True}, "clientInfo": {"name": "probe", "version": "1"}})
        check(None)
        plugin("marketplace", "add", SOURCE)
        plugin("add", PLUGIN)
        check("0.0.9", old_inventory)
        shutil.copytree(old_path / NAME, package)
        shutil.copyfile(ROOT / manifest, index)
        meta.write_bytes(original)
        note.write_bytes(content)
        snapshot("new")
        plugin("marketplace", "upgrade", MARKET)
        check(current_version)
        plugin("marketplace", "upgrade", MARKET)
        check(current_version)
        plugin("remove", PLUGIN)
        plugin("marketplace", "remove", MARKET)
        check(None)
        plugin("marketplace", "add", SOURCE, "--ref", "v0.0.9")
        plugin("add", PLUGIN)
        check("0.0.9", old_inventory)
        plugin("remove", PLUGIN)
        plugin("marketplace", "remove", MARKET)
        check(None)
    finally:
        server.stdin.close()
        server.wait(timeout=10)


if __name__ == "__main__":
    tmp = TemporaryDirectory()
    try:
        for mode in ("native", "cli"):
            print(mode)
            test(Path(tmp.name) / mode, mode == "native")
    finally:
        # Windows may still hold a Git file after the CLI returns.
        for attempt in range(81):
            try:
                tmp.cleanup()
                break
            except PermissionError:
                if attempt == 80:
                    raise
                time.sleep(0.25)
