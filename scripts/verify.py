"""Check a built marketplace or an installed plugin against local source."""
import hashlib
from pathlib import Path
import sys
import tempfile
from package import build, NAME, SKILLS


def inventory(root):
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob("*") if p.is_file()}


def verify(root):
    with tempfile.TemporaryDirectory() as tmp:
        expected = Path(tmp) / "market"
        build(expected)
        if (root / ".codex-plugin").is_dir():
            expected = expected / "plugins" / NAME
        a, b = inventory(expected), inventory(root)
        delta = [k for k in a.keys() | b.keys() if a.get(k) != b.get(k)]
        if delta:
            raise ValueError(sorted(delta))
        print(f"{len(SKILLS)} skills, {len(b)} files match")


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
