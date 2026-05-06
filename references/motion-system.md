# Motion System — Timing, Easing, Choreography

---

## CORE MOTION PHILOSOPHY

Every animation must answer ONE of these questions:
1. Does this improve **spatial orientation** (where did this element come from/go)?
2. Does this communicate **state change** (what changed and why)?
3. Does this provide **feedback** (did the system hear my action)?
4. Does this improve **emotional pacing** (does this feel appropriately premium/fast/playful)?

If the animation answers none of these — remove it.

**Motion is not decoration. It is a behavioral system.**

---

## DECISION FRAMEWORK

### Should this animate at all?

| Frequency of interaction | Decision |
|---|---|
| 100+ times/day (keyboard shortcuts, command palette, search toggle) | NO animation. Ever. |
| Tens of times/day (hover effects, list navigation, frequent buttons) | Remove or reduce dramatically |
| Several times/day (modals, drawers, page transitions) | Standard animation |
| Occasional (onboarding, confirmations, empty states) | Can add delight |
| Rare / first-time (celebration, first milestone, error recovery) | Rich animation acceptable |

**Never animate keyboard-triggered actions.** Keyboard users perform actions hundreds of times per session. Animation on these paths is a penalty, not a delight.

---

## TIMING SCALE

```css
--duration-instant:   0ms;    /* No animation (keyboard actions, toggles used 100x/day) */
--duration-micro:     100ms;  /* Button press, checkbox, small state change */
--duration-fast:      150ms;  /* Toggle, tooltip appear, small icon change */
--duration-standard:  200ms;  /* Dropdown open, popover, badge change */
--duration-medium:    300ms;  /* Modal open, drawer slide, page tab switch */
--duration-slow:      400ms;  /* Drawer open (large), sidebar expand */
--duration-deliberate: 500ms; /* Onboarding step, page transition */
--duration-cinematic:  800ms+; /* Hero reveal, narrative scroll, first-load */
```

**Rule:** UI animations ≤ 300ms. Marketing/storytelling animations can be longer.

**Exit is always faster than entry.** Exit = 60–70% of entry duration.
```
Enter: 250ms ease-out
Exit:  160ms ease-in
```

---

## EASING SYSTEM

```css
/* UI ENTRANCES — starts fast, decelerates (instant feedback, smooth landing) */
--ease-out:           cubic-bezier(0.23, 1, 0.32, 1);

/* UI EXITS — accelerates into the direction of exit */
--ease-in:            cubic-bezier(0.55, 0, 1, 0.45);

/* ON-SCREEN MOVEMENT — natural acceleration and deceleration */
--ease-in-out:        cubic-bezier(0.77, 0, 0.175, 1);

/* DRAWERS / SHEETS — iOS-inspired pull-up feel */
--ease-drawer:        cubic-bezier(0.32, 0.72, 0, 1);

/* PLAYFUL / BOUNCE — for celebration states, success, first-time moments */
--ease-bounce:        cubic-bezier(0.34, 1.56, 0.64, 1);

/* CONSTANT MOTION — loaders, progress bars, marquees */
--ease-linear:        linear;

/* HOVER / COLOR CHANGE — smooth and symmetric */
--ease-smooth:        ease;
```

### Easing decision tree

```
Is the element entering the screen?
  YES → ease-out (starts fast, lands smooth)
Is the element leaving the screen?
  YES → ease-in (accelerates into exit)
Is the element moving across the screen?
  YES → ease-in-out (natural physics)
Is it a hover state / color change?
  YES → ease (symmetric, non-dramatic)
Is it a loader / spinner / progress bar?
  YES → linear (constant, not distracting)
Is it a celebration / success / bounce?
  YES → ease-bounce (spring-like delight)
Is it a mobile drawer / bottom sheet?
  YES → ease-drawer (iOS-native feel)
```

**Never use ease-in for UI animations.** It starts slowly — which means the element doesn't respond immediately to user action. This feels laggy even when it isn't. `ease-in` at 300ms FEELS slower than `ease-out` at 300ms because the initial movement is delayed.

---

## PROPERTY CONSTRAINTS

**Only animate these CSS properties for performance:**
- `transform` (translate, scale, rotate) — GPU-accelerated
- `opacity` — GPU-accelerated
- `clip-path` — GPU-accelerated
- `filter` — GPU-accelerated (use sparingly)

