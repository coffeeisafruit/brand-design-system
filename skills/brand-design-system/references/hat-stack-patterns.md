# HAT Stack Patterns Reference

**HAT Stack** = HTMX + Alpine.js + Tailwind CSS

This reference covers patterns for building interactive web applications using the HAT stack, particularly with Django backends. The HAT stack enables rich interactivity with minimal JavaScript while maintaining progressive enhancement and SEO-friendly server-rendered HTML.

---

## 1. When to Use HAT Stack

### Ideal Use Cases

**Django/Flask/Rails Backends**
- Server-side rendering is the primary architecture
- Backend templates generate initial HTML
- Want to add interactivity without full SPA complexity
- Team has strong backend skills, lighter frontend expertise

**Progressive Enhancement**
- Core functionality works without JavaScript
- JavaScript enhances the experience but isn't required
- Graceful degradation for older browsers or JS-disabled users
- Forms submit traditionally if HTMX fails to load

**SEO-Important Content**
- Content marketing sites, blogs, documentation
- E-commerce product pages and listings
- Public-facing pages that need search engine visibility
- Initial page load contains full semantic HTML

**Minimal JavaScript Complexity**
- Don't need complex state management (Redux, Vuex)
- Interactions are mostly CRUD operations and UI state
- Server is the source of truth
- Avoid build tooling complexity (Webpack, Vite)

### When NOT to Use HAT Stack

- Complex client-side state (real-time collaboration, heavy data visualization)
- Offline-first applications
- Need for mobile app with shared component library (React Native, etc.)
- Team prefers component-based frameworks (React, Vue, Svelte)

---

## 2. HTMX Patterns

HTMX extends HTML with attributes to make AJAX requests and update the DOM declaratively.

### Basic AJAX Requests

```html
<!-- GET request to load content -->
<button hx-get="/api/stats" hx-target="#stats-container">
  Load Stats
</button>

<div id="stats-container">
  <!-- Content will be inserted here -->
</div>

<!-- POST request for form submission -->
<form hx-post="/api/workouts" hx-target="#workout-list" hx-swap="afterbegin">
  <input type="text" name="title" required>
  <button type="submit">Add Workout</button>
</form>
```

### Trigger Events

Control when HTMX makes requests:

```html
<!-- Trigger on page load -->
<div hx-get="/api/notifications"
     hx-trigger="load"
     hx-target="#notifications">
</div>

<!-- Trigger on custom event -->
<div hx-get="/api/messages"
     hx-trigger="refreshMessages from:body"
     hx-target="#messages">
</div>

<!-- Polling every 5 seconds -->
<div hx-get="/api/live-score"
     hx-trigger="every 5s"
     hx-target="#score">
</div>

<!-- Debounced input (search-as-you-type) -->
<input type="search"
       name="q"
       hx-get="/api/search"
       hx-trigger="keyup changed delay:500ms"
       hx-target="#search-results">

<!-- Click with modifier -->
<button hx-get="/api/details"
        hx-trigger="click[ctrlKey]"
        hx-target="#details">
  Ctrl+Click for Details
</button>
```

### Swap Strategies

Control how returned HTML updates the DOM:

```html
<!-- Replace inner HTML (default) -->
<div hx-get="/api/content" hx-swap="innerHTML"></div>

<!-- Replace entire element -->
<div hx-get="/api/content" hx-swap="outerHTML"></div>

<!-- Insert at beginning of container -->
<div id="list" hx-get="/api/item" hx-swap="afterbegin"></div>

<!-- Insert at end of container -->
<div id="list" hx-get="/api/item" hx-swap="beforeend"></div>

<!-- Insert before element -->
<div hx-get="/api/item" hx-swap="beforebegin"></div>

<!-- Insert after element -->
<div hx-get="/api/item" hx-swap="afterend"></div>

<!-- Delete the element -->
<button hx-delete="/api/item/123" hx-swap="delete">Delete</button>

<!-- No swap (just trigger request) -->
<button hx-post="/api/log-click" hx-swap="none">Track Click</button>
```

### Target Specification

```html
<!-- Target by ID -->
<button hx-get="/api/data" hx-target="#result">Load</button>

<!-- Target closest parent with class -->
<button hx-get="/api/data" hx-target="closest .card">Load</button>

<!-- Target next sibling -->
<button hx-get="/api/data" hx-target="next .content">Load</button>

<!-- Target previous sibling -->
<button hx-get="/api/data" hx-target="previous .content">Load</button>

<!-- Target this element -->
<button hx-get="/api/status" hx-target="this" hx-swap="outerHTML">
  Refresh
</button>
```

