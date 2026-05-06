# UX Guidelines — 99 Rules Across 10 Categories

---

## CATEGORY 1 — COGNITIVE LOAD (10 rules)

**1.1** Never show more than 7±2 items in any list without visual grouping or progressive disclosure.

**1.2** One primary action per screen. Secondary actions must be visually subordinate (60% smaller visual weight minimum).

**1.3** Progressive disclosure — reveal complexity only when the user explicitly requests it. Default to simplest state.

**1.4** Default selections must represent the safest, most common choice — never leave users to guess.

**1.5** Eliminate every UI element that doesn't directly serve the user's current task. Decoration = cognitive tax.

**1.6** Choice paralysis prevention: when presenting options, limit primary choices to 3 maximum. Offer "view all" for edge cases.

**1.7** Labels before inputs, always. Never placeholder-only forms — labels disappear on focus, destroying orientation.

**1.8** Error messages must explain what happened AND what to do — never just "invalid input."

**1.9** Confirmation dialogs for irreversible actions only. Reversible actions need undo, not confirmation.

**1.10** Never move UI elements while a user is interacting with a region. CLS (Cumulative Layout Shift) is a UX failure, not just a performance metric.

---

## CATEGORY 2 — INFORMATION HIERARCHY (10 rules)

**2.1** F-pattern layout for text-heavy pages. Z-pattern for landing pages with sparse content. Apply accordingly.

**2.2** Size contrast ratio between headline and body text: minimum 2:1 (e.g., 32px headline, 16px body). Ideal: 3:1 or greater.

**2.3** Whitespace is content. 40% empty space minimum for premium/luxury feel. Crowding signals low quality.

**2.4** Color hierarchy: 60% dominant (background), 30% secondary (cards/panels), 10% accent (CTAs, highlights). Never invert.

**2.5** Never more than 3 levels of visual hierarchy per section or card. If you need 4 — restructure the content.

**2.6** Above-the-fold rule: users must understand what this product is and what to do next within 5 seconds, without scrolling.

**2.7** Navigation items: maximum 7 top-level items. Beyond 7 — use category grouping or move to a hamburger/overflow pattern.

**2.8** Page titles must describe content, not just name the product. "Dashboard" is weak. "Q2 Revenue Overview" is correct.

**2.9** Empty states are not errors — they are onboarding opportunities. Every empty state needs: illustration/icon + explanation + primary action.

**2.10** Data tables: always sortable columns, always sticky headers, always pagination controls. Never a data table without all three.

---

## CATEGORY 3 — CONVERSION PSYCHOLOGY (10 rules)

**3.1** CTA above the fold, always, for commercial pages. Never make users scroll to discover what action to take.

**3.2** Social proof adjacent to primary CTA. Testimonial or logo strip within 200px of the action button increases conversion.

**3.3** Price anchoring: always show the higher price (original, competitor, or premium tier) before showing your price.

**3.4** Urgency signals must be truthful. False scarcity ("Only 2 left!") creates short-term conversion and long-term trust destruction.

**3.5** Form fields: remove every non-essential field. Each additional field costs approximately 10% conversion. Ask only what is necessary to start — get the rest later.

**3.6** CTA button copy: use first-person active verbs. "Get My Report" > "Submit." "Start My Trial" > "Sign Up."

**3.7** Trust signals near risk moments: show security badges, payment logos, and guarantees adjacent to price or data collection.

**3.8** Pricing page: always make the recommended/popular tier visually distinct (border, badge, slight scale) — users follow the path of least decision.

**3.9** The "Why now?" question must be answerable by the page without the user asking. If they can come back later without consequence, most will never return.

**3.10** CTA hierarchy: one primary CTA (high contrast, solid button), one secondary CTA (outline or text link). Never two solid CTAs of equal weight.

---

## CATEGORY 4 — SCANNING BEHAVIOR (10 rules)

**4.1** Users scan, they don't read. Design for scanners first, readers second. Every page must make sense in 3-second scanning.

**4.2** Bullet points for scannable content: maximum 5 items per list. Beyond 5 — group or restructure.

**4.3** Bold only the single most important word or phrase per paragraph — not sentences, not multiple phrases.

**4.4** Section headers must be self-explanatory when read in isolation (imagine a table of contents test).

**4.5** Images should carry information, not just aesthetics. Decorative images slow scanning without adding value.

