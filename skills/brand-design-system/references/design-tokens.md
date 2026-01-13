# Design Tokens Reference

Design tokens are the atomic building blocks of a design system. They establish visual consistency across products by encoding design decisions into reusable variables. This reference provides implementation patterns for color, typography, spacing, and visual effect tokens.

## Color System Architecture

### Primary Color Selection

Choose a primary brand color that becomes the anchor for your entire color system. This color should reflect brand personality and ensure adequate contrast ratios for accessibility.

Start with a base hue (500 shade) and generate a complete scale from 50 (lightest) to 950 (darkest). Use HSL color space for easier manipulation:

```css
/* Base primary color at 500 */
--color-primary-500: hsl(220, 85%, 50%);
```

Generate lighter shades by increasing lightness and slightly decreasing saturation:

```css
--color-primary-50: hsl(220, 75%, 98%);
--color-primary-100: hsl(220, 75%, 95%);
--color-primary-200: hsl(220, 73%, 88%);
--color-primary-300: hsl(220, 71%, 78%);
--color-primary-400: hsl(220, 78%, 62%);
```

Generate darker shades by decreasing lightness and increasing saturation:

```css
--color-primary-600: hsl(220, 90%, 42%);
--color-primary-700: hsl(220, 92%, 35%);
--color-primary-800: hsl(220, 88%, 28%);
--color-primary-900: hsl(220, 85%, 22%);
--color-primary-950: hsl(220, 80%, 15%);
```

### Secondary and Accent Colors

Define secondary colors for visual hierarchy and accent colors for interactive elements. Maintain the same 11-shade structure (50-950) for consistency.

```css
/* Secondary color (typically complementary or analogous) */
--color-secondary-50: hsl(280, 70%, 97%);
--color-secondary-500: hsl(280, 75%, 55%);
--color-secondary-900: hsl(280, 85%, 20%);

/* Accent color (high energy, used sparingly) */
--color-accent-50: hsl(30, 90%, 95%);
--color-accent-500: hsl(30, 95%, 58%);
--color-accent-900: hsl(30, 100%, 25%);
```

Use secondary colors for less prominent UI elements like secondary buttons, badges, and decorative elements. Reserve accent colors for critical actions, notifications, and interactive highlights.

### Semantic Colors

Establish semantic color tokens that communicate meaning independent of brand colors. These should meet WCAG AA contrast requirements (4.5:1 for normal text, 3:1 for large text).

```css
/* Success states */
--color-success-50: hsl(142, 70%, 97%);
--color-success-100: hsl(142, 68%, 92%);
--color-success-200: hsl(142, 65%, 85%);
--color-success-300: hsl(142, 68%, 72%);
--color-success-400: hsl(142, 70%, 58%);
--color-success-500: hsl(142, 71%, 45%); /* #22C55E */
--color-success-600: hsl(142, 75%, 35%);
--color-success-700: hsl(142, 77%, 28%);
--color-success-800: hsl(142, 78%, 22%);
--color-success-900: hsl(142, 80%, 20%);
--color-success-950: hsl(142, 85%, 12%);

/* Warning states */
--color-warning-50: hsl(48, 95%, 96%);
--color-warning-100: hsl(48, 93%, 88%);
--color-warning-200: hsl(48, 90%, 76%);
--color-warning-300: hsl(48, 88%, 64%);
--color-warning-400: hsl(48, 90%, 54%);
--color-warning-500: hsl(48, 89%, 48%); /* #EAB308 */
--color-warning-600: hsl(48, 92%, 38%);
--color-warning-700: hsl(48, 94%, 30%);
--color-warning-800: hsl(48, 95%, 24%);
--color-warning-900: hsl(48, 95%, 22%);
--color-warning-950: hsl(48, 98%, 12%);

/* Error states */
--color-error-50: hsl(0, 85%, 97%);
--color-error-100: hsl(0, 88%, 92%);
--color-error-200: hsl(0, 86%, 84%);
--color-error-300: hsl(0, 84%, 72%);
--color-error-400: hsl(0, 86%, 64%);
--color-error-500: hsl(0, 84%, 60%); /* #EF4444 */
--color-error-600: hsl(0, 88%, 48%);
--color-error-700: hsl(0, 90%, 38%);
--color-error-800: hsl(0, 90%, 32%);
--color-error-900: hsl(0, 90%, 30%);
--color-error-950: hsl(0, 92%, 16%);

/* Info states */
--color-info-50: hsl(214, 90%, 96%);
--color-info-100: hsl(214, 88%, 90%);
--color-info-200: hsl(214, 85%, 82%);
--color-info-300: hsl(214, 80%, 70%);
--color-info-400: hsl(214, 78%, 62%);
--color-info-500: hsl(214, 77%, 56%); /* #3B82F6 */
--color-info-600: hsl(214, 82%, 45%);
--color-info-700: hsl(214, 84%, 38%);
--color-info-800: hsl(214, 85%, 32%);
--color-info-900: hsl(214, 85%, 28%);
--color-info-950: hsl(214, 88%, 18%);
```

