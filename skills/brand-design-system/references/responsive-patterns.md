# Responsive Patterns Reference

Responsive design creates flexible interfaces that adapt gracefully across device sizes, orientations, and contexts. This reference provides patterns for breakpoints, fluid typography, adaptive layouts, and touch-optimized components using modern CSS techniques.

## Breakpoint Philosophy

### Mobile-First Approach

Build layouts starting from mobile constraints and progressively enhance for larger screens. This ensures core functionality works on all devices and improves performance on mobile connections.

```css
/* Mobile base styles (no media query needed) */
.container {
  padding: 1rem;
  width: 100%;
}

/* Tablet: enhance for wider screens */
@media (min-width: 768px) {
  .container {
    padding: 2rem;
    max-width: 768px;
    margin: 0 auto;
  }
}

/* Desktop: enhance further */
@media (min-width: 1024px) {
  .container {
    padding: 3rem;
    max-width: 1200px;
  }
}
```

### Breakpoint Tokens

Define standard breakpoints as CSS custom properties for consistency:

```css
:root {
  /* Screen width breakpoints */
  --breakpoint-xs: 375px;   /* Small phones */
  --breakpoint-sm: 640px;   /* Large phones */
  --breakpoint-md: 768px;   /* Tablets */
  --breakpoint-lg: 1024px;  /* Laptops */
  --breakpoint-xl: 1280px;  /* Desktops */
  --breakpoint-2xl: 1536px; /* Large desktops */

  /* Container max-widths */
  --container-sm: 640px;
  --container-md: 768px;
  --container-lg: 1024px;
  --container-xl: 1280px;
  --container-2xl: 1536px;
}
```

Use breakpoints in media queries:

```css
/* Mobile styles */
.hero {
  font-size: 2rem;
  padding: 2rem 1rem;
}

/* Tablet and above */
@media (min-width: 768px) {
  .hero {
    font-size: 3rem;
    padding: 4rem 2rem;
  }
}

/* Desktop and above */
@media (min-width: 1024px) {
  .hero {
    font-size: 4rem;
    padding: 6rem 3rem;
  }
}
```

### Container Queries

Use container queries for component-level responsiveness independent of viewport size:

```css
/* Define container context */
.card-grid {
  container-type: inline-size;
  container-name: card-grid;
}

/* Base card styles */
.card {
  padding: 1rem;
}

/* Adapt based on container width, not viewport */
@container card-grid (min-width: 400px) {
  .card {
    display: grid;
    grid-template-columns: 150px 1fr;
    gap: 1.5rem;
    padding: 1.5rem;
  }
}

@container card-grid (min-width: 600px) {
  .card {
    grid-template-columns: 200px 1fr;
    gap: 2rem;
    padding: 2rem;
  }
}
```

### Responsive Utility Classes

Create utility classes for common responsive patterns:

```css
/* Hide elements at specific breakpoints */
.hidden-mobile {
  display: none;
}

@media (min-width: 768px) {
  .hidden-mobile {
    display: block;
  }
}

.hidden-desktop {
  display: block;
}

@media (min-width: 1024px) {
  .hidden-desktop {
    display: none;
  }
}

/* Responsive text alignment */
.text-center-mobile {
  text-align: center;
}

@media (min-width: 768px) {
  .text-center-mobile {
    text-align: left;
  }
}
```

## Fluid Typography

### Clamp Function Fundamentals

Use clamp() to create fluid type scales that adapt smoothly between minimum and maximum sizes:

```css
/* Basic clamp syntax: clamp(min, preferred, max) */
h1 {
  font-size: clamp(2rem, 5vw, 4rem);
  /* Min: 32px, Grows with viewport, Max: 64px */
}
```

### Calculating Fluid Type Scales

Generate precise fluid typography using viewport width units:

```css
/* Calculate preferred value: min + (max - min) * viewport-ratio */

h1 {
  /* 32px at 375px viewport, 64px at 1440px viewport */
  font-size: clamp(2rem, 1.5rem + 3vw, 4rem);
}

h2 {
  /* 24px at 375px viewport, 48px at 1440px viewport */
  font-size: clamp(1.5rem, 1.125rem + 2.25vw, 3rem);
}

h3 {
  /* 20px at 375px viewport, 36px at 1440px viewport */
  font-size: clamp(1.25rem, 0.9375rem + 1.875vw, 2.25rem);
}

body {
  /* 16px at 375px viewport, 18px at 1440px viewport */
  font-size: clamp(1rem, 0.9375rem + 0.375vw, 1.125rem);
}
```

