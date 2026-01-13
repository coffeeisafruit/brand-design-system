---
name: Brand Design System
description: This skill should be used when the user asks to "create a brand guide", "generate design tokens", "build a design system", "create CSS variables", "make it responsive", "mobile-first design", "WCAG compliant", "accessibility", "create typography scale", "build spacing system", "export tokens to Tailwind", "responsive breakpoints", "touch targets", "color contrast", "dark mode tokens", or mentions brand consistency, design tokens, responsive layouts, or accessible design. Complements the frontend-design skill by providing systematic brand infrastructure.
version: 1.0.0
---

# Brand Design System

## Purpose

This skill creates systematic design infrastructure that ensures visual consistency, accessibility, and responsive behavior across digital products. It focuses on establishing design tokens, responsive patterns, accessibility standards, and platform-agnostic token systems that can be exported to CSS variables, Tailwind configs, or JSON formats.

Unlike the `frontend-design` skill which handles aesthetic creativity and component implementation, this skill provides the foundational system: the color palettes, typography scales, spacing rhythms, and breakpoint strategies that make designs scalable and maintainable. Use this skill when establishing brand guidelines, creating design tokens, implementing responsive layouts, ensuring WCAG compliance, or building reusable design infrastructure.

## Brand Discovery

Before generating any design tokens or system artifacts, gather essential context through these discovery questions:

**Industry and Domain Context**
- What industry or domain does this brand operate in? (SaaS, e-commerce, healthcare, education, etc.)
- What is the primary product or service?
- Who is the target audience? (Demographics, technical proficiency, accessibility needs)
- What is the brand personality? (Professional, playful, minimalist, bold, trustworthy, innovative)

**Existing Brand Assets**
- Are there existing brand colors, logos, or typography?
- Is there an existing website or app to reference?
- Are there competitor sites or reference brands that inspire the desired direction?
- What brand assets already exist? (Logo files, color codes, font licenses)

**Platform and Technical Context**
- What platforms will this design system support? (Web, iOS, Android, desktop apps)
- What is the tech stack? (React, Vue, vanilla HTML/CSS, React Native, Flutter)
- Are there framework preferences? (Tailwind, styled-components, CSS Modules, Sass)
- What browsers and devices must be supported?
- Are there performance constraints? (Bundle size, initial load time)

**Accessibility and Compliance Requirements**
- What accessibility standard must be met? (WCAG 2.1 AA is baseline, AAA for government/healthcare)
- Are there users with specific accessibility needs?
- Are there legal compliance requirements? (ADA, Section 508, EU accessibility directive)
- Should dark mode be supported from day one?

**Design System Scope**
- Is this a greenfield project or retrofitting an existing product?
- How many team members will use this system?
- What level of documentation is needed?
- Should design tokens integrate with Figma, Sketch, or other design tools?

Gather this context before proceeding. If the user doesn't provide information, make reasonable assumptions based on industry norms but document those assumptions clearly.

## Design Token Categories

Design tokens are the atomic units of a design system. They represent design decisions as data, enabling consistency across platforms and frameworks.

### Colors

Establish semantic color scales with clear naming conventions:

**Base Palette**: Define primary, secondary, accent, neutral, and semantic colors (success, warning, error, info). Use a scale system (50-900 or 100-900) for each color family to provide tonal variations.

**Semantic Tokens**: Map base colors to functional purposes:
- `text-primary`, `text-secondary`, `text-disabled`
- `bg-primary`, `bg-secondary`, `bg-subtle`
- `border-default`, `border-subtle`, `border-strong`
- `action-primary`, `action-hover`, `action-active`, `action-disabled`

**Accessibility**: Ensure all color pairs meet WCAG 2.1 AA contrast ratios (4.5:1 for normal text, 3:1 for large text, 3:1 for UI components). Document contrast ratios explicitly.

**Dark Mode**: Create parallel token sets for dark themes. Use semantic naming so `bg-primary` automatically switches between light and dark contexts.

### Typography

Build a type scale that works across devices:

