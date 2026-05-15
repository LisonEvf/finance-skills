# Claude Code Integration

Claude Code natively supports this marketplace. The repository's `.claude-plugin/marketplace.json` and `SKILL.md` files follow Claude Code's standard format.

## Installation

### Method 1: Auto-install script

```bash
git clone https://github.com/LisonEvf/finance-skills.git
cd finance-skills
python scripts/install.py
```

This adds the marketplace to `~/.claude/settings.json` and enables the `finance-trading` plugin.

### Method 2: Manual configuration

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

Then restart Claude Code or run `/doctor` to reload plugins.

## Available Commands

Once installed, Claude Code automatically discovers all skills. You can ask:

- "What skills are available?" → triggers `query-skills`
- "Backtest my MACD strategy" → triggers `backtest-strategy`
- "Calculate RSI for 000001" → triggers `technical-analysis`