### Fluid Type Scale System

Create a complete fluid type system using CSS custom properties:

```css
:root {
  /* Viewport boundaries for fluid scaling */
  --viewport-min: 375;
  --viewport-max: 1440;

  /* Fluid font sizes */
  --font-size-xs: clamp(0.75rem, 0.7rem + 0.25vw, 0.875rem);
  --font-size-sm: clamp(0.875rem, 0.8125rem + 0.3125vw, 1rem);
  --font-size-base: clamp(1rem, 0.9375rem + 0.375vw, 1.125rem);
  --font-size-lg: clamp(1.125rem, 1.0313rem + 0.5625vw, 1.375rem);
  --font-size-xl: clamp(1.25rem, 1.125rem + 0.75vw, 1.625rem);
  --font-size-2xl: clamp(1.5rem, 1.3125rem + 1.125vw, 2rem);
  --font-size-3xl: clamp(1.875rem, 1.5938rem + 1.6875vw, 2.75rem);
  --font-size-4xl: clamp(2.25rem, 1.875rem + 2.25vw, 3.5rem);
  --font-size-5xl: clamp(3rem, 2.4375rem + 3.375vw, 4.5rem);
}

/* Apply fluid typography */
h1 {
  font-size: var(--font-size-5xl);
}

h2 {
  font-size: var(--font-size-4xl);
}

h3 {
  font-size: var(--font-size-3xl);
}

body {
  font-size: var(--font-size-base);
}
```

### Fluid Spacing with Clamp

Apply the same fluid scaling principles to spacing:

```css
:root {
  /* Fluid spacing scale */
  --spacing-xs: clamp(0.5rem, 0.4375rem + 0.375vw, 0.75rem);
  --spacing-sm: clamp(0.75rem, 0.6563rem + 0.5625vw, 1.125rem);
  --spacing-md: clamp(1rem, 0.875rem + 0.75vw, 1.5rem);
  --spacing-lg: clamp(1.5rem, 1.3125rem + 1.125vw, 2.25rem);
  --spacing-xl: clamp(2rem, 1.75rem + 1.5vw, 3rem);
  --spacing-2xl: clamp(3rem, 2.625rem + 2.25vw, 4.5rem);
  --spacing-3xl: clamp(4rem, 3.5rem + 3vw, 6rem);

  /* Section spacing */
  --section-padding-y: clamp(3rem, 2rem + 6vw, 8rem);
  --section-padding-x: clamp(1rem, 0.5rem + 3vw, 3rem);
}

/* Apply fluid spacing */
section {
  padding: var(--section-padding-y) var(--section-padding-x);
}

.card {
  padding: var(--spacing-lg);
  margin-bottom: var(--spacing-xl);
}
```

### Fluid Line Height

Adjust line height based on viewport size for better readability:

```css
:root {
  /* Tighter line height on mobile, looser on desktop */
  --line-height-body: clamp(1.5, 1.4 + 0.5vw, 1.75);
  --line-height-heading: clamp(1.1, 1.05 + 0.25vw, 1.3);
}

body {
  line-height: var(--line-height-body);
}

h1, h2, h3, h4, h5, h6 {
  line-height: var(--line-height-heading);
}
```

## Layout Patterns

### Stack to Horizontal Pattern

Transform vertical stacks into horizontal layouts at larger breakpoints:

```css
/* Mobile: vertical stack */
.feature-list {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

/* Tablet and above: horizontal layout */
@media (min-width: 768px) {
  .feature-list {
    flex-direction: row;
    gap: 2rem;
  }

  .feature-item {
    flex: 1;
  }
}
```

Use flexbox with wrapping for automatic flowing:

```css
.tag-list {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
}

/* Items naturally flow to next line when space runs out */
.tag {
  padding: 0.25rem 0.75rem;
  border-radius: 9999px;
  white-space: nowrap;
}
```

### Sidebar Collapse Pattern

Convert sidebars to full-width stacks on mobile:

```css
/* Mobile: stacked layout */
.layout {
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.sidebar {
  width: 100%;
}

.main-content {
  width: 100%;
}

/* Desktop: sidebar layout */
@media (min-width: 1024px) {
  .layout {
    flex-direction: row;
    gap: 3rem;
  }

  .sidebar {
    width: 280px;
    flex-shrink: 0;
  }

  .main-content {
    flex: 1;
    min-width: 0; /* Prevent flex item overflow */
  }
}
```

Alternative using CSS Grid:

```css
/* Mobile: single column */
.layout {
  display: grid;
  gap: 2rem;
}

/* Desktop: sidebar + content */
@media (min-width: 1024px) {
  .layout {
    grid-template-columns: 280px 1fr;
    gap: 3rem;
  }
}
```

### Responsive Card Grids

Create auto-flowing card grids that adapt to available space:

```css
/* Auto-fit: creates as many columns as will fit */
.card-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 1.5rem;
}

/* Auto-fill: maintains column count even with fewer items */
.photo-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
  gap: 1rem;
}
```

Progressive enhancement for card grids:

```css
/* Base: mobile stacked */
.product-grid {
  display: grid;
  gap: 1rem;
}

/* Small screens: 2 columns */
@media (min-width: 480px) {
  .product-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 1.5rem;
  }
}

/* Medium screens: 3 columns */
@media (min-width: 768px) {
  .product-grid {
    grid-template-columns: repeat(3, 1fr);
    gap: 2rem;
  }
}

/* Large screens: 4 columns */
@media (min-width: 1200px) {
  .product-grid {
    grid-template-columns: repeat(4, 1fr);
  }
}
```

### Asymmetric Grid Layouts

Create magazine-style layouts with CSS Grid:

```css
/* Mobile: simple stack */
.featured-content {
  display: grid;
  gap: 1.5rem;
}

/* Tablet: 2-column grid with featured item spanning */
@media (min-width: 768px) {
  .featured-content {
    grid-template-columns: repeat(2, 1fr);
    gap: 2rem;
  }

  .featured-item {
    grid-column: span 2;
  }
}

/* Desktop: complex asymmetric layout */
@media (min-width: 1024px) {
  .featured-content {
    grid-template-columns: repeat(4, 1fr);
    grid-template-rows: repeat(3, 200px);
    gap: 1.5rem;
  }

  .featured-item-1 {
    grid-column: 1 / 3;
    grid-row: 1 / 3;
  }

  .featured-item-2 {
    grid-column: 3 / 5;
    grid-row: 1 / 2;
  }

  .featured-item-3 {
    grid-column: 3 / 4;
    grid-row: 2 / 4;
  }

  .featured-item-4 {
    grid-column: 4 / 5;
    grid-row: 2 / 4;
  }

  .featured-item-5 {
    grid-column: 1 / 3;
    grid-row: 3 / 4;
  }
}
```

### Responsive Navigation

Transform navigation patterns across breakpoints:

```css
/* Mobile: hamburger menu (hidden by default) */
.nav-menu {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100vh;
  background: white;
  transform: translateX(-100%);
  transition: transform 300ms ease-out;
  z-index: 100;
}

.nav-menu.is-open {
  transform: translateX(0);
}

.nav-items {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  padding: 2rem;
}

.hamburger {
  display: block;
}

/* Desktop: horizontal navigation */
@media (min-width: 1024px) {
  .nav-menu {
    position: static;
    transform: none;
    width: auto;
    height: auto;
    background: transparent;
  }

  .nav-items {
    flex-direction: row;
    gap: 2rem;
    padding: 0;
  }

  .hamburger {
    display: none;
  }
}
```

## Touch Optimization

### Safe Area Handling

Respect device safe areas (notches, rounded corners):

```css
/* Use safe area insets for padding */
.app-header {
  padding-top: env(safe-area-inset-top);
  padding-left: env(safe-area-inset-left);
  padding-right: env(safe-area-inset-right);
}

.app-footer {
  padding-bottom: env(safe-area-inset-bottom);
}

/* Combine with regular padding */
.content {
  padding: 1rem;
  padding-top: calc(1rem + env(safe-area-inset-top));
  padding-bottom: calc(1rem + env(safe-area-inset-bottom));
}
```

Add viewport meta tag for safe area support:

```html
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
```

### Touch Target Sizing

Ensure interactive elements meet minimum touch target sizes:

```css
/* Minimum 44x44px touch targets */
.button,
.link,
.checkbox-wrapper,
.radio-wrapper {
  min-height: 44px;
  min-width: 44px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
}

/* Increase on touch devices */
@media (pointer: coarse) {
  .button,
  .link {
    min-height: 48px;
    min-width: 48px;
    padding: 0.75rem 1.5rem;
  }
}

/* Adequate spacing between touch targets */
.button-group {
  display: flex;
  gap: 0.5rem;
}

@media (pointer: coarse) {
  .button-group {
    gap: 0.75rem;
  }
}
```

### Touch Gesture Support

Optimize for touch interactions:

```css
/* Remove tap highlight on mobile */
button, a {
  -webkit-tap-highlight-color: transparent;
}

/* Prevent text selection during touch interactions */
.draggable {
  user-select: none;
  -webkit-user-select: none;
  touch-action: none;
}

/* Smooth scrolling on touch devices */
.scrollable {
  -webkit-overflow-scrolling: touch;
  overflow-y: auto;
}

/* Larger hit areas on touch devices */
@media (pointer: coarse) {
  .icon-button {
    padding: 0.75rem;
  }

  .icon-button svg {
    width: 24px;
    height: 24px;
  }
}
```

### Hover State Alternatives

Provide touch-friendly alternatives to hover states:

```css
/* Desktop: hover effects */
@media (hover: hover) and (pointer: fine) {
  .card {
    transition: transform 150ms ease-out;
  }

  .card:hover {
    transform: translateY(-4px);
    box-shadow: 0 8px 16px rgba(0, 0, 0, 0.1);
  }
}

/* Touch devices: tap active state */
@media (hover: none) and (pointer: coarse) {
  .card:active {
    transform: scale(0.98);
    transition: transform 100ms ease-out;
  }
}

/* Show content on focus for keyboard and touch */
.tooltip-trigger:focus + .tooltip,
.tooltip-trigger:active + .tooltip {
  opacity: 1;
  visibility: visible;
}
```

## Responsive Component Examples

### Responsive Hero Section

```css
/* Mobile-first hero */
.hero {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  padding: clamp(2rem, 5vw, 4rem) 1rem;
  gap: 1.5rem;
}

.hero-title {
  font-size: clamp(2rem, 5vw, 4rem);
  line-height: 1.1;
}

.hero-description {
  font-size: clamp(1rem, 2vw, 1.25rem);
  max-width: 60ch;
}

.hero-image {
  width: 100%;
  max-width: 400px;
  height: auto;
}

/* Tablet: side-by-side layout */
@media (min-width: 768px) {
  .hero {
    flex-direction: row;
    text-align: left;
    align-items: center;
    gap: 3rem;
  }

  .hero-content {
    flex: 1;
  }

  .hero-image {
    flex: 1;
    max-width: 500px;
  }
}

/* Desktop: larger spacing and sizing */
@media (min-width: 1024px) {
  .hero {
    padding: clamp(4rem, 8vw, 8rem) 2rem;
    gap: 4rem;
  }

  .hero-image {
    max-width: 600px;
  }
}
```

### Responsive Data Table

```css
/* Mobile: card-style layout */
.responsive-table {
  width: 100%;
}

.table-row {
  display: grid;
  gap: 0.5rem;
  padding: 1rem;
  border: 1px solid var(--color-border-default);
  border-radius: 0.5rem;
  margin-bottom: 1rem;
}

.table-cell {
  display: grid;
  grid-template-columns: 120px 1fr;
  gap: 0.5rem;
}

.table-cell::before {
  content: attr(data-label);
  font-weight: 600;
}

.table-header {
  display: none;
}

/* Tablet and above: traditional table layout */
@media (min-width: 768px) {
  .table-header {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1rem;
    padding: 1rem;
    font-weight: 600;
    border-bottom: 2px solid var(--color-border-strong);
  }

  .table-row {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1rem;
    padding: 1rem;
    border: none;
    border-bottom: 1px solid var(--color-border-default);
    border-radius: 0;
    margin-bottom: 0;
  }

  .table-cell {
    display: block;
  }

  .table-cell::before {
    content: none;
  }
}
```

### Responsive Modal