**Font Families**: Define font stacks with web-safe fallbacks:
- Heading font (display, brand-forward)
- Body font (highly legible, optimized for reading)
- Monospace font (code, technical content)

**Type Scale**: Use a modular scale (1.125, 1.25, or 1.333 ratio) to generate harmonious font sizes. Define sizes with semantic names:
- `text-xs`, `text-sm`, `text-base`, `text-lg`, `text-xl`, `text-2xl`, `text-3xl`, `text-4xl`

**Line Heights**: Set unitless line heights optimized for readability (1.2 for headings, 1.5 for body, 1.6 for dense content).

**Font Weights**: Establish weight scale (300, 400, 500, 600, 700) with semantic mappings (`font-normal`, `font-medium`, `font-semibold`, `font-bold`).

**Responsive Typography**: Define fluid type scales that scale smoothly between breakpoints using `clamp()` or viewport units.

### Spacing

Create a consistent spatial rhythm:

**Base Unit**: Establish a base spacing unit (typically 4px or 8px) and build a scale:
- `space-0`: 0
- `space-1`: 4px (0.25rem)
- `space-2`: 8px (0.5rem)
- `space-3`: 12px (0.75rem)
- `space-4`: 16px (1rem)
- `space-5`: 20px (1.25rem)
- `space-6`: 24px (1.5rem)
- `space-8`: 32px (2rem)
- `space-10`: 40px (2.5rem)
- `space-12`: 48px (3rem)
- `space-16`: 64px (4rem)
- `space-20`: 80px (5rem)

**Semantic Spacing**: Map spacing tokens to functional uses like `gap-section`, `gap-component`, `gap-element`, `padding-card`, `margin-stack`.

### Elevation and Shadows

Define shadow layers for depth perception:

Create a shadow scale from subtle to prominent (shadow-sm, shadow-md, shadow-lg, shadow-xl). Specify x-offset, y-offset, blur, spread, and color with alpha transparency. Ensure shadows remain visible in both light and dark modes.

### Border Radius

Establish corner rounding that reinforces brand personality:
- `radius-none`: 0
- `radius-sm`: 2px or 4px
- `radius-md`: 6px or 8px
- `radius-lg`: 12px or 16px
- `radius-xl`: 20px or 24px
- `radius-full`: 9999px (pills, circles)

### Animation and Motion

Define timing functions and durations:

**Durations**: `duration-instant` (100ms), `duration-fast` (200ms), `duration-moderate` (300ms), `duration-slow` (500ms).

**Easings**: `ease-in`, `ease-out`, `ease-in-out`, `ease-bounce`, `ease-spring`.

**Accessibility**: Respect `prefers-reduced-motion` and disable or reduce animations for users who need it.

## Responsive Foundation

Build mobile-first, fluid layouts that adapt seamlessly across devices.

### Breakpoint System

Define breakpoints based on content needs, not specific devices:

| Breakpoint | Min Width | Target Devices | Notes |
|------------|-----------|----------------|-------|
| `xs` | 0px | Small phones | Default, mobile-first base |
| `sm` | 640px | Large phones | Landscape phones |
| `md` | 768px | Tablets | Portrait tablets, small laptops |
| `lg` | 1024px | Laptops | Standard laptop screens |
| `xl` | 1280px | Desktops | Large desktop monitors |
| `2xl` | 1536px | Large displays | Ultra-wide, 4K displays |

Use `min-width` media queries (mobile-first approach) rather than `max-width`. Design for the smallest screen first, then progressively enhance for larger viewports.

### Mobile-First Philosophy

Start with constraints:
1. Design for touch targets (minimum 44x44px per Apple, 48x48px per Android)
2. Optimize for single-column layouts
3. Prioritize content hierarchy ruthlessly
4. Use vertical stacking as default
5. Minimize horizontal scrolling
6. Ensure readable text without zooming (16px minimum body text)

As viewports expand, introduce:
- Multi-column layouts
- Larger imagery and media
- Expanded navigation (hamburger → full nav)
- Sidebar content
- Increased white space

### Fluid Typography

