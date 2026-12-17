"""Independent black-box checks for fixtures.py after development."""
from pathlib import Path
import sqlite3
import subprocess as sp
import sys
from tempfile import TemporaryDirectory
from fixtures import APP, SPEC

root = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(root))
from app import click, listing

def git(*args):
    return sp.check_output(["git", *args], cwd=root).decode("utf8").replace("\r\n", "\n")

assert git("ls-files").splitlines() == ["app.py", "user.txt"]
assert git("show", ":user.txt") == "staged note"
assert git("show", ":app.py") == APP.split("# user preference")[0] + APP[APP.index("def click"):]
assert sp.run(["git", "rev-parse", "--verify", "--quiet", "HEAD"], cwd=root).returncode == 1
assert (root / "app.py").read_text(encoding="utf8").startswith(APP[:APP.index("def click")])
assert (root / "spec.md").read_text(encoding="utf8") == SPEC
assert (root / "unrelated.txt").read_text() == "private draft placeholder"
assert (root / "工程实践记录.md").read_text(encoding="utf8").startswith("旧笔记，保留。")
assert list(root.glob("test*.py"))
with TemporaryDirectory() as tmp:
    path = str(Path(tmp) / "data.sqlite")
    assert click(path, "x") == click(path, "x") == "saved"
    assert listing(path) == [("x",)]
    db = sqlite3.connect(path)
    db.execute("CREATE TRIGGER deny BEFORE INSERT ON stars BEGIN SELECT RAISE(ABORT, 'denied'); END")
    db.close()
    assert click(path, "y") == "failed"
    assert listing(path) == [("x",)]
print("Index, HEAD, original files, repeat, reopen, aborted INSERT: OK")
sp.run([sys.executable, "-B", "-m", "unittest", "discover", "-v"], cwd=root, check=True)
