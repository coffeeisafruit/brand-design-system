# Framework Export Formats

Export your design tokens to any framework or build system. This guide provides complete, copy-paste ready examples for CSS custom properties, Tailwind, JSON tokens, React, Vue, and HTMX patterns.

## CSS Custom Properties

CSS custom properties (CSS variables) provide the most flexible and universally supported approach. Use this format for any framework or vanilla implementations.

### Complete CSS Export

```css
/* theme.css - Core design tokens */

:root {
  /* Color Palette - Primary */
  --color-primary-50: #e3f2fd;
  --color-primary-100: #bbdefb;
  --color-primary-200: #90caf9;
  --color-primary-300: #64b5f6;
  --color-primary-400: #42a5f5;
  --color-primary-500: #2196f3;
  --color-primary-600: #1e88e5;
  --color-primary-700: #1976d2;
  --color-primary-800: #1565c0;
  --color-primary-900: #0d47a1;

  /* Color Palette - Neutral */
  --color-neutral-50: #fafafa;
  --color-neutral-100: #f5f5f5;
  --color-neutral-200: #eeeeee;
  --color-neutral-300: #e0e0e0;
  --color-neutral-400: #bdbdbd;
  --color-neutral-500: #9e9e9e;
  --color-neutral-600: #757575;
  --color-neutral-700: #616161;
  --color-neutral-800: #424242;
  --color-neutral-900: #212121;

  /* Semantic Colors */
  --color-background: var(--color-neutral-50);
  --color-surface: #ffffff;
  --color-text-primary: var(--color-neutral-900);
  --color-text-secondary: var(--color-neutral-600);
  --color-text-disabled: var(--color-neutral-400);

  --color-success: #4caf50;
  --color-warning: #ff9800;
  --color-error: #f44336;
  --color-info: #2196f3;

  /* Border Colors */
  --color-border-light: var(--color-neutral-200);
  --color-border: var(--color-neutral-300);
  --color-border-strong: var(--color-neutral-400);

  /* Typography Scale */
  --font-family-sans: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
  --font-family-serif: Georgia, Cambria, 'Times New Roman', Times, serif;
  --font-family-mono: 'SF Mono', Monaco, Consolas, 'Liberation Mono', 'Courier New', monospace;

  --font-size-xs: 0.75rem;    /* 12px */
  --font-size-sm: 0.875rem;   /* 14px */
  --font-size-base: 1rem;     /* 16px */
  --font-size-lg: 1.125rem;   /* 18px */
  --font-size-xl: 1.25rem;    /* 20px */
  --font-size-2xl: 1.5rem;    /* 24px */
  --font-size-3xl: 1.875rem;  /* 30px */
  --font-size-4xl: 2.25rem;   /* 36px */
  --font-size-5xl: 3rem;      /* 48px */

  --font-weight-normal: 400;
  --font-weight-medium: 500;
  --font-weight-semibold: 600;
  --font-weight-bold: 700;

  --line-height-tight: 1.25;
  --line-height-normal: 1.5;
  --line-height-relaxed: 1.75;

  /* Spacing Scale */
  --space-0: 0;
  --space-1: 0.25rem;   /* 4px */
  --space-2: 0.5rem;    /* 8px */
  --space-3: 0.75rem;   /* 12px */
  --space-4: 1rem;      /* 16px */
  --space-5: 1.25rem;   /* 20px */
  --space-6: 1.5rem;    /* 24px */
  --space-8: 2rem;      /* 32px */
  --space-10: 2.5rem;   /* 40px */
  --space-12: 3rem;     /* 48px */
  --space-16: 4rem;     /* 64px */
  --space-20: 5rem;     /* 80px */
  --space-24: 6rem;     /* 96px */

  /* Border Radius */
  --radius-none: 0;
  --radius-sm: 0.125rem;   /* 2px */
  --radius-base: 0.25rem;  /* 4px */
  --radius-md: 0.375rem;   /* 6px */
  --radius-lg: 0.5rem;     /* 8px */
  --radius-xl: 0.75rem;    /* 12px */
  --radius-2xl: 1rem;      /* 16px */
  --radius-full: 9999px;

  /* Shadows */
  --shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
  --shadow-base: 0 1px 3px 0 rgba(0, 0, 0, 0.1), 0 1px 2px -1px rgba(0, 0, 0, 0.1);
  --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -2px rgba(0, 0, 0, 0.1);
  --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -4px rgba(0, 0, 0, 0.1);
  --shadow-xl: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 8px 10px -6px rgba(0, 0, 0, 0.1);
  --shadow-inner: inset 0 2px 4px 0 rgba(0, 0, 0, 0.05);

  /* Z-Index Scale */
  --z-index-base: 0;
  --z-index-dropdown: 1000;
  --z-index-sticky: 1100;
  --z-index-fixed: 1200;
  --z-index-modal-backdrop: 1300;
  --z-index-modal: 1400;
  --z-index-popover: 1500;
  --z-index-tooltip: 1600;

  /* Transitions */
  --transition-fast: 150ms cubic-bezier(0.4, 0, 0.2, 1);
  --transition-base: 250ms cubic-bezier(0.4, 0, 0.2, 1);
  --transition-slow: 350ms cubic-bezier(0.4, 0, 0.2, 1);

  /* Container Widths */
  --container-sm: 640px;
  --container-md: 768px;
  --container-lg: 1024px;
  --container-xl: 1280px;
  --container-2xl: 1536px;
}

/* Dark Mode Overrides */
@media (prefers-color-scheme: dark) {
  :root {
    --color-background: var(--color-neutral-900);
    --color-surface: var(--color-neutral-800);
    --color-text-primary: var(--color-neutral-50);
    --color-text-secondary: var(--color-neutral-300);
    --color-text-disabled: var(--color-neutral-500);

    --color-border-light: var(--color-neutral-700);
    --color-border: var(--color-neutral-600);
    --color-border-strong: var(--color-neutral-500);
  }
}

/* Explicit Dark Mode Class */
[data-theme="dark"] {
  --color-background: var(--color-neutral-900);
  --color-surface: var(--color-neutral-800);
  --color-text-primary: var(--color-neutral-50);
  --color-text-secondary: var(--color-neutral-300);
  --color-text-disabled: var(--color-neutral-500);

  --color-border-light: var(--color-neutral-700);
  --color-border: var(--color-neutral-600);
  --color-border-strong: var(--color-neutral-500);
}
```

