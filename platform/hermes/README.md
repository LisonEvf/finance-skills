# Hermes Integration

[Hermes](https://github.com/NousResearch/hermes-agent) natively supports SKILL.md files. The finance-skills marketplace is directly compatible — no conversion needed.

## Installation

### Method 1: Via external_dirs (recommended)

Add to `~/.hermes/config.yaml`:

```yaml
skills:
  external_dirs:
    - ~/.hermes/skills
    - /path/to/finance-skills/skills
```

Replace `/path/to/finance-skills/skills` with your actual clone path.

All 11 skills appear as native Hermes skills with `/skill-name` slash commands.

### Method 2: Symlink into Hermes skills directory

```bash
# Create category symlinks
ln -s /path/to/finance-skills/skills/trading ~/.hermes/skills/finance-trading
ln -s /path/to/finance-skills/skills/data ~/.hermes/skills/finance-data
ln -s /path/to/finance-skills/skills/analysis ~/.hermes/skills/finance-analysis
ln -s /path/to/finance-skills/skills/development ~/.hermes/skills/finance-development
```

### Method 3: Copy into Hermes

```bash
cp -r /path/to/finance-skills/skills/trading ~/.hermes/skills/finance-trading
```

## Hermes-Specific Features

All finance-skills include `metadata.hermes.*` in their SKILL.md frontmatter:

```yaml
metadata:
  hermes:
    tags: [tag1, tag2]
    category: trading
    requires_toolsets: [terminal]   # optional
    config:                          # optional
      - key: setting.key
        description: "What this controls"
        default: "value"
```

This enables Hermes features like:
- `/skill-name` slash commands
- Tag-based skill filtering
- Toolset-conditioned activation (`requires_toolsets`)
- User-configurable skill settings (`config`)

## Skill Discovery

In Hermes, ask: "What finance skills do you have?" — Hermes reads SKILL.md descriptions and matches via its own intent routing.
