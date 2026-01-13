# Accessibility Checklist: WCAG 2.1 AA Compliance

Use this checklist to ensure your implementation meets WCAG 2.1 Level AA standards. Test every component and page against these criteria before deployment.

## Principle 1: Perceivable

Information and user interface components must be presentable to users in ways they can perceive.

### 1.1 Text Alternatives

Provide text alternatives for all non-text content so it can be changed into other forms people need.

#### Alt Text for Images

**Informative Images:**
```html
<!-- Good: Descriptive alt text -->
<img src="chart.png" alt="Bar chart showing 40% increase in user engagement from January to March 2024">

<!-- Bad: Generic or missing alt -->
<img src="chart.png" alt="chart">
<img src="chart.png">
```

**Decorative Images:**
```html
<!-- Use empty alt for decorative images -->
<img src="divider.svg" alt="" role="presentation">

<!-- Or use CSS background images -->
<div class="decorative-border"></div>
```

**Functional Images (Buttons/Links):**
```html
<!-- Describe the action, not the image -->
<button>
  <img src="trash.svg" alt="Delete item">
</button>

<!-- Alternative: Use aria-label -->
<button aria-label="Delete item">
  <img src="trash.svg" alt="" aria-hidden="true">
</button>
```

**Complex Images:**
```html
<!-- Provide short alt + detailed description -->
<figure>
  <img src="architecture.png" alt="System architecture diagram">
  <figcaption>
    Detailed description: The diagram shows three layers:
    presentation layer (top), business logic layer (middle),
    and data layer (bottom), with arrows indicating data flow.
  </figcaption>
</figure>
```

#### Icons with Meaning

```html
<!-- Icon buttons need accessible names -->
<button aria-label="Close dialog">
  <svg aria-hidden="true">...</svg>
</button>

<!-- Icons with adjacent text -->
<a href="/settings">
  <svg aria-hidden="true">...</svg>
  <span>Settings</span>
</a>

<!-- Status icons need context -->
<span class="status">
  <svg aria-hidden="true">...</svg>
  <span class="visually-hidden">Success:</span>
  Payment processed
</span>
```

### 1.2 Time-Based Media

Provide alternatives for time-based media (audio, video).

#### Video Content

```html
<!-- Provide captions for pre-recorded video -->
<video controls>
  <source src="tutorial.mp4" type="video/mp4">
  <track kind="captions" src="captions.vtt" srclang="en" label="English">
  <track kind="descriptions" src="descriptions.vtt" srclang="en" label="Audio descriptions">
</video>

<!-- WebVTT caption file format -->
```
```vtt
WEBVTT

00:00:00.000 --> 00:00:03.000
Welcome to the tutorial.

00:00:03.500 --> 00:00:07.000
First, click the settings icon in the top right.
```

#### Audio Content

```html
<!-- Provide transcript for audio -->
<audio controls>
  <source src="podcast.mp3" type="audio/mpeg">
</audio>
<details>
  <summary>Transcript</summary>
  <p>[00:00] Welcome to episode 42...</p>
</details>
```

### 1.3 Adaptable Content

Create content that can be presented in different ways without losing information or structure.

#### Semantic HTML Structure

```html
<!-- Use proper heading hierarchy -->
<main>
  <h1>Dashboard</h1>

  <section>
    <h2>Recent Activity</h2>
    <article>
      <h3>Project Update</h3>
      <p>Details about the update...</p>
    </article>
  </section>

  <section>
    <h2>Statistics</h2>
    <!-- Never skip heading levels (h2 -> h4) -->
    <h3>This Month</h3>
  </section>
</main>
```

#### Lists and Data Tables

```html
<!-- Use semantic list markup -->
<ul>
  <li>First item</li>
  <li>Second item</li>
</ul>

<!-- Not div soup -->
<div class="list">
  <div class="item">First item</div>
</div>
```

```html
<!-- Data tables need headers -->
<table>
  <caption>User Activity Report</caption>
  <thead>
    <tr>
      <th scope="col">Name</th>
      <th scope="col">Status</th>
      <th scope="col">Last Login</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Sarah Chen</td>
      <td>Active</td>
      <td>2024-03-15</td>
    </tr>
  </tbody>
</table>
```

