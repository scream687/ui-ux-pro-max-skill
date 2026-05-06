# Reasoning Rules — 161 Industry-Specific Design Rules

Each rule maps a product type to: recommended pattern, style priority, color mood, typography mood, key effects, and anti-patterns.

---

## HOW TO USE

1. Find your product category below
2. Read the full rule block
3. Apply recommendations to the design system generator
4. Cross-reference with `styles.md`, `palettes.md`, `typography.md`

---

## CATEGORY 1 — TECH & SAAS (32 rules)

### 1.1 SaaS — General
**Pattern:** Feature-Led + Social Proof
**Style Priority:** Minimalism > Linear-Inspired > Flat Design
**Color Mood:** Cool neutrals (#F8FAFC bg, #0F172A text, #6366F1 accent)
**Typography Mood:** Geometric Sans — Inter, DM Sans, Plus Jakarta Sans
**Key Effects:** Smooth page transitions, skeleton loaders, subtle hover elevations
**Anti-Patterns:** Heavy gradients, glassmorphism abuse, oversized heroes with no value prop

### 1.2 Micro SaaS
**Pattern:** Waitlist/Pre-launch or Problem-Solution
**Style Priority:** Minimalism > Swiss > Vercel-Inspired
**Color Mood:** Pure white + one bold accent (black, electric blue, or terracotta)
**Typography Mood:** Tight geometric sans, high contrast headline vs body
**Key Effects:** Single scroll-triggered reveal, sticky CTA bar
**Anti-Patterns:** Feature overload, complex nav, enterprise-looking layout for a simple tool

### 1.3 B2B Service
**Pattern:** Hero-Centric + Social Proof + Feature detail
**Style Priority:** Enterprise > Stripe-Inspired > Minimal
**Color Mood:** Navy/slate base, white surface, blue or teal CTA
**Typography Mood:** Professional geometric — Inter, IBM Plex Sans
**Key Effects:** Subtle scroll animations, data counter reveals
**Anti-Patterns:** Dark mode forced, playful illustrations, consumer-app aesthetics

### 1.4 Developer Tool / IDE
**Pattern:** Product-Demo first, then Feature-Led
**Style Priority:** Terminal/CLI > Dark System > Vercel-Inspired
**Color Mood:** Dark (#0D1117), syntax-highlight accents (green, blue, orange)
**Typography Mood:** Mono for code blocks, geometric sans for UI — JetBrains Mono + Inter
**Key Effects:** Live code demos, animated terminal outputs, syntax highlighting transitions
**Anti-Patterns:** Light-mode-only, decorative gradients, consumer-app softness

### 1.5 AI / Chatbot Platform
**Pattern:** Narrative-Scroll + Product Demo
**Style Priority:** AI-Native > Dark System > Minimalism
**Color Mood:** Deep dark with neural-blue or violet accent (#6366F1 or #8B5CF6)
**Typography Mood:** Clean geometric sans — Syne, Outfit, or Space Grotesk
**Key Effects:** Typewriter effects, streaming text simulation, gradient mesh backgrounds
**Anti-Patterns:** Generic purple gradients (overused), chatbot widget as hero, stock AI imagery

### 1.6 Cybersecurity Platform
**Pattern:** Problem-Solution + Authority
**Style Priority:** Dark System > Enterprise > Geometric
**Color Mood:** Deep dark, electric green (#00FF41) or red alert accents
**Typography Mood:** Technical mono + clean sans — JetBrains Mono + IBM Plex Sans
**Key Effects:** Grid animations, scan line effects (subtle), data flow visualizations
**Anti-Patterns:** Soft colors, rounded corners everywhere, consumer-friendly aesthetics

### 1.7 Data Analytics Platform
**Pattern:** Dashboard-Demo + Feature-Led
**Style Priority:** Enterprise > Data-Dense > Linear-Inspired
**Color Mood:** Light neutral base, data visualization accent palette (blue, teal, amber)
**Typography Mood:** Data-optimized — tabular numbers, Inter or DM Sans
**Key Effects:** Live chart animations, number counter reveals, smooth filter transitions
**Anti-Patterns:** Decorative motion, dark-only, heavy imagery over data

### 1.8 Productivity App
**Pattern:** Problem-Solution + Feature-Led
**Style Priority:** Apple-Inspired > Minimal > Notion-Inspired
**Color Mood:** Clean white, one task-color accent, semantic status colors
**Typography Mood:** Humanist sans — SF Pro proxy (Inter), clean hierarchy
**Key Effects:** Micro-interactions on task completion, smooth list animations
**Anti-Patterns:** Complexity, heavy landing pages, enterprise visual tone

### 1.9 Project Management
**Pattern:** Feature-Led + Social Proof
**Style Priority:** Linear-Inspired > Bento Grid > Minimal
**Color Mood:** White/light gray base, brand accent for status, semantic colors for states
**Typography Mood:** Efficient geometric — Inter, Geist
**Key Effects:** Kanban drag animations (product demo), progress indicators
**Anti-Patterns:** Overly playful, heavy motion, unclear information hierarchy

### 1.10 No-Code / Low-Code Tool
**Pattern:** Narrative-Scroll + Product Demo
**Style Priority:** Framer-Inspired > Minimalism > Apple-Inspired
**Color Mood:** White base, bold colorful accent, component preview cards
**Typography Mood:** Friendly geometric — Plus Jakarta Sans, Nunito
**Key Effects:** Drag-and-drop demo animations, component build reveals
**Anti-Patterns:** Technical/developer aesthetics, terminal UI, dark-heavy

---

## CATEGORY 2 — FINANCE (18 rules)

### 2.1 Fintech / Neobank
**Pattern:** Problem-Solution + Feature-Led
**Style Priority:** Apple-Inspired > Minimalism > Dark System
**Color Mood:** Dark base or pure white, single strong accent (not red for safety)
**Typography Mood:** Clean modern geometric — Neue Haas, Plus Jakarta Sans
**Key Effects:** Card flip animations, smooth number transitions, balance reveals
**Anti-Patterns:** "AI purple/pink gradients" (destroys trust), complex backgrounds, cartoon illustrations

### 2.2 Crypto / Web3
**Pattern:** Narrative-Scroll + Waitlist
**Style Priority:** Cyberpunk > Dark System > Geometric
**Color Mood:** Deep dark, electric accents (cyan, purple, green)
**Typography Mood:** Futuristic geometric — Syne, Rajdhani, Exo 2
**Key Effects:** Particle systems, grid animations, wallet connect flows
**Anti-Patterns:** Traditional banking aesthetics, sans-serif only, light mode forced

### 2.3 Banking / Traditional Finance
**Pattern:** Hero-Centric + Social Proof + Feature
**Style Priority:** Enterprise > Minimalism > Swiss
**Color Mood:** Navy, dark blue, slate + white — ZERO playful colors
**Typography Mood:** Authority serif or geometric sans — Playfair Display + Inter, or IBM Plex
**Key Effects:** Minimal — subtle fade-ins only, no entertainment motion
**Anti-Patterns:** Gradients, dark mode, playful illustrations, rounded-corner excess

### 2.4 Insurance
**Pattern:** Problem-Solution + Trust-First
**Style Priority:** Minimalism > Enterprise > Swiss
**Color Mood:** Calm blue, teal, or green — safety and stability palette
**Typography Mood:** Readable body text priority — Georgia or Lora + Inter
**Key Effects:** Comparison table animations, checklist reveals
**Anti-Patterns:** Urgency messaging, dark backgrounds, complex interactions

### 2.5 Personal Finance Tracker
**Pattern:** Product-Demo + Feature-Led
**Style Priority:** Minimalism > Apple-Inspired > Bento Grid
**Color Mood:** Warm white, teal or sage accent, semantic budget colors (green/red/amber)
**Typography Mood:** Humanist sans with tabular number support
**Key Effects:** Chart growth animations, spending reveal transitions
**Anti-Patterns:** Overcomplicated dashboard demo, financial jargon in hero

### 2.6 Invoice & Billing Tool
**Pattern:** Feature-Led + Comparison-Led
**Style Priority:** Enterprise > Minimal > Stripe-Inspired
**Color Mood:** White, neutral gray, single brand accent
**Typography Mood:** Professional sans — Inter, DM Sans
**Key Effects:** Invoice preview animations, step-by-step workflow reveals
**Anti-Patterns:** Dark mode as default, overly decorative, consumer aesthetics

---

## CATEGORY 3 — HEALTHCARE (14 rules)

### 3.1 Medical Clinic / Hospital
**Pattern:** Trust-First + Service detail + Booking
**Style Priority:** Minimalism > Soft UI Evolution > Swiss
**Color Mood:** Clinical white, calm blue or teal, ZERO red (danger association)
**Typography Mood:** Humanist, highly readable — Lato, Source Sans, Open Sans
**Key Effects:** Minimal motion — subtle fade only, respect reduced-motion preference
**Anti-Patterns:** Dark mode, aggressive CTAs, complex animations, stock photo clichés

### 3.2 Mental Health App
**Pattern:** Narrative-Scroll + Trust-First
**Style Priority:** Organic/Biomorphic > Soft UI > Japandi
**Color Mood:** Sage green, warm ivory, soft lavender — calm and non-clinical
**Typography Mood:** Warm humanist — Nunito, Quicksand, or Lato
**Key Effects:** Gentle breathing animations, soft reveal transitions
**Anti-Patterns:** Clinical white + blue, corporate aesthetics, hard shadows, urgent CTAs

### 3.3 Pharmacy
**Pattern:** Feature-Led + Trust
**Style Priority:** Minimalism > Enterprise > Flat Design
**Color Mood:** Clean white, pharmacy green, or pharmaceutical blue
**Typography Mood:** Clear and readable — Open Sans, Roboto
**Key Effects:** Product card hovers, category filter animations
**Anti-Patterns:** Dark backgrounds, playful colors, complex interactions

### 3.4 Dental Clinic
**Pattern:** Hero-Centric + Social Proof + Booking
**Style Priority:** Minimalism > Soft UI > Apple-Inspired
**Color Mood:** Clinical white + soft accent (teal, sky blue, or mint)
**Typography Mood:** Friendly professional — Nunito + Open Sans
**Key Effects:** Before/after image sliders, testimonial carousels
**Anti-Patterns:** Hard clinical aesthetics, fear-inducing imagery, heavy dark tones

---

## CATEGORY 4 — E-COMMERCE (16 rules)

### 4.1 General E-commerce
**Pattern:** Product-Demo + Social Proof + Comparison
**Style Priority:** Minimalism > Flat Design > Apple-Inspired
**Color Mood:** White product base, brand accent for CTAs, semantic cart/checkout colors
**Typography Mood:** Clean readable — Inter, DM Sans, Nunito
**Key Effects:** Product image zoom, cart slide-in, filter transitions, skeleton loaders
**Anti-Patterns:** Cluttered layouts, auto-playing carousels, popup overload

### 4.2 Luxury E-commerce
**Pattern:** Narrative-Scroll + Editorial + Product feature
**Style Priority:** Luxury > Editorial > Monochromatic
**Color Mood:** Black, warm white, gold accent — NO bright colors
**Typography Mood:** Luxury serif + geometric — Didot proxy (Playfair Display) + Futura proxy (Outfit)
**Key Effects:** Cinematic scroll, product model reveal, parallax imagery
**Anti-Patterns:** Discount messaging, badge overload, bright UI colors, rounded corners everywhere

### 4.3 Subscription Box
**Pattern:** Hero-Centric + Feature-Led + Social Proof
**Style Priority:** Claymorphism > Flat Design > Maximalist
**Color Mood:** Warm, inviting palette — mustard, terra, sage, or coral
**Typography Mood:** Friendly rounded — Nunito, Quicksand, Poppins
**Key Effects:** Unboxing reveal animations, product rotation, surprise element reveals
**Anti-Patterns:** Dark mode, corporate aesthetics, complexity

### 4.4 Food Delivery
**Pattern:** Product-Demo + Hero-Centric + Speed-focused
**Style Priority:** Flat Design > Claymorphism > Apple-Inspired
**Color Mood:** Warm appetite-stimulating — orange, red, yellow accents on white
**Typography Mood:** Bold, fast-read — Poppins, Nunito Bold
**Key Effects:** Fast micro-interactions, delivery tracking animations, menu filter slides
**Anti-Patterns:** Blue/purple (appetite suppressors), slow animations, complex checkout

---

## CATEGORY 5 — SERVICES (14 rules)

### 5.1 Beauty Salon / Spa
**Pattern:** Hero-Centric + Social Proof + Booking
**Style Priority:** Soft UI Evolution > Luxury > Organic
**Color Mood:** Soft pink, sage green, warm ivory, or blush — feminine and calm
**Typography Mood:** Elegant — Cormorant Garamond + Lato, or Playfair + Nunito
**Key Effects:** Smooth image transitions, booking flow animations, service card reveals
**Anti-Patterns:** Dark themes, aggressive CTAs, corporate aesthetics, harsh contrast

### 5.2 Restaurant
**Pattern:** Hero-Centric + Feature + Booking
**Style Priority:** Editorial > Luxury > Flat Design
**Color Mood:** Dark moody (fine dining) OR warm and inviting (casual) — based on brand
**Typography Mood:** Menu-inspired — Playfair Display + Lato (fine dining), Nunito + DM Sans (casual)
**Key Effects:** Food photography transitions, menu category reveals, reservation flow
**Anti-Patterns:** Stock food photos, Comic Sans or playful fonts for fine dining

### 5.3 Hotel / Hospitality
**Pattern:** Narrative-Scroll + Luxury + Booking
**Style Priority:** Luxury > Editorial > Organic
**Color Mood:** Warm neutrals, gold accents, deep rich darks OR bright coastal whites
**Typography Mood:** Luxury serif + clean sans — Cormorant + Inter
**Key Effects:** Room reveal parallax, amenity card animations, booking date pickers
**Anti-Patterns:** Budget aesthetic for premium brands, cluttered layouts

### 5.4 Legal Services
**Pattern:** Authority + Trust-First + Feature
**Style Priority:** Swiss > Enterprise > Minimalism
**Color Mood:** Navy, charcoal, dark slate — zero playful colors
**Typography Mood:** Authority serif — Georgia, Libre Baskerville, or Garamond + Inter
**Key Effects:** Minimal — subtle fade-ins only
**Anti-Patterns:** Playful designs, rounded corners excess, informal language, dark-mode forced

### 5.5 Home Services
**Pattern:** Problem-Solution + Trust + Booking
**Style Priority:** Flat Design > Minimalism > Apple-Inspired
**Color Mood:** Trustworthy blue or green, clean white, warm accent
**Typography Mood:** Readable and approachable — Nunito, DM Sans
**Key Effects:** Service area map reveal, before/after sliders, booking confirmation flows
**Anti-Patterns:** Overly corporate, complex animations, luxury aesthetics

---

## CATEGORY 6 — CREATIVE (12 rules)

### 6.1 Portfolio / Personal Brand
**Pattern:** Narrative-Scroll + Product Demo
**Style Priority:** Minimalism > Editorial > Neo-Brutalism (or match designer's style)
**Color Mood:** White + one signature color, OR full dark with accent
**Typography Mood:** Distinctive display + readable body — any creative pairing
**Key Effects:** Case study reveals, scroll-triggered project showcases, cursor effects
**Anti-Patterns:** Generic template aesthetic, unclear personal voice

### 6.2 Design Agency
**Pattern:** Narrative-Scroll + Feature-Led + Social Proof
**Style Priority:** Awwwards-Inspired > Minimalism > Editorial
**Color Mood:** Brand-specific — should be distinctive and ownable
**Typography Mood:** Confident display + humanist body
**Key Effects:** Work showcase reveals, smooth project transitions, cursor effects
**Anti-Patterns:** Generic startup aesthetic, template-looking layouts

### 6.3 Photography
**Pattern:** Editorial + Portfolio + Booking
**Style Priority:** Minimalism > Luxury > Monochromatic
**Color Mood:** White or black — photography is the palette
**Typography Mood:** Elegant serif or ultra-minimal sans — let photos dominate
**Key Effects:** Masonry grid reveals, lightbox, smooth image transitions
**Anti-Patterns:** Busy backgrounds, competing colors, heavy UI chrome

### 6.4 Gaming
**Pattern:** Narrative-Scroll + Hero-Centric + Feature
**Style Priority:** Cyberpunk > Dark System > Maximalist
**Color Mood:** Dark with neon accents — electric blue, green, purple, or gold
**Typography Mood:** Display/game-font + readable sans — Rajdhani, Barlow, Bebas Neue
**Key Effects:** Particle systems, parallax worlds, character reveals, trailer integration
**Anti-Patterns:** Light mode, corporate aesthetics, text-heavy, slow loads

---

## CATEGORY 7 — REAL ESTATE (12 rules)

### 7.1 Property Listings Platform
**Pattern:** Feature-Led + Search-First + Social Proof
**Style Priority:** Minimalism > Apple-Inspired > Enterprise
**Color Mood:** Clean white, professional blue or teal, warm accent for premium
**Typography Mood:** Clear and readable for specs — Inter, DM Sans
**Key Effects:** Map integrations, filter animations, image gallery transitions
**Anti-Patterns:** Dark mode, heavy motion, complex onboarding

### 7.2 Real Estate Developer (Premium)
**Pattern:** Narrative-Scroll + Project Showcase + Trust
**Style Priority:** Luxury > Editorial > Minimalism
**Color Mood:** Warm neutrals, gold accents, deep charcoal or rich green
**Typography Mood:** Luxury pairing — Cormorant Garamond + Outfit, or Playfair + Lato
**Key Effects:** Project reveal parallax, floor plan animations, video hero
**Anti-Patterns:** Cheap-looking renders, stock imagery, aggressive price CTAs, cluttered layouts

### 7.3 Real Estate Advisory (Trust-First)
**Pattern:** Authority + Social Proof + Trust-First
**Style Priority:** Swiss > Minimalism > Editorial
**Color Mood:** Terracotta/warm earth (trust + warmth) OR slate/charcoal (authority)
**Typography Mood:** Professional with warmth — Outfit Bold + Outfit Regular, or Lato + Georgia
**Key Effects:** Testimonial reveals, market data animations, scroll-triggered stat counters
**Anti-Patterns:** Aggressive sales tone, luxury aesthetics for mass-market, fake scarcity

### 7.4 Land Sales
**Pattern:** Project Showcase + Authority + Booking
**Style Priority:** Minimalism > Editorial > Luxury
**Color Mood:** Earthy warm palette — terracotta, sage green, warm ivory
**Typography Mood:** Authoritative but warm — Outfit, Lato, or Playfair + DM Sans
**Key Effects:** Site video hero, plot map reveals, approval badge highlights
**Anti-Patterns:** Cold corporate blue, pushy pricing tactics, small unreadable fine print

### 7.5 Rental Platform
**Pattern:** Search-First + Feature-Led + Social Proof
**Style Priority:** Apple-Inspired > Minimalism > Flat Design
**Color Mood:** Clean white, warm accent, semantic availability colors
**Typography Mood:** Friendly readable — DM Sans, Nunito
**Key Effects:** Filter slide animations, map pin clustering, availability calendar
**Anti-Patterns:** Complex onboarding, dark mode, heavy hero for search-intent users

---

## CATEGORY 8 — LIFESTYLE (12 rules)

### 8.1 Meditation / Mindfulness App
**Pattern:** Narrative-Scroll + Trust-First
**Style Priority:** Organic > Japandi > Soft UI
**Color Mood:** Deep calm palette — midnight blue, forest green, warm sand
**Typography Mood:** Gentle humanist — Nunito, Quicksand, or Lato Light
**Key Effects:** Breathing circle animations, ambient sound indicators, gentle reveals
**Anti-Patterns:** Bright harsh colors, fast animations, aggressive CTAs

### 8.2 Habit Tracker
**Pattern:** Product-Demo + Feature-Led
**Style Priority:** Minimalism > Apple-Inspired > Bento Grid
**Color Mood:** Clean white + satisfaction green for streaks + semantic task colors
**Typography Mood:** Clear and efficient — Inter, DM Sans
**Key Effects:** Streak counter animations, calendar reveals, progress rings
**Anti-Patterns:** Overcomplicated dashboard, dark-heavy, gamification overload

### 8.3 Recipe & Cooking
**Pattern:** Editorial + Feature-Led + Search
**Style Priority:** Organic > Editorial > Flat Design
**Color Mood:** Warm appetizing palette — cream, warm orange, herb green
**Typography Mood:** Friendly editorial — Playfair Display + Lato, or Merriweather + Open Sans
**Key Effects:** Recipe step transitions, ingredient highlight hovers, cooking timer UI
**Anti-Patterns:** Cold sterile palette, complex navigation, stock food images

---

## CATEGORY 9 — EMERGING TECH (11 rules)

### 9.1 Web3 / NFT Platform
**Pattern:** Narrative-Scroll + Waitlist + Product Demo
**Style Priority:** Cyberpunk > Dark System > Geometric
**Color Mood:** Deep dark, gradient accents (purple → cyan or gold → orange)
**Typography Mood:** Futuristic display — Syne, Rajdhani, or Exo 2 + Roboto Mono
**Key Effects:** Wallet connection flows, NFT card reveals, blockchain data animations
**Anti-Patterns:** Traditional web aesthetics, light mode only, sans-serif corporate

### 9.2 Spatial Computing / AR-VR
**Pattern:** Narrative-Scroll + Product Demo + Cinematic
**Style Priority:** AI-Native > Futuristic > Cyberpunk
**Color Mood:** Deep dark with holographic accents — cyan, electric blue, ghosted white
**Typography Mood:** Technical geometric — Orbitron for display, Rajdhani for body
**Key Effects:** 3D model integrations (Three.js), spatial depth transitions, parallax worlds
**Anti-Patterns:** Flat 2D aesthetics, heavy text walls, light backgrounds

### 9.3 AI Research / Lab
**Pattern:** Authority + Feature-Led + Editorial
**Style Priority:** Minimalism > Swiss > Dark System
**Color Mood:** White or dark academic, single precise accent
**Typography Mood:** Academic precision — IBM Plex Serif + IBM Plex Sans
**Key Effects:** Paper/publication reveals, research data animations (subtle)
**Anti-Patterns:** Consumer-app aesthetics, heavy motion, marketing-heavy tone

---

## QUICK REFERENCE — ANTI-PATTERNS BY INDUSTRY

| Industry | Never Do |
|---|---|
| Banking/Legal | Gradients, playful fonts, dark mode, rounded corners excess |
| Healthcare | Red accents, dark mode, aggressive CTAs, fast animations |
| E-commerce (Luxury) | Discount badges, bright colors, Comic-Sans-adjacent fonts |
| Food | Blue/purple palettes, cold aesthetics, slow micro-interactions |
| AI/Tech | Generic purple gradient hero, stock AI robot images, chatbot widget hero |
| Real Estate (Advisory) | False scarcity, aggressive sales copy, cold corporate blue |
| Gaming | Light mode, corporate aesthetics, text walls |
| Wellness | Harsh contrast, corporate tone, fast disorienting animations |
| Portfolio/Agency | Generic template look, unclear personal voice, stock mockups |

---

## DATASET-DERIVED CATEGORY ADDITIONS
### From 694 Editor's Choice Sites

---

## CATEGORY 10 — CREATIVE STUDIOS / BOUTIQUE AGENCIES (from 694-site analysis)

### 10.1 Boutique Design Studio (Founder-Led)
**Pattern:** Work-First + POV Statement
**Style Priority:** Minimalism > Editorial > Neo-Brutalism
**Color Mood:** Black + white OR one strong brand color — full commitment
**Typography Mood:** Confident display or tight geometric — Syne, Space Grotesk, custom
**Key Effects:** Scroll-triggered work reveal, cursor effect, magnetic CTA
**Copy formula:** "Design partner for [specific audience] who [specific value]" — Halaska model
**Anti-Patterns:** Services list in hero, tools/skills listed, anonymous studio (no human visible)
**Nav pattern:** Work / About / (Process) / Contact — 3–4 items max

### 10.2 Global Design & Technology Studio
**Pattern:** Narrative-Scroll + Work Showcase
**Style Priority:** Editorial > Minimalism > Dark System
**Color Mood:** Brand-specific — must be ownable, not generic
**Typography Mood:** High-confidence display + readable body
**Key Effects:** Project reveal, motion reel integration, client logo marquee
**Copy formula:** "[Geographic reach] studio [accelerating/building/transforming] [outcome]" — New Genre model
**Anti-Patterns:** Generic hero stock images, services lead (vs work lead), 8+ nav items
**Client proof:** Named recognizable brands in marquee, not counts

### 10.3 Content / Social Media Agency
**Pattern:** Social Proof-First + Service Detail
**Style Priority:** Bold colors > Flat Design > Claymorphism
**Color Mood:** High-energy — matches platform aesthetic
**Typography Mood:** Bold, fast-read — Poppins, Nunito Bold
**Key Effects:** Video content examples in hero, result numbers animated
**Copy formula:** "[Industry] focused. [Strategy] driven. [Outcome] oriented." — What Matters Agency model
**Anti-Patterns:** Stock photography, cluttered portfolios, platform logos as credibility

---

## CATEGORY 11 — CONSUMER CPG / FOOD / BEVERAGE (from dataset)

### 11.1 DTC Food Brand (Artisan/Premium)
**Pattern:** Product-Demo-First + Brand Story
**Style Priority:** Organic > Editorial > Flat Design
**Color Mood:** Warm, appetite-driven — brand color IS the product color
**Typography Mood:** Bold with personality — not generic serif
**Key Effects:** Product image transitions, recipe/use-case reveals
**Copy formula:** "[Product] made from [specific ingredient/origin]. [One sensory line]." — Graza model
**Anti-Patterns:** Ingredient list buried below fold, pricing too prominent before desire created, cold palette

### 11.2 Specialty Coffee / Beverage
**Pattern:** Community + Product + Subscription
**Style Priority:** Editorial > Organic > Retro
**Color Mood:** Warm, approachable — coffee earth tones or brand accent
**Typography Mood:** Humanist editorial — Merriweather, Libre Baskerville
**Key Effects:** Product photography reveals, community imagery
**Anti-Patterns:** Corporate aesthetics, heavy animation, complex navigation

### 11.3 Indie Magazine / Editorial Brand
**Pattern:** Editorial + Subscription/Shop
**Style Priority:** Editorial > Paper/Print > Swiss
**Color Mood:** Issue-specific or brand-fixed — Dhoop Mag example: warm editorial
**Typography Mood:** Serif-led editorial — display serif + humanist body
**Key Effects:** Slow dissolves, text reveals, image overlays
**Copy:** Long-form intro is acceptable and expected — editorial readers aren't skimmers
**Anti-Patterns:** Fast UI motion, SaaS-style layout, subscription before showing content quality

---

## CATEGORY 12 — BIOTECH / DEEP TECH / SCIENCE (from dataset)

### 12.1 Lab Automation / Scientific SaaS
**Pattern:** Problem-Solution + Demo + Authority
**Style Priority:** Enterprise > Minimalism > Dark System
**Color Mood:** Science blue or clean green — trust + precision
**Typography Mood:** Technical but readable — IBM Plex Sans, Inter
**Key Effects:** Process diagrams animated, data visualization reveals
**Copy formula:** "[Outcome] without [specific pain]. [Specific time/cost claim]." — Trilobio model
**Hero requirement:** Show the actual hardware or software — not abstract
**Anti-Patterns:** Consumer aesthetics, buzzword-heavy copy, vague "revolutionary" claims
**Trust signals:** Named institutions, research publications, specific scientist testimonials

### 12.2 Healthcare SaaS (Administrative)
**Pattern:** Problem-Solution + Authority + Social Proof
**Style Priority:** Enterprise > Minimalism > Soft UI
**Color Mood:** Clinical blue or calm teal — safety and competence
**Typography Mood:** Maximum readability — Inter, Open Sans
**Key Effects:** Minimal — workflow diagrams, stat counters
**Copy formula:** "Make [care/outcome] your primary focus. [Brand] handles [administrative pain]." — Silna model
**Trust signals:** G2 ranking + review count, patient/provider numbers, state/payor coverage
**Anti-Patterns:** Consumer aesthetics, playful illustrations, dark mode default, fast animations

---

## CATEGORY 13 — INVESTMENT / FINANCE / EQUITY (from dataset)

### 13.1 Private Equity / Investment Platform (Exclusive)
**Pattern:** Authority + Narrative-Scroll + Manifesto
**Style Priority:** Luxury > Dark System > Swiss
**Color Mood:** Dark + gold, or deep charcoal + white — exclusivity palette
**Typography Mood:** Authoritative — compressed display + elegant body
**Key Effects:** Dramatic load sequence, numbered section reveals, 3D element optional
**Copy formula:** "Invitation only. [What sets access apart]. [Vision statement]." — TitanGate model
**Anti-Patterns:** Transparent pricing, consumer-friendly language, bright colors, generic trust badges
**Nav:** Minimal — only essential. No pricing page for invitation-only products.

### 13.2 Growth Strategy Consultancy
**Pattern:** Authority + Problem-Solution + Client Proof
**Style Priority:** Editorial > Swiss > Minimalism
**Color Mood:** Warm editorial or deep professional — editorial beige or charcoal
**Typography Mood:** Editorial authority — serif headline + humanist body
**Key Effects:** 3D model or dramatic visual as prestige signal, numbered sections
**Copy formula:** "[Uncertainty or problem] → [What we help clarify]" — Covelent model
**Anti-Patterns:** Startup aesthetics, playful fonts, generic "trusted partner" language

---

## CATEGORY 14 — GAMING / ENTERTAINMENT / CULTURE (from dataset)

### 14.1 Indie Game / Entertainment Brand
**Pattern:** Narrative-Scroll + World-Building + Waitlist
**Style Priority:** Cyberpunk > Dark System > Maximalist
**Color Mood:** Dark + neon or rich saturated palette
**Typography Mood:** Character-appropriate display — game fonts, condensed aggressive
**Key Effects:** Particle systems, world-reveal parallax, trailer video integration
**Anti-Patterns:** Corporate aesthetics, serif body text, bright white backgrounds

### 14.2 Skate / Streetwear Brand
**Pattern:** Editorial + Product
**Style Priority:** Neo-Brutalism > Retro > Flat Design
**Color Mood:** Raw — brand color often black/white with bold accent
**Typography Mood:** Bold condensed or hand-lettered — Bebas Neue, custom
**Key Effects:** Raw, unpolished motion — aligned to brand ethos
**Anti-Patterns:** Over-polished design, corporate nav, luxury aesthetics

---

## CATEGORY 15 — ARCHITECTURE / INTERIORS / PROPERTY (from dataset)

### 15.1 Boutique Interior Design Studio
**Pattern:** Portfolio-First + Story + Contact
**Style Priority:** Editorial > Luxury > Minimal
**Color Mood:** Material-led — what the interiors look like defines the palette
**Typography Mood:** Elegant serif or refined sans — Cormorant + Lato
**Key Effects:** Photography transitions, material reveal
**Copy formula:** "[What you restore/create] for [outcome]. [Philosophy in one line]." — The Houses model
**Anti-Patterns:** Stock photography, generic project names, hidden contact info

### 15.2 Architecture Firm
**Pattern:** Portfolio-First + Awards + Contact
**Style Priority:** Swiss > Minimalism > Monochromatic
**Color Mood:** White/near-white dominant — photography carries all color
**Typography Mood:** Precise geometric — Neue Haas Grotesk proxy
**Key Effects:** Full-bleed image reveals, project filter by type
**Trust signals:** Award citations, named publications, principal visibility
**Anti-Patterns:** 3D renders over real photography, long text walls, cluttered layouts