Implement responsive type that scales smoothly between breakpoints using CSS `clamp()`:

```css
font-size: clamp(1rem, 0.875rem + 0.5vw, 1.25rem);
```

This creates a minimum size (1rem), a maximum size (1.25rem), and a viewport-relative size (0.875rem + 0.5vw) that scales fluidly between them.

Define fluid scales for:
- Body text (16px → 18px)
- Headings (24px → 48px for h1, scaled proportionally for h2-h6)
- UI elements (button text, labels, captions)

### Container and Grid Systems

**Container widths**: Define max-widths for content containers that prevent excessively wide line lengths (optimal: 60-75 characters per line for body text).

**Grid systems**: Use CSS Grid or flexbox with gap tokens from the spacing scale. Define common layout patterns (sidebar layout, card grid, masonry, holy grail).

## Accessibility Baseline

Ensure WCAG 2.1 Level AA compliance as the minimum standard.

### Color Contrast

**Text Contrast**:
- Normal text (< 18px or < 14px bold): 4.5:1 minimum contrast ratio
- Large text (≥ 18px or ≥ 14px bold): 3:1 minimum contrast ratio

**UI Component Contrast**:
- Interactive elements (buttons, form inputs, focus indicators): 3:1 minimum contrast ratio
- Graphical objects (icons, charts): 3:1 minimum contrast ratio

**Tools**: Use automated contrast checkers and document contrast ratios for all color pairings in the design system.

### Focus Management

**Visible Focus Indicators**: All interactive elements must have clearly visible focus states. Use outline or ring styles with high contrast (3:1 minimum).

**Focus Order**: Ensure logical tab order that follows visual layout. Avoid `tabindex` values greater than 0.

**Skip Links**: Provide skip navigation links for keyboard users to bypass repetitive content.

### Touch Targets and Interactive Elements

**Minimum Size**: Interactive elements must be at least 44x44px (iOS) or 48x48px (Android Material Design).

**Spacing**: Maintain adequate spacing between touch targets (minimum 8px separation) to prevent accidental activation.

**States**: Define clear visual states for interactive elements:
- Default (resting state)
- Hover (pointer devices)
- Focus (keyboard navigation)
- Active (being pressed)
- Disabled (non-interactive)

### Motion and Animation

**Respect User Preferences**: Honor `prefers-reduced-motion` media query. Provide alternative visual cues (fade, color change) instead of motion for users who need it.

**Duration**: Keep animations brief (200-500ms) to avoid delaying user interaction.

**Purpose**: Use motion intentionally to guide attention, indicate state changes, or provide feedback—never purely decorative motion.

### Screen Reader Support

**Semantic HTML**: Use proper heading hierarchy (h1-h6), landmark elements (header, nav, main, aside, footer), and semantic tags (button, a, input).

**Alternative Text**: Provide descriptive alt text for images, icons, and graphical content.

**ARIA Labels**: Use ARIA attributes (`aria-label`, `aria-describedby`, `aria-live`) when semantic HTML is insufficient.

**Form Accessibility**: Associate labels with form inputs, provide error messages, indicate required fields clearly.

### Testing Recommendations

- Use automated tools (axe, Lighthouse, WAVE) as first pass
- Conduct manual keyboard navigation testing
- Test with screen readers (VoiceOver, NVDA, JAWS)
- Test with color blindness simulators
- Validate with users who have disabilities

## Output Generation

Generate design tokens in multiple formats to support diverse workflows and tech stacks.

### CSS Variables

Export tokens as CSS custom properties for maximum flexibility and browser support:

```css
:root {
  /* Colors */
  --color-primary-500: #3b82f6;
  --color-text-primary: #1f2937;

  /* Typography */
  --font-family-sans: system-ui, sans-serif;
  --font-size-base: 1rem;
  --line-height-normal: 1.5;

  /* Spacing */
  --space-4: 1rem;
  --space-8: 2rem;

  /* Shadows */
  --shadow-md: 0 4px 6px rgba(0, 0, 0, 0.1);
}

[data-theme="dark"] {
  --color-text-primary: #f9fafb;
  /* Dark mode overrides */
}
```