#### Form Labels and Structure

```html
<!-- Every input needs a label -->
<div class="form-field">
  <label for="email">Email address</label>
  <input type="email" id="email" name="email" required>
</div>

<!-- Group related inputs -->
<fieldset>
  <legend>Shipping address</legend>
  <label for="street">Street</label>
  <input type="text" id="street" name="street">

  <label for="city">City</label>
  <input type="text" id="city" name="city">
</fieldset>
```

### 1.4 Distinguishable

Make it easier for users to see and hear content.

#### Color Contrast

**Minimum Contrast Ratios (WCAG AA):**
- Normal text: 4.5:1
- Large text (18pt+ or 14pt+ bold): 3:1
- UI components and graphics: 3:1

```css
/* Good contrast examples */
.text-primary {
  color: #1a1a1a; /* Black text */
  background: #ffffff; /* White background */
  /* Contrast: 20.35:1 ✓ */
}

.button-primary {
  color: #ffffff; /* White text */
  background: #0066cc; /* Blue background */
  /* Contrast: 4.58:1 ✓ */
}

/* Fail: Insufficient contrast */
.text-muted {
  color: #999999; /* Light gray */
  background: #ffffff; /* White */
  /* Contrast: 2.85:1 ✗ Fails for normal text */
}
```

**Test Contrast:**
```bash
# Use online tools:
# - WebAIM Contrast Checker: https://webaim.org/resources/contrastchecker/
# - Chrome DevTools: Inspect element > Styles > Color picker shows contrast
```

#### Non-Color Information

```html
<!-- Don't rely on color alone -->
<!-- Bad: Color only -->
<span style="color: red;">Error</span>
<span style="color: green;">Success</span>

<!-- Good: Color + icon + text -->
<span class="status-error">
  <svg aria-hidden="true"><use href="#icon-error"></svg>
  <span class="visually-hidden">Error:</span>
  Form submission failed
</span>

<span class="status-success">
  <svg aria-hidden="true"><use href="#icon-check"></svg>
  <span class="visually-hidden">Success:</span>
  Form submitted successfully
</span>
```

#### Text Resize and Reflow

```css
/* Support 200% text zoom without loss of content */
/* Use relative units */
body {
  font-size: 1rem; /* 16px base */
}

h1 {
  font-size: 2rem; /* Scales with user preferences */
}

/* Support reflow at 320px width */
.container {
  max-width: 100%;
  padding: 1rem;
}

/* Avoid horizontal scrolling */
img, video {
  max-width: 100%;
  height: auto;
}

/* Don't fix text size */
.do-not-do-this {
  font-size: 16px !important; /* ✗ Prevents user scaling */
}
```

#### Visually Hidden but Screen Reader Accessible

```css
/* Standard visually-hidden utility */
.visually-hidden {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}

/* Show on focus (skip links) */
.visually-hidden:focus {
  position: static;
  width: auto;
  height: auto;
  margin: 0;
  overflow: visible;
  clip: auto;
  white-space: normal;
}
```

## Principle 2: Operable

User interface components and navigation must be operable.

### 2.1 Keyboard Accessible

Make all functionality available from a keyboard.

#### Keyboard Navigation

```html
<!-- All interactive elements must be keyboard accessible -->
<button>Click me</button> <!-- ✓ Focusable by default -->
<a href="/page">Link</a> <!-- ✓ Focusable by default -->

<!-- Make custom interactive elements focusable -->
<div role="button" tabindex="0"
     onclick="handleClick()"
     onkeydown="handleKeyPress(event)">
  Custom button
</div>
```

```javascript
// Handle Enter and Space for custom buttons
function handleKeyPress(event) {
  if (event.key === 'Enter' || event.key === ' ') {
    event.preventDefault();
    handleClick();
  }
}
```

#### Focus Management

