# Typography System — 57 Font Pairings + Hierarchy Scales

---

## TYPOGRAPHY PHILOSOPHY

Typography is not decoration. It is:
- **Information hierarchy** — what gets read in what order
- **Brand personality** — what emotional tone does the brand carry
- **Readability system** — how long can users comfortably read
- **Conversion tool** — proper hierarchy guides users to CTAs

Never choose fonts randomly. Every pairing must justify:
1. Personality match to brand
2. Contrast between heading and body (weight, style, or letterform)
3. Readability at body sizes (16px+)
4. Availability and licensing

---

## HIERARCHY SCALE (DESKTOP)

```
Display:  72–96px / 700–800 / -0.03em tracking / 1.1 line-height
H1:       48–60px / 700   / -0.02em tracking / 1.1 line-height
H2:       36–48px / 600   / -0.01em tracking / 1.15 line-height
H3:       24–32px / 600   / 0em tracking    / 1.2 line-height
H4:       20–24px / 600   / 0em tracking    / 1.25 line-height
Body L:   20px    / 400   / 0em tracking    / 1.7 line-height
Body:     16–18px / 400   / 0em tracking    / 1.6 line-height
Body S:   14px    / 400   / 0.01em tracking / 1.55 line-height
Caption:  12px    / 400   / 0.02em tracking / 1.4 line-height
Label:    11–12px / 500   / 0.06em tracking / uppercase
```

## RESPONSIVE SCALING

Use `clamp()` for fluid typography:
```css
/* Display */
font-size: clamp(48px, 8vw, 96px);
/* H1 */
font-size: clamp(32px, 5vw, 60px);
/* H2 */
font-size: clamp(24px, 3.5vw, 48px);
/* Body */
font-size: clamp(15px, 1.2vw, 18px);
```

Mobile multiplier: 70–80% of desktop sizes
Tablet multiplier: 85–90% of desktop sizes

---

## UNIVERSAL RULES

1. Never mix more than 2 typeface families in one product
2. Measure (line length): 45–75 characters for body text (optimal reading)
3. Minimum body text: 16px (accessibility), 18px (premium feel)
4. All-caps: only for labels/buttons, max 4 words, always letter-spaced (0.06–0.1em)
5. Italic: sparingly — editorial pull quotes and emphasis only
6. Line-height: 1.5 minimum (body), 1.1–1.2 for large headlines
7. Orphans: avoid single words on last line of paragraph
8. Never use font-weight below 300 for body text
9. Tabular numbers: use `font-variant-numeric: tabular-nums` for data displays

---

## SECTION 1 — AUTHORITY PAIRINGS (Serif + Geometric Sans)

For: Legal, finance, banking, luxury, editorial, real estate premium

### 1.1 Playfair Display + Lato
**Personality:** Classic authority, warmth, editorial confidence
**Display:** Playfair Display 700 — dramatic serifs, high contrast strokes
**Body:** Lato 400 — humanist, friendly yet professional
**Google Fonts:** `family=Playfair+Display:wght@700&family=Lato:wght@400;700`
**Best For:** Luxury real estate, legal, finance, restaurant, hospitality
**Avoid For:** Tech products, developer tools, gaming

### 1.2 Cormorant Garamond + Inter
**Personality:** Ultra-luxury, refined, European elegance
**Display:** Cormorant Garamond 600 — thin high-contrast strokes, aristocratic
**Body:** Inter 400 — neutral, technical precision
**Google Fonts:** `family=Cormorant+Garamond:wght@600;700&family=Inter:wght@400;500`
**Best For:** Luxury fashion, fine dining, premium hospitality, jewelry, watches
**Avoid For:** Anything mass-market, tech, data products