**4.6** Card layouts: lead with the most differentiating element per card. Don't bury the key data in the third line.

**4.7** Pull quotes serve scanning: extract the single most powerful sentence and format it large. Serves both scanners and readers.

**4.8** Numbered lists (1, 2, 3) imply sequence. Bullet lists imply no order. Use correctly — wrong list type creates confusion.

**4.9** Price, key stat, or outcome should be the visually largest element on commercial pages — not the logo or the product name.

**4.10** Button labels must state the outcome, not the action. "See Pricing" > "Click Here." "Get Started Free" > "Next."

---

## CATEGORY 5 — TRUST SYSTEMS (10 rules)

**5.1** SSL/security indicators near any data collection point. Users look for them; absence triggers subconscious doubt.

**5.2** Real photos outperform stock photos for trust. Real team photos, real office photos, real product photos — always.

**5.3** Named, specific testimonials outperform anonymous reviews by 3–5x. Full name + company + role = maximum trust.

**5.4** Specific numbers > vague claims. "2,847 clients served" > "Thousands of happy customers."

**5.5** Privacy policy and terms links must be visible near any form. Absence raises suspicion; presence barely registers.

**5.6** Trust sequence: establish credibility → demonstrate value → provide proof → reduce risk → invite action. Rushing to action before credibility kills conversion.

**5.7** Media mentions and logos: use only logos the target audience recognizes. An unknown logo provides zero trust signal.

**5.8** Founder/team transparency on service-based businesses dramatically increases trust. Faceless companies lose to named humans.

**5.9** Guarantee or return policy near the primary CTA reduces perceived risk. "30-day money back" adjacent to purchase button increases conversions.

**5.10** Approval, certification, or accreditation badges: show near the relevant claim, not in a generic footer logo cloud.

---

## CATEGORY 6 — MOBILE ERGONOMICS (10 rules)

**6.1** Minimum tap target: 44×44px (iOS), 48×48dp (Android). Below these = missed taps = frustration = abandonment.

**6.2** Primary actions in the thumb zone: bottom 60% of screen on mobile. Navigation, primary CTA, key interactions must be reachable without grip shift.

**6.3** Swipe gestures require visual affordance indicators. Never expect users to discover swipe behavior without a visible hint.

**6.4** Bottom navigation: maximum 5 items. Beyond 5 — use a tab overflow or hamburger drawer.

**6.5** Eliminate hover-dependent interactions from mobile UX entirely. Everything must be achievable via tap.

**6.6** Mobile forms: auto-capitalize names and sentences, auto-correct off for passwords and usernames, correct keyboard type per field (numeric, email, tel).

**6.7** Above-fold on mobile = 667–844px height (based on iPhone SE to iPhone 14 Pro). Design the hero for this viewport first.

**6.8** Font size: never below 14px on mobile for readable content. Labels minimum 12px.

**6.9** Line length on mobile: 45–65 characters maximum. Full-width text columns destroy mobile readability.

**6.10** Loading speed on mobile (4G): meaningful content must appear within 1.5 seconds. Beyond 3 seconds = 40% abandonment.

---

## CATEGORY 7 — ACCESSIBILITY (10 rules)

**7.1** WCAG AA minimum for all production UIs. Healthcare, government, education: WCAG AAA target.

**7.2** Color alone never conveys meaning. Always pair color with icon, pattern, or text label. (Colorblind users: ~8% male, ~0.5% female.)

**7.3** Focus states must be visible and styled. Never `outline: none` without replacing with a custom focus ring.

**7.4** Tab order must follow visual reading order. If visual layout differs from DOM order — use `tabindex` to correct.

**7.5** Alt text on all meaningful images. Decorative images: `alt=""`. Icons: `aria-label` on the button/link.

**7.6** Forms: every input needs an associated `<label>` element (not just placeholder). Screen readers need the label.

**7.7** Error messages: associate with the field via `aria-describedby`. Don't just color the border red — announce the error.

**7.8** Keyboard navigation: all interactive elements reachable and operable via keyboard alone. Test without a mouse.

**7.9** Motion: implement `prefers-reduced-motion` for every animation. Vestibular disorders affect ~35% of adults over 40.

**7.10** Minimum touch target and color contrast standards apply to every state: default, hover, focus, active, disabled, error.

---

## CATEGORY 8 — INTERACTION PREDICTABILITY (10 rules)