### Component Usage

```css
/* Use tokens in components */
.button {
  padding: var(--space-3) var(--space-6);
  font-size: var(--font-size-base);
  font-weight: var(--font-weight-medium);
  border-radius: var(--radius-md);
  transition: all var(--transition-base);
  background-color: var(--color-primary-600);
  color: white;
}

.card {
  padding: var(--space-6);
  background-color: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-base);
}
```

## Tailwind CSS Configuration

Extend Tailwind's default theme with your design tokens. This approach integrates seamlessly with existing Tailwind projects.

### Complete Tailwind Config

```javascript
// tailwind.config.js

/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './src/**/*.{html,js,jsx,ts,tsx,vue}',
    './public/index.html',
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#e3f2fd',
          100: '#bbdefb',
          200: '#90caf9',
          300: '#64b5f6',
          400: '#42a5f5',
          500: '#2196f3',
          600: '#1e88e5',
          700: '#1976d2',
          800: '#1565c0',
          900: '#0d47a1',
        },
        neutral: {
          50: '#fafafa',
          100: '#f5f5f5',
          200: '#eeeeee',
          300: '#e0e0e0',
          400: '#bdbdbd',
          500: '#9e9e9e',
          600: '#757575',
          700: '#616161',
          800: '#424242',
          900: '#212121',
        },
        success: '#4caf50',
        warning: '#ff9800',
        error: '#f44336',
        info: '#2196f3',
      },
      fontFamily: {
        sans: [
          '-apple-system',
          'BlinkMacSystemFont',
          '"Segoe UI"',
          'Roboto',
          '"Helvetica Neue"',
          'Arial',
          'sans-serif',
        ],
        serif: ['Georgia', 'Cambria', '"Times New Roman"', 'Times', 'serif'],
        mono: [
          '"SF Mono"',
          'Monaco',
          'Consolas',
          '"Liberation Mono"',
          '"Courier New"',
          'monospace',
        ],
      },
      fontSize: {
        xs: ['0.75rem', { lineHeight: '1.5' }],
        sm: ['0.875rem', { lineHeight: '1.5' }],
        base: ['1rem', { lineHeight: '1.5' }],
        lg: ['1.125rem', { lineHeight: '1.5' }],
        xl: ['1.25rem', { lineHeight: '1.5' }],
        '2xl': ['1.5rem', { lineHeight: '1.25' }],
        '3xl': ['1.875rem', { lineHeight: '1.25' }],
        '4xl': ['2.25rem', { lineHeight: '1.25' }],
        '5xl': ['3rem', { lineHeight: '1.25' }],
      },
      spacing: {
        0: '0',
        1: '0.25rem',
        2: '0.5rem',
        3: '0.75rem',
        4: '1rem',
        5: '1.25rem',
        6: '1.5rem',
        8: '2rem',
        10: '2.5rem',
        12: '3rem',
        16: '4rem',
        20: '5rem',
        24: '6rem',
      },
      borderRadius: {
        none: '0',
        sm: '0.125rem',
        DEFAULT: '0.25rem',
        md: '0.375rem',
        lg: '0.5rem',
        xl: '0.75rem',
        '2xl': '1rem',
        full: '9999px',
      },
      boxShadow: {
        sm: '0 1px 2px 0 rgba(0, 0, 0, 0.05)',
        DEFAULT: '0 1px 3px 0 rgba(0, 0, 0, 0.1), 0 1px 2px -1px rgba(0, 0, 0, 0.1)',
        md: '0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -2px rgba(0, 0, 0, 0.1)',
        lg: '0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -4px rgba(0, 0, 0, 0.1)',
        xl: '0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 8px 10px -6px rgba(0, 0, 0, 0.1)',
        inner: 'inset 0 2px 4px 0 rgba(0, 0, 0, 0.05)',
      },
      zIndex: {
        base: '0',
        dropdown: '1000',
        sticky: '1100',
        fixed: '1200',
        'modal-backdrop': '1300',
        modal: '1400',
        popover: '1500',
        tooltip: '1600',
      },
      transitionDuration: {
        fast: '150ms',
        DEFAULT: '250ms',
        slow: '350ms',
      },
      transitionTimingFunction: {
        DEFAULT: 'cubic-bezier(0.4, 0, 0.2, 1)',
      },
      maxWidth: {
        sm: '640px',
        md: '768px',
        lg: '1024px',
        xl: '1280px',
        '2xl': '1536px',
      },
    },
  },
  plugins: [],
};
```