### 1.3 Libre Baskerville + Source Sans Pro
**Personality:** Academic authority, trustworthy, institutional
**Display:** Libre Baskerville 700 — newspaper authority, clear and readable
**Body:** Source Sans Pro 400 — neutral, clean, widely readable
**Google Fonts:** `family=Libre+Baskerville:wght@700&family=Source+Sans+3:wght@400;600`
**Best For:** Legal services, government, academic, news publishing
**Avoid For:** Consumer apps, gaming, creative agencies

### 1.4 Merriweather + Nunito
**Personality:** Warm authority, approachable expertise
**Display:** Merriweather 700 — strong serifs, reading-optimized
**Body:** Nunito 400 — rounded, friendly, accessible
**Google Fonts:** `family=Merriweather:wght@700&family=Nunito:wght@400;600`
**Best For:** Healthcare, wellness, publishing, advisory services
**Avoid For:** Aggressive tech products, gaming

### 1.5 IM Fell English + DM Mono
**Personality:** Historical gravitas, editorial, investigative journalism
**Display:** IM Fell English — typewritten imperfection, journalistic
**Body:** DM Mono — technical precision contrasting the organic display
**Best For:** Investigative journalism, literary brands, independent media

---

## SECTION 2 — INNOVATION PAIRINGS (Variable + Mono)

For: Tech products, AI, developer tools, SaaS, crypto

### 2.1 Inter + JetBrains Mono
**Personality:** Technical precision, developer trust, clean efficiency
**Display:** Inter 700 — the neutral workhorse of tech UI
**Body/Code:** JetBrains Mono 400 — developer-optimized, ligature support
**Google Fonts:** `family=Inter:wght@400;500;700&family=JetBrains+Mono:wght@400;500`
**Best For:** Developer tools, code editors, technical documentation, CLI tools
**Avoid For:** Consumer lifestyle, luxury, editorial

### 2.2 Syne + Roboto Mono
**Personality:** Avant-garde innovation, mathematical creativity
**Display:** Syne 700 — geometric variable, futuristic personality
**Body:** Roboto Mono 400 — familiar code aesthetic
**Google Fonts:** `family=Syne:wght@700;800&family=Roboto+Mono:wght@400;500`
**Best For:** AI products, design tools, creative tech, experimental SaaS
**Avoid For:** Conservative industries, healthcare, banking

### 2.3 Space Grotesk + Fira Code
**Personality:** Startup intelligence, modern SaaS sophistication
**Display:** Space Grotesk 700 — distinctive geometry, not generic
**Body/Code:** Fira Code 400 — coding ligatures, developer authenticity
**Google Fonts:** `family=Space+Grotesk:wght@600;700&family=Fira+Code:wght@400;500`
**Best For:** SaaS products, developer platforms, fintech challengers
**Avoid For:** Traditional finance, luxury, editorial

### 2.4 IBM Plex Sans + IBM Plex Mono
**Personality:** Corporate tech intelligence, systematic clarity
**Display:** IBM Plex Sans 700 — engineered precision, corporate confidence
**Body/Code:** IBM Plex Mono — systematic, matches parent typeface
**Google Fonts:** `family=IBM+Plex+Sans:wght@400;700&family=IBM+Plex+Mono:wght@400;500`
**Best For:** Enterprise tech, cybersecurity, B2B SaaS, infrastructure
**Avoid For:** Consumer, luxury, creative agencies

### 2.5 Geist + Geist Mono
**Personality:** Maximum technical minimalism, Vercel-inspired
**Display:** Geist 700 — Vercel's own typeface, ultra-clean
**Body/Code:** Geist Mono — systematic companion
**Available:** Via Vercel CDN or next/font
**Best For:** Developer infrastructure, hosting, CLI tools, technical products
**Avoid For:** Non-technical products, luxury, emotional brands

### 2.6 Outfit + DM Mono
**Personality:** Modern AI-native, friendly tech
**Display:** Outfit 700 — geometric with approachable curves
**Body:** Outfit 400 — consistent family, single-font approach
**Google Fonts:** `family=Outfit:wght@300;400;600;700`
**Best For:** AI consumer products, modern SaaS, tech brands with human side
**Avoid For:** Traditional industries, heavy technical tools