```css
/* Mobile: full-screen modal */
.modal {
  position: fixed;
  inset: 0;
  background: white;
  z-index: 100;
  overflow-y: auto;
}

.modal-content {
  padding: 1rem;
  padding-top: calc(1rem + env(safe-area-inset-top));
  min-height: 100vh;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;
}

.modal-close {
  min-width: 44px;
  min-height: 44px;
}

/* Tablet: centered modal with backdrop */
@media (min-width: 768px) {
  .modal {
    display: flex;
    align-items: center;
    justify-content: center;
    background: rgba(0, 0, 0, 0.5);
    padding: 2rem;
  }

  .modal-content {
    background: white;
    border-radius: 1rem;
    padding: 2rem;
    max-width: 600px;
    width: 100%;
    min-height: auto;
    max-height: 90vh;
    overflow-y: auto;
  }
}

/* Desktop: larger modal */
@media (min-width: 1024px) {
  .modal-content {
    max-width: 800px;
    padding: 3rem;
  }
}
```

### Responsive Form

```css
/* Mobile: stacked form fields */
.form {
  display: grid;
  gap: 1.5rem;
}

.form-group {
  display: grid;
  gap: 0.5rem;
}

.form-label {
  font-weight: 500;
}

.form-input {
  width: 100%;
  padding: 0.75rem 1rem;
  border: 1px solid var(--color-border-default);
  border-radius: 0.5rem;
  font-size: 1rem;
  min-height: 44px;
}

/* Tablet: two-column for short fields */
@media (min-width: 768px) {
  .form-row {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 1.5rem;
  }

  .form-group-full {
    grid-column: span 2;
  }
}

/* Desktop: larger spacing */
@media (min-width: 1024px) {
  .form {
    max-width: 800px;
    margin: 0 auto;
  }
}
```

### Responsive Image Gallery

```css
/* Mobile: single column */
.gallery {
  display: grid;
  gap: 1rem;
}

.gallery-item {
  aspect-ratio: 4 / 3;
  overflow: hidden;
  border-radius: 0.5rem;
}

.gallery-item img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

/* Small screens: 2 columns */
@media (min-width: 480px) {
  .gallery {
    grid-template-columns: repeat(2, 1fr);
  }
}

/* Medium screens: 3 columns */
@media (min-width: 768px) {
  .gallery {
    grid-template-columns: repeat(3, 1fr);
    gap: 1.5rem;
  }
}

/* Large screens: 4 columns */
@media (min-width: 1200px) {
  .gallery {
    grid-template-columns: repeat(4, 1fr);
    gap: 2rem;
  }
}

/* Feature first item on desktop */
@media (min-width: 1200px) {
  .gallery-item:first-child {
    grid-column: span 2;
    grid-row: span 2;
  }
}
```

## Performance Optimization

### Responsive Images

Serve appropriately sized images for different viewports:

```html
<!-- Modern responsive image -->
<img
  src="image-800w.jpg"
  srcset="
    image-400w.jpg 400w,
    image-800w.jpg 800w,
    image-1200w.jpg 1200w,
    image-1600w.jpg 1600w
  "
  sizes="
    (max-width: 640px) 100vw,
    (max-width: 1024px) 50vw,
    800px
  "
  alt="Descriptive text"
  loading="lazy"
>

<!-- Picture element for art direction -->
<picture>
  <source
    media="(min-width: 1024px)"
    srcset="hero-desktop.jpg"
  >
  <source
    media="(min-width: 768px)"
    srcset="hero-tablet.jpg"
  >
  <img
    src="hero-mobile.jpg"
    alt="Hero image"
    loading="eager"
  >
</picture>
```

### Conditional Loading

Load resources based on viewport or connection:

```css
/* Load background images conditionally */
.hero {
  background-color: #f0f0f0;
}

@media (min-width: 768px) {
  .hero {
    background-image: url('hero-tablet.jpg');
  }
}

@media (min-width: 1024px) and (min-resolution: 2dppx) {
  .hero {
    background-image: url('hero-desktop-2x.jpg');
  }
}
```

Use JavaScript for advanced conditional loading:

```js
// Load resources based on connection speed
if ('connection' in navigator) {
  const connection = navigator.connection

  if (connection.effectiveType === '4g') {
    // Load high-quality assets
    loadHighQualityImages()
  } else {
    // Load compressed assets
    loadOptimizedImages()
  }
}

// Respect user preferences
if (matchMedia('(prefers-reduced-data: reduce)').matches) {
  // Load minimal assets
  loadEssentialAssetsOnly()
}
```

This responsive patterns reference provides the foundation for building flexible, performant interfaces that adapt beautifully across all device sizes and contexts while maintaining optimal user experience.