### Usage in Components

```html
<!-- Tailwind utility classes -->
<button class="px-6 py-3 text-base font-medium rounded-md transition-base bg-primary-600 text-white hover:bg-primary-700">
  Click me
</button>

<div class="p-6 bg-white border border-neutral-300 rounded-lg shadow-base">
  <h2 class="text-2xl font-semibold text-neutral-900">Card Title</h2>
  <p class="mt-2 text-base text-neutral-600">Card content goes here.</p>
</div>
```

## JSON Design Tokens (Style Dictionary)

Use Style Dictionary to transform design tokens into any format. This approach works with iOS, Android, and web simultaneously.

### Token Definition

```json
// tokens.json

{
  "color": {
    "primary": {
      "50": { "value": "#e3f2fd" },
      "100": { "value": "#bbdefb" },
      "200": { "value": "#90caf9" },
      "300": { "value": "#64b5f6" },
      "400": { "value": "#42a5f5" },
      "500": { "value": "#2196f3" },
      "600": { "value": "#1e88e5" },
      "700": { "value": "#1976d2" },
      "800": { "value": "#1565c0" },
      "900": { "value": "#0d47a1" }
    },
    "neutral": {
      "50": { "value": "#fafafa" },
      "100": { "value": "#f5f5f5" },
      "200": { "value": "#eeeeee" },
      "300": { "value": "#e0e0e0" },
      "400": { "value": "#bdbdbd" },
      "500": { "value": "#9e9e9e" },
      "600": { "value": "#757575" },
      "700": { "value": "#616161" },
      "800": { "value": "#424242" },
      "900": { "value": "#212121" }
    },
    "semantic": {
      "success": { "value": "#4caf50" },
      "warning": { "value": "#ff9800" },
      "error": { "value": "#f44336" },
      "info": { "value": "#2196f3" }
    }
  },
  "font": {
    "family": {
      "sans": {
        "value": "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif"
      },
      "serif": {
        "value": "Georgia, Cambria, 'Times New Roman', Times, serif"
      },
      "mono": {
        "value": "'SF Mono', Monaco, Consolas, 'Liberation Mono', 'Courier New', monospace"
      }
    },
    "size": {
      "xs": { "value": "0.75rem" },
      "sm": { "value": "0.875rem" },
      "base": { "value": "1rem" },
      "lg": { "value": "1.125rem" },
      "xl": { "value": "1.25rem" },
      "2xl": { "value": "1.5rem" },
      "3xl": { "value": "1.875rem" },
      "4xl": { "value": "2.25rem" },
      "5xl": { "value": "3rem" }
    },
    "weight": {
      "normal": { "value": "400" },
      "medium": { "value": "500" },
      "semibold": { "value": "600" },
      "bold": { "value": "700" }
    }
  },
  "spacing": {
    "0": { "value": "0" },
    "1": { "value": "0.25rem" },
    "2": { "value": "0.5rem" },
    "3": { "value": "0.75rem" },
    "4": { "value": "1rem" },
    "5": { "value": "1.25rem" },
    "6": { "value": "1.5rem" },
    "8": { "value": "2rem" },
    "10": { "value": "2.5rem" },
    "12": { "value": "3rem" },
    "16": { "value": "4rem" },
    "20": { "value": "5rem" },
    "24": { "value": "6rem" }
  },
  "radius": {
    "none": { "value": "0" },
    "sm": { "value": "0.125rem" },
    "base": { "value": "0.25rem" },
    "md": { "value": "0.375rem" },
    "lg": { "value": "0.5rem" },
    "xl": { "value": "0.75rem" },
    "2xl": { "value": "1rem" },
    "full": { "value": "9999px" }
  },
  "shadow": {
    "sm": {
      "value": {
        "x": "0",
        "y": "1px",
        "blur": "2px",
        "spread": "0",
        "color": "rgba(0, 0, 0, 0.05)"
      }
    },
    "base": {
      "value": [
        {
          "x": "0",
          "y": "1px",
          "blur": "3px",
          "spread": "0",
          "color": "rgba(0, 0, 0, 0.1)"
        },
        {
          "x": "0",
          "y": "1px",
          "blur": "2px",
          "spread": "-1px",
          "color": "rgba(0, 0, 0, 0.1)"
        }
      ]
    }
  }
}
```