---

## SECTION 3 — WARMTH PAIRINGS (Humanist Sans)

For: Wellness, food, lifestyle, consumer apps, community

### 3.1 Nunito + Open Sans
**Personality:** Friendly, accessible, community-first
**Display:** Nunito 700 — rounded, approachable, safe
**Body:** Open Sans 400 — maximum readability, neutral warmth
**Google Fonts:** `family=Nunito:wght@400;600;700&family=Open+Sans:wght@400;600`
**Best For:** Healthcare, children's apps, community platforms, e-learning
**Avoid For:** Luxury, B2B enterprise, technical products

### 3.2 Quicksand + Lato
**Personality:** Playful calm, wellness-forward
**Display:** Quicksand 700 — rounded caps, friendly personality
**Body:** Lato 400 — warm and neutral
**Google Fonts:** `family=Quicksand:wght@600;700&family=Lato:wght@400;700`
**Best For:** Meditation, wellness, food delivery, lifestyle apps
**Avoid For:** Enterprise, finance, healthcare (clinical)

### 3.3 Poppins + DM Sans
**Personality:** Modern consumer, energetic approachability
**Display:** Poppins 700 — geometric roundness, youthful energy
**Body:** DM Sans 400 — clean and practical
**Google Fonts:** `family=Poppins:wght@600;700&family=DM+Sans:wght@400;500`
**Best For:** Consumer startups, subscription boxes, food, lifestyle e-commerce
**Avoid For:** Luxury, legal, banking

---

## SECTION 4 — EDITORIAL PAIRINGS (Serif Headline + Modern Body)

For: Media, publications, luxury, thought leadership

### 4.1 Playfair Display + Source Serif 4
**Personality:** Premium editorial, long-form authority
**Display:** Playfair Display 700 — editorial drama
**Body:** Source Serif 4 400 — readable serif body for long-form
**Best For:** Long-form journalism, annual reports, luxury editorial
**Avoid For:** Short-form web apps

### 4.2 Fraunces + Inter
**Personality:** Independent editorial, distinctive intellectual
**Display:** Fraunces 700 — optical size variable, distinctive
**Body:** Inter 400 — neutral contrast
**Google Fonts:** `family=Fraunces:wght@700&family=Inter:wght@400;500`
**Best For:** Independent media, creative editorial, thought leadership brands

### 4.3 Libre Franklin + Libre Baskerville
**Personality:** Classic print editorial, news authority
**Display:** Libre Franklin 800 — condensed news strength
**Body:** Libre Baskerville 400 — print-readable serif
**Best For:** News publications, journalism, printed editorial

---

## SECTION 5 — MINIMAL PAIRINGS (Geometric Sans Only)

For: SaaS, productivity, developer tools, utility apps

### 5.1 Inter Only (Single Font System)
**Personality:** Neutral precision, maximum clarity, zero personality
**Scale:** 800/700 display, 500 subtitle, 400 body, 300 caption
**Google Fonts:** `family=Inter:wght@300;400;500;700;800`
**Best For:** SaaS dashboards, developer tools, data products, B2B
**Avoid For:** Brand-heavy products, luxury, emotional categories

### 5.2 DM Sans Only
**Personality:** Clean modern neutral with slight warmth
**Scale:** 700 display, 500 subtitle, 400 body
**Google Fonts:** `family=DM+Sans:wght@400;500;700`
**Best For:** Modern SaaS, fintech, productivity tools
**Avoid For:** Luxury, editorial, heritage brands

### 5.3 Plus Jakarta Sans + DM Sans
**Personality:** Premium neutral, startup sophistication
**Display:** Plus Jakarta Sans 700 — slightly more personality than Inter
**Body:** DM Sans 400 — warm neutral body
**Google Fonts:** `family=Plus+Jakarta+Sans:wght@600;700&family=DM+Sans:wght@400;500`
**Best For:** Premium SaaS, fintech, modern B2B
**Avoid For:** Traditional industries, luxury serif-expected categories

