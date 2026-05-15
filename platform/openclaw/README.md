# OpenClaw Integration

[OpenClaw](https://github.com/nicholasgriffintn/openclaw) uses the same SKILL.md convention as Claude Code and Hermes. The finance-skills skills are directly compatible.

## Installation

### Method 1: Direct copy

```bash
cp -r /path/to/finance-skills/skills/trading ~/.openclaw/skills/
cp -r /path/to/finance-skills/skills/data ~/.openclaw/skills/
cp -r /path/to/finance-skills/skills/analysis ~/.openclaw/skills/
cp -r /path/to/finance-skills/skills/development ~/.openclaw/skills/
```

### Method 2: Via OpenClaw skills config

Add to `~/.openclaw/config.yaml`:

```yaml
skills:
  entries:
    - path: /path/to/finance-skills/skills/trading
    - path: /path/to/finance-skills/skills/data
    - path: /path/to/finance-skills/skills/analysis
    - path: /path/to/finance-skills/skills/development
```

### Migrate to Hermes

If migrating from OpenClaw to Hermes, the Hermes migration script handles skill transfer automatically:

```bash
python hermes-agent/optional-skills/migration/openclaw-migration/scripts/openclaw_to_hermes.py
```

Select the "skills" migration option to copy all OpenClaw skills (including finance-skills) into `~/.hermes/skills/openclaw-imports/`.

## Note

If OpenClaw's skill format differs from the standard SKILL.md, use `skills/_index/skills.json` as the canonical registry and write a small adapter script to convert:

```python
import json

with open("skills/_index/skills.json") as f:
    index = json.load(f)

for skill in index["skills"]:
    name = skill["name"]
    description = skill["description"]
    path = skill["path"]
    # Convert to OpenClaw format as needed
```

Contributions to improve OpenClaw integration are welcome.