```html
<!-- Skip link for keyboard users -->
<a href="#main-content" class="skip-link">
  Skip to main content
</a>

<main id="main-content" tabindex="-1">
  <!-- Page content -->
</main>
```

```javascript
// Trap focus in modal dialogs
function trapFocus(element) {
  const focusableElements = element.querySelectorAll(
    'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])'
  );
  const firstFocusable = focusableElements[0];
  const lastFocusable = focusableElements[focusableElements.length - 1];

  element.addEventListener('keydown', (e) => {
    if (e.key === 'Tab') {
      if (e.shiftKey && document.activeElement === firstFocusable) {
        e.preventDefault();
        lastFocusable.focus();
      } else if (!e.shiftKey && document.activeElement === lastFocusable) {
        e.preventDefault();
        firstFocusable.focus();
      }
    }

    if (e.key === 'Escape') {
      closeModal();
    }
  });
}
```

#### Keyboard Shortcuts

```javascript
// Provide keyboard shortcuts but don't override browser shortcuts
document.addEventListener('keydown', (e) => {
  // Use Ctrl/Cmd + key combinations
  if ((e.ctrlKey || e.metaKey) && e.key === 's') {
    e.preventDefault();
    saveDocument();
  }
});

// Document keyboard shortcuts for users
```

### 2.2 Enough Time

Provide users enough time to read and use content.

```html
<!-- Warn before session timeout -->
<div role="alert" class="timeout-warning" hidden>
  <p>Your session will expire in <span id="countdown">60</span> seconds.</p>
  <button onclick="extendSession()">Stay logged in</button>
</div>
```

```javascript
// Give users control over time limits
function startTimeoutWarning() {
  let timeLeft = 60;
  const warning = document.querySelector('.timeout-warning');
  warning.hidden = false;

  const countdown = setInterval(() => {
    timeLeft--;
    document.getElementById('countdown').textContent = timeLeft;

    if (timeLeft <= 0) {
      clearInterval(countdown);
      logout();
    }
  }, 1000);
}

// Pause auto-advancing carousels
const carousel = document.querySelector('.carousel');
carousel.addEventListener('mouseenter', pauseCarousel);
carousel.addEventListener('focusin', pauseCarousel);
```

### 2.3 Seizures and Physical Reactions

Do not design content in a way that is known to cause seizures or physical reactions.

```css
/* Avoid flashing more than 3 times per second */
/* Provide option to disable animations */

@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

### 2.4 Navigable

Provide ways to help users navigate, find content, and determine where they are.

#### Page Titles

```html
<!-- Unique, descriptive page titles -->
<title>Edit Profile - Settings - App Name</title>
```

#### Focus Visible

```css
/* Always show visible focus indicator */
:focus {
  outline: 2px solid #0066cc;
  outline-offset: 2px;
}

/* Custom focus styles must meet 3:1 contrast */
button:focus {
  outline: 3px solid #0066cc;
  outline-offset: 2px;
}

/* Never remove focus without replacement */
/* ✗ DO NOT DO THIS */
:focus {
  outline: none;
}
```

#### Link Purpose

```html
<!-- Links should make sense out of context -->
<!-- Bad: Generic link text -->
<a href="/report.pdf">Click here</a>

<!-- Good: Descriptive link text -->
<a href="/report.pdf">Download the 2024 annual report (PDF, 2.3 MB)</a>

<!-- Use aria-label for context when needed -->
<article>
  <h3>New Feature Launch</h3>
  <p>We've added dark mode support...</p>
  <a href="/blog/dark-mode" aria-label="Read more about the new feature launch">
    Read more
  </a>
</article>
```

#### Target Size

```css
/* Minimum touch target size: 44x44 pixels */
button,
a,
input[type="checkbox"],
input[type="radio"] {
  min-width: 44px;
  min-height: 44px;
}

/* Expand clickable area with padding */
.icon-button {
  padding: 12px;
  /* Icon itself may be 20x20, but total target is 44x44 */
}
```

## Principle 3: Understandable

Information and the operation of the user interface must be understandable.

### 3.1 Readable

Make text content readable and understandable.

#### Language of Page

```html
<!-- Declare page language -->
<html lang="en">

