# UI UX Pro Max Skill
### v2.5.0 — Complete AI-Native Design Intelligence System

An AI skill that provides complete design intelligence for building professional UI/UX across any platform, industry, and tech stack.

---

## What This Skill Does

When installed, this skill automatically activates whenever you request UI/UX work — no manual triggering needed. It transforms Claude into a complete design intelligence engine covering:

- **67 UI Styles** — Glassmorphism, Brutalism, Minimalism, AI-Native, Luxury, Cyberpunk, and 61 more
- **161 Color Palettes** — Industry-aligned token systems with WCAG compliance status
- **57 Font Pairings** — Curated typography combinations with Google Fonts imports
- **161 Reasoning Rules** — Industry-specific design decisions for 9 categories
- **99 UX Guidelines** — Best practices across 10 UX domains
- **25 Chart Types** — Dashboard and analytics visualization decisions
- **15 Tech Stacks** — React, Next.js, Vue, Nuxt, Svelte, Astro, Angular, Laravel, SwiftUI, React Native, Flutter, Tailwind, shadcn/ui, Jetpack Compose, HTML/CSS
- **Motion System** — Timing, easing, choreography, spring animations, scroll triggers
- **Domain Intelligence** — Deep expertise for Real Estate, SaaS/AI, Dashboards
- **Anti-Pattern Engine** — Industry-specific what-not-to-do rules

---

## Repository Structure

```
ui-ux-pro-max-skill/
├── SKILL.md                          # Entry point — always loaded
├── README.md                         # This file
├── scripts/
│   └── pre-delivery-check.py        # Automated quality validation
└── references/
    ├── reasoning-rules.md            # 161 industry-specific design rules
    ├── styles.md                     # 67 UI styles with full specs
    ├── palettes.md                   # Color palettes with token systems
    ├── typography.md                 # 57 font pairings + hierarchy scales
    ├── ux-guidelines.md              # 99 UX rules across 10 categories
    ├── motion-system.md              # Complete animation & motion system
    ├── anti-patterns.md              # Industry anti-pattern engine
    ├── domain-real-estate.md         # Real estate domain intelligence
    ├── domain-saas-ai.md             # SaaS & AI domain intelligence
    └── domain-dashboard.md          # Dashboard & analytics intelligence
```

---

## Installation

### Claude Code
```bash
# Via Claude Marketplace
/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill
/plugin install ui-ux-pro-max@ui-ux-pro-max-skill
```

### Manual Installation (Any AI Assistant)
1. Copy `SKILL.md` to your AI assistant's skills directory
2. Copy the `references/` folder alongside it
3. Copy `scripts/` if you want the automated quality checker

---

## Usage

### Auto-activation
Once installed, the skill activates automatically when you request UI/UX work:

```
"Build a landing page for my SaaS product"
"Create a dashboard for healthcare analytics"
"Design a real estate website"
"Make a mobile app UI for e-commerce"
"Fix the styling on this component"
```

### Advanced Modes
Activate specific modes by naming them:

```
"Build a landing page in LUXURY MODE"
"Create this in CONVERSION MODE — focus on maximizing signups"
"Design in ENTERPRISE MODE for a B2B SaaS"
"Build in CINEMATIC MODE with scroll storytelling"
```

### Design System Generator
```
"Generate a complete design system for a mental health SaaS"
"What design system should I use for a luxury real estate brand?"
"Create a design system for an Indian food delivery app"
```

### Pre-Delivery Quality Check
```bash
# Run full checklist
python scripts/pre-delivery-check.py

# Check contrast ratio
python scripts/pre-delivery-check.py contrast "#FFFFFF" "#C2512B"

# Scan CSS for anti-patterns
python scripts/pre-delivery-check.py css src/styles/main.css

# Scan HTML for UX issues
python scripts/pre-delivery-check.py html src/index.html
```

---

## Design System Persistence (Multi-Session Projects)

For projects spanning multiple sessions, use the Master + Overrides pattern:

1. Generate your master design system:
   ```
   "Generate the complete design system for [Project Name] and save it as MASTER"
   ```

2. For each page, use the context prompt:
   ```
   I am building the [Page Name] page.
   Read design-system/MASTER.md.
   Check if design-system/pages/[page-name].md exists.
   If yes — use page rules. If no — use Master rules.
   Generate code now.
   ```

This prevents visual drift across sessions — the #1 reason AI-built websites look inconsistent.

---

## Supported Stacks

| Category | Stacks |
|---|---|
| Web (default) | HTML + Tailwind |
| React | React, Next.js, shadcn/ui |
| Vue | Vue, Nuxt.js, Nuxt UI |
| Other Web | Svelte, Astro, Angular |
| PHP | Laravel (Blade, Livewire, Inertia.js) |
| iOS | SwiftUI |
| Android | Jetpack Compose |
| Cross-Platform | React Native, Flutter |

---

## Industry Coverage

| Category | Examples |
|---|---|
| Tech & SaaS | SaaS, AI/Chatbot, Developer Tools, Cybersecurity |
| Finance | Fintech, Banking, Insurance, Crypto |
| Healthcare | Medical Clinic, Mental Health, Pharmacy |
| E-commerce | Luxury, General, Subscription, Food Delivery |
| Services | Beauty, Restaurant, Hotel, Legal |
| Creative | Portfolio, Agency, Photography, Gaming |
| Real Estate | Advisory, Developer, Land Sales, Rentals |
| Lifestyle | Wellness, Meditation, Habit Trackers |
| Emerging Tech | Web3, Spatial Computing, AI Research |

---

## License

MIT License — free to use, modify, and distribute.

---

## Contributing

This skill improves through real-world use. If you find a missing industry rule, anti-pattern, or style:

1. Fork the repository
2. Add your contribution to the appropriate reference file
3. Submit a PR with your reasoning

---

*Built for Claude Code, Cursor, Windsurf, and all frontier AI coding assistants.*
