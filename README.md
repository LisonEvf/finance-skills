# Finance Skills Marketplace

A collection of AI coding tool skills for finance and trading. Compatible with **Claude Code**, **OpenClaw**, and **Hermes**.

## Quick Install

### Claude Code

```bash
git clone https://github.com/LisonEvf/finance-skills.git
cd finance-skills
python scripts/install.py
```

Or manually add to `~/.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "finance-skills": {
      "source": { "source": "github", "repo": "LisonEvf/finance-skills" }
    }
  },
  "enabledPlugins": {
    "finance-trading@finance-skills": true
  }
}
```

### Hermes

```bash
git clone https://github.com/LisonEvf/finance-skills.git
```

Add to `~/.hermes/config.yaml`:
```yaml
skills:
  external_dirs:
    - /path/to/finance-skills/skills
```

### OpenClaw

```bash
cp -r finance-skills/skills/trading ~/.openclaw/skills/
cp -r finance-skills/skills/data ~/.openclaw/skills/
cp -r finance-skills/skills/analysis ~/.openclaw/skills/
cp -r finance-skills/skills/development ~/.openclaw/skills/
```

### Other Platforms

See [platform/claude-code/](platform/claude-code/), [platform/openclaw/](platform/openclaw/), [platform/hermes/](platform/hermes/).

## Available Skills (13)

| Domain | Skill | Description |
|--------|-------|-------------|
| System | query-skills | Discover and search available skills by keyword or domain |
| Trading | market-data | Fetch real-time and historical stock data from TDX |
| Trading | backtest-strategy | Backtest strategies with Sharpe, drawdown, win rate |
| Trading | technical-analysis | Compute MACD, RSI, Bollinger Bands, and more |
| Trading | strategy-development | Design and implement new trading strategies |
| Trading | portfolio-risk | Analyze risk metrics, VaR, position sizing |
| Trading | gelan-trinity-trading | 格兰书院三位一体交易系统 (MA+Structure+Timeframe) |
| Trading | yeren-trading-system | 野人交易系统 (Sentiment+Leading Stock+Swing) |
| Data | data-cleaning | Clean financial data, handle missing values, adjust for splits |
| Analysis | report-generation | Generate structured trading performance reports |
| Analysis | visualization | Create candlestick charts, equity curves, heatmaps |
| Development | code-review-finance | Review code for lookahead bias, overfitting, decimal issues |
| Development | doc-generation | Document trading strategies, API references, README files |

## How LLMs Discover Skills

1. The LLM reads `skills/_index/skills.json` (the machine-readable index)
2. Each skill entry has `name`, `description`, `trigger_phrases`, and `domain`
3. The LLM matches user requests against trigger phrases and descriptions
4. The matched skill's `SKILL.md` provides detailed instructions

### Command-line query

```bash
# Search by keyword
python skills/_query/scripts/query_skills.py --keyword "回测"

# List all skills as JSON
python skills/_query/scripts/query_skills.py --list-all --json

# Filter by domain
python skills/_query/scripts/query_skills.py --domain trading
```

## Repository Structure

```
.claude-plugin/marketplace.json   # Claude Code marketplace manifest
skills/
  _index/skills.json              # Machine-readable skills index
  _query/query-skills/            # Meta-skill for skill discovery
  _templates/new-skill/           # Template for creating new skills
  trading/                        # Trading strategy and market data skills
  data/                           # Data management skills
  analysis/                       # Reporting and visualization skills
  development/                    # Code review and documentation skills
scripts/
  generate-index.py               # Regenerate skills.json from SKILL.md files
  validate-skills.py              # Validate all skills for structural correctness
  install.py                      # Cross-platform installation helper
platform/                         # Platform-specific integration docs
```

## Adding a New Skill

1. Create `skills/<domain>/<skill-name>/SKILL.md` with YAML frontmatter
2. Add the skill path to `.claude-plugin/marketplace.json`
3. Run `python scripts/generate-index.py` to update the index
4. Run `python scripts/validate-skills.py` to verify

## License

MIT — see [LICENSE](LICENSE).
