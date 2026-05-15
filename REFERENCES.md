# External References

## AI Coding Tools

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) — Native plugin system, uses `.claude-plugin/marketplace.json` + `SKILL.md`
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) — Multi-agent framework, natively reads `SKILL.md` via `external_dirs`
- [OpenClaw](https://github.com/nicholasgriffintn/openclaw) — AI coding agent, uses `SKILL.md` convention

## Skill Format

All three platforms (Claude Code, Hermes, OpenClaw) use the same `SKILL.md` format:
- YAML frontmatter with `name`, `description` (required)
- Optional `metadata.hermes.*` for Hermes-specific features
- Markdown body with instructions in imperative form

## Code Projects Referenced

- `tradinglearn/` — Trading backtest framework (main project)
  - `backtest/backtester.py` — `Backtester` class
  - `strategies/macd_strategy.py` — `MACDStrategy`
  - `utils/technical_indicators.py` — indicator calculations
- `tradinglearn/pytdx2/` — TDX protocol client library
  - `client/quotationClient.py` — `QuotationClient`
  - `const.py` — Market enums, server lists
  - `backtest.py` — Alternative backtest engine

## Hermes Migration

If migrating from OpenClaw to Hermes:
- `hermes-agent/optional-skills/migration/openclaw-migration/scripts/openclaw_to_hermes.py`
- Handles SOUL.md, MEMORY.md, skills, MCP servers, config, cron jobs, etc.
