# Brand Design System Utility Scripts

Python utility scripts for working with design tokens and validating accessibility compliance.

## Scripts

### extract-tokens.py

Parses CSS files to extract custom properties (CSS variables) from `:root` selectors and outputs them as structured JSON.

**Features:**
- Extracts CSS custom properties from `:root`, `html`, and `[data-theme]` selectors
- Supports dark mode and media query contexts
- Automatically categorizes tokens (colors, typography, spacing, etc.)
- Outputs structured JSON for use in design systems

**Usage:**
```bash
# Extract tokens and print to stdout
python extract-tokens.py path/to/styles.css

# Save to JSON file
python extract-tokens.py path/to/styles.css --output tokens.json

# Pretty-print output
python extract-tokens.py path/to/styles.css --pretty
```

**Example:**
```bash
python extract-tokens.py ../../static/css/theme.css -o design-tokens.json --pretty
```

### validate-contrast.py

Calculates WCAG 2.1 contrast ratios between foreground and background colors and reports AA/AAA compliance.

**Features:**
- Validates single color pairs or batch processes from tokens JSON
- Supports hex, rgb(), hsl(), and named CSS colors
- Calculates WCAG 2.1 contrast ratios using proper luminance formulas
- Reports AA (4.5:1) and AAA (7:1) compliance for normal and large text
- Generates detailed accessibility reports

**WCAG 2.1 Standards:**
- **Level AA:** 4.5:1 for normal text, 3:1 for large text (18pt+/14pt+ bold)
- **Level AAA:** 7:1 for normal text, 4.5:1 for large text

**Usage:**
```bash
# Validate single color pair
python validate-contrast.py "#ffffff" "#006747"

# Validate large text requirements
python validate-contrast.py "#fff" "#006747" --size large

# Batch validate from tokens file
python validate-contrast.py --tokens tokens.json

# Generate detailed report
python validate-contrast.py --tokens tokens.json --report contrast-report.txt
```

**Examples:**
```bash
# Test brand colors
python validate-contrast.py "#ffffff" "#006747"
# Output: Ratio: 6.93:1, AA: ✓ PASS, AAA: ❌ FAIL

# Test with different color formats
python validate-contrast.py "rgb(255, 255, 255)" "hsl(158, 100%, 20%)"

# Batch validate all combinations from extracted tokens
python validate-contrast.py --tokens design-tokens.json --report accessibility-audit.txt
```

## Complete Workflow

Extract tokens and validate accessibility in one workflow:

```bash
# 1. Extract design tokens from CSS
python extract-tokens.py /path/to/theme.css -o tokens.json --pretty

# 2. Validate all color combinations
python validate-contrast.py --tokens tokens.json --report contrast-audit.txt

# 3. Review the report for accessibility issues
cat contrast-audit.txt
```

## Requirements

- Python 3.7+
- No external dependencies (uses standard library only)

## Color Format Support

Both scripts support the following color formats:

- **Hex:** `#ffffff`, `#fff`, `#006747`
- **RGB:** `rgb(255, 255, 255)`, `rgba(255, 255, 255, 1)`
- **HSL:** `hsl(158, 100%, 20%)`, `hsla(158, 100%, 20%, 1)`
- **Named:** `white`, `black`, `red`, `green`, `blue`, etc.

## Output Examples

### extract-tokens.py Output

```json
{
  "colors": {
    "default": {
      "primary": "#006747",
      "text-primary": "#1F2937",
      "background": "#F7FAF8"
    },
    "dark": {
      "primary": "#00876B",
      "text-primary": "#F9FAFB"
    }
  },
  "typography": {
    "default": {
      "font-sans": "'Inter', system-ui, sans-serif",
      "text-base": "1rem"
    }
  }
}
```

### validate-contrast.py Output

```
Color Contrast Validation
============================================================
Foreground: #ffffff (255, 255, 255)
Background: #006747 (0, 103, 71)
Text Size: normal

Contrast Ratio: 6.93:1

WCAG 2.1 Compliance:
  Level AA  (>= 4.5:1): ✓ PASS
  Level AAA (>= 7.0:1): ❌ FAIL
```

## License

Part of the brand-design-system Claude Code skill.