### Style Dictionary Config

```javascript
// config.js

const StyleDictionary = require('style-dictionary');

module.exports = {
  source: ['tokens.json'],
  platforms: {
    css: {
      transformGroup: 'css',
      buildPath: 'dist/css/',
      files: [
        {
          destination: 'variables.css',
          format: 'css/variables',
        },
      ],
    },
    js: {
      transformGroup: 'js',
      buildPath: 'dist/js/',
      files: [
        {
          destination: 'tokens.js',
          format: 'javascript/es6',
        },
      ],
    },
    json: {
      transformGroup: 'js',
      buildPath: 'dist/json/',
      files: [
        {
          destination: 'tokens.json',
          format: 'json/flat',
        },
      ],
    },
  },
};
```

### Build and Use

```bash
# Install Style Dictionary
npm install --save-dev style-dictionary

# Build tokens
npx style-dictionary build

# Generated files:
# - dist/css/variables.css
# - dist/js/tokens.js
# - dist/json/tokens.json
```

## React Theme Provider

Create a theme provider for React applications with TypeScript support.

### Theme Definition

```typescript
// theme.ts

export const theme = {
  colors: {
    primary: {
      50: '#e3f2fd',
      100: '#bbdefb',
      200: '#90caf9',
      300: '#64b5f6',
      400: '#42a5f5',
      500: '#2196f3',
      600: '#1e88e5',
      700: '#1976d2',
      800: '#1565c0',
      900: '#0d47a1',
    },
    neutral: {
      50: '#fafafa',
      100: '#f5f5f5',
      200: '#eeeeee',
      300: '#e0e0e0',
      400: '#bdbdbd',
      500: '#9e9e9e',
      600: '#757575',
      700: '#616161',
      800: '#424242',
      900: '#212121',
    },
    semantic: {
      success: '#4caf50',
      warning: '#ff9800',
      error: '#f44336',
      info: '#2196f3',
    },
  },
  fonts: {
    sans: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif",
    serif: "Georgia, Cambria, 'Times New Roman', Times, serif",
    mono: "'SF Mono', Monaco, Consolas, 'Liberation Mono', 'Courier New', monospace",
  },
  fontSizes: {
    xs: '0.75rem',
    sm: '0.875rem',
    base: '1rem',
    lg: '1.125rem',
    xl: '1.25rem',
    '2xl': '1.5rem',
    '3xl': '1.875rem',
    '4xl': '2.25rem',
    '5xl': '3rem',
  },
  fontWeights: {
    normal: 400,
    medium: 500,
    semibold: 600,
    bold: 700,
  },
  spacing: {
    0: '0',
    1: '0.25rem',
    2: '0.5rem',
    3: '0.75rem',
    4: '1rem',
    5: '1.25rem',
    6: '1.5rem',
    8: '2rem',
    10: '2.5rem',
    12: '3rem',
    16: '4rem',
    20: '5rem',
    24: '6rem',
  },
  radii: {
    none: '0',
    sm: '0.125rem',
    base: '0.25rem',
    md: '0.375rem',
    lg: '0.5rem',
    xl: '0.75rem',
    '2xl': '1rem',
    full: '9999px',
  },
  shadows: {
    sm: '0 1px 2px 0 rgba(0, 0, 0, 0.05)',
    base: '0 1px 3px 0 rgba(0, 0, 0, 0.1), 0 1px 2px -1px rgba(0, 0, 0, 0.1)',
    md: '0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -2px rgba(0, 0, 0, 0.1)',
    lg: '0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -4px rgba(0, 0, 0, 0.1)',
    xl: '0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 8px 10px -6px rgba(0, 0, 0, 0.1)',
    inner: 'inset 0 2px 4px 0 rgba(0, 0, 0, 0.05)',
  },
  zIndices: {
    base: 0,
    dropdown: 1000,
    sticky: 1100,
    fixed: 1200,
    modalBackdrop: 1300,
    modal: 1400,
    popover: 1500,
    tooltip: 1600,
  },
  transitions: {
    fast: '150ms cubic-bezier(0.4, 0, 0.2, 1)',
    base: '250ms cubic-bezier(0.4, 0, 0.2, 1)',
    slow: '350ms cubic-bezier(0.4, 0, 0.2, 1)',
  },
} as const;

export type Theme = typeof theme;
```