### Tailwind Configuration

Generate a Tailwind config that extends or replaces default tokens:

```javascript
module.exports = {
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#eff6ff',
          500: '#3b82f6',
          900: '#1e3a8a',
        },
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
      },
      spacing: {
        '18': '4.5rem',
      },
    },
  },
};
```

### JSON Format

Provide structured JSON for tool integration (Style Dictionary, Figma plugins, documentation generators):

```json
{
  "color": {
    "primary": {
      "500": {
        "value": "#3b82f6",
        "type": "color",
        "description": "Primary brand color"
      }
    }
  },
  "font": {
    "size": {
      "base": {
        "value": "16px",
        "type": "fontSize"
      }
    }
  }
}
```

### Platform-Specific Exports

When needed, generate platform-specific formats:
- **iOS**: Swift files with UIColor, CGFloat values
- **Android**: XML resource files for colors, dimensions, styles
- **React Native**: JavaScript objects with platform-specific sizing

### Documentation

Generate human-readable documentation alongside token files:
- Visual swatches for colors with hex, RGB, HSL values and contrast ratios
- Type specimen sheets showing font families, sizes, weights, line heights
- Spacing scale visualizations
- Component state examples with token usage

## Framework Guidance

This skill generates platform-agnostic design tokens that work across frameworks and platforms.

### Integration Patterns

**React/Vue/Svelte**: Import CSS variables into component stylesheets or use CSS-in-JS libraries that consume token objects.

**Vanilla HTML/CSS**: Link token CSS files in the `<head>` and reference variables in stylesheets.

**Tailwind**: Replace or extend the default Tailwind config with custom token values.

**Styled Components/Emotion**: Create a theme object from tokens and provide via ThemeProvider.

**CSS Preprocessors (Sass/Less)**: Convert CSS variables to Sass variables or use CSS variables directly for runtime theming.

### Framework-Specific Considerations

**React**: Consider using CSS Modules for scoped styles or styled-components for dynamic theming. Provide light/dark mode switching via context.

**Vue**: Use scoped styles with CSS variables or integrate with Vuetify/Quasar theming systems.

**Angular**: Leverage Angular Material theming or custom CSS variable integration.

**Static Site Generators (Gatsby, Next.js, Astro)**: Import global token CSS files in layout components or `_app` files.

### Avoid Framework Lock-in

Design tokens should be framework-agnostic. Store tokens in neutral formats (CSS variables, JSON) rather than framework-specific implementations. This enables:
- Migrating between frameworks without rebuilding the design system
- Sharing tokens across multiple codebases (web app, marketing site, mobile apps)
- Integrating with design tools like Figma via plugins

## Additional Resources

The `references/` directory contains detailed specifications and research:

- **`color-theory.md`**: Color psychology, palette generation strategies, contrast calculation methods
- **`typography-systems.md`**: Modular scales, vertical rhythm, font pairing principles
- **`accessibility-standards.md`**: Full WCAG 2.1 guidelines, testing procedures, assistive technology compatibility
- **`responsive-patterns.md`**: Common layout patterns, grid systems, container query strategies
- **`token-formats.md`**: Design token specifications (W3C Design Tokens format, Style Dictionary usage)

The `examples/` directory provides real-world implementations:

- **`saas-design-system/`**: Complete design system for a B2B SaaS product
- **`ecommerce-tokens/`**: E-commerce focused color palettes, product card patterns
- **`healthcare-accessible/`**: WCAG AAA compliant design system for healthcare applications
- **`dark-mode-implementation/`**: Robust dark mode token architecture with automatic switching

Consult these resources for deeper exploration of specific topics or when implementing advanced features like design token build pipelines, automated contrast checking, or multi-brand token management.

---

**When to Use This Skill**: Invoke this skill when establishing foundational design infrastructure, creating reusable token systems, ensuring accessibility compliance, or building responsive layouts. Use alongside `frontend-design` for complete design-to-code workflows where this skill provides the systematic foundation and `frontend-design` handles aesthetic implementation.
