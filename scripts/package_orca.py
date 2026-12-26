"""Build the standalone Orca panel without copying Codex hooks or local files."""
import json
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile

from package import NAME, ROOT, SKILLS, SOURCE

FILES = ("orca-plugin.json", "orca/index.html", "orca/panel.css", "orca/panel.js", "LICENSE")


def build():
    manifest = json.loads((ROOT / FILES[0]).read_bytes())
    version = json.loads((SOURCE / ".codex-plugin/plugin.json").read_bytes())["version"]
    if (manifest["version"] != version or manifest["id"] != NAME
            or manifest["execution"] != "sandboxed-ui" or manifest["capabilities"]
            or manifest["contributes"]["panels"][0]["entry"] != FILES[1]):
        raise ValueError("Check the Orca manifest, version and panel permissions")
    catalog = (ROOT / "orca/panel.js").read_text(encoding="utf8")
    slugs = re.findall(r'^  \["[^"]+", "([a-z-]+)",', catalog, re.MULTILINE)
    if sorted(slugs) != sorted(SKILLS):
        raise ValueError("Expected one Orca task for each public skill")
    output = ROOT / "dist" / f"{NAME}-orca-v{version}"
    archive = output.with_suffix(output.suffix + ".zip")
    output.mkdir(parents=True, exist_ok=True)
    unexpected = {p.relative_to(output).as_posix() for p in output.rglob("*") if p.is_file()} - set(FILES)
    if unexpected:
        raise ValueError(f"Unexpected local files in {output}: {unexpected}")
    with ZipFile(archive, "w", ZIP_DEFLATED) as bundle:
        for name in FILES:
            data = (ROOT / name).read_bytes()
            target = output / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            bundle.writestr(name, data)
    print(output, archive, sep="\n")


if __name__ == "__main__":
    build()
