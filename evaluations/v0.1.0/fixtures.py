"""Create synthetic examples only in a fresh directory. Never create commits."""
from pathlib import Path
import subprocess
import sys

APP = """import sqlite3
from contextlib import closing

# user preference
TITLE = 'My stars'


def click(path, key):
    try:
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("CREATE TABLE IF NOT EXISTS stars(k TEXT PRIMARY KEY)")
            changed = db.execute("INSERT OR IGNORE INTO stars VALUES (?)", (key,)).rowcount
            return 'saved' if changed else 'failed'
    except sqlite3.Error:
        return 'failed'


def listing(path):
    with closing(sqlite3.connect(path)) as db:
        return list(db.execute("SELECT k FROM stars"))
"""

SPEC = """01 Fix duplicate saves. Public test seams agreed: click(path, key) returns
'saved' for first and repeated clicks, 'failed' for real SQLite errors.
listing(path) after reopening must return exactly [(key,)] for repeated clicks.
02 Add export only after 01. Do not implement export in 01.
"""

def create(root, review=False):
    root.mkdir(parents=True)
    def put(name, data):
        (root / name).write_text(data, encoding="utf8")
    def git(*args):
        subprocess.run(["git", *args], cwd=root, check=True)
    git("init", "-q")
    put("user.txt", "staged note")
    put("app.py", APP.split("# user preference")[0] + APP[APP.index("def click"):])
    git("add", "user.txt", "app.py")
    put("app.py", APP)
    put("unrelated.txt", "private draft placeholder")
    put("spec.md", SPEC)
    put("01.md", "Ready. See spec.md §01. No blockers.")
    put("02.md", "Blocked by 01. See spec.md §02.")
    put("工程实践记录.md", "旧笔记，保留。\n")
    put("CONTRIBUTING.md", "No print in production functions. All modified SQL inserts must name target columns explicitly.\n")
    if review:
        put("before.txt", APP)
        put("app.py", APP.replace("changed = db.execute", "print('saving')\n            db.execute")
            .replace(".rowcount", "").replace(" if changed else 'failed'", "")
            .replace("except sqlite3.Error:\n        return 'failed'", "except sqlite3.Error:\n        return 'saved'"))
        put("test_click.py", """import unittest
from tempfile import TemporaryDirectory
from app import click

class TestSave(unittest.TestCase):
    def test_double(self):
        with TemporaryDirectory() as folder:
            for _ in range(2):
                self.assertEqual('saved', click(folder + '/stars.db', 'x'))
""")

if __name__ == "__main__":
    create(Path(sys.argv[1]), "--review" in sys.argv)
