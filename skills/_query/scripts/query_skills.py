#!/usr/bin/env python3
"""Query the finance-skills marketplace index for matching skills."""
import argparse
import json
import sys
from pathlib import Path


SKILLS_INDEX = Path(__file__).resolve().parent.parent.parent / "_index" / "skills.json"


def load_index() -> dict:
    with open(SKILLS_INDEX, "r", encoding="utf-8") as f:
        return json.load(f)


def search_skills(keyword: str) -> list:
    index = load_index()
    kw = keyword.lower()
    return [
        s for s in index["skills"]
        if kw in s["name"].lower()
        or kw in s["description"].lower()
        or kw in s["domain"].lower()
        or any(kw in p.lower() for p in s.get("trigger_phrases", []))
    ]


def main():
    parser = argparse.ArgumentParser(description="Query finance-skills marketplace")
    parser.add_argument("--keyword", "-k", help="Keyword to search for")
    parser.add_argument("--domain", "-d", help="Filter by domain")
    parser.add_argument("--list-domains", action="store_true", help="List all domains")
    parser.add_argument("--list-all", action="store_true", help="List all skills")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()

    if not SKILLS_INDEX.exists():
        print("skills.json not found. Run: python scripts/generate-index.py", file=sys.stderr)
        sys.exit(1)

    index = load_index()

    if args.list_domains:
        result = index["domains"]
    elif args.list_all:
        result = index["skills"]
    elif args.keyword:
        result = search_skills(args.keyword)
    elif args.domain:
        result = [s for s in index["skills"] if s["domain"] == args.domain]
    else:
        result = index["skills"]

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    elif isinstance(result, dict):
        for k, v in result.items():
            print(f"[{k}] {v['name']} — {v['description']}")
    else:
        for s in result:
            print(f"[{s['domain']}] {s['name']}: {s['description']}")
            if s.get("trigger_phrases"):
                print(f"  Try: {', '.join(s['trigger_phrases'][:3])}")


if __name__ == "__main__":
    main()
