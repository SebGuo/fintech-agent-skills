"""Build single-skill archives from reviewed release files, without publishing."""
import hashlib
import json
from pathlib import Path
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def package(target):
    catalogue = json.loads((ROOT / "collections.json").read_text(encoding="utf-8"))
    reviewed = {r["skill"]: r["sha256"] for r in json.loads((ROOT / "tests/routes.json").read_text(encoding="utf-8"))}
    manifest = {}
    payloads = {}
    for repo, group in catalogue.items():
        for name in group["skills"]:
            if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or name in manifest:
                raise ValueError(name)
            content = (ROOT / "skills" / name / "SKILL.md").read_bytes().replace(b"\r\n", b"\n")
            head = content.decode("utf-8").split("\n---\n", 1)[0].splitlines()
            if head[1] != "name: " + name or hashlib.sha256(content).hexdigest() != reviewed[name]:
                raise ValueError("Unreviewed change " + name)
            payloads[name] = content
            manifest[name] = dict(collection=repo, summary=json.loads(head[2][13:]), sha256=reviewed[name],
                                  source=f"https://github.com/SebGuo/{repo}/blob/main/skills/{name}/SKILL.md")
    if set(reviewed) != set(manifest):
        raise ValueError("Incomplete inventory")
    target.mkdir(parents=True, exist_ok=False)
    for name, content in payloads.items():
        archive = target / (name + ".zip")
        with zipfile.ZipFile(archive, "x") as z:
            z.writestr(zipfile.ZipInfo("SKILL.md"), content, compress_type=zipfile.ZIP_DEFLATED)
        with zipfile.ZipFile(archive) as z:
            if z.namelist() != ["SKILL.md"] or z.read("SKILL.md") != content:
                raise ValueError(archive)
        manifest[name]["archive_sha256"] = hashlib.sha256(archive.read_bytes()).hexdigest()
    (target / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    print(len(manifest), "verified packages")


if __name__ == "__main__":
    package(Path(sys.argv[1]))
