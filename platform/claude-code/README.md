# Claude Code Integration

Claude Code natively supports this marketplace via `.claude-plugin/marketplace.json`.

## Installation

### Method 1: Auto-install

```bash
git clone https://github.com/LisonEvf/finance-skills.git
cd finance-skills
python scripts/install.py
```

### Method 2: GitHub marketplace (recommended for users)

Add to `~/.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "finance-skills": {
      "source": {
        "source": "github",
        "repo": "LisonEvf/finance-skills"
      }
    }
  },
  "enabledPlugins": {
    "finance-trading@finance-skills": true
  }
}
```

### Method 3: Local development

```json
{
  "extraKnownMarketplaces": {
    "finance-skills": {
      "source": {
        "source": "github",
        "repo": "LisonEvf/finance-skills"
      }
    }
  },
  "enabledPlugins": {
    "finance-trading@finance-skills": true
  }
}
```

Restart Claude Code or run `/doctor` to reload.

## Skill Discovery

Once installed, all 11 skills are auto-discovered. Try:

- "What skills do you have?" → `query-skills`
- "Backtest my MACD strategy" → `backtest-strategy`
- "Fetch K-line data for 000001" → `market-data`

## Skill Format

Each skill follows the standard Claude Code `SKILL.md` format with YAML frontmatter:

```yaml
---
name: my-skill
description: When to trigger this skill and what it does
metadata:
  hermes:
    tags: [tag1, tag2]
    category: trading
---
# Skill body
```