### Loading Indicators

```html
<!-- Show spinner during request -->
<button hx-get="/api/slow-data"
        hx-target="#results"
        hx-indicator="#spinner">
  Load Data
</button>

<div id="spinner" class="htmx-indicator">
  <svg class="animate-spin h-5 w-5" ...>Loading...</svg>
</div>

<!-- CSS for htmx-indicator -->
<style>
  .htmx-indicator {
    opacity: 0;
    transition: opacity 200ms ease-in;
  }
  .htmx-request .htmx-indicator {
    opacity: 1;
  }
</style>

<!-- Inline loading state -->
<button hx-get="/api/data" hx-target="#content">
  <span class="htmx-indicator hidden">Loading...</span>
  <span>Load Data</span>
</button>
```

### CSRF Token Handling in Django

```html
<!-- In your base template head -->
<meta name="csrf-token" content="{{ csrf_token }}">

<!-- HTMX automatically reads this for POST/PUT/DELETE -->
<script>
  document.addEventListener('DOMContentLoaded', function() {
    document.body.addEventListener('htmx:configRequest', function(event) {
      event.detail.headers['X-CSRFToken'] =
        document.querySelector('meta[name="csrf-token"]').content;
    });
  });
</script>

<!-- Or use django-htmx package which handles this automatically -->
```

### Response Headers

```python
# Django view returning HTMX-specific headers
from django.http import HttpResponse

def delete_item(request, item_id):
    item = Item.objects.get(id=item_id)
    item.delete()

    # Trigger client-side event
    response = HttpResponse()
    response['HX-Trigger'] = 'itemDeleted'
    return response

def update_item(request, item_id):
    # ... update logic ...

    # Multiple triggers with JSON payload
    response = render(request, 'partials/item.html', context)
    response['HX-Trigger'] = json.dumps({
        'itemUpdated': {'id': item_id},
        'showNotification': {'message': 'Item updated successfully'}
    })
    return response
```

---

## 3. Alpine.js Patterns

Alpine.js provides reactive UI state with declarative HTML.

### Component State with x-data

```html
<!-- Simple counter -->
<div x-data="{ count: 0 }">
  <button @click="count++">Increment</button>
  <span x-text="count"></span>
</div>

<!-- Form with validation -->
<div x-data="{
  email: '',
  isValid: false,
  validate() {
    this.isValid = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(this.email);
  }
}">
  <input
    type="email"
    x-model="email"
    @input="validate()"
    class="border"
    :class="{ 'border-red-500': email && !isValid }">
  <span x-show="email && !isValid" class="text-red-500 text-sm">
    Invalid email
  </span>
</div>

<!-- Dropdown menu -->
<div x-data="{ open: false }" @click.away="open = false">
  <button @click="open = !open" class="px-4 py-2 bg-pine-600 text-white">
    Menu
  </button>
  <div x-show="open"
       x-transition
       class="absolute mt-2 w-48 bg-white shadow-lg">
    <a href="#" class="block px-4 py-2 hover:bg-gray-100">Profile</a>
    <a href="#" class="block px-4 py-2 hover:bg-gray-100">Settings</a>
  </div>
</div>
```

### Attribute Binding with x-bind

```html
<!-- Dynamic classes -->
<button
  x-data="{ active: false }"
  @click="active = !active"
  :class="{ 'bg-pine-600': active, 'bg-gray-400': !active }"
  class="px-4 py-2 text-white">
  Toggle
</button>

<!-- Dynamic attributes -->
<img
  x-data="{ src: '/default.jpg', alt: 'Default image' }"
  :src="src"
  :alt="alt">

<!-- Conditional attributes -->
<button
  x-data="{ loading: false }"
  :disabled="loading"
  @click="loading = true; setTimeout(() => loading = false, 2000)">
  <span x-show="!loading">Submit</span>
  <span x-show="loading">Loading...</span>
</button>
```

### Event Handling with x-on

```html
<!-- Multiple modifiers -->
<form @submit.prevent="handleSubmit()">
  <input type="text" @keyup.enter="search()">
  <input type="text" @input.debounce.500ms="autoSave()">
</form>

<!-- Custom events -->
<div x-data="{ items: [] }"
     @item-added.window="items.push($event.detail)">
  <ul>
    <template x-for="item in items" :key="item.id">
      <li x-text="item.name"></li>
    </template>
  </ul>
</div>

<!-- Self-removing event -->
<button @click.once="showWelcome()">Show Welcome Message</button>
```