---

## SECTION 6 — EXPRESSIVE PAIRINGS (Display + Body Contrast)

For: Gaming, entertainment, creative agencies, fashion

### 6.1 Bebas Neue + Barlow
**Personality:** Bold editorial, aggressive impact
**Display:** Bebas Neue — all-caps condensed, maximum impact
**Body:** Barlow 400 — clean wide body contrast
**Google Fonts:** `family=Bebas+Neue&family=Barlow:wght@400;500`
**Best For:** Gaming, sports, energy brands, streetwear, entertainment
**Avoid For:** Professional services, healthcare, luxury

### 6.2 Syne + Inter
**Personality:** Avant-garde creative, geometric personality
**Display:** Syne 800 — variable, distinctive, geometric
**Body:** Inter 400 — neutral anchor
**Google Fonts:** `family=Syne:wght@700;800&family=Inter:wght@400;500`
**Best For:** Design studios, creative tech, AI brands, portfolio
**Avoid For:** Conservative industries

### 6.3 Unbounded + DM Sans
**Personality:** Loud modern, Web3-forward, statement-making
**Display:** Unbounded 700 — wide, aggressive, spacious
**Body:** DM Sans 400 — practical contrast
**Google Fonts:** `family=Unbounded:wght@700&family=DM+Sans:wght@400;500`
**Best For:** Web3, crypto, NFT platforms, bold tech brands, fashion
**Avoid For:** Traditional finance, healthcare

### 6.4 Raleway + Lato
**Personality:** Elegant modern, premium but accessible
**Display:** Raleway 700 — geometric elegance, thin strokes
**Body:** Lato 400 — warm complement
**Google Fonts:** `family=Raleway:wght@600;700&family=Lato:wght@400;700`
**Best For:** Premium lifestyle, beauty, real estate, modern luxury
**Avoid For:** Technical products, data dashboards

---

## SECTION 7 — CORPORATE PAIRINGS (Neutral Sans Systems)

For: Enterprise, B2B, government, institutional

### 7.1 IBM Plex Sans + IBM Plex Serif
**Personality:** Systematic corporate authority
**Display:** IBM Plex Serif 600 — unexpected serif gravity in tech context
**Body:** IBM Plex Sans 400 — neutral clarity
**Best For:** Enterprise technology, research institutions, corporate publishing

### 7.2 Roboto + Roboto Slab
**Personality:** Google ecosystem, familiar enterprise
**Display:** Roboto Slab 700 — authority slab for enterprise
**Body:** Roboto 400 — universal readability
**Best For:** Android enterprise, Google-adjacent products, government apps

### 7.3 Work Sans + Noto Sans
**Personality:** International neutral, government-appropriate
**Display:** Work Sans 700 — clean geometric sans
**Body:** Noto Sans 400 — designed for global language support
**Best For:** Government, international organizations, multilingual products

---

## HINDI / DEVANAGARI PAIRINGS

For products with Hindi or multilingual Indian market requirements:

### D.1 Noto Sans Devanagari + Outfit
**Personality:** Modern Indian brand, clean bilingual system
**Hindi Display:** Noto Sans Devanagari 700
**English:** Outfit 700 — geometric companion
**Google Fonts:** `family=Noto+Sans+Devanagari:wght@400;700&family=Outfit:wght@400;700`
**Best For:** Indian real estate, FMCG, advisory brands, NPL-type companies

### D.2 Hind + Inter
**Personality:** Functional bilingual, professional
**Hindi:** Hind 600 — designed for Indian UI
**English:** Inter 400 — universal complement
**Google Fonts:** `family=Hind:wght@400;600&family=Inter:wght@400;500`
**Best For:** B2B, fintech, government, enterprise in India

