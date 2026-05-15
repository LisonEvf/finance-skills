#!/usr/bin/env python3
"""Validate all skills in the marketplace for structural correctness."""
import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
MARKETPLACE_PATH = ROOT / ".claude-plugin" / "marketplace.json"
REQUIRED_FM_FIELDS = {"name", "description"}


def validate():
    errors = []

    for skill_md in sorted(SKILLS_DIR.rglob("SKILL.md")):
        # Skip templates
        if "/_templates/" in str(skill_md):
            continue

        text = skill_md.read_text(encoding="utf-8")
        m = re.match(r'^---\s*\n(.*?)\n---', text, re.DOTALL)
        if not m:
            errors.append(f"{skill_md}: missing YAML frontmatter")
            continue

        fm = {}
        for line in m.group(1).strip().split("\n"):
            if ":" in line:
                k, _, v = line.partition(":")
                fm[k.strip()] = v.strip()

        for f in REQUIRED_FM_FIELDS:
            if f not in fm:
                errors.append(f"{skill_md}: missing required frontmatter field '{f}'")

    # Validate marketplace.json paths
    if MARKETPLACE_PATH.exists():
        mp = json.loads(MARKETPLACE_PATH.read_text(encoding="utf-8"))
        for plugin in mp.get("plugins", []):
            sp = plugin.get("source", ".")
            for sk_path in plugin.get("skills", []):
                full = (ROOT / sp / sk_path / "SKILL.md").resolve()
                if not full.exists():
                    errors.append(f"marketplace.json: {sk_path}/SKILL.md not found")

    return errors


if __name__ == "__main__":
    errs = validate()
    if errs:
        for e in errs:
            print(f"ERROR: {e}")
        sys.exit(1)
    print("All skills validated successfully")
