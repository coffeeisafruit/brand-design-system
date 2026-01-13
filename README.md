# Brand Design System

A Claude Code skill for creating comprehensive brand guides with design tokens, responsive patterns, and accessibility compliance.

## Overview

This skill helps you build systematic design infrastructure for any frontend project. It complements the aesthetic-focused `frontend-design` skill by providing:

- **Design Token Systems** - Colors, typography, spacing, shadows, animations
- **Responsive Patterns** - Mobile-first breakpoints, fluid typography, touch optimization
- **Accessibility Compliance** - WCAG 2.1 AA patterns, contrast validation, focus management
- **Multi-Format Export** - CSS variables, Tailwind config, JSON tokens

## Installation

### From Claude Code Marketplace

```bash
claude plugins install brand-design-system
```

### Manual Installation

Clone this repository to your Claude Code plugins directory:

```bash
git clone https://github.com/josephtepe/brand-design-system.git ~/.claude/plugins/local/brand-design-system
```

## Usage

The skill activates when you mention:

- "create a brand guide"
- "generate design tokens"
- "build a design system"
- "make it responsive"
- "WCAG compliant"
- "accessibility"
- "dark mode tokens"
- "export to Tailwind"

### Example Prompts

```
Create a brand guide for a fitness app with an energetic, modern aesthetic
```

```
Generate design tokens for my project with a dark mode variant
```

```
Make this component responsive and accessible
```

## What's Included

### Core Skill (`skills/brand-design-system/SKILL.md`)

The main skill file with brand discovery workflow, token categories reference, responsive foundation, and accessibility baseline.

### Reference Documentation (`references/`)

| File | Description |
|------|-------------|
| `design-tokens.md` | Deep dive into color systems, typography scales, spacing, shadows |
| `responsive-patterns.md` | Breakpoints, fluid typography, layout patterns, touch optimization |
| `accessibility-checklist.md` | Complete WCAG 2.1 AA checklist with testing procedures |
| `framework-exports.md` | Export formats for CSS, Tailwind, JSON, React, Vue |
| `hat-stack-patterns.md` | HTMX + Alpine.js + Tailwind integration patterns |

### Example Brand Systems (`examples/`)

| Directory | Description |
|-----------|-------------|
| `sports-broadcast-brand/` | Bold broadcast aesthetic with forest green + gold |
| `saas-dashboard-brand/` | Professional B2B with slate blue + coral |
| `minimal-agency-brand/` | Editorial aesthetic with serif + monochrome |
| `output-formats/` | JSON tokens in Style Dictionary format |

### Utility Scripts (`scripts/`)

| Script | Description |
|--------|-------------|
| `extract-tokens.py` | Extract CSS custom properties to JSON |
| `validate-contrast.py` | Check WCAG color contrast compliance |

## Scripts Usage

### Extract Design Tokens

```bash
# Extract tokens from existing CSS
python scripts/extract-tokens.py path/to/styles.css --output tokens.json --pretty
```

### Validate Color Contrast

```bash
# Check a single color pair
python scripts/validate-contrast.py "#ffffff" "#006747"

# Validate all combinations from tokens file
python scripts/validate-contrast.py --tokens tokens.json --report accessibility-report.txt
```

## Framework Support

This skill is platform-agnostic and works with:

- **React** / Next.js
- **Vue** / Nuxt
- **Svelte** / SvelteKit
- **HTMX + Alpine.js** (HAT Stack)
- **Vanilla HTML/CSS/JS**
- **Tailwind CSS** (any framework)

## Relationship to `frontend-design`

| Aspect | frontend-design | brand-design-system |
|--------|-----------------|---------------------|
| Focus | Aesthetic creativity | Systematic infrastructure |
| Output | Distinctive visual designs | Reusable token systems |
| Color | "What's bold and memorable?" | "What passes contrast?" |
| Layout | "What breaks the grid?" | "What works at 320px?" |

Use both skills together: `frontend-design` for creative direction, `brand-design-system` for implementation infrastructure.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - see [LICENSE](LICENSE) for details.

## Author

Joseph Tepe

---

Built for [Claude Code](https://claude.ai/claude-code)
