# Anti-Pattern Engine — What Never To Do

---

## UNIVERSAL ANTI-PATTERNS (Applies to every project)

### Visual Design
- Gradients on gradients (gradient background + gradient text + gradient buttons = visual chaos)
- More than 3 typeface families in one product
- Justified text in narrow columns (creates "rivers" of whitespace)
- Pure black (#000000) text on pure white (#FFFFFF) background — too harsh, use #111827 on #FFFFFF
- All-caps body text longer than 4 words
- Font size below 14px for any readable content
- Border-radius on one side only when all 4 sides have borders (looks broken)
- Drop shadows with wrong angle — always consistent light source

### UX / Interaction
- Placeholder text as the only label (disappears on focus, destroys orientation)
- Color as the only error indicator (fails colorblind users)
- Hover-only interactions that don't work on touch/mobile
- Auto-playing audio/video with sound on page load
- Pop-up on page load (before user has seen any value)
- Multiple CTAs of equal visual weight competing for attention
- "Submit" as button copy (tells user the action, not the outcome)
- Unrelated login wall before any value is demonstrated

### Engineering
- `transition: all` — always specify exact properties
- Animating `width`, `height`, `top`, `left` — triggers layout reflow
- Scaling from `scale(0)` — always start from `scale(0.9)` or `scale(0.95)`
- Using `!important` throughout CSS — signals unplanned specificity
- Inline styles for design decisions — put in CSS/Tailwind
- No `will-change` cleanup after animation completes

### Accessibility
- `outline: none` with no replacement focus style
- `alt=""` on meaningful images
- Missing `<label>` on form inputs (placeholder is not a label)
- Insufficient contrast (below 4.5:1 for normal text)
- Tab order that doesn't follow visual reading order
- No `prefers-reduced-motion` implementation on animated UIs

---

## INDUSTRY-SPECIFIC ANTI-PATTERNS

### Banking / Finance / Legal
- Purple-to-pink AI-style gradients (destroys institutional trust)
- Playful rounded fonts (Nunito, Quicksand) for primary headers
- Dark mode as default (conservative users associate darkness with risk)
- Cartoon or flat-color illustrations (signals consumer app, not institutional)
- Excessive animation (implies instability)
- Hiding fees or complex terms in accordion/small print below fold
- Red accent colors (signals danger/loss in financial context)
- "Invest Now" urgency without adequate risk disclosure

### Healthcare
- Red as primary brand color (signals emergency/danger, causes anxiety)
- Complex animations or motion-heavy experiences
- Dark backgrounds as default (clinical contexts require clarity and calm)
- Aggressive CTA copy ("Start Now", "Get Immediate Access")
- Stock photos of overly-happy patients/doctors
- Clinical jargon without plain-language explanation
- Missing accessibility (keyboard nav, reduced motion, contrast)
- WCAG AA non-compliance — healthcare sites face legal exposure

### Real Estate
- 3D renders / CGI replacing real site photography
- "Only X plots remaining" when unverifiable
- "Prices increasing tomorrow" or any false urgency
- Hiding location until after inquiry (signals something is wrong with location)
- No WhatsApp CTA (critical for Indian market)
- Desktop-first design for Indian regional market
- Generic stock photos of families/couples
- Blocking details behind mandatory phone number capture
- Not showing actual government approval documents
- Testimonials without names, locations, or photos (anonymous = unverifiable)

### E-commerce (Luxury)
- Discount badges or "SALE" banners on luxury product pages
- Cluttered product grids (luxury requires breathing room)
- Comic-sans adjacent fonts or overly playful typography
- Low-resolution product photography
- Neon CTA buttons on white luxury backgrounds
- Auto-play carousels (signals lack of confidence in primary product)
- Aggressive countdown timers on premium items
- Pop-ups within 10 seconds of landing

### E-commerce (General)
- No product size/dimension context
- Only one product image per item
- Hidden shipping costs until checkout (top reason for cart abandonment)
- Mandatory account creation before purchase
- Auto-applying discount codes user didn't request
- Unclear return policy placement
- Broken mobile checkout (the single highest-impact conversion killer)

### SaaS / Tech Products
- Feature list as hero headline ("256+ features for your workflow")
- Generic stock photos of teams in meeting rooms or people on laptops
- No product screenshot or demo above fold
- "Sign up" as the only CTA without any friction reduction
- Pricing hidden behind "Contact Sales" for self-serve product
- "Enterprise" tier with only "Custom" pricing visible
- Missing social proof (logos, numbers, testimonials)
- Dark mode-only without light mode option (accessibility issue, preference diversity)

### AI Products
- Neural network / brain visualization as hero illustration (2021 cliché)
- "Powered by ChatGPT" in the hero (commoditized trust signal)
- Purple + blue gradient blob background (overused in 2023–2024)
- "Revolutionary AI" without concrete explanation of what it does
- No data privacy statement or training data disclosure
- Chatbot demo without showing output quality
- Pricing hidden until signup (AI tools have skeptical trial mindset)

### Gaming / Entertainment
- Light mode as default (dissonant with genre expectations)
- Conservative corporate fonts (Helvetica, Times New Roman)
- Slow page animations (gamers have sub-100ms expectation for response)
- No sound/mute control for any audio
- Missing age rating for games with mature content

### Portfolio / Creative Agency
- Generic template aesthetic (defeats the purpose of a portfolio)
- Project showcase without context (what was the problem? what did you solve?)
- No contact CTA (creative work without a conversion path)
- Autoplay video reel without pause control
- Accessibility ignored (ironic for designers who claim to care about users)
- Password-protected work without explanation of why

### Wellness / Meditation / Mental Health
- Aggressive or urgent CTA copy
- Loud, fast, or disorienting animations
- Corporate palette (navy + white signals institutional, not calm)
- Anxiety-inducing comparison ("Are you sleeping less than 7 hours? You might be damaging your brain")
- No crisis resources or escalation path for mental health apps
- Gamification mechanics that create addictive loop (wellness apps have ethical responsibility)

---

## MOTION-SPECIFIC ANTI-PATTERNS

- Animating `width`, `height` (layout reflow → dropped frames)
- Animating `top`, `left` instead of `transform: translate()`
- `transition: all` — causes unintended transitions on all property changes
- Starting animations from `scale(0)` or `opacity: 0` with `scale(0)` — looks like appearing from nothing (unnatural)
- Same timing for enter and exit — exit should always be 60–70% of enter duration
- `ease-in` on UI elements — starts slow, feels unresponsive
- Stagger delays over 80ms between list items — makes the list feel slow
- Animation on keyboard-triggered actions (used 100+ times/day)
- No `prefers-reduced-motion` implementation
- `will-change: transform` never cleaned up after animation — memory leak

---

## TYPOGRAPHY ANTI-PATTERNS

- Comic Sans, Papyrus, Impact in any professional context
- Three or more typeface families in one product
- All-caps paragraphs (destroys readability at scale)
- Justified text in single-column web layouts (rivers of whitespace)
- Font size below 14px for readable body content
- Line-height below 1.4 for body text
- Font-weight 100 or 200 for body text (insufficient weight for screens)
- Using display/serif headlines at 12–14px body sizes
- Letter-spacing on body text (only for all-caps labels)
- Ignoring line length — beyond 75 characters per line destroys readability

---

## THE "DRIBBBLE TRAP" ANTI-PATTERNS

Beautiful in a screenshot. Unusable in production.

- Screens with no empty states, no error states, no loading states
- Navigation with no active state or hover state
- Forms with no validation, no error messages
- Data tables that only work with the exact data shown
- Responsive design that only works at exactly 1440px
- Dark mode that's never been tested
- Interactions that are only possible with specific screen sizes or hover
- Typography that's never been tested on real, varied content lengths
- Color palette that fails WCAG AA on actual backgrounds

**Always test against real, imperfect data. Never against ideal data.**

---

## DATASET-DERIVED ANTI-PATTERNS
### From 694 Editor's Choice Sites — What Separates Good from Mediocre

These patterns were identified by contrasting Editor's Choice sites against what they are NOT doing.

### Copy Anti-Patterns (from 694 headline analysis)

- **"We are a [adjective] [agency type] that [generic claim]"** — Never lead with what you are. Lead with what the user gets or what you believe. Seen in rejected sites, absent from Editor's Choice.
- **"Powered by AI"** as a headline differentiator — commoditized in 2025–2026. Seen on 60%+ of weak AI sites. Not a single top-tier AI site leads with this.
- **"World-class" / "Best-in-class" / "Industry-leading"** — self-awarded, unverifiable, ignored.
- **"Your success is our success"** / "We put clients first" — hollow. Every company claims this.
- **Passive voice in CTAs**: "Get in Touch" outperforms "Contact Form Available" by 3–5x. Active verbs always.
- **Long headlines over 12 words**: The top 20% of sites in the dataset average 7 words for primary headlines. Every additional word dilutes impact.
- **No specificity**: "Many clients" < "150k+ patients." "Great results" < "15% conversion lift in 4 weeks." Vague claims are invisible.

### Navigation Anti-Patterns (from navigation analysis)

- **More than 7 nav items**: creates cognitive overload. 4–5 is the sweet spot across all top agencies in the dataset.
- **"Services" as first nav item for agencies**: signals product thinking, not creative positioning. Top agencies lead with "Work."
- **Dropdown megamenus for studios under 10 people**: complexity signal that doesn't match team size.
- **Equal visual weight between Login and CTA**: Login should always be muted (text link), CTA should be colored/contained. Every top SaaS site does this.
- **Hiding pricing from nav**: if you have public pricing, it belongs in nav. Hiding it signals shame or complexity.

### Hero Anti-Patterns (from hero section analysis)

- **Abstract motion as hero for a product company**: if your product has a UI, show the UI. Abstract animation is chosen when teams don't believe the product is visual enough — which means the product needs work, not a creative workaround.
- **Stock photography of diverse teams in open offices**: visible in 0% of Editor's Choice sites. 100% of mediocre sites. The dataset is definitive on this.
- **Purple/blue gradient with floating orbs for AI products**: the cliché of 2023–2024. Top AI sites (Adaline, Bland AI, Epiminds, Format AI) all avoid it.
- **No product screenshot above fold**: the dataset shows that sites showing actual product UI or output in the first viewport have stronger positioning signal than those that don't.
- **Generic "Join the waitlist" with no explanation of why**: waitlist CTAs need to answer "why should I wait?" before asking for the email.

### Trust Signal Anti-Patterns (from trust signal analysis)

- **Logo walls with unknown brands**: if the viewer doesn't recognize 80%+ of logos, the logo wall works against you. Use recognizable names only, or use named testimonials instead.
- **Anonymous testimonials**: "5 stars — Great product! — J.S." signals fake. Named, specific testimonials with company and role convert significantly better.
- **"Trusted by 1000+ customers"** without any of those customers being named: the number means nothing without identity. "Trusted by Vercel, Linear, Cursor, Harvey" (Basement Studio) is infinitely more powerful.
- **Review badges without review count**: "4.8/5 on G2" needs the number of reviews. "4.8/5 (772 reviews) on G2" is a different statement.
- **Putting social proof below the fold**: the dataset shows that sites with social proof in the first or second section outperform those that bury it.

### Color Anti-Patterns (from 694-site color analysis)

- **Three or more competing accent colors without a clear hierarchy**: the top sites are almost universally 1–2 color palettes. Color complexity signals indecision.
- **Gradient as substitute for brand**: many weak sites use gradient backgrounds to add visual interest without having a real color identity. Graza committed to orange. New Genre committed to black. Commitment beats complexity.
- **Low-contrast call-to-action buttons**: the most common single conversion killer in the dataset. CTA button must pass 3:1 against its background, always.
- **Generic teal-green for "sustainability"**: overused to the point of invisibility. The best environmental brands in the dataset (Airloom, Rune Energy) use unexpected, ownable colors.

### Motion Anti-Patterns (from motion analysis)

- **Scroll-jacking** (controlling scroll speed or direction): absent from all Editor's Choice sites. Users hate losing control of their scroll.
- **Loading screens over 2 seconds for non-portfolio sites**: Covelent uses a 3D load screen because it signals technical sophistication for a strategy firm. For most sites, this is arrogance.
- **Motion that doesn't match brand character**: Dhoop Mag (slow, editorial cultural magazine) uses slow dissolves. Graza (energetic olive oil brand) would use fast, punchy transitions. Mismatched motion = dissonance.
- **GSAP effects on every element**: Made with GSAP (the reference site for GSAP effects) shows that the best GSAP work is selective. Animating everything signals inexperience with the tool.