Map semantic tokens to usage contexts:

```css
--color-success-text: var(--color-success-700);
--color-success-bg: var(--color-success-50);
--color-success-border: var(--color-success-500);

--color-warning-text: var(--color-warning-800);
--color-warning-bg: var(--color-warning-50);
--color-warning-border: var(--color-warning-500);

--color-error-text: var(--color-error-700);
--color-error-bg: var(--color-error-50);
--color-error-border: var(--color-error-500);

--color-info-text: var(--color-info-700);
--color-info-bg: var(--color-info-50);
--color-info-border: var(--color-info-500);
```

### Neutral Scale Generation

Create a comprehensive neutral scale for text, borders, backgrounds, and surfaces. Use true gray (no hue) or add a subtle tint matching your primary color.

```css
/* Pure neutral scale */
--color-neutral-50: hsl(0, 0%, 98%);
--color-neutral-100: hsl(0, 0%, 96%);
--color-neutral-200: hsl(0, 0%, 92%);
--color-neutral-300: hsl(0, 0%, 84%);
--color-neutral-400: hsl(0, 0%, 64%);
--color-neutral-500: hsl(0, 0%, 50%);
--color-neutral-600: hsl(0, 0%, 38%);
--color-neutral-700: hsl(0, 0%, 28%);
--color-neutral-800: hsl(0, 0%, 18%);
--color-neutral-900: hsl(0, 0%, 10%);
--color-neutral-950: hsl(0, 0%, 5%);

/* Warm neutral scale (subtle primary hue) */
--color-neutral-50: hsl(220, 15%, 98%);
--color-neutral-100: hsl(220, 15%, 96%);
--color-neutral-200: hsl(220, 13%, 92%);
--color-neutral-300: hsl(220, 12%, 84%);
--color-neutral-400: hsl(220, 10%, 64%);
--color-neutral-500: hsl(220, 8%, 50%);
--color-neutral-600: hsl(220, 10%, 38%);
--color-neutral-700: hsl(220, 12%, 28%);
--color-neutral-800: hsl(220, 15%, 18%);
--color-neutral-900: hsl(220, 20%, 10%);
--color-neutral-950: hsl(220, 25%, 5%);
```

Map neutrals to semantic usage:

```css
--color-text-primary: var(--color-neutral-900);
--color-text-secondary: var(--color-neutral-600);
--color-text-tertiary: var(--color-neutral-400);
--color-text-disabled: var(--color-neutral-300);
--color-text-inverse: var(--color-neutral-50);

--color-bg-primary: var(--color-neutral-50);
--color-bg-secondary: var(--color-neutral-100);
--color-bg-tertiary: var(--color-neutral-200);
--color-bg-elevated: hsl(0, 0%, 100%);
--color-bg-overlay: hsl(0, 0%, 100%);

--color-border-default: var(--color-neutral-200);
--color-border-strong: var(--color-neutral-300);
--color-border-subtle: var(--color-neutral-100);
--color-border-focus: var(--color-primary-500);
```

### Dark Mode Strategies

Implement dark mode by inverting lightness values while adjusting saturation to prevent oversaturation. Create a separate set of tokens or use CSS custom properties with prefers-color-scheme.

**Invert and adjust approach:**

```css
:root {
  --color-primary-500: hsl(220, 85%, 50%);
  --color-primary-600: hsl(220, 90%, 42%);
}

@media (prefers-color-scheme: dark) {
  :root {
    /* Reduce saturation in dark mode */
    --color-primary-500: hsl(220, 70%, 55%);
    --color-primary-600: hsl(220, 72%, 48%);
  }
}
```

**Semantic mapping approach:**

```css
:root {
  --color-bg-primary: var(--color-neutral-50);
  --color-bg-secondary: var(--color-neutral-100);
  --color-bg-elevated: hsl(0, 0%, 100%);
  --color-text-primary: var(--color-neutral-900);
  --color-text-secondary: var(--color-neutral-600);
  --color-border-default: var(--color-neutral-200);
}

@media (prefers-color-scheme: dark) {
  :root {
    --color-bg-primary: var(--color-neutral-900);
    --color-bg-secondary: var(--color-neutral-800);
    --color-bg-elevated: var(--color-neutral-950);
    --color-text-primary: var(--color-neutral-50);
    --color-text-secondary: var(--color-neutral-400);
    --color-border-default: var(--color-neutral-700);
  }
}
```

**Dark mode elevation technique:**

Lighten surfaces as they elevate to simulate light reflection:

```css
@media (prefers-color-scheme: dark) {
  :root {
    --color-bg-base: hsl(220, 20%, 10%);
    --color-bg-elevated-1: hsl(220, 18%, 12%);
    --color-bg-elevated-2: hsl(220, 16%, 15%);
    --color-bg-elevated-3: hsl(220, 14%, 18%);
  }
}
```

Adjust shadows and borders for dark mode:

```css
:root {
  --shadow-md: 0 4px 6px -1px rgb(0 0 0 / 0.1),
               0 2px 4px -2px rgb(0 0 0 / 0.1);
  --shadow-color: 0 0 0;
}

@media (prefers-color-scheme: dark) {
  :root {
    --shadow-md: 0 4px 6px -1px rgb(0 0 0 / 0.5),
                 0 2px 4px -2px rgb(0 0 0 / 0.5);
    --shadow-color: 0 0 0;
  }
}
```

### CSS Variable Naming Convention

Follow a consistent naming pattern: `--color-{semantic}-{variant}`

```css
/* Semantic naming */
--color-primary-base
--color-primary-hover
--color-primary-active
--color-primary-disabled

/* Component-specific tokens */
--color-button-primary-bg
--color-button-primary-text
--color-button-primary-border
--color-button-secondary-bg
--color-button-secondary-text
--color-button-secondary-border

/* State-aware naming */
--color-interactive-default
--color-interactive-hover
--color-interactive-focus
--color-interactive-active
--color-interactive-disabled
```

### Color Accessibility Testing

Verify contrast ratios for all text and interactive elements:

```css
/* Text contrast requirements */
/* WCAG AA: 4.5:1 for normal text, 3:1 for large text (18px+) */
/* WCAG AAA: 7:1 for normal text, 4.5:1 for large text */

.text-on-primary {
  background-color: var(--color-primary-500);
  color: white; /* Ensure 4.5:1 contrast ratio */
}

.large-text-on-primary {
  background-color: var(--color-primary-500);
  font-size: 1.25rem; /* 20px */
  color: var(--color-neutral-100); /* Ensure 3:1 contrast ratio */
}
```

Use online tools like WebAIM's Contrast Checker or integrate automated testing:

```bash
# Install axe-core for accessibility testing
npm install @axe-core/cli --save-dev

# Run contrast checks
axe https://your-site.com --rules color-contrast
```

## Typography Scale

### Font Family Categories

Define font stacks for different typographic purposes. Include web-safe fallbacks and system font stacks for performance.

```css
/* Display fonts (headlines, large text) */
--font-display: 'Inter Display', -apple-system, BlinkMacSystemFont,
  'Segoe UI', 'Roboto', 'Helvetica Neue', Arial, sans-serif;

/* Body fonts (paragraphs, UI text) */
--font-body: 'Inter', -apple-system, BlinkMacSystemFont,
  'Segoe UI', 'Roboto', 'Helvetica Neue', Arial, sans-serif;

/* Monospace fonts (code, data) */
--font-mono: 'JetBrains Mono', 'Fira Code', 'SF Mono',
  'Consolas', 'Monaco', 'Courier New', monospace;

/* System fonts (OS-native feel) */
--font-system: -apple-system, BlinkMacSystemFont,
  'Segoe UI', 'Roboto', 'Oxygen', 'Ubuntu', 'Cantarell',
  'Helvetica Neue', sans-serif;

/* Serif fonts (editorial content) */
--font-serif: 'Georgia', 'Cambria', 'Times New Roman',
  'Times', serif;
```

Load fonts efficiently:

```css
/* Preload critical fonts */
/* In HTML: <link rel="preload" href="/fonts/Inter-Variable.woff2" as="font" type="font/woff2" crossorigin> */

@font-face {
  font-family: 'Inter';
  font-weight: 100 900;
  font-style: normal;
  font-display: swap; /* Show fallback immediately, swap when loaded */
  src: url('/fonts/Inter-Variable.woff2') format('woff2-variations');
}

@font-face {
  font-family: 'Inter Display';
  font-weight: 100 900;
  font-style: normal;
  font-display: swap;
  src: url('/fonts/Inter-Display-Variable.woff2') format('woff2-variations');
}
```

### Font Metrics

Define metrics tokens for consistent vertical rhythm:

```css
--font-cap-height: 0.72; /* Proportion of em-box */
--font-x-height: 0.52;
--font-ascender: 0.95;
--font-descender: 0.24;
--font-line-gap: 0.05;
```

Use font metrics for precise text alignment:

```css
.button-text {
  /* Align text optically centered in button */
  padding-top: calc((1em - var(--font-cap-height) * 1em) / 2);
  padding-bottom: calc((1em - var(--font-cap-height) * 1em) / 2);
}
```

### Modular Scale Ratios

Choose a scale ratio that defines the relationship between type sizes. Common ratios create harmonious proportions.

```css
/* Minor Third (1.2) - subtle, compact */
--scale-ratio: 1.2;

/* Major Third (1.25) - balanced */
--scale-ratio: 1.25;

/* Perfect Fourth (1.333) - dramatic */
--scale-ratio: 1.333;

/* Augmented Fourth (1.414) - modern */
--scale-ratio: 1.414;

/* Perfect Fifth (1.5) - bold */
--scale-ratio: 1.5;

/* Golden Ratio (1.618) - classical */
--scale-ratio: 1.618;
```

Apply the ratio to generate size scales:

```css
/* Base size: 16px = 1rem */
--font-size-base: 1rem;

/* Scale up */
--font-size-lg: calc(var(--font-size-base) * 1.25);
--font-size-xl: calc(var(--font-size-lg) * 1.25);
--font-size-2xl: calc(var(--font-size-xl) * 1.25);
--font-size-3xl: calc(var(--font-size-2xl) * 1.25);

/* Scale down */
--font-size-sm: calc(var(--font-size-base) / 1.25);
--font-size-xs: calc(var(--font-size-sm) / 1.25);
```

### Size Scale Tokens

Define concrete size tokens with rem values for predictable sizing:

```css
--font-size-xs: 0.75rem;    /* 12px */
--font-size-sm: 0.875rem;   /* 14px */
--font-size-base: 1rem;     /* 16px */
--font-size-md: 1rem;       /* 16px (alias for base) */
--font-size-lg: 1.125rem;   /* 18px */
--font-size-xl: 1.25rem;    /* 20px */
--font-size-2xl: 1.5rem;    /* 24px */
--font-size-3xl: 1.875rem;  /* 30px */
--font-size-4xl: 2.25rem;   /* 36px */
--font-size-5xl: 3rem;      /* 48px */
--font-size-6xl: 3.75rem;   /* 60px */
--font-size-7xl: 4.5rem;    /* 72px */
--font-size-8xl: 6rem;      /* 96px */
--font-size-9xl: 8rem;      /* 128px */
```

Create semantic type scale mappings:

```css
--font-size-display-1: var(--font-size-7xl);
--font-size-display-2: var(--font-size-6xl);
--font-size-h1: var(--font-size-5xl);
--font-size-h2: var(--font-size-4xl);
--font-size-h3: var(--font-size-3xl);
--font-size-h4: var(--font-size-2xl);
--font-size-h5: var(--font-size-xl);
--font-size-h6: var(--font-size-lg);
--font-size-body: var(--font-size-base);
--font-size-caption: var(--font-size-sm);
--font-size-overline: var(--font-size-xs);
```

### Weight Mappings

Map semantic weight names to numeric values:

```css
--font-weight-thin: 100;
--font-weight-extralight: 200;
--font-weight-light: 300;
--font-weight-normal: 400;
--font-weight-medium: 500;
--font-weight-semibold: 600;
--font-weight-bold: 700;
--font-weight-extrabold: 800;
--font-weight-black: 900;

/* Semantic aliases */
--font-weight-body: var(--font-weight-normal);
--font-weight-heading: var(--font-weight-bold);
--font-weight-emphasis: var(--font-weight-semibold);
--font-weight-ui: var(--font-weight-medium);
--font-weight-label: var(--font-weight-medium);
```

Ensure your chosen font family supports these weights. Variable fonts offer fine-grained control:

```css
@font-face {
  font-family: 'Inter';
  font-weight: 100 900;
  font-style: normal;
  src: url('/fonts/Inter-Variable.woff2') format('woff2');
}

/* Use any weight between 100-900 */
.custom-weight {
  font-weight: 537; /* Precise control with variable fonts */
}
```

### Line Height Defaults

Set line heights based on content type and reading context:

```css
/* Tight (large headings) */
--line-height-tight: 1.1;
--line-height-snug: 1.25;

/* Normal (UI elements) */
--line-height-normal: 1.5;

/* Relaxed (body text) */
--line-height-relaxed: 1.625;
--line-height-loose: 2;

/* Semantic mapping */
--line-height-heading: var(--line-height-tight);
--line-height-subheading: var(--line-height-snug);
--line-height-body: var(--line-height-normal);
--line-height-paragraph: var(--line-height-relaxed);
--line-height-caption: var(--line-height-snug);
--line-height-ui: var(--line-height-normal);
```

Use unitless values for line-height to maintain proportional scaling:

```css
/* Good: scales with font size */
line-height: 1.5;

/* Avoid: fixed height doesn't scale */
line-height: 24px;
```

Match line-height to text width for optimal readability:

```css
/* Wide text blocks need more line height */
.prose {
  max-width: 65ch;
  line-height: var(--line-height-relaxed);
}

/* Narrow text blocks need less line height */
.sidebar {
  max-width: 35ch;
  line-height: var(--line-height-normal);
}
```

### Letter Spacing Adjustments

Apply tracking adjustments for optical balance:

```css
/* Positive tracking (loosen) */
--letter-spacing-wide: 0.025em;
--letter-spacing-wider: 0.05em;
--letter-spacing-widest: 0.1em;

/* Negative tracking (tighten) */
--letter-spacing-tight: -0.025em;
--letter-spacing-tighter: -0.05em;

/* Normal tracking */
--letter-spacing-normal: 0;

/* Semantic usage */
--letter-spacing-heading: var(--letter-spacing-tight);
--letter-spacing-display: var(--letter-spacing-tighter);
--letter-spacing-body: var(--letter-spacing-normal);
--letter-spacing-caption: var(--letter-spacing-wide);
--letter-spacing-button: var(--letter-spacing-wide);
--letter-spacing-label: var(--letter-spacing-wider);
--letter-spacing-overline: var(--letter-spacing-widest);
```