<!-- Declare language changes -->
<p>The French phrase <span lang="fr">mise en place</span> means...</p>
```

### 3.2 Predictable

Make web pages appear and operate in predictable ways.

```html
<!-- Don't change context on focus -->
<!-- Bad: Opens modal on focus -->
<input onfocus="openModal()"> <!-- ✗ -->

<!-- Good: Requires user action -->
<input>
<button onclick="openModal()">Open settings</button> <!-- ✓ -->
```

### 3.3 Input Assistance

Help users avoid and correct mistakes.

#### Error Identification

```html
<!-- Identify errors clearly -->
<div class="form-field">
  <label for="email">Email address</label>
  <input type="email" id="email" aria-invalid="true" aria-describedby="email-error">
  <div id="email-error" class="error-message" role="alert">
    <svg aria-hidden="true"><use href="#icon-error"></svg>
    Enter a valid email address (example: name@example.com)
  </div>
</div>
```

```css
/* Style invalid inputs clearly */
[aria-invalid="true"] {
  border: 2px solid #d32f2f;
  background-color: #fff5f5;
}

.error-message {
  color: #d32f2f;
  margin-top: 0.5rem;
}
```

#### Labels and Instructions

```html
<!-- Provide clear labels and instructions -->
<div class="form-field">
  <label for="password">
    Password
    <span class="required" aria-label="required">*</span>
  </label>
  <p id="password-help" class="help-text">
    Password must be at least 8 characters and include uppercase, lowercase, number, and symbol.
  </p>
  <input type="password" id="password" aria-describedby="password-help" required>
</div>
```

#### Error Prevention

```html
<!-- Confirm before irreversible actions -->
<form onsubmit="return confirmDelete()">
  <p>Are you sure you want to delete your account? This action cannot be undone.</p>
  <button type="submit" class="button-danger">Delete account</button>
  <button type="button" onclick="cancelDelete()">Cancel</button>
</form>

<!-- Allow users to review before submitting -->
<div class="review-step">
  <h2>Review your order</h2>
  <!-- Show summary -->
  <button type="button" onclick="goBack()">Edit order</button>
  <button type="submit">Confirm order</button>
</div>
```

## Principle 4: Robust

Content must be robust enough that it can be interpreted by a wide variety of user agents, including assistive technologies.

### 4.1 Compatible

Maximize compatibility with current and future user agents, including assistive technologies.

#### Valid HTML

```html
<!-- Use valid HTML5 -->
<!-- Run validator: https://validator.w3.org/ -->

<!-- ✓ Properly nested elements -->
<div>
  <p>Content</p>
</div>

<!-- ✗ Improperly nested -->
<p>
  <div>Invalid</div>
</p>
```

#### ARIA Usage

```html
<!-- Use ARIA to enhance native semantics -->

<!-- Status messages -->
<div role="status" aria-live="polite">
  <p>Saving draft...</p>
</div>

<!-- Alerts -->
<div role="alert" aria-live="assertive">
  <p>Error: Connection lost</p>
</div>

<!-- Loading states -->
<button aria-busy="true" aria-label="Saving changes...">
  <span aria-hidden="true">Saving...</span>
</button>

<!-- Expanded/collapsed regions -->
<button aria-expanded="false" aria-controls="details-panel">
  Show details
</button>
<div id="details-panel" hidden>
  Details content
</div>
```

#### Status Messages

```javascript
// Announce dynamic content changes
function announceToScreenReader(message, priority = 'polite') {
  const announcement = document.createElement('div');
  announcement.setAttribute('role', 'status');
  announcement.setAttribute('aria-live', priority);
  announcement.className = 'visually-hidden';
  announcement.textContent = message;

  document.body.appendChild(announcement);

  setTimeout(() => {
    document.body.removeChild(announcement);
  }, 1000);
}

// Usage
announceToScreenReader('3 new messages received');
announceToScreenReader('Error: Failed to save', 'assertive');
```

## Testing Checklist

### Automated Testing

```bash
# Install axe-core for automated testing
npm install --save-dev @axe-core/cli