### D.3 Poppins + Noto Sans Devanagari
**Personality:** Consumer-facing Indian brand, youthful
**English:** Poppins 700 — rounded consumer energy
**Hindi:** Noto Sans Devanagari 400 — companion body
**Google Fonts:** `family=Poppins:wght@400;700&family=Noto+Sans+Devanagari:wght@400;600`
**Best For:** Indian consumer apps, food delivery, lifestyle, real estate marketing

---

## ANTI-PATTERNS IN TYPOGRAPHY

- Comic Sans, Papyrus, Impact — never in professional UI
- Mixing 3+ typeface families in one product
- All-caps body text (destroys readability)
- Justified text in narrow columns (creates rivers)
- Line-height below 1.4 for body text
- Font-size below 14px for any readable content
- Font-weight 100 or 200 for body text on screens
- Color-only hierarchy (size + weight must also differentiate)
- Letter-spacing body text (only for labels/all-caps)
- Using display fonts at body sizes

---

## SECTION 8 — DATASET-OBSERVED TYPOGRAPHY PATTERNS
### From 694 Editor's Choice Sites

### What the top-performing sites actually use (frequency analysis)

**Top font choices observed across 694 sites:**

| Font | Approx. Frequency | Category Affinity |
|---|---|---|
| Inter | ~22% | SaaS, developer tools, health tech, anything needing neutral clarity |
| DM Sans | ~8% | Consumer health, modern startups, real estate |
| Plus Jakarta Sans | ~6% | Premium SaaS, fintech challengers |
| Syne | ~5% | Creative agencies, AI products with personality, design studios |
| Space Grotesk | ~5% | Developer tools, tech with character |
| Bebas Neue | ~4% | Gaming, streetwear, sports, bold consumer brands |
| Playfair Display | ~4% | Luxury, food editorial, architecture, advisory |
| IBM Plex Sans/Mono | ~3% | Technical products, science, developer infrastructure |
| Cormorant Garamond | ~3% | Ultra-luxury, fine dining, heritage brands |
| Custom variable | ~3% | Top-tier agencies only (Lusion, New Genre-level) |

### Typography personality mapping (from dataset)

**Graza (olive oil brand):** Bold rounded sans — Matches the playful premium DTC food energy
**TitanGate Equity:** Compressed display — Signals private access, institutional gravity
**Basement Studio:** Geometric tight — Confidence, technical capability
**Dhoop Mag:** Editorial serif — Culture, slowness, intentional reading
**Trilobio:** Clean technical — Science, precision, approachability
**Bland AI:** Geometric sans + mono accents — Technical product for enterprise buyers
**Covelent:** Display + body weight contrast — Prestige consulting firm
**Halaska Studio:** Restrained geometric — "Senior" positioning — not trying to impress

### Font pairing insight from top performers

The dataset reveals a consistent principle: **the best typography pairings create contrast through personality, not complexity.**

- Graza: ONE font family, multiple weights — commitment over variety
- New Genre: ONE display font — confident enough not to need contrast
- Trilobio: ONE geometric sans, multiple weights — scientific precision
- Aesop: Heritage serif — the typography IS the brand language

The lesson: **single-font systems with strong weight variation appear in ~35% of top sites** and consistently look more intentional than complex multi-family pairings. Start with one font executed well before reaching for a pairing.

### When to use serif in 2025–2026 (from dataset)

Serifs are making a clear comeback in the dataset — but only in specific contexts:
- Advisory / strategy consultancies (Synthesis, Covelent — gravitas)
- Luxury brands (The Houses, Aesop — heritage)
- Editorial / culture brands (Dhoop Mag — intentional pace)
- Investment/finance (TitanGate — authority)

Serifs are NOT appropriate for:
- Developer tools (tech buyers expect sans)
- AI products (except editorial-positioned ones)
- Health/wellness SaaS (clinical clarity > warmth in primary UI)
- Fast-action consumer products (speed = sans)