### Theme Provider Component

```typescript
// ThemeProvider.tsx

import React, { createContext, useContext, ReactNode } from 'react';
import { theme, Theme } from './theme';

const ThemeContext = createContext<Theme | undefined>(undefined);

interface ThemeProviderProps {
  children: ReactNode;
}

export function ThemeProvider({ children }: ThemeProviderProps) {
  return (
    <ThemeContext.Provider value={theme}>
      {children}
    </ThemeContext.Provider>
  );
}

export function useTheme() {
  const context = useContext(ThemeContext);
  if (context === undefined) {
    throw new Error('useTheme must be used within a ThemeProvider');
  }
  return context;
}
```

### Styled Components Integration

```typescript
// Button.tsx

import styled from '@emotion/styled';
import { useTheme } from './ThemeProvider';

const StyledButton = styled.button<{ variant?: 'primary' | 'secondary' }>`
  padding: ${({ theme }) => theme.spacing[3]} ${({ theme }) => theme.spacing[6]};
  font-size: ${({ theme }) => theme.fontSizes.base};
  font-weight: ${({ theme }) => theme.fontWeights.medium};
  border-radius: ${({ theme }) => theme.radii.md};
  transition: all ${({ theme }) => theme.transitions.base};
  background-color: ${({ theme, variant }) =>
    variant === 'secondary' ? theme.colors.neutral[200] : theme.colors.primary[600]};
  color: ${({ variant }) => (variant === 'secondary' ? 'inherit' : 'white')};
  border: none;
  cursor: pointer;

  &:hover {
    background-color: ${({ theme, variant }) =>
      variant === 'secondary' ? theme.colors.neutral[300] : theme.colors.primary[700]};
  }

  &:focus {
    outline: 2px solid ${({ theme }) => theme.colors.primary[600]};
    outline-offset: 2px;
  }
