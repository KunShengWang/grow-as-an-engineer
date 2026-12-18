"""Render a local annotated Git patch. Never invoke a delivery operation."""
import argparse
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re
import subprocess
import tempfile


def sections(patch):
    for file in re.split(r"(?m)(?=^diff --git )", patch):
        if not file:
            continue
        header, *parts = re.split(r"(?m)(?=^@@ )", file)
        yield header, parts or [""]


def collect(scope):
    common = ["--no-color", "--no-ext-diff", "--no-textconv", "-M", "--src-prefix=a/", "--dst-prefix=b/"]
    if scope in ("staged", "unstaged"):
        args = ["diff", *common]
        if scope == "staged":
            args.append("--cached")
    else:
        if not re.fullmatch("[0-9a-f]{40}|[0-9a-f]{64}", scope):
            raise ValueError("Expected staged, unstaged or a full commit ID")
        args = ["show", "--format=", "--diff-merges=first-parent", *common, scope]
    raw = subprocess.check_output(["git", "-c", "core.quotePath=false", *args, "--"])
    if not raw:
        raise ValueError("No patch for " + scope)
    return raw.decode("utf8", "backslashreplace")


STYLE = """
:root{color-scheme:light dark;--edge:light-dark(#d9dfe3,#42494f)}
body{font:14px/1.6 system-ui;margin:0 auto;padding:12px;max-width:1050px;overflow-wrap:anywhere}
header{position:sticky;top:0;background:Canvas;padding:8px 0;border-bottom:1px solid var(--edge)}
button,select{color:inherit;background:Canvas;border:1px solid var(--edge);padding:6px;border-radius:5px;max-width:100%}
summary,button{cursor:pointer}summary{font-weight:550;padding:12px 0}
details{border-bottom:1px solid var(--edge)}
details>div{max-height:48vh;overflow:auto}
code{font:12px/1.65 ui-monospace,monospace;display:grid;grid-template-columns:9ch 1fr;white-space:pre-wrap;overflow-wrap:anywhere}
code:before{content:attr(data-line);opacity:.65;text-align:right;padding-right:1ch}
.add{background:light-dark(#e4f7eb,#133a29)}.del{background:light-dark(#ffebe9,#522729)}
.meta{background:light-dark(#eef2f7,#293340)}
p{margin:10px 0 18px;padding:0 10px;border-left:3px solid light-dark(#2375a5,#73bee9)}
"""


def lines(block):
    old = new = 0
    for line in block.splitlines():
        match = re.match(r"@@ -(\d+).*? \+(\d+)", line)
        kind, numbers = "meta", ""
        if match:
            old, new = map(int, match.groups())
        elif (old or new) and line.startswith(("+", "-", " ")):
            kind = {"+": "add", "-": "del", " ": "ctx"}[line[0]]
            numbers = f"{old if kind != 'add' else '':>4} {new if kind != 'del' else '':>4}"
            old += kind != "add"
            new += kind != "del"
        yield f'<code class="{kind}" data-line="{numbers}">{escape(line)}</code>'


def render(patch, scope, notes):
    files = list(sections(patch))
    count = sum(len(parts) for _, parts in files)
    if len(notes) != count or not all(isinstance(n, str) and n.strip() for n in notes):
        raise ValueError(f"Expected {count} nonempty notes, got {len(notes)}")
    options, body = [], []
    explanations = iter(notes)
    for i, (header, parts) in enumerate(files):
        title = escape(header.splitlines()[0].split(" b/", 1)[-1])
        options.append(f'<option value="{i}">{title}</option>')
        body.append(f'<details open><summary>{title}</summary>')
        for j, part in enumerate(parts):
            block = (header if not j else "") + part
            body.extend(["<div>", *lines(block), "</div>", f"<p>{escape(next(explanations))}</p>"])
        body.append("</details>")
    return f"""<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Git · {escape(scope)}</title><style>{STYLE}</style>
<header><strong>{escape(scope)}</strong> · {len(files)} 文件 · {count} 段
<button onclick="const expand=!!this.dataset.fold; for(const d of document.querySelectorAll('details'))d.open=expand;this.dataset.fold=expand?'':'1';this.textContent=expand?'全部折叠':'全部展开'">全部折叠</button>
<select aria-label="跳转到文件" onchange="const d=document.querySelectorAll('details')[this.value];if(d){{d.open=true;d.scrollIntoView();scrollBy(0,-this.parentNode.offsetHeight)}}"><option value="">选择文件</option>{''.join(options)}</select></header>
{''.join(body)}"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("scope")
    parser.add_argument("notes", nargs="?", type=Path)
    args = parser.parse_args()
    patch = collect(args.scope)
    key = sha256((args.scope + patch).encode()).hexdigest()
    if not args.notes:
        print(key)
        print(patch)
    else:
        data = json.loads(args.notes.read_text(encoding="utf8"))
        if data["key"] != key:
            raise SystemExit("Patch changed. Read it again.")
        html = render(patch, args.scope, data["notes"])
        path = Path(tempfile.mkdtemp(prefix="git-review-")) / "review.html"
        path.write_text(html, encoding="utf8")
        print(path)