Apply tighter tracking to large text and looser tracking to small text:

```css
h1 {
  font-size: var(--font-size-5xl);
  letter-spacing: var(--letter-spacing-tighter);
}

.caption {
  font-size: var(--font-size-sm);
  letter-spacing: var(--letter-spacing-wider);
  text-transform: uppercase;
}
```

## Spacing System

### Base Unit Choice

Select a base spacing unit that divides evenly and supports consistent layouts. The 4px and 8px systems are most common.

**4px base system:**

```css
--spacing-unit: 0.25rem; /* 4px */

--spacing-1: calc(var(--spacing-unit) * 1);  /* 4px */
--spacing-2: calc(var(--spacing-unit) * 2);  /* 8px */
--spacing-3: calc(var(--spacing-unit) * 3);  /* 12px */
--spacing-4: calc(var(--spacing-unit) * 4);  /* 16px */
--spacing-5: calc(var(--spacing-unit) * 5);  /* 20px */
--spacing-6: calc(var(--spacing-unit) * 6);  /* 24px */
--spacing-8: calc(var(--spacing-unit) * 8);  /* 32px */
--spacing-10: calc(var(--spacing-unit) * 10); /* 40px */
--spacing-12: calc(var(--spacing-unit) * 12); /* 48px */
--spacing-16: calc(var(--spacing-unit) * 16); /* 64px */
--spacing-20: calc(var(--spacing-unit) * 20); /* 80px */
--spacing-24: calc(var(--spacing-unit) * 24); /* 96px */
```

**8px base system:**

```css
--spacing-unit: 0.5rem; /* 8px */

--spacing-1: calc(var(--spacing-unit) * 1);  /* 8px */
--spacing-2: calc(var(--spacing-unit) * 2);  /* 16px */
--spacing-3: calc(var(--spacing-unit) * 3);  /* 24px */
--spacing-4: calc(var(--spacing-unit) * 4);  /* 32px */
--spacing-6: calc(var(--spacing-unit) * 6);  /* 48px */
--spacing-8: calc(var(--spacing-unit) * 8);  /* 64px */
--spacing-12: calc(var(--spacing-unit) * 12); /* 96px */
```

Choose 4px for fine-grained control, 8px for faster decisions and fewer options.

### Complete Spacing Scale

Define a comprehensive scale for margin, padding, and gap properties:

```css
--spacing-0: 0;
--spacing-px: 1px;
--spacing-0-5: 0.125rem;  /* 2px */
--spacing-1: 0.25rem;     /* 4px */
--spacing-1-5: 0.375rem;  /* 6px */
--spacing-2: 0.5rem;      /* 8px */
--spacing-2-5: 0.625rem;  /* 10px */
--spacing-3: 0.75rem;     /* 12px */
--spacing-3-5: 0.875rem;  /* 14px */
--spacing-4: 1rem;        /* 16px */
--spacing-5: 1.25rem;     /* 20px */
--spacing-6: 1.5rem;      /* 24px */
--spacing-7: 1.75rem;     /* 28px */
--spacing-8: 2rem;        /* 32px */
--spacing-9: 2.25rem;     /* 36px */
--spacing-10: 2.5rem;     /* 40px */
--spacing-11: 2.75rem;    /* 44px */
--spacing-12: 3rem;       /* 48px */
--spacing-14: 3.5rem;     /* 56px */
--spacing-16: 4rem;       /* 64px */
--spacing-20: 5rem;       /* 80px */
--spacing-24: 6rem;       /* 96px */
--spacing-28: 7rem;       /* 112px */
--spacing-32: 8rem;       /* 128px */
--spacing-36: 9rem;       /* 144px */
--spacing-40: 10rem;      /* 160px */
--spacing-44: 11rem;      /* 176px */
--spacing-48: 12rem;      /* 192px */
--spacing-52: 13rem;      /* 208px */
--spacing-56: 14rem;      /* 224px */
--spacing-60: 15rem;      /* 240px */
--spacing-64: 16rem;      /* 256px */
--spacing-72: 18rem;      /* 288px */
--spacing-80: 20rem;      /* 320px */
--spacing-96: 24rem;      /* 384px */
```

### Touch Target Minimums

Ensure interactive elements meet minimum size requirements for accessibility and usability:

```css
/* WCAG 2.1 Level AAA (minimum 44x44px) */
--touch-target-min-wcag: 2.75rem; /* 44px */

/* Material Design (minimum 48x48px) */
--touch-target-min-material: 3rem; /* 48px */

/* Apple HIG (minimum 44x44pt) */
--touch-target-min-apple: 2.75rem; /* 44px */

/* Large targets (outdoor, gloves, motor impairments) */
--touch-target-min-large: 3.5rem; /* 56px */

/* Button minimum heights */
--button-height-sm: var(--touch-target-min-wcag);
--button-height-md: var(--touch-target-min-material);
--button-height-lg: var(--touch-target-min-large);

/* Icon button sizes */
--icon-button-size-sm: var(--touch-target-min-wcag);
--icon-button-size-md: var(--touch-target-min-material);
--icon-button-size-lg: var(--touch-target-min-large);
```