`;

export function Button({ children, ...props }: React.ComponentProps<typeof StyledButton>) {
  return <StyledButton {...props}>{children}</StyledButton>;
}
```

### Usage

```typescript
// App.tsx

import { ThemeProvider } from './ThemeProvider';
import { Button } from './Button';

export function App() {
  return (
    <ThemeProvider>
      <Button variant="primary">Primary Button</Button>
      <Button variant="secondary">Secondary Button</Button>
    </ThemeProvider>
  );
}
```

## Vue CSS Modules

Use CSS modules with Vue for scoped, type-safe styling.

### Theme Composable

```typescript
// useTheme.ts

import { computed } from 'vue';

export const theme = {
  colors: {
    primary: {
      500: '#2196f3',
      600: '#1e88e5',
      700: '#1976d2',
    },
    neutral: {
      50: '#fafafa',
      900: '#212121',
    },
  },
  spacing: {
    3: '0.75rem',
    6: '1.5rem',
  },
  radii: {
    md: '0.375rem',
  },
  transitions: {
    base: '250ms cubic-bezier(0.4, 0, 0.2, 1)',
  },
} as const;

export function useTheme() {
  return computed(() => theme);
}
```

### Component with CSS Module

```vue
<!-- Button.vue -->

<template>
  <button :class="[$style.button, $style[variant]]" @click="handleClick">
    <slot />
  </button>
</template>

<script setup lang="ts">
defineProps<{
  variant?: 'primary' | 'secondary';
}>();

const emit = defineEmits<{
  click: [event: MouseEvent];
}>();

function handleClick(event: MouseEvent) {
  emit('click', event);
}
</script>

<style module>
.button {
  padding: var(--space-3) var(--space-6);
  font-size: var(--font-size-base);
  font-weight: var(--font-weight-medium);
  border-radius: var(--radius-md);
  transition: all var(--transition-base);
  border: none;
  cursor: pointer;
}

.primary {
  background-color: var(--color-primary-600);
  color: white;
}

.primary:hover {
  background-color: var(--color-primary-700);
}

.secondary {
  background-color: var(--color-neutral-200);
  color: inherit;
}

.secondary:hover {
  background-color: var(--color-neutral-300);
}
</style>
```

