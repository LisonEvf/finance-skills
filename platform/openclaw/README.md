# OpenClaw Integration

[OpenClaw](https://github.com/nicholasgriffintn/openclaw) is an AI coding agent that supports skill-based extensions. This document describes how to consume finance-skills on OpenClaw.

## Skill Format Compatibility

OpenClaw's skill format may differ from Claude Code's `SKILL.md`. This marketplace provides a platform-agnostic skills index at `skills/_index/skills.json` that any tool can consume.

## Integration Options

### Option 1: Direct SKILL.md consumption

If OpenClaw supports Claude Code's `SKILL.md` format, clone the repo and point OpenClaw to the `skills/` directory.

### Option 2: Index-based adapter

Use `skills/_index/skills.json` to build an adapter:

```python
import json

with open("skills/_index/skills.json") as f:
    index = json.load(f)

for skill in index["skills"]:
    print(f"[{skill['domain']}] {skill['name']}: {skill['description']}")
```

### Option 3: Query via script

```bash
python skills/_query/scripts/query_skills.py --keyword "backtest" --json
```

## TODO

- [ ] Verify OpenClaw's exact skill/plugin format
- [ ] Create OpenClaw-specific manifest if needed
- [ ] Add OpenClaw installation documentation

Contributions welcome — if you use OpenClaw and know its skill format, please submit a PR.