# Run automated accessibility audit
npx axe https://your-site.com

# Lighthouse accessibility audit
npx lighthouse https://your-site.com --only-categories=accessibility
```

### Manual Testing

**Keyboard Navigation:**
- [ ] Tab through entire page in logical order
- [ ] All interactive elements receive visible focus
- [ ] No keyboard traps
- [ ] Modal dialogs trap focus appropriately
- [ ] Escape key closes modals and menus

**Screen Reader Testing:**
- [ ] Test with NVDA (Windows) or VoiceOver (Mac)
- [ ] All images have appropriate alt text
- [ ] Form inputs have associated labels
- [ ] Error messages are announced
- [ ] Status updates are announced
- [ ] Page structure makes sense (headings, landmarks)

**Zoom and Reflow:**
- [ ] Zoom to 200% - all content remains accessible
- [ ] Resize browser to 320px width - no horizontal scrolling
- [ ] Content reflows appropriately at all breakpoints

**Color and Contrast:**
- [ ] Check all text meets 4.5:1 contrast (3:1 for large text)
- [ ] Information not conveyed by color alone
- [ ] Links distinguishable from surrounding text
- [ ] Focus indicators meet 3:1 contrast with background

**Forms:**
- [ ] All inputs have visible labels
- [ ] Required fields clearly marked
- [ ] Error messages specific and helpful
- [ ] Error messages associated with inputs (aria-describedby)
- [ ] Successful submissions confirmed

**Reduced Motion:**
- [ ] Test with prefers-reduced-motion enabled
- [ ] All essential animations have static alternatives
- [ ] No flashing content over 3 times per second

### Browser Testing

Test in multiple browsers with built-in accessibility features:
- Chrome DevTools Lighthouse
- Firefox Accessibility Inspector
- Safari VoiceOver
- Edge Accessibility Insights

### Validation Tools

```javascript
// Add to development build
import axe from '@axe-core/react';

if (process.env.NODE_ENV !== 'production') {
  axe(React, ReactDOM, 1000);
}
```

## Common Patterns

### Accessible Modal Dialog

```html
<div class="modal-overlay" role="dialog" aria-modal="true" aria-labelledby="modal-title">
  <div class="modal-content">
    <h2 id="modal-title">Confirm action</h2>
    <p>Are you sure you want to proceed?</p>
    <div class="modal-actions">
      <button onclick="confirm()">Confirm</button>
      <button onclick="closeModal()">Cancel</button>
    </div>
    <button class="close-button" aria-label="Close dialog" onclick="closeModal()">×</button>
  </div>
</div>
```

### Accessible Dropdown Menu

```html
<div class="dropdown">
  <button aria-haspopup="true" aria-expanded="false" id="menu-button">
    Menu
  </button>
  <ul role="menu" aria-labelledby="menu-button" hidden>
    <li role="none">
      <a href="#" role="menuitem">Option 1</a>
    </li>
    <li role="none">
      <a href="#" role="menuitem">Option 2</a>
    </li>
  </ul>
</div>
```

### Accessible Tabs

```html
<div class="tabs">
  <div role="tablist" aria-label="Settings tabs">
    <button role="tab" aria-selected="true" aria-controls="panel-1" id="tab-1">
      General
    </button>
    <button role="tab" aria-selected="false" aria-controls="panel-2" id="tab-2">
      Privacy
    </button>
  </div>

  <div role="tabpanel" id="panel-1" aria-labelledby="tab-1">
    General settings content
  </div>

  <div role="tabpanel" id="panel-2" aria-labelledby="tab-2" hidden>
    Privacy settings content
  </div>
</div>
```

## Resources

- **WCAG 2.1 Guidelines:** https://www.w3.org/WAI/WCAG21/quickref/
- **WebAIM:** https://webaim.org/
- **A11y Project:** https://www.a11yproject.com/
- **ARIA Authoring Practices:** https://www.w3.org/WAI/ARIA/apg/

Accessibility is not optional. Build it into every component from the start.