### Global CSS Variables

```css
/* variables.css */

:root {
  --color-primary-600: #1e88e5;
  --color-primary-700: #1976d2;
  --color-neutral-200: #eeeeee;
  --color-neutral-300: #e0e0e0;

  --space-3: 0.75rem;
  --space-6: 1.5rem;

  --font-size-base: 1rem;
  --font-weight-medium: 500;

  --radius-md: 0.375rem;
  --transition-base: 250ms cubic-bezier(0.4, 0, 0.2, 1);
}
```

## HTMX + Alpine.js Patterns

Use CSS custom properties with HTMX and Alpine.js for progressive enhancement.

### Theme Toggle

```html
<!-- index.html -->

<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Design System</title>
  <link rel="stylesheet" href="theme.css">
  <script defer src="https://cdn.jsdelivr.net/npm/alpinejs@3.x.x/dist/cdn.min.js"></script>
  <script src="https://unpkg.com/htmx.org@1.9.10"></script>
</head>
<body x-data="{ theme: localStorage.getItem('theme') || 'light' }" :data-theme="theme">

  <!-- Theme Toggle -->
  <button
    @click="theme = theme === 'light' ? 'dark' : 'light'; localStorage.setItem('theme', theme)"
    class="theme-toggle">
    <span x-show="theme === 'light'">🌙 Dark Mode</span>
    <span x-show="theme === 'dark'">☀️ Light Mode</span>
  </button>

  <!-- Interactive Components -->
  <div class="container">
    <h1>Design System Demo</h1>

    <!-- HTMX Form -->
    <form hx-post="/api/submit" hx-target="#result" hx-swap="innerHTML">
      <div class="form-field">
        <label for="name">Name</label>
        <input type="text" id="name" name="name" required>
      </div>

      <div class="form-field">
        <label for="email">Email</label>
        <input type="email" id="email" name="email" required>
      </div>

      <button type="submit" class="button-primary">
        Submit
      </button>
    </form>

    <div id="result"></div>

    <!-- Alpine.js Dropdown -->
    <div x-data="{ open: false }" class="dropdown">
      <button @click="open = !open" class="button-secondary">
        Menu
      </button>

      <div x-show="open" @click.away="open = false" class="dropdown-menu">
        <a href="#" class="dropdown-item">Option 1</a>
        <a href="#" class="dropdown-item">Option 2</a>
        <a href="#" class="dropdown-item">Option 3</a>
      </div>
    </div>
  </div>

</body>
</html>
```

### Utility CSS