### Visibility Control

```html
<!-- x-show (CSS display) -->
<div x-data="{ showDetails: false }">
  <button @click="showDetails = !showDetails">Toggle</button>
  <div x-show="showDetails" x-transition>
    Details content here
  </div>
</div>

<!-- x-if (DOM removal) -->
<template x-if="user.isPremium">
  <div class="premium-badge">Premium Member</div>
</template>

<!-- x-cloak to prevent flash -->
<style>
  [x-cloak] { display: none !important; }
</style>

<div x-data="{ loaded: false }"
     x-init="setTimeout(() => loaded = true, 100)"
     x-cloak>
  Content that shouldn't flash
</div>
```

### Transitions

```html
<!-- Basic transition -->
<div x-show="open" x-transition>
  Fades in and out
</div>

<!-- Custom transition -->
<div x-show="open"
     x-transition:enter="transition ease-out duration-300"
     x-transition:enter-start="opacity-0 transform scale-90"
     x-transition:enter-end="opacity-100 transform scale-100"
     x-transition:leave="transition ease-in duration-200"
     x-transition:leave-start="opacity-100 transform scale-100"
     x-transition:leave-end="opacity-0 transform scale-90">
  Custom animation
</div>
```

### Alpine Stores for Global State

```html
<!-- Define store in a script -->
<script>
  document.addEventListener('alpine:init', () => {
    Alpine.store('theme', {
      mode: localStorage.getItem('theme') || 'light',

      toggle() {
        this.mode = this.mode === 'light' ? 'dark' : 'light';
        localStorage.setItem('theme', this.mode);
      },

      isDark() {
        return this.mode === 'dark';
      }
    });
  });
</script>

<!-- Use store in components -->
<button @click="$store.theme.toggle()">
  Toggle Theme
</button>

<div :class="{ 'dark': $store.theme.isDark() }">
  Content adapts to theme
</div>
```

---

## 4. Combined HTMX + Alpine Patterns

### Theme Toggle with Persistence

```html
<div x-data="{
  theme: localStorage.getItem('theme') || 'light',
  toggle() {
    this.theme = this.theme === 'light' ? 'dark' : 'light';
    localStorage.setItem('theme', this.theme);
    document.documentElement.classList.toggle('dark');
  }
}"
x-init="theme === 'dark' && document.documentElement.classList.add('dark')">
  <button @click="toggle()"
          class="p-2 rounded-lg bg-pine-100 dark:bg-pine-800">
    <svg x-show="theme === 'light'" class="w-6 h-6"><!-- sun icon --></svg>
    <svg x-show="theme === 'dark'" class="w-6 h-6"><!-- moon icon --></svg>
  </button>
</div>
```

### Form Validation + HTMX Submission

```html
<form x-data="{
  title: '',
  distance: '',
  isValid() {
    return this.title.length > 0 && this.distance > 0;
  }
}"
hx-post="/workouts/create"
hx-target="#workout-list"
hx-swap="afterbegin"
@htmx:after-request="title = ''; distance = ''">

  <input
    type="text"
    name="title"
    x-model="title"
    placeholder="Workout Title"
    class="border px-3 py-2">

  <input
    type="number"
    name="distance"
    x-model="distance"
    placeholder="Distance (miles)"
    class="border px-3 py-2">

  <button
    type="submit"
    :disabled="!isValid()"
    :class="{ 'opacity-50 cursor-not-allowed': !isValid() }"
    class="px-4 py-2 bg-pine-600 text-white">
    Add Workout
  </button>
</form>
```

### Modal Dialog with Dynamic Content

```html
<!-- Modal trigger -->
<button hx-get="/workout/123/details"
        hx-target="#modal-content"
        hx-swap="innerHTML"
        @click="$store.modal.open()">
  View Details
</button>

<!-- Modal component -->
<div x-data
     x-show="$store.modal.isOpen"
     x-transition.opacity
     @keydown.escape.window="$store.modal.close()"
     class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">

  <div @click.away="$store.modal.close()"
       x-transition
       class="bg-white rounded-lg p-6 max-w-2xl w-full mx-4">

    <div id="modal-content" class="htmx-indicator">
      <!-- Content loaded via HTMX -->
      <div class="text-center py-8">Loading...</div>
    </div>

    <button @click="$store.modal.close()"
            class="mt-4 px-4 py-2 bg-gray-200 rounded">
      Close
    </button>
  </div>
</div>

<!-- Alpine store definition -->
<script>
  document.addEventListener('alpine:init', () => {
    Alpine.store('modal', {
      isOpen: false,
      open() { this.isOpen = true; },
      close() { this.isOpen = false; }
    });
  });
</script>
```

