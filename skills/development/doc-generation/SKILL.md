---
name: doc-generation
description: Generates documentation for trading and financial code: strategy documentation, API references, usage examples, README files, and inline code comments. Trigger when the user wants to document trading code or generate project documentation.
---

# Documentation Generation

Creates clear, structured documentation for financial codebases.

## Output Types

- **Strategy docs**: parameters, logic description, assumptions, performance expectations
- **API docs**: function signatures, parameter descriptions, return values, usage examples
- **README**: project overview, quick start, installation, examples, dependencies
- **Inline comments**: explain non-obvious financial logic, formula references, edge cases

## Strategy Documentation Template

```markdown
# Strategy Name

## Overview
One-sentence description of the strategy's core idea.

## Signal Logic
How entry and exit signals are generated, with formulas if applicable.

## Parameters
| Parameter | Default | Description |
|-----------|---------|-------------|
| fast_period | 12 | Short EMA period |

## Risk Management
Stop-loss, position sizing, and other risk controls.

## Expected Performance
Typical Sharpe, win rate, drawdown characteristics (if known).
```

## Style Guidelines

- Explain the "why" behind financial logic, not just the "what"
- Reference standard formulas (e.g., "Sharpe = (R - Rf) / sigma")
- Include warnings about known limitations or assumptions
- Keep comments focused on non-obvious behavior
