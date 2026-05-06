# UI Styles Reference — 67 Styles

All styles include: description, visual signature, color approach, typography approach, best-fit industries, tech notes, and accessibility status.

---

## HOW TO CHOOSE A STYLE

1. Match to industry rule from `reasoning-rules.md`
2. Check business goal: Trust → clean. Premium → editorial. Innovation → experimental.
3. Validate accessibility status before choosing for healthcare/government
4. Check tech notes for performance implications

---

## SECTION A — GENERAL STYLES (49)

### A-01 Minimalism
**Visual Signature:** Maximum whitespace, one accent color, tight grid, restrained motion
**Color:** White/near-white bg, single brand color, neutral grays
**Typography:** Single geometric sans — Inter, DM Sans, Geist
**Best For:** SaaS, productivity, developer tools, professional services
**Tech Notes:** Excellent performance, easy to maintain
**Accessibility:** WCAG AAA achievable
**Avoid For:** Gaming, entertainment, luxury emotional brands

### A-02 Neo-Brutalism
**Visual Signature:** High contrast, visible borders, raw layout, deliberate "ugly" elements, flat colors
**Color:** Black borders, white or yellow fill, one bold accent
**Typography:** Bold display fonts, uppercase labels — Space Grotesk, Syne, or custom
**Best For:** Creative agencies, portfolio, disruptive startups, fintech challengers
**Tech Notes:** Low CSS complexity, excellent performance
**Accessibility:** Easy AA — high contrast by design
**Avoid For:** Healthcare, banking, luxury, government

### A-03 Glassmorphism
**Visual Signature:** Frosted glass panels, backdrop blur, translucent cards, light/depth layering
**Color:** Dark or gradient bg behind glass, white text, subtle colored glows
**Typography:** Clean sans on frosted panels — Inter, Plus Jakarta Sans
**Best For:** AI products, music apps, finance apps (modern), creative tools
**Tech Notes:** Performance-heavy (backdrop-filter). Use sparingly — max 3 glass elements per view
**Accessibility:** Often fails WCAG — always check contrast on glass surfaces
**Avoid For:** Text-heavy pages, healthcare, government, enterprise dashboards

### A-04 Claymorphism
**Visual Signature:** Soft 3D look, inflated shapes, inner shadow + outer glow, candy-like
**Color:** Pastel bg, vibrant 3D elements, soft shadows
**Typography:** Rounded friendly — Nunito, Quicksand, Poppins
**Best For:** Consumer apps, subscription boxes, kids apps, food delivery, lifestyle
**Tech Notes:** CSS-achievable with box-shadow + border-radius. Avoid for complex data UIs
**Accessibility:** WCAG AA achievable with care
**Avoid For:** B2B, enterprise, healthcare, legal, finance

### A-05 Neumorphism
**Visual Signature:** Same-color shadows creating extruded/inset effect, ultra-soft 3D
**Color:** Single mid-tone bg (usually gray or beige), subtle shadow only
**Typography:** Light weight sans — Roboto Light, DM Sans Light
**Best For:** Calculator apps, audio interfaces, smart home UIs (niche use only)
**Tech Notes:** Very limited use cases — fails accessibility in most implementations
**Accessibility:** HIGH RISK — almost always fails WCAG contrast. Use only for decorative elements
**Avoid For:** Almost everything except niche audio/calculator UIs

