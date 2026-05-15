# Hermes Integration

[Hermes](https://github.com/nicholasgriffintn/hermes) is a multi-agent AI framework. This document describes how to consume finance-skills on Hermes.

## Skill Format Compatibility

Hermes may use a different skill/agent definition format than Claude Code. The platform-agnostic skills index at `skills/_index/skills.json` serves as the canonical skill registry.

## Integration Options

### Option 1: Convert SKILL.md to Hermes agent format

Each `SKILL.md` contains a YAML frontmatter with `name` and `description`, plus detailed instructions. These can be mapped to Hermes agent definitions.

### Option 2: Use the skills index

```python
import json

with open("skills/_index/skills.json") as f:
    index = json.load(f)

for skill in index["skills"]:
    print(f"Agent: {skill['name']}")
    print(f"Prompt: {skill['description']}")
    print(f"Path: {skill['path']}")
```

### Option 3: Query via CLI

```bash
python skills/_query/scripts/query_skills.py --list-all --json
```

## TODO

- [ ] Verify Hermes's exact agent definition format
- [ ] Create a conversion script from SKILL.md to Hermes format
- [ ] Add Hermes installation documentation

If you use Hermes and know its format, contributions are welcome.
