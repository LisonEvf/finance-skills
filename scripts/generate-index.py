#!/usr/bin/env python3
"""Regenerate skills/_index/skills.json from all SKILL.md files."""
import json
import re
import sys
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
INDEX_PATH = SKILLS_DIR / "_index" / "skills.json"

DOMAIN_INFO = {
    "trading": {"name": "Trading", "description": "Skills for trading strategies, market data, and backtesting"},
    "data": {"name": "Data", "description": "Skills for data fetching, cleaning, and management"},
    "analysis": {"name": "Analysis", "description": "Skills for financial analysis, reporting, and visualization"},
    "development": {"name": "Development", "description": "Skills for code review and documentation in finance contexts"},
    "_query": {"name": "System", "description": "Meta-skills for marketplace operation and discovery"},
}


def parse_frontmatter(text: str) -> dict:
    m = re.match(r'^---\s*\n(.*?)\n---', text, re.DOTALL)
    if not m:
        return {}
    result = {}
    for line in m.group(1).strip().split("\n"):
        if ":" in line:
            key, _, val = line.partition(":")
            key = key.strip()
            val = val.strip()
            if val.startswith("[") and val.endswith("]"):
                val = [x.strip().strip('"').strip("'") for x in val[1:-1].split(",") if x.strip()]
            elif val.lower() == "true":
                val = True
            elif val.lower() == "false":
                val = False
            result[key] = val
    return result


def scan_all_skills():
    skills = []
    for skill_md in sorted(SKILLS_DIR.rglob("SKILL.md")):
        rel = skill_md.relative_to(SKILLS_DIR)
        parts = rel.parts
        if parts[0] in ("_templates", "_index"):
            continue
        domain = parts[0]
        skill_name = parts[1]
        fm = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        has_script = (skill_md.parent / "scripts").exists()

        skills.append({
            "id": f"{domain}/{skill_name}",
            "name": fm.get("name", skill_name),
            "description": fm.get("description", ""),
            "domain": domain,
            "trigger_phrases": fm.get("trigger_phrases", []),
            "path": str(skill_md.relative_to(ROOT).as_posix()),
            "has_script": has_script,
        })
    return skills


def main():
    skills = scan_all_skills()
    index = {
        "marketplace": "finance-skills",
        "version": "1.0.0",
        "last_updated": date.today().isoformat(),
        "description": "Finance and trading skills collection for AI coding tools",
        "platforms": ["claude-code", "openclaw", "hermes"],
        "domains": DOMAIN_INFO,
        "skills": skills,
    }
    INDEX_PATH.parent.mkdir(parents=True, exist_ok=True)
    INDEX_PATH.write_text(json.dumps(index, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Generated index: {len(skills)} skills written to {INDEX_PATH}")


if __name__ == "__main__":
    main()