**Never animate these for performance reasons:**
- `width`, `height`, `padding`, `margin` — triggers layout recalculation
- `border-width` — triggers layout
- `top`, `left`, `right`, `bottom` — triggers layout (use `transform: translate` instead)
- `color`, `background-color` — triggers paint (use for hover only, 100ms max)

```css
/* WRONG — triggers layout */
.card:hover { height: 220px; }

/* CORRECT — GPU accelerated */
.card:hover { transform: scaleY(1.05); }
```

---

## SPECIFIC INTERACTION PATTERNS

### Button Press
```css
button {
  transition: transform 100ms var(--ease-out),
              background-color 100ms ease;
}
button:active {
  transform: scale(0.97);
}
```

### Card Hover Elevation
```css
.card {
  transition: transform 200ms var(--ease-out),
              box-shadow 200ms var(--ease-out);
}
.card:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 40px rgba(0,0,0,0.12);
}
```

### Modal Open/Close
```css
/* Overlay */
.overlay {
  transition: opacity 200ms ease;
}
/* Modal */
.modal {
  transition: transform 250ms var(--ease-out),
              opacity 250ms ease;
}
.modal[data-closed] {
  transform: scale(0.95);
  opacity: 0;
}
/* Never scale from 0 — always 0.9 to 1.0, never 0 to 1.0 */
```

### Dropdown / Select
```css
.dropdown {
  transform-origin: top center;
  transition: transform 150ms var(--ease-out),
              opacity 150ms ease;
}
.dropdown[data-closed] {
  transform: scaleY(0.9);
  opacity: 0;
}
/* ALWAYS set transform-origin to where the dropdown spawns from */
```

### Tooltip
```css
.tooltip {
  transition: opacity 125ms ease,
              transform 125ms var(--ease-out);
}
.tooltip[data-closed] {
  opacity: 0;
  transform: translateY(4px);
}
```

### Page Transition (Next.js / SPA)
```css
.page-enter {
  opacity: 0;
  transform: translateY(8px);
}
.page-enter-active {
  opacity: 1;
  transform: translateY(0);
  transition: opacity 200ms ease, transform 200ms var(--ease-out);
}
```

### Drawer / Bottom Sheet
```css
.drawer {
  transition: transform 300ms var(--ease-drawer);
}
.drawer[data-closed] {
  transform: translateX(100%); /* right drawer */
  /* or translateY(100%) for bottom sheet */
}
```

### Stagger List Items
```css
.list-item {
  opacity: 0;
  transform: translateY(8px);
  animation: fadeInUp 300ms var(--ease-out) forwards;
}
.list-item:nth-child(1) { animation-delay: 0ms; }
.list-item:nth-child(2) { animation-delay: 50ms; }
.list-item:nth-child(3) { animation-delay: 100ms; }
.list-item:nth-child(4) { animation-delay: 150ms; }
/* Max stagger: 50–80ms between items. Beyond 80ms = feels slow */

@keyframes fadeInUp {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
```

---

## SCROLL-TRIGGERED ANIMATIONS

### Intersection Observer (recommended approach)
```javascript
const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        observer.unobserve(entry.target); // Only trigger once
      }
    });
  },
  { threshold: 0.15 } // Trigger when 15% visible
);

document.querySelectorAll('.animate-on-scroll').forEach(el => {
  observer.observe(el);
});
```

```css
.animate-on-scroll {
  opacity: 0;
  transform: translateY(20px);
  transition: opacity 400ms ease, transform 400ms var(--ease-out);
}
.animate-on-scroll.visible {
  opacity: 1;
  transform: translateY(0);
}
```

### Scroll-triggered rules
- Trigger at 10–20% element visibility (not 0% — jarring; not 50% — too late)
- Stagger by 80–120ms for multiple elements appearing together
- Always `unobserve()` after trigger — don't re-animate on scroll back
- Never animate more than 3–4 elements per viewport simultaneously

---

## LOADING STATES

