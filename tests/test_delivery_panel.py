import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] /
                       "plugins/grow-as-an-engineer/skills/review-before-delivery/scripts"))
import panel


class ReviewPanel(unittest.TestCase):
    def test_per_hunk(self):
        patch = ("diff --git a/x b/x\n@@ -1 +1 @@\n-old\n+<b>\n"
                 "@@ -20 +20 @@\n-a\n+b\n"
                 "diff --git a/y b/y\nBinary files a/y and b/y differ\n")
        html = panel.render(patch, "staged", ["first", "second", "<binary>"])
        self.assertEqual(html.count("</div><p>"), 3)
        self.assertLess(html.index("+&lt;b&gt;"), html.index("<p>first"))
        self.assertLess(html.index("<p>first"), html.index("@@ -20"))
        self.assertIn("<p>&lt;binary&gt;</p>", html)
        for notes in (["one"], ["one", "two", " "]):
            with self.assertRaises(ValueError):
                panel.render(patch, "staged", notes)

    def test_stale_notes(self):
        with tempfile.TemporaryDirectory() as tmp:
            def git(*args):
                subprocess.run(["git", *args], cwd=tmp, check=True, capture_output=True)
            git("init")
            file = Path(tmp) / "x"
            file.write_text("before")
            git("add", "x")
            cmd = [sys.executable, panel.__file__, "staged"]
            key = subprocess.check_output(cmd, cwd=tmp, text=True).splitlines()[0]
            notes = Path(tmp) / "notes.json"
            notes.write_text(json.dumps(dict(key=key, notes=["first"])))
            file.write_text("after")
            git("add", "x")
            p = subprocess.run([*cmd, notes], cwd=tmp, text=True, capture_output=True)
            self.assertNotEqual(p.returncode, 0)
            self.assertIn("Patch changed", p.stderr)