Apply touch targets to interactive components:

```css
.button {
  min-height: var(--touch-target-min-material);
  min-width: var(--touch-target-min-material);
  padding: var(--spacing-3) var(--spacing-6);
}

.checkbox-wrapper {
  min-height: var(--touch-target-min-wcag);
  min-width: var(--touch-target-min-wcag);
  display: flex;
  align-items: center;
  justify-content: center;
}

.icon-button {
  width: var(--icon-button-size-md);
  height: var(--icon-button-size-md);
  display: flex;
  align-items: center;
  justify-content: center;
}
```

Add safe spacing between touch targets:

```css
/* Minimum 8px spacing between touch targets */
.button-group {
  display: flex;
  gap: var(--spacing-2);
}

/* Increase spacing on touch devices */
@media (pointer: coarse) {
  .button-group {
    gap: var(--spacing-3);
  }
}
```

### Component-Specific Spacing Patterns

Create semantic spacing tokens for common component patterns:

```css
/* Card spacing */
--spacing-card-padding: var(--spacing-6);
--spacing-card-gap: var(--spacing-4);
--spacing-card-header-gap: var(--spacing-3);

/* Form spacing */
--spacing-form-field-gap: var(--spacing-4);
--spacing-form-label-gap: var(--spacing-2);
--spacing-form-section-gap: var(--spacing-8);
--spacing-form-group-gap: var(--spacing-6);

/* Layout spacing */
--spacing-section-gap: var(--spacing-16);
--spacing-section-padding-y: var(--spacing-20);
--spacing-section-padding-x: var(--spacing-6);
--spacing-container-padding: var(--spacing-6);
--spacing-grid-gap: var(--spacing-4);
--spacing-stack-gap: var(--spacing-6);

/* Navigation spacing */
--spacing-nav-item-gap: var(--spacing-2);
--spacing-nav-padding: var(--spacing-4);
--spacing-nav-section-gap: var(--spacing-6);

/* List spacing */
--spacing-list-gap: var(--spacing-3);
--spacing-list-item-padding: var(--spacing-4);

/* Modal spacing */
--spacing-modal-padding: var(--spacing-6);
--spacing-modal-content-gap: var(--spacing-4);
--spacing-modal-footer-gap: var(--spacing-3);
```

## Visual Tokens

### Shadow Elevation System

Create a layered elevation system using box shadows to establish visual hierarchy:

```css
/* No elevation */
--shadow-none: none;

/* Subtle lift (cards, buttons) */
--shadow-xs: 0 1px 2px 0 rgb(0 0 0 / 0.05);
--shadow-sm: 0 1px 3px 0 rgb(0 0 0 / 0.1),
             0 1px 2px -1px rgb(0 0 0 / 0.1);

/* Medium elevation (dropdowns, popovers) */
--shadow-md: 0 4px 6px -1px rgb(0 0 0 / 0.1),
             0 2px 4px -2px rgb(0 0 0 / 0.1);

/* High elevation (modals, drawers) */
--shadow-lg: 0 10px 15px -3px rgb(0 0 0 / 0.1),
             0 4px 6px -4px rgb(0 0 0 / 0.1);
--shadow-xl: 0 20px 25px -5px rgb(0 0 0 / 0.1),
             0 8px 10px -6px rgb(0 0 0 / 0.1);

/* Maximum elevation (notifications, tooltips) */
--shadow-2xl: 0 25px 50px -12px rgb(0 0 0 / 0.25);

/* Inner shadow (inset inputs) */
--shadow-inner: inset 0 2px 4px 0 rgb(0 0 0 / 0.05);

/* Colored shadows for emphasis */
--shadow-primary: 0 8px 16px -4px rgb(var(--color-primary-500) / 0.3);
--shadow-success: 0 8px 16px -4px rgb(var(--color-success-500) / 0.3);
--shadow-error: 0 8px 16px -4px rgb(var(--color-error-500) / 0.3);
```

Apply shadows based on component elevation:

```css
.card {
  box-shadow: var(--shadow-sm);
  transition: box-shadow var(--duration-fast) var(--ease-out);
}

.card:hover {
  box-shadow: var(--shadow-md);
}

.dropdown-menu {
  box-shadow: var(--shadow-lg);
}

.modal {
  box-shadow: var(--shadow-2xl);
}

.input {
  box-shadow: var(--shadow-inner);
}

.input:focus {
  box-shadow: var(--shadow-inner),
              0 0 0 3px var(--color-primary-200);
}

.button-primary {
  box-shadow: var(--shadow-sm);
}

.button-primary:hover {
  box-shadow: var(--shadow-primary);
}
```

### Border Radius Personality

Define border radius tokens that establish interface personality:

```css
/* Sharp (technical, precise) */
--radius-none: 0;
--radius-sharp: 0.125rem; /* 2px */

/* Soft (friendly, modern) */
--radius-sm: 0.25rem;   /* 4px */
--radius-md: 0.375rem;  /* 6px */
--radius-lg: 0.5rem;    /* 8px */
--radius-xl: 0.75rem;   /* 12px */
--radius-2xl: 1rem;     /* 16px */
--radius-3xl: 1.5rem;   /* 24px */

/* Rounded (playful, organic) */
--radius-full: 9999px;  /* Pill shape */

/* Component-specific */
--radius-button: var(--radius-lg);
--radius-button-sm: var(--radius-md);
--radius-button-lg: var(--radius-xl);
--radius-card: var(--radius-xl);
--radius-modal: var(--radius-2xl);
--radius-input: var(--radius-md);
--radius-avatar: var(--radius-full);
--radius-badge: var(--radius-full);
--radius-chip: var(--radius-full);
--radius-tooltip: var(--radius-md);
```

Use consistent radius across related components:

```css
.card {
  border-radius: var(--radius-card);
}

.card-image {
  /* Only round top corners */
  border-radius: var(--radius-card) var(--radius-card) 0 0;
}

.button {
  border-radius: var(--radius-button);
}

.input {
  border-radius: var(--radius-input);
}
```

### Z-Index Layers

Establish a consistent stacking context system:

```css
/* Base layer */
--z-index-base: 0;
--z-index-below: -1;

/* Content layers */
--z-index-dropdown: 10;
--z-index-sticky: 20;
--z-index-fixed: 30;
--z-index-backdrop: 40;
--z-index-modal: 50;
--z-index-popover: 60;
--z-index-toast: 70;
--z-index-tooltip: 80;

/* System layers */
--z-index-debug: 90;
--z-index-max: 999;
```

Use semantic names for component-specific layers:

```css
--z-index-header: var(--z-index-sticky);
--z-index-sidebar: var(--z-index-fixed);
--z-index-notification: var(--z-index-toast);
--z-index-dialog: var(--z-index-modal);
--z-index-menu: var(--z-index-dropdown);
```

Apply z-index systematically:

```css
.header {
  position: sticky;
  top: 0;
  z-index: var(--z-index-header);
}

.modal-backdrop {
  position: fixed;
  inset: 0;
  z-index: var(--z-index-backdrop);
}

.modal {
  position: fixed;
  z-index: var(--z-index-modal);
}

.toast {
  position: fixed;
  z-index: var(--z-index-toast);
}
```

### Animation Durations

Define timing tokens for consistent motion:

```css
/* Ultra fast (micro-interactions) */
--duration-instant: 100ms;

/* Fast (hover, focus states) */
--duration-fast: 150ms;

/* Normal (most transitions) */
--duration-normal: 250ms;

/* Slow (complex animations) */
--duration-slow: 350ms;
--duration-slower: 500ms;

/* Very slow (page transitions) */
--duration-slowest: 750ms;

/* Extra slow (special effects) */
--duration-glacial: 1000ms;
```

Match duration to animation complexity:

```css
/* Simple property changes: fast */
.button {
  transition: background-color var(--duration-fast) var(--ease-out);
}

/* Multiple properties: normal */
.card {
  transition:
    transform var(--duration-normal) var(--ease-out),
    box-shadow var(--duration-normal) var(--ease-out);
}

/* Complex animations: slow */
.modal {
  animation: modal-enter var(--duration-slow) var(--ease-entrance);
}

/* Page transitions: slower */
.page-transition {
  animation: page-enter var(--duration-slower) var(--ease-entrance);
}
```

### Easing Functions

Create natural motion with easing curves:

```css
/* Standard easing */
--ease-linear: linear;
--ease-in: cubic-bezier(0.4, 0, 1, 1);
--ease-out: cubic-bezier(0, 0, 0.2, 1);
--ease-in-out: cubic-bezier(0.4, 0, 0.2, 1);

/* Custom easing (Material Design) */
--ease-standard: cubic-bezier(0.4, 0, 0.2, 1);
--ease-decelerate: cubic-bezier(0, 0, 0.2, 1);
--ease-accelerate: cubic-bezier(0.4, 0, 1, 1);

/* Bounce and elastic */
--ease-bounce: cubic-bezier(0.68, -0.55, 0.265, 1.55);
--ease-elastic: cubic-bezier(0.68, -0.6, 0.32, 1.6);

/* Smooth and natural */
--ease-smooth: cubic-bezier(0.25, 0.1, 0.25, 1);
--ease-emphasis: cubic-bezier(0.37, 0, 0.63, 1);

/* Semantic mapping */
--ease-entrance: var(--ease-decelerate);
--ease-exit: var(--ease-accelerate);
--ease-transition: var(--ease-standard);
--ease-interactive: var(--ease-out);
```

Apply duration and easing together:

```css
.button {
  transition:
    background-color var(--duration-fast) var(--ease-out),
    transform var(--duration-fast) var(--ease-out),
    box-shadow var(--duration-fast) var(--ease-out);
}

.modal {
  animation: modal-enter var(--duration-normal) var(--ease-entrance);
}

@keyframes modal-enter {
  from {
    opacity: 0;
    transform: scale(0.95) translateY(-20px);
  }
  to {
    opacity: 1;
    transform: scale(1) translateY(0);
  }
}

.drawer {
  transition: transform var(--duration-slow) var(--ease-standard);
}

.drawer.is-open {
  transform: translateX(0);
}

.drawer.is-closed {
  transform: translateX(-100%);
}
```

### Opacity Scales

Define opacity tokens for layering and states:

```css
/* Opacity scale */
--opacity-0: 0;
--opacity-5: 0.05;
--opacity-10: 0.1;
--opacity-20: 0.2;
--opacity-30: 0.3;
--opacity-40: 0.4;
--opacity-50: 0.5;
--opacity-60: 0.6;
--opacity-70: 0.7;
--opacity-80: 0.8;
--opacity-90: 0.9;
--opacity-95: 0.95;
--opacity-100: 1;

/* Semantic opacity */
--opacity-disabled: var(--opacity-40);
--opacity-secondary: var(--opacity-70);
--opacity-hover: var(--opacity-90);
--opacity-backdrop: var(--opacity-60);
--opacity-overlay: var(--opacity-80);
```

Apply opacity to states and overlays:

```css
.button:disabled {
  opacity: var(--opacity-disabled);
  cursor: not-allowed;
}

.secondary-text {
  opacity: var(--opacity-secondary);
}

.backdrop {
  background-color: rgb(0 0 0 / var(--opacity-backdrop));
}

.loading-overlay {
  background-color: rgb(255 255 255 / var(--opacity-overlay));
}
```

## Token Implementation

Organize tokens in CSS custom properties for runtime theming:

```css
:root {
  /* Color tokens */
  --color-primary-500: hsl(220, 85%, 50%);
  --color-text-primary: var(--color-neutral-900);
  --color-bg-primary: var(--color-neutral-50);

  /* Typography tokens */
  --font-size-base: 1rem;
  --font-weight-normal: 400;
  --line-height-normal: 1.5;

  /* Spacing tokens */
  --spacing-4: 1rem;
  --spacing-6: 1.5rem;

  /* Visual effect tokens */
  --shadow-md: 0 4px 6px -1px rgb(0 0 0 / 0.1);
  --radius-lg: 0.5rem;

  /* Animation tokens */
  --duration-fast: 150ms;
  --ease-out: cubic-bezier(0, 0, 0.2, 1);
}
```

Use tokens in component styles:

```css
.card {
  padding: var(--spacing-6);
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-sm);
  background-color: var(--color-bg-elevated);
  transition:
    box-shadow var(--duration-fast) var(--ease-out),
    transform var(--duration-fast) var(--ease-out);
}

.card:hover {
  box-shadow: var(--shadow-md);
  transform: translateY(-2px);
}

.heading {
  font-family: var(--font-display);
  font-size: var(--font-size-3xl);
  font-weight: var(--font-weight-bold);
  line-height: var(--line-height-tight);
  letter-spacing: var(--letter-spacing-tight);
  color: var(--color-text-primary);
}

.button {
  padding: var(--spacing-3) var(--spacing-6);
  border-radius: var(--radius-button);
  font-weight: var(--font-weight-medium);
  letter-spacing: var(--letter-spacing-wide);
  transition:
    background-color var(--duration-fast) var(--ease-out),
    transform var(--duration-fast) var(--ease-out);
}
```

Export tokens for JavaScript frameworks:

```js
// tokens.js
export const tokens = {
  color: {
    primary: {
      50: 'hsl(220, 75%, 98%)',
      500: 'hsl(220, 85%, 50%)',
      900: 'hsl(220, 85%, 22%)',
    },
    text: {
      primary: 'var(--color-neutral-900)',
      secondary: 'var(--color-neutral-600)',
    },
  },
  spacing: {
    4: '1rem',
    6: '1.5rem',
  },
  fontSize: {
    base: '1rem',
    lg: '1.125rem',
  },
  shadow: {
    sm: '0 1px 3px 0 rgb(0 0 0 / 0.1)',
    md: '0 4px 6px -1px rgb(0 0 0 / 0.1)',
  },
}
```

Create theme variants:

```css
/* Light theme (default) */
:root {
  --color-bg-primary: var(--color-neutral-50);
  --color-text-primary: var(--color-neutral-900);
}

/* Dark theme */
[data-theme="dark"] {
  --color-bg-primary: var(--color-neutral-900);
  --color-text-primary: var(--color-neutral-50);
}

/* High contrast theme */
[data-theme="high-contrast"] {
  --color-bg-primary: hsl(0, 0%, 100%);
  --color-text-primary: hsl(0, 0%, 0%);
  --color-border-default: hsl(0, 0%, 0%);
}
```

This token system provides the foundation for consistent, maintainable design systems that scale across products and platforms.