"""Validate collection membership and optional local mirrors."""
import json
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
groups = json.loads((root / "collections.json").read_text(encoding="utf-8"))
names = [n for group in groups.values() for n in group["skills"]]
if len(groups) != 8 or len(names) != 34 or len(set(names)) != 34:
    sys.exit("Unexpected size or duplicate identifier")
if set(names) != {p.name for p in (root / "skills").iterdir() if p.is_dir()}:
    sys.exit("Skill directory mismatch")
if len(sys.argv) > 1:
    for slug, group in groups.items():
        folder = Path(sys.argv[1]) / slug / "skills"
        if set(group["skills"]) != {p.name for p in folder.iterdir() if p.is_dir()}:
            sys.exit("Check collection " + slug)
        for name in group["skills"]:
            path = Path(name) / "SKILL.md"
            if (folder / path).read_text(encoding="utf-8") != (root / "skills" / path).read_text(encoding="utf-8"):
                sys.exit("Mismatched copy " + name)
print("8 collections, 34 distinct skills", "with matching copies" if len(sys.argv)>1 else "")