### Skeleton Loader
```css
.skeleton {
  background: linear-gradient(
    90deg,
    var(--color-surface) 25%,
    var(--color-surface-alt) 50%,
    var(--color-surface) 75%
  );
  background-size: 200% 100%;
  animation: skeleton-shimmer 1.5s ease-in-out infinite;
}

@keyframes skeleton-shimmer {
  0% { background-position: 200% 0; }
  100% { background-position: -200% 0; }
}
```

### Spinner
```css
.spinner {
  width: 20px;
  height: 20px;
  border: 2px solid var(--color-border);
  border-top-color: var(--color-primary);
  border-radius: 50%;
  animation: spin 0.6s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}
```

**Spinner speed rule:** Faster spinners (0.5–0.6s) feel like the app is working harder. Slower spinners (1s+) feel like the app is stuck.

---

## SPRING ANIMATIONS (Advanced)

Springs simulate physics — no fixed duration, settles based on stiffness + damping.

**When to use springs:**
- Drag interactions with momentum (card drag, reorder)
- Mouse-tracking elements (cursor follower, magnetic buttons)
- Elements that should feel "alive" (Apple Dynamic Island-style)
- Gesture-driven interactions that can be interrupted mid-animation

### Framer Motion spring (React)
```jsx
import { motion, useSpring } from 'framer-motion';

// For mouse tracking
const springX = useSpring(mouseX, { stiffness: 300, damping: 30 });
const springY = useSpring(mouseY, { stiffness: 300, damping: 30 });

// For element animation
<motion.div
  animate={{ scale: 1 }}
  initial={{ scale: 0.9 }}
  transition={{ type: 'spring', stiffness: 400, damping: 25 }}
/>
```

### Spring parameter guide
| Feel | Stiffness | Damping |
|---|---|---|
| Snappy/responsive | 400–600 | 25–35 |
| Natural/physical | 200–400 | 20–30 |
| Bouncy/playful | 150–250 | 10–20 |
| Slow/dramatic | 50–150 | 15–25 |

---

## REDUCED MOTION

**Always implement. Vestibular disorders affect ~35% of adults over 40.**

```css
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

**Reduced motion ≠ no motion.** Keep:
- Opacity transitions (comprehension aid)
- Color transitions (state communication)
- Scroll position changes

Remove:
- Transform-based movement (translateX, translateY, scale)
- Rotation animations
- Particle systems
- Parallax effects

```css
/* Example: keep fade, remove movement */
@media (prefers-reduced-motion: reduce) {
  .animate-on-scroll {
    transform: none;
    transition: opacity 200ms ease;
  }
}
```

---

## ENGINEERING NOTES

### Hardware acceleration
```css
/* Force GPU layer for smooth animation */
.will-animate {
  will-change: transform, opacity;
  /* Use sparingly — each layer costs GPU memory */
}

/* Remove after animation completes */
element.addEventListener('animationend', () => {
  element.style.willChange = 'auto';
});
```

### Framer Motion hardware acceleration caveat
Framer Motion shorthand props (`x`, `y`, `scale`) run on the main JS thread via `requestAnimationFrame`. Under load, they drop frames.

```jsx
/* NOT hardware accelerated */
<motion.div animate={{ x: 100 }} />

/* Hardware accelerated */
<motion.div animate={{ transform: "translateX(100px)" }} />
```

Use CSS animations for predetermined, non-interactive animations — they run off the main thread.

### CSS vs JS animation decision
| Situation | Use |
|---|---|
| Fixed path, no interaction | CSS animation (off main thread) |
| Dynamic values from JS | CSS transition triggered by class |
| Interruptible (can change mid-animation) | Framer Motion / GSAP |
| Gesture / drag / physics | Framer Motion springs |
| High-performance 60fps requirement | WAAPI (`element.animate()`) |

---

## MOTION ANTI-PATTERNS

- Animating `width`, `height`, `top`, `left` — always triggers layout
- Using `transition: all` — always specify exact properties
- Scale from `0` to `1` — always start from `0.9` or `0.95` (nothing scales from nothing in the real world)
- Same duration for enter and exit — exit must be faster
- Bouncy spring for serious/enterprise UIs — match motion to product personality
- Animation on every interaction — many interactions need no animation
- Sequential animations that block the next action — users shouldn't wait for motion to complete
- Long stagger delays (>80ms per item) — makes lists feel slow, not refined
- Animating DOM position while user is trying to click — CLS as UX failure