### Infinite Scroll with HTMX

```html
<div x-data="{ page: 1 }">
  <div id="workout-list">
    <!-- Initial workouts -->
  </div>

  <!-- Load more trigger -->
  <div hx-get="/workouts/list"
       hx-trigger="intersect once"
       hx-target="#workout-list"
       hx-swap="beforeend"
       hx-vals="js:{page: document.querySelector('[x-data]').__x.$data.page + 1}"
       @htmx:after-request="page++"
       class="h-20 flex items-center justify-center">
    <span class="htmx-indicator">Loading more...</span>
  </div>
</div>
```

---

## 5. Django Template Integration

### Partial Templates for HTMX Responses

```python
# views.py
from django.shortcuts import render
from django_htmx.http import HttpResponseClientRedirect

def workout_list(request):
    if request.htmx:
        # Return partial template for HTMX requests
        workouts = Workout.objects.all()[:10]
        return render(request, 'workouts/_list_items.html', {
            'workouts': workouts
        })
    else:
        # Return full page for direct navigation
        return render(request, 'workouts/list.html')

def create_workout(request):
    if request.method == 'POST':
        # ... create workout ...

        if request.htmx:
            # Return the new item partial
            return render(request, 'workouts/_list_item.html', {
                'workout': workout
            })
        else:
            return redirect('workout_list')
```

```html
<!-- templates/workouts/list.html (full page) -->
{% extends "base.html" %}

{% block content %}
<div id="workout-list">
  {% include "workouts/_list_items.html" %}
</div>
{% endblock %}

<!-- templates/workouts/_list_items.html (partial) -->
{% for workout in workouts %}
  {% include "workouts/_list_item.html" %}
{% endfor %}

<!-- templates/workouts/_list_item.html (partial) -->
<div class="border-b py-4">
  <h3 class="font-semibold">{{ workout.title }}</h3>
  <p class="text-sm text-gray-600">{{ workout.distance }} miles</p>
</div>
```

### django-htmx Package Usage

```python
# settings.py
INSTALLED_APPS = [
    # ...
    'django_htmx',
]

MIDDLEWARE = [
    # ...
    'django_htmx.middleware.HtmxMiddleware',
]

# views.py
def my_view(request):
    # Check if request is from HTMX
    if request.htmx:
        # Access HTMX request headers
        trigger = request.htmx.trigger  # Element that triggered request
        target = request.htmx.target    # Target element ID

        # Return partial
        return render(request, 'partials/content.html')

    # Full page render
    return render(request, 'full_page.html')
```

### CSRF Token Pattern

```html
<!-- base.html -->
<!DOCTYPE html>
<html>
<head>
  <meta name="csrf-token" content="{{ csrf_token }}">
  <script src="https://unpkg.com/htmx.org@1.9.10"></script>
  <script defer src="https://unpkg.com/alpinejs@3.x.x/dist/cdn.min.js"></script>
</head>
<body>
  {% block content %}{% endblock %}

  <script>
    // Configure HTMX to send CSRF token
    document.addEventListener('DOMContentLoaded', function() {
      document.body.addEventListener('htmx:configRequest', function(event) {
        event.detail.headers['X-CSRFToken'] =
          document.querySelector('meta[name="csrf-token"]').content;
      });
    });
  </script>
</body>
</html>
```

---

## Best Practices

1. **Progressive Enhancement**: Always ensure core functionality works without JavaScript
2. **Semantic HTML**: Use proper HTML elements; HTMX and Alpine enhance, don't replace
3. **Server Authority**: Keep business logic on the server; client handles only UI state
4. **Partial Templates**: Create reusable partial templates for HTMX responses
5. **Error Handling**: Handle HTMX errors with `htmx:responseError` events
6. **Performance**: Use `hx-boost` for full-page navigation with AJAX
7. **Accessibility**: Ensure keyboard navigation and screen reader compatibility
8. **Testing**: Test with JavaScript disabled to verify progressive enhancement

---

## Resources

- [HTMX Documentation](https://htmx.org/docs/)
- [Alpine.js Documentation](https://alpinejs.dev/)
- [django-htmx Package](https://django-htmx.readthedocs.io/)
- [Tailwind CSS Documentation](https://tailwindcss.com/docs)