### A-06 Dark Mode / Dark System
**Visual Signature:** Deep dark bg, light text, colored accent glow, elevated surface layers
**Color:** #0D1117 or #111827 bg, #F8FAFC text, single glow accent
**Typography:** High-contrast geometric — Inter, Geist, JetBrains Mono (for code)
**Best For:** Developer tools, code editors, analytics, gaming, AI products, crypto
**Tech Notes:** Use CSS custom properties for theming. Test on OLED screens
**Accessibility:** WCAG AA achievable — avoid pure black (#000) + pure white (#FFF)
**Avoid For:** Healthcare, children's apps, food, retail

### A-07 Bento Grid
**Visual Signature:** Irregular card grid, varying card sizes, asymmetric layout, info-dense
**Color:** Light neutral bg, cards in white or subtle colors, accent for key cards
**Typography:** Compact geometric — Inter, DM Sans, Geist
**Best For:** SaaS feature pages, portfolio showcases, product overview pages
**Tech Notes:** CSS Grid with named areas. Responsive requires careful breakpoint planning
**Accessibility:** Good — all content in standard blocks
**Avoid For:** Mobile-first products (complex on small screens), simple landing pages

### A-08 AI-Native UI
**Visual Signature:** Generative/dynamic elements, gradient meshes, flowing shapes, streaming text
**Color:** Dark base + electric accent (blue, violet, or cyan), gradient overlays
**Typography:** Modern geometric — Syne, Outfit, Space Grotesk
**Best For:** AI products, ML platforms, research labs, next-gen SaaS
**Tech Notes:** Canvas/WebGL for effects. Performance-test on low-end devices
**Accessibility:** Motion — always add prefers-reduced-motion. Contrast requires manual testing
**Avoid For:** Traditional finance, healthcare, government

### A-09 Swiss / International Style
**Visual Signature:** Grid-based, mathematical layout, Helvetica-adjacent typography, objective clarity
**Color:** Black, white, and ONE primary color (traditionally red)
**Typography:** Helvetica Neue, Aktiv Grotesk, or Neue Haas Grotesk
**Best For:** Corporate, institutional, high-end publishing, architecture, government
**Tech Notes:** Pure CSS grid. Excellent performance
**Accessibility:** WCAG AAA achievable
**Avoid For:** Consumer apps, gaming, anything requiring warmth

### A-10 Editorial / Magazine
**Visual Signature:** Large typography, full-bleed images, pull quotes, asymmetric layout
**Color:** Publication-specific — often neutral with one strong editorial accent
**Typography:** Serif headline + humanist body — Playfair + Lato, or Libre Baskerville + Open Sans
**Best For:** Media publications, luxury brands, high-end editorial content, annual reports
**Tech Notes:** Requires careful responsive type scaling
**Accessibility:** WCAG AA achievable — watch image caption contrast
**Avoid For:** Apps, dashboards, utility products

### A-11 Luxury Editorial
**Visual Signature:** Generous whitespace, serif typography dominance, restrained palette, slow motion
**Color:** Black + cream + gold (or platinum) — zero bright colors
**Typography:** Luxury serif — Didot proxy (Playfair Display), Cormorant, or custom
**Best For:** Luxury fashion, premium real estate, high-end hospitality, jewelry, watches
**Tech Notes:** High-resolution imagery critical. Slow animations are intentional
**Accessibility:** WCAG AA achievable — check serif body text at small sizes
**Avoid For:** Mass-market products, anything requiring urgency

### A-12 Retro / Vintage
**Visual Signature:** Aged textures, distressed elements, warm sepia palette, classic typography
**Color:** Sepia, mustard, rust, cream — no pure digital colors
**Typography:** Slab serif or script + vintage sans — Playfair, Abril Fatface, or League Spartan
**Best For:** Craft brands, food/beverage, heritage products, music, lifestyle
**Tech Notes:** Texture overlays via CSS or image — keep file sizes optimized
**Accessibility:** WCAG AA achievable with care on texture contrast
**Avoid For:** Tech products, professional services, enterprise

### A-13 Cyberpunk
**Visual Signature:** Neon glows, dark dystopian bg, glitch effects, scanlines, aggressive typography
**Color:** Deep dark + neon accent (cyan, magenta, or electric green)
**Typography:** Geometric aggressive — Rajdhani, Exo 2, or Barlow Condensed
**Best For:** Gaming, crypto, Web3, entertainment, energy drinks, edgy tech
**Tech Notes:** CSS glow effects + filter. Use WebGL for particle systems. Performance-heavy
**Accessibility:** Contrast often fails — requires careful implementation
**Avoid For:** Healthcare, banking, legal, children, lifestyle wellness

### A-14 Organic / Biomorphic
**Visual Signature:** Flowing organic shapes, natural curves, earth textures, plant-inspired layouts
**Color:** Earthy natural palette — sage, terracotta, stone, forest green, cream
**Typography:** Humanist or organic serif — Cormorant, Nunito, or Lato
**Best For:** Wellness, organic food, sustainability brands, nature tourism, yoga
**Tech Notes:** SVG blob shapes + CSS clip-paths for organic forms
**Accessibility:** WCAG AA achievable
**Avoid For:** Tech, finance, enterprise, anything requiring precision

### A-15 Geometric
**Visual Signature:** Mathematical shapes, pattern-based layouts, precise grid, angular compositions
**Color:** Bold primaries OR monochromatic + one accent
**Typography:** Geometric sans — Futura proxy (Outfit), DM Sans, or Nunito
**Best For:** Architecture, engineering, design tools, modern corporate
**Tech Notes:** CSS shape clipping + SVG. Clean and performant
**Accessibility:** WCAG AA achievable
**Avoid For:** Wellness, children, organic/natural brands

### A-16 Japandi
**Visual Signature:** Japanese-Scandinavian fusion — minimal, natural, functional, wabi-sabi imperfection
**Color:** Warm neutral — off-white, taupe, muted sage, charcoal — no bright colors
**Typography:** Clean minimal sans — Noto Sans, DM Sans Light, or Montserrat Light
**Best For:** Interior design, furniture, wellness, mindfulness, sustainable luxury
**Tech Notes:** Excellent performance — minimal JS, CSS-only effects
**Accessibility:** WCAG AA achievable — watch light-weight type on light bg
**Avoid For:** Tech, gaming, e-commerce (complex), financial

### A-17 Flat Design
**Visual Signature:** No shadows, no gradients, bold colors, simple icons, 2D elements
**Color:** Bold saturated palette or clean neutral
**Typography:** Bold geometric sans — Montserrat, Nunito, Poppins
**Best For:** Mobile apps, consumer products, onboarding, illustrations
**Tech Notes:** Excellent performance — pure CSS, minimal complexity
**Accessibility:** WCAG AA achievable
**Avoid For:** Premium/luxury, complex data products

### A-18 Material Design
**Visual Signature:** Card-based, elevation system, ripple effects, motion-rich, Google-aesthetic
**Color:** Material You dynamic color system or classic Material palette
**Typography:** Roboto or Google Sans
**Best For:** Android apps, Google ecosystem products, enterprise web apps
**Tech Notes:** Material UI library available. Well-documented
**Accessibility:** WCAG AA — baked into Material guidelines
**Avoid For:** Apple-adjacent products, luxury, editorial

### A-19 Fluent Design (Windows)
**Visual Signature:** Acrylic material (translucency), depth, light effects, Reveal highlight
**Color:** Neutral windows palette + app accent
**Typography:** Segoe UI or Inter
**Best For:** Windows apps, Microsoft ecosystem, enterprise
**Tech Notes:** Fluent UI library available
**Accessibility:** WCAG AA — baked into Fluent guidelines
**Avoid For:** Non-Microsoft products, consumer web

### A-20 Maximalist
**Visual Signature:** Everything intentionally busy — layers, textures, mixed typography, visual richness
**Color:** Everything — intentional color chaos with underlying logic
**Typography:** Mixed sizes, mixed weights, multiple fonts with editorial intent
**Best For:** Fashion (editorial), music, entertainment, art platforms, creative agencies
**Tech Notes:** Performance-intensive. Requires experienced designer judgment
**Accessibility:** High risk — requires deliberate planning
**Avoid For:** Utility products, data-heavy UIs, conversion-focused landing pages

### A-21 Monochromatic
**Visual Signature:** Single hue in multiple shades, sophisticated simplicity
**Color:** One hue — multiple tints, tones, shades (e.g., 50 to 900 blue)
**Typography:** Any — let the mono palette be the statement
**Best For:** Photography, portfolio, luxury, brand studies, editorial
**Tech Notes:** Excellent performance
**Accessibility:** WCAG AA achievable — watch insufficient contrast between shades
**Avoid For:** Data products (needs semantic colors), e-commerce (needs varied CTA)

### A-22 Duotone
**Visual Signature:** Photos filtered to two-color palette, strong visual identity
**Color:** Two chosen colors — usually brand primary + neutral
**Typography:** Any — typography stands out against filtered imagery
**Best For:** Music, creative agencies, portfolios, concert/event brands
**Tech Notes:** CSS filter: grayscale() + color overlay. Or Photoshop pre-processed
**Accessibility:** WCAG AA achievable
**Avoid For:** Food (color accuracy critical), healthcare (clinical clarity)

### A-23 Gradient-Heavy
**Visual Signature:** Bold gradient backgrounds, colored mesh gradients, multicolor fills
**Color:** Brand gradient — avoid generic purple-to-pink (overused)
**Typography:** White or dark on gradient — always check contrast
**Best For:** Modern SaaS, fintech, creative tools, app marketing pages
**Tech Notes:** CSS gradient or conic-gradient. Mesh gradients via SVG filters or Figma export
**Accessibility:** Gradient + text = high contrast risk. Always check
**Avoid For:** Banking, healthcare, legal, enterprise

### A-24 Neon / Glow
**Visual Signature:** Dark bg, neon color glows, luminous elements, dramatic depth
**Color:** Dark/black bg, electric neon accents (cyan, magenta, green, orange)
**Typography:** High-contrast white or neon-colored on dark
**Best For:** Gaming, crypto, nightlife, entertainment, energy products
**Tech Notes:** CSS box-shadow for glow. WebGL for advanced effects
**Accessibility:** WCAG AA achievable on dark bg with bright neon
**Avoid For:** Professional services, healthcare, anything requiring trust

### A-25 High-Contrast
**Visual Signature:** Maximum contrast, bold type, minimal color, forced legibility
**Color:** Black + white + one signal color maximum
**Typography:** Bold large — accessible first
**Best For:** Accessibility-first products, government, public service, news
**Tech Notes:** WCAG AAA achievable by design
**Accessibility:** Excellent
**Avoid For:** Luxury, premium branding

### A-26 Soft UI Evolution (Glassmorphism 2.0)
**Visual Signature:** Subtle frosted glass, soft shadows, gentle blur, refined depth
**Color:** Light neutral bg, soft glass cards, gentle tints
**Typography:** Clean sans — Inter, DM Sans
**Best For:** Consumer apps, wellness, beauty, lifestyle, SaaS (light mode)
**Tech Notes:** backdrop-filter: blur() — test on Firefox (fallback needed)
**Accessibility:** WCAG AA achievable with care
**Avoid For:** Dark-primary products, text-heavy content

### A-27 Apple-Inspired
**Visual Signature:** Large type, full-bleed imagery, product hero, restraint, premium feel
**Color:** White or dark backgrounds, single accent, product photography-driven
**Typography:** SF Pro proxy (Inter at various weights) — tight tracking on headlines
**Best For:** Consumer hardware, premium apps, lifestyle products, fintech (modern)
**Tech Notes:** Large media files — optimize aggressively
**Accessibility:** WCAG AA achievable
**Avoid For:** Budget brands, B2B enterprise, text-heavy

### A-28 Stripe-Inspired
**Visual Signature:** Purple-to-dark gradient, documentation-quality layout, precise grid, gradient orbs
**Color:** #635BFF (Stripe purple), dark bg, white type, gradient orb accents
**Typography:** Inter (Stripe's font) — consistent weight system
**Best For:** Payment products, developer tools, fintech APIs, SaaS infrastructure
**Tech Notes:** Medium complexity — gradient orbs via SVG or canvas
**Accessibility:** WCAG AA achievable
**Avoid For:** Consumer lifestyle, luxury, healthcare

### A-29 Linear-Inspired
**Visual Signature:** Dark, minimal, fast-feeling, crisp type, blue-purple accent
**Color:** Dark (#0F0F0F) bg, blue/violet accent (#5E6AD2), white text
**Typography:** Inter — tight, efficient, fast-reading
**Best For:** Developer tools, project management, B2B SaaS, productivity
**Tech Notes:** Low complexity — excellent performance
**Accessibility:** WCAG AA achievable
**Avoid For:** Consumer, healthcare, luxury

### A-30 Vercel-Inspired
**Visual Signature:** Black + white maximum contrast, geist font, technical precision, zero decoration
**Color:** Pure black (#000) + pure white (#FFF) + gray scale — no accent color
**Typography:** Geist (Vercel's font) or Inter — ultra-tight
**Best For:** Developer infrastructure, hosting, CLI tools, technical products
**Tech Notes:** Excellent performance — no imagery, pure type+layout
**Accessibility:** WCAG AA achievable — watch gray shades
**Avoid For:** Consumer, emotional brands, lifestyle

### A-31 Notion-Inspired
**Visual Signature:** Clean document-first, block-based layout, readable editorial grid
**Color:** White bg, near-black text, single muted accent
**Typography:** Inter or similar — documentation-optimized
**Best For:** Note-taking, documentation, wiki products, knowledge tools
**Tech Notes:** Excellent performance
**Accessibility:** WCAG AA achievable
**Avoid For:** Entertainment, luxury, landing pages

### A-32 Framer-Inspired
**Visual Signature:** Motion-first, interactive demos, smooth scroll, gradient-adjacent
**Color:** Dark or white, gradient accent panels, product showcase focus
**Typography:** Syne or Inter — modern creative
**Best For:** No-code tools, creative tech products, portfolio tools
**Tech Notes:** Motion-heavy — requires Framer Motion or GSAP
**Accessibility:** Requires prefers-reduced-motion implementation
**Avoid For:** Enterprise, healthcare, text-heavy content

### A-33 GitHub-Inspired
**Visual Signature:** Dark, developer-authentic, monospace code blocks, contribution-graph aesthetics
**Color:** Dark (#0D1117) bg, green contribution accent, white text
**Typography:** JetBrains Mono / GitHub Mono + Geist or Inter
**Best For:** Developer tools, open source products, technical documentation
**Tech Notes:** Excellent performance
**Accessibility:** WCAG AA achievable
**Avoid For:** Consumer, lifestyle, luxury

### A-34 Terminal / CLI
**Visual Signature:** Black screen, monospaced font, green or white text, cursor blink
**Color:** #000 or #0C0C0C bg, #00FF41 (Matrix green) or white text
**Typography:** JetBrains Mono, Fira Code, Cascadia Code
**Best For:** Developer tools, hacking tools, CLI product marketing, cybersecurity
**Tech Notes:** Low complexity — pure CSS + typewriter JS
**Accessibility:** WCAG AA achievable
**Avoid For:** Anything non-developer, consumer apps, healthcare

### A-35 Data-Dense / Enterprise
**Visual Signature:** Information-rich layouts, small type, tables, no decorative elements
**Color:** Neutral light (#F8F9FA bg) or dark system, semantic data colors
**Typography:** Tabular-number-supporting sans — Inter, IBM Plex Sans, DM Sans
**Best For:** Analytics, finance dashboards, enterprise SaaS, ERP systems
**Tech Notes:** Excellent performance — requires responsive table strategy
**Accessibility:** WCAG AA achievable — watch small type sizes
**Avoid For:** Consumer, marketing pages, lifestyle

### A-36 Bauhaus
**Visual Signature:** Primary colors, geometric shapes, form follows function, grid-strict
**Color:** Primary triad (red/yellow/blue) + black + white
**Typography:** Geometric sans — inspired by Universal/Bauhaus typefaces
**Best For:** Art/design schools, architecture, experimental studios, brand identity
**Tech Notes:** Low complexity — geometric CSS shapes
**Accessibility:** WCAG AA achievable
**Avoid For:** Conservative industries, consumer mass-market

### A-37 Art Deco
**Visual Signature:** Geometric symmetry, gold/black palette, ornamental details, sharp angles
**Color:** Black + gold + cream — occasionally deep jewel tones
**Typography:** Geometric serif or deco-inspired — Poiret One, Josefin Sans
**Best For:** Luxury hotels, casinos, premium events, vintage-inspired brands
**Tech Notes:** Ornamental SVG elements — medium complexity
**Accessibility:** WCAG AA achievable with care
**Avoid For:** Modern tech, consumer apps, anything casual

### A-38 Memphis
**Visual Signature:** Squiggles, random geometric shapes, bold clashing colors, postmodern chaos
**Color:** Bold bright palette — pink, teal, yellow, black, red
**Typography:** Bold geometric display fonts
**Best For:** Fashion, lifestyle brands, 80s revival, youth brands, events
**Tech Notes:** SVG patterns — medium complexity
**Accessibility:** High risk — chaos can destroy readability
**Avoid For:** Professional services, data products, anything requiring trust

### A-39 Hand-drawn / Illustrative
**Visual Signature:** Sketch-style elements, imperfect lines, illustration-heavy, personal feel
**Color:** Warm naturalistic palette — matches illustration style
**Typography:** Handwriting-adjacent or rounded sans — Caveat, Nunito
**Best For:** Personal blogs, creative studios, children's products, indie brands
**Tech Notes:** SVG illustrations — optimize file sizes
**Accessibility:** WCAG AA achievable
**Avoid For:** Enterprise, finance, healthcare (credibility impact)

### A-40 Pixel / 8-bit
**Visual Signature:** Pixel art aesthetics, retro game feel, low-resolution intentional design
**Color:** Limited palette — retro game color restrictions
**Typography:** Pixel or monospace fonts — Press Start 2P
**Best For:** Gaming, retro brands, nostalgia products, developer portfolios
**Tech Notes:** Low complexity — CSS pixelation filter or sprite sheets
**Accessibility:** WCAG AA achievable
**Avoid For:** Professional services, healthcare, luxury

### A-41 Isometric
**Visual Signature:** 3D-looking 2D illustrations, isometric grid, architectural product demos
**Color:** Palette-matched to brand — isometric allows rich scenes
**Typography:** Clean sans behind isometric scenes — Inter, DM Sans
**Best For:** SaaS product demos, infrastructure visualization, fintech, tech editorial
**Tech Notes:** SVG isometric illustrations — complex to create but CSS-displayable
**Accessibility:** Illustrations = decorative alt text
**Avoid For:** Text-heavy products, mobile-first (complexity on small screens)

### A-42 Paper / Print
**Visual Signature:** Paper textures, print-inspired typography, off-white surfaces, ink-like elements
**Color:** Off-white paper tones, black ink, occasional accent color
**Typography:** Print-optimized serif or slab — Playfair, Merriweather, Libre Baskerville
**Best For:** Publishing, books/reading apps, journalism, academic products
**Tech Notes:** Texture via CSS or image overlay — watch performance
**Accessibility:** WCAG AA achievable
**Avoid For:** High-tech products, gaming, anything fast-paced

### A-43 Newspaper
**Visual Signature:** Column grids, serif headlines, dense text, date/edition styling
**Color:** Newsprint off-white + black + single editorial color (red or blue)
**Typography:** Classic newspaper serif — IM Fell English, Libre Baskerville + tabular body
**Best For:** News platforms, editorial products, investigative journalism tools
**Tech Notes:** Multi-column CSS layout — responsive requires careful planning
**Accessibility:** WCAG AA achievable — serif body text requires minimum 16px
**Avoid For:** Consumer apps, interactive products

### A-44 Comic / Graphic Novel
**Visual Signature:** Bold outlines, halftone dots, speech bubbles, panel-based layout
**Color:** Bold primary palette + black outlines
**Typography:** Comic-style fonts — Bangers, Permanent Marker, or Bebas Neue
**Best For:** Comics, gaming, entertainment, youth brands, creative portfolios
**Tech Notes:** SVG outlines + CSS halftone filters
**Accessibility:** WCAG AA achievable
**Avoid For:** Professional services, healthcare, luxury

### A-45 Cinematic
**Visual Signature:** Film-grade imagery, dark atmospheric tones, motion storytelling, full-bleed
**Color:** Dark, desaturated base + warm or cool cinematic grade
**Typography:** Display serif or high-contrast sans — Cormorant, Cinzel, or custom
**Best For:** Film/entertainment, luxury travel, high-end hotels, narrative brands
**Tech Notes:** Video-heavy. Performance-critical — lazy load, WebP/AVIF
**Accessibility:** Video needs captions + prefers-reduced-motion alt
**Avoid For:** Utility products, data products, fast-load-required mobile

### A-46 Skeuomorphism
**Visual Signature:** Real-world object imitation — leather textures, metal finishes, realistic shadows
**Color:** Material-matched — wood, leather, metal, glass tones
**Typography:** Embossed or printed-on-material aesthetic
**Best For:** Music apps, audio interfaces, luxury watchfaces, nostalgia products
**Tech Notes:** Complex CSS + image textures. Performance-intensive
**Accessibility:** WCAG AA achievable with effort
**Avoid For:** Modern SaaS, data products, mobile-light apps

### A-47 Spatial Computing UI
**Visual Signature:** visionOS-inspired — glass panels, depth layers, no hard borders, spatial hierarchy
**Color:** Translucent whites, dark ambient bg, muted accent glows
**Typography:** Rounded system fonts — SF Rounded proxy (Nunito) or custom
**Best For:** visionOS apps, AR products, spatial computing marketing
**Tech Notes:** Requires advanced CSS + potentially WebGL for true spatial feel
**Accessibility:** Motion-sensitive — aggressive prefers-reduced-motion required
**Avoid For:** Standard web products, mobile-only, enterprise

### A-48 Futuristic
**Visual Signature:** Holographic elements, glitch text, grid overlays, sci-fi UI panels
**Color:** Dark bg + holographic accent gradient + white text
**Typography:** Technical geometric — Orbitron, Rajdhani, or Exo 2
**Best For:** AI products, robotics, space tech, gaming, experimental tech brands
**Tech Notes:** CSS clip-path for panel cuts + canvas for particle effects
**Accessibility:** High risk — requires deliberate contrast management
**Avoid For:** Consumer lifestyle, healthcare, conservative industries

### A-49 High-Fashion UI
**Visual Signature:** Massive editorial type, full-bleed model photography, extreme whitespace, slow luxury pacing
**Color:** Black + white + seasonal accent
**Typography:** Luxury fashion serif or ultra-condensed sans — Unbounded, Bebas Neue, or custom
**Best For:** Fashion brands, luxury beauty, premium lifestyle, editorial campaigns
**Tech Notes:** Performance-intensive — high-res imagery critical
**Accessibility:** WCAG AA achievable with care
**Avoid For:** Utility products, mass-market, anything non-luxury

---

## SECTION B — LANDING PAGE STYLES (8)

### B-01 Hero-Centric
**Pattern:** Large visual hero with headline + CTA above fold, social proof below
**Best For:** Consumer products, SaaS, services with visual products
**CTA Placement:** Above fold + repeat after testimonials

### B-02 Problem-Solution
**Pattern:** Pain point hook → agitation → solution reveal → features → proof → CTA
**Best For:** B2B SaaS, service businesses, productivity tools
**CTA Placement:** After solution reveal + final CTA

### B-03 Feature-Led
**Pattern:** Value prop → feature grid → feature deep-dive → pricing → CTA
**Best For:** Complex SaaS, multi-feature products
**CTA Placement:** After each feature section

### B-04 Social-Proof-First
**Pattern:** Lead with testimonials/logos → then features → CTA
**Best For:** High-trust industries, competitive markets, advisory services
**CTA Placement:** After first proof block + final CTA

### B-05 Narrative-Scroll
**Pattern:** Cinematic story unfolds as user scrolls — world → problem → hero → solution → invitation
**Best For:** Premium brands, experiential products, storytelling-first companies
**CTA Placement:** At narrative climax + sticky final

### B-06 Product-Demo
**Pattern:** Interactive or video product demo as hero, then feature callouts, then CTA
**Best For:** Software products, developer tools, apps with strong visual UX
**CTA Placement:** Adjacent to demo + post-demo CTA

### B-07 Comparison-Led
**Pattern:** Before/after or vs competitor comparison early → why we win → proof → CTA
**Best For:** Challenger brands, switching-audience products, clear differentiation
**CTA Placement:** After each comparison point

### B-08 Waitlist / Pre-launch
**Pattern:** Vision/manifesto → what's coming → exclusivity hook → email capture
**Best For:** Pre-launch products, beta access, community building
**CTA Placement:** Above fold + mid-page

---

## SECTION C — DASHBOARD STYLES (10)

### C-01 Executive Summary
One-glance KPIs, trend indicators, period comparison — no detail drill-down
Best For: CEO/CFO dashboards, weekly reports

### C-02 Operational Monitoring
Real-time metrics, alert states, status indicators — dense but scannable
Best For: DevOps, infrastructure, support operations

### C-03 Financial Dashboard
Number-precise tables + trend charts, period filters, export-first
Best For: Finance teams, accounting, investor reporting

### C-04 Marketing Analytics
Funnel visualization, channel attribution, campaign comparison, multi-metric
Best For: Marketing teams, growth, paid advertising

### C-05 Sales Pipeline
Deal stage kanban, revenue forecast, rep performance, win/loss
Best For: Sales teams, CRM integrations, revenue operations

### C-06 Product Metrics
DAU/MAU, retention curves, feature adoption, NPS trend
Best For: Product managers, growth teams

### C-07 Healthcare Analytics
Patient outcomes, compliance tracking, appointment utilization — conservative visual tone
Best For: Hospital systems, clinic management

### C-08 IoT / Sensor
Real-time sensor readings, device status, geographic map, alert thresholds
Best For: Smart buildings, industrial, environmental monitoring

### C-09 Security / Threat
Event logs, threat severity map, incident timeline, alert hierarchy
Best For: SOC teams, cybersecurity platforms

### C-10 Custom KPI
User-defined metric cards, flexible widget system, drag-to-rearrange
Best For: General-purpose BI tools, white-label analytics

---

## SECTION D — DATASET-OBSERVED EMERGING STYLES (from 694 sites)

### D-01 Editorial Dark (Emerging)
**Source:** Dhoop Mag, Synthesis, TitanGate Equity, Telescope Films
**Visual Signature:** Dark editorial palette, slow photography reveals, generous whitespace, editorial typography hierarchy, culture-magazine aesthetic applied to product/brand context
**Color:** Deep dark background, warm image tones, minimal or no accent color
**Typography:** Serif headline (Playfair, Cormorant) + humanist body — editorial rhythm
**Motion:** Slow cross-dissolves, no snappy micro-interactions — matches editorial pacing
**Best For:** Culture brands, strategy consultancies, exclusive investment platforms, editorial products
**Differentiation from Dark System:** Dark System = developer-aesthetic. Editorial Dark = culture-aesthetic.

### D-02 Kinetic Typography (Emerging)
**Source:** New Genre, Good Fella, Halaska Studio, What Matters Agency, Mango Media
**Visual Signature:** Moving text as the primary visual element — scrolling, morphing, stacking type
**Color:** Usually minimal — black/white or single accent — letting motion carry the visual load
**Typography:** Large, confident display fonts — tight tracking, oversized weight
**Motion:** Text is the animation — marquees, stagger reveals, scroll-linked letter morphing
**Best For:** Creative studios, agencies, motion-forward brands where the medium IS the message
**Technical:** GSAP SplitText or Framer Motion for text animations
**Anti-Patterns:** Kinetic type on content-heavy sites (destroys readability)

### D-03 Brutalist Consumer (Emerging)
**Source:** Graza (partial), Brethren Design Co, Maeve Chocolate, Dhoop Mag
**Visual Signature:** High contrast, product-centric, bold color commitment, raw copy voice
**Color:** One strong color, full commitment — brand orange (Graza), forest green, brick red
**Typography:** Bold, personality-forward — not trying to look "premium"
**Motion:** Fast and direct — matches brand energy
**Best For:** DTC challenger brands, artisan food/beverage, indie brands punching above weight
**Key insight:** Consumer brands using this style often outperform "premium" styled competitors because they feel more authentic and specific

### D-04 Hyper-Technical Minimal (Emerging)
**Source:** Mesh Optical, Trilobio, Bland AI, Retool, Mintlify
**Visual Signature:** Monospace elements, technical diagrams, spec sheets as design elements, code snippets featured
**Color:** White or dark base, single technical accent (green, blue, amber)
**Typography:** Mono + technical sans — JetBrains Mono, IBM Plex
**Motion:** Precise, not decorative — typewriter effects, data stream animations
**Best For:** Deep tech, biotech, developer-adjacent tools, technical hardware
**Key insight:** This style communicates "we are the real thing" to technical buyers — shows expertise before a word is read

### D-05 Documentary / Cinematic Real (Emerging)
**Source:** Lusion, Telescope Films, Basement Studio (reel), What Matters Agency (venue content)
**Visual Signature:** Film-grade asset quality, behind-the-scenes tone, process visibility, raw/authentic photography
**Color:** Cinematic grading — warm or cool grade over neutrals
**Typography:** Clean, doesn't compete with imagery — Inter or minimal geometric
**Motion:** Film-paced — not snappy, deliberate
**Best For:** Film studios, content agencies, event companies, documentary-format brand storytelling
**Technical:** Large video files — optimize aggressively, lazy load below fold