**8.1** Links look like links (underline or consistent color). Buttons look like buttons (contained shape, visible affordance). Never disguise one as the other.

**8.2** Interactive elements must change on hover (cursor change + visual feedback). Static-looking clickable elements lose clicks.

**8.3** Loading states for every async action taking longer than 300ms. Silence after user action = confusion.

**8.4** Success confirmations for consequential actions: form submission, purchase, deletion. Silent success creates doubt.

**8.5** Destructive actions (delete, cancel subscription) must be visually distinct from standard actions — red accent, confirmation step.

**8.6** Modal/drawer close behavior: always closable via Escape key + background click + explicit close button. Never trap users.

**8.7** Scroll position preservation: navigating away and back should restore scroll position. Losing scroll position after back navigation is a usability failure.

**8.8** Tooltips: appear within 300ms of hover. Disappear only when hover leaves the trigger area (not when mouse moves to tooltip).

**8.9** Pagination vs. infinite scroll: pagination for content users need to return to. Infinite scroll for content consumed linearly (social feeds). Never confuse the two.

**8.10** Search: results appear within 200ms of keystroke (instant feedback, even if partial). Never require "Search" button press for each query.

---

## CATEGORY 9 — ONBOARDING & FIRST-USE (10 rules)

**9.1** Time to value: the user must experience the core value of the product within the first session, ideally within 2 minutes of sign-up.

**9.2** Progressive onboarding > mandatory tutorial. Let users explore first, surface guidance when they hit confusion points.

**9.3** Empty state as onboarding: when a user's account/workspace is empty, show them exactly what it should look like with sample data or a direct action to fill it.

**9.4** Never require credit card for free trials. The friction-to-trust ratio is unfavorable for early relationship building.

**9.5** Onboarding steps: maximum 5. Beyond 5 steps = users bail. Collect additional info later, post-value-delivery.

**9.6** Progress indicator for multi-step flows: always show step X of Y. Uncertainty about remaining effort causes abandonment.

**9.7** Welcome email triggers on first sign-up: confirm the action, deliver immediate value, set the expectation for what happens next.

**9.8** Skip options on optional onboarding steps. Forcing irrelevant steps destroys goodwill before the product has been experienced.

**9.9** Personalization questions: ask maximum 3, only if the answers meaningfully change the product experience. Never ask what you can infer.

**9.10** First-run experience: celebrate first meaningful action (first task, first upload, first save). Positive reinforcement builds habit loops.

---

## CATEGORY 10 — USER FATIGUE PREVENTION (9 rules)

**10.1** Maximum content density on a single page: break long pages into sections with clear visual breathing room between each section.

**10.2** Never autoplay video with sound. Autoplay video muted with captions is acceptable if the content is immediately relevant.

**10.3** Notification frequency: user-controllable always. Default to minimum-necessary frequency. Notification fatigue kills retention.

**10.4** Survey or feedback requests: maximum once per quarter, triggered only after demonstrated product value (not immediately post-sign-up).

**10.5** Pop-ups and overlays: zero at landing/first visit. Show only after user has demonstrated engagement (60+ seconds on page, scroll depth 50%+).

**10.6** Email frequency for marketing: maximum 2× per week. Daily emails without explicit user opt-in destroy list health.

**10.7** Session length design: every 20–30 minutes of content-heavy experience should have a natural exit/pause point. Never design for infinite scrolling of effortful content.

**10.8** Error recovery: always provide a clear path forward after an error. "Try again" + specific guidance. Never a dead end.

**10.9** Reading progress for long-form content (articles, docs): show a progress bar. Users persist longer when they can see how far they've come.

---

## QUICK ANTI-PATTERNS CHECKLIST

Before shipping any UI, verify none of these are present:

- [ ] Placeholder text as the only label
- [ ] Form without visible labels
- [ ] Color as the only error indicator
- [ ] Hover-only interactions (kills mobile)
- [ ] Auto-playing audio
- [ ] Unannounced loading states (>300ms blank)
- [ ] Multiple competing CTAs of equal visual weight
- [ ] Below-4.5:1 contrast on text
- [ ] Invisible focus states
- [ ] Content blocked by cookie/subscription modals at first visit
- [ ] Navigation items beyond 7 at top level
- [ ] Form with more than 5 fields before first value delivery
- [ ] Undiscoverable swipe gestures without affordance
- [ ] Tap targets below 44px
- [ ] Font size below 14px on mobile
