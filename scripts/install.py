#!/usr/bin/env python3
"""
Install the finance-skills marketplace for supported AI coding tools.
Detects the platform and configures it to add this marketplace.
"""
import json
import sys
from pathlib import Path


CLAUDE_SETTINGS = Path.home() / ".claude" / "settings.json"
MARKETPLACE_NAME = "finance-skills"
PLUGIN_NAME = "finance-trading"
PLUGIN_KEY = f"{PLUGIN_NAME}@{MARKETPLACE_NAME}"


def install_claude_code():
    repo_path = str(Path(__file__).resolve().parent.parent)

    settings = {}
    if CLAUDE_SETTINGS.exists():
        settings = json.loads(CLAUDE_SETTINGS.read_text(encoding="utf-8"))

    marketplaces = settings.setdefault("extraKnownMarketplaces", {})
    if MARKETPLACE_NAME not in marketplaces:
        marketplaces[MARKETPLACE_NAME] = {
            "source": {
                "source": "github",
                "repo": "LisonEvf/finance-skills"
            }
        }
        print(f"Added marketplace '{MARKETPLACE_NAME}' to extraKnownMarketplaces")

    plugins = settings.setdefault("enabledPlugins", {})
    if PLUGIN_KEY not in plugins:
        plugins[PLUGIN_KEY] = True
        print(f"Enabled plugin '{PLUGIN_KEY}'")

    CLAUDE_SETTINGS.parent.mkdir(parents=True, exist_ok=True)
    # Backup existing settings
    if CLAUDE_SETTINGS.exists():
        backup = CLAUDE_SETTINGS.with_suffix(".json.bak")
        backup.write_text(CLAUDE_SETTINGS.read_text(encoding="utf-8"), encoding="utf-8")
        print(f"Backed up settings to {backup}")

    settings_text = json.dumps(settings, indent=2, ensure_ascii=False)
    CLAUDE_SETTINGS.write_text(settings_text, encoding="utf-8")
    print(f"Done. Settings written to {CLAUDE_SETTINGS}")


def main():
    platforms = {
        "claude-code": install_claude_code,
    }
    target = sys.argv[1] if len(sys.argv) > 1 else "claude-code"
    if target in platforms:
        platforms[target]()
    else:
        print(f"Usage: python scripts/install.py [{'|'.join(platforms.keys())}]")
        sys.exit(1)


if __name__ == "__main__":
    main()