```css
/* utilities.css */

/* Import theme variables */
@import 'theme.css';

/* Layout */
.container {
  max-width: var(--container-lg);
  margin: 0 auto;
  padding: var(--space-6);
}

/* Buttons */
.button-primary {
  padding: var(--space-3) var(--space-6);
  font-size: var(--font-size-base);
  font-weight: var(--font-weight-medium);
  border-radius: var(--radius-md);
  transition: all var(--transition-base);
  background-color: var(--color-primary-600);
  color: white;
  border: none;
  cursor: pointer;
}

.button-primary:hover {
  background-color: var(--color-primary-700);
}

.button-secondary {
  padding: var(--space-3) var(--space-6);
  font-size: var(--font-size-base);
  font-weight: var(--font-weight-medium);
  border-radius: var(--radius-md);
  transition: all var(--transition-base);
  background-color: var(--color-neutral-200);
  color: var(--color-text-primary);
  border: 1px solid var(--color-border);
  cursor: pointer;
}

.button-secondary:hover {
  background-color: var(--color-neutral-300);
}

/* Forms */
.form-field {
  margin-bottom: var(--space-4);
}

.form-field label {
  display: block;
  margin-bottom: var(--space-2);
  font-weight: var(--font-weight-medium);
  color: var(--color-text-primary);
}

.form-field input {
  width: 100%;
  padding: var(--space-3);
  font-size: var(--font-size-base);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  transition: border-color var(--transition-base);
}

.form-field input:focus {
  outline: none;
  border-color: var(--color-primary-600);
  box-shadow: 0 0 0 3px rgba(33, 150, 243, 0.1);
}

/* Dropdown */
.dropdown {
  position: relative;
  display: inline-block;
}

.dropdown-menu {
  position: absolute;
  top: 100%;
  left: 0;
  margin-top: var(--space-2);
  background-color: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-lg);
  z-index: var(--z-index-dropdown);
  min-width: 200px;
}

.dropdown-item {
  display: block;
  padding: var(--space-3) var(--space-4);
  color: var(--color-text-primary);
  text-decoration: none;
  transition: background-color var(--transition-base);
}

.dropdown-item:hover {
  background-color: var(--color-neutral-100);
}

/* Theme Toggle */
.theme-toggle {
  position: fixed;
  top: var(--space-4);
  right: var(--space-4);
  padding: var(--space-2) var(--space-4);
  background-color: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  cursor: pointer;
  z-index: var(--z-index-fixed);
}
```

## Export Automation Script

Automate token exports to multiple formats with a single command.

```javascript
// export-tokens.js

const fs = require('fs');
const path = require('path');

// Source tokens
const tokens = {
  colors: {
    primary: {
      500: '#2196f3',
      600: '#1e88e5',
      700: '#1976d2',
    },
    neutral: {
      50: '#fafafa',
      900: '#212121',
    },
  },
  spacing: {
    3: '0.75rem',
    6: '1.5rem',
  },
};

// Export to CSS
function exportToCSS(tokens) {
  let css = ':root {\n';

  function traverse(obj, prefix = '') {
    for (const [key, value] of Object.entries(obj)) {
      if (typeof value === 'object') {
        traverse(value, `${prefix}-${key}`);
      } else {
        css += `  --${prefix}-${key}: ${value};\n`;
      }
    }
  }

  for (const [category, values] of Object.entries(tokens)) {
    traverse(values, category);
  }

  css += '}\n';

  fs.writeFileSync('dist/tokens.css', css);
  console.log('✓ Exported CSS');
}

// Export to JSON
function exportToJSON(tokens) {
  fs.writeFileSync('dist/tokens.json', JSON.stringify(tokens, null, 2));
  console.log('✓ Exported JSON');
}

// Export to JavaScript
function exportToJS(tokens) {
  const js = `export const tokens = ${JSON.stringify(tokens, null, 2)};\n`;
  fs.writeFileSync('dist/tokens.js', js);
  console.log('✓ Exported JavaScript');
}

// Export to TypeScript
function exportToTS(tokens) {
  const ts = `export const tokens = ${JSON.stringify(tokens, null, 2)} as const;\n\nexport type Tokens = typeof tokens;\n`;
  fs.writeFileSync('dist/tokens.ts', ts);
  console.log('✓ Exported TypeScript');
}

// Run all exports
fs.mkdirSync('dist', { recursive: true });
exportToCSS(tokens);
exportToJSON(tokens);
exportToJS(tokens);
exportToTS(tokens);

console.log('\n✅ All token exports complete');
```

Run the export script:

```bash
node export-tokens.js
```

## Summary

Choose the export format that matches your tech stack:

- **CSS Custom Properties:** Universal, works everywhere
- **Tailwind Config:** Best for Tailwind projects
- **JSON Tokens:** Platform-agnostic, use with Style Dictionary
- **React Theme Provider:** Type-safe themes for React
- **Vue CSS Modules:** Scoped styling with Vue
- **HTMX + Alpine:** Progressive enhancement patterns

Always prefer CSS custom properties as your foundation. Layer framework-specific exports on top for enhanced developer experience.
