# Domain Intelligence — Dashboards & Analytics

---

## DASHBOARD DESIGN PRINCIPLES

### Information Hierarchy

```
Level 1 — STATUS (Can I understand everything in one glance?)
  → KPI cards with current value + trend vs prior period

Level 2 — EXCEPTIONS (What needs my attention RIGHT NOW?)
  → Alert states, threshold breaches, anomalies flagged

Level 3 — TREND (Is this getting better or worse over time?)
  → Sparklines, trend lines, period comparison charts

Level 4 — DETAIL (Drill down only when needed)
  → Data tables, individual records, export
```

Never mix levels in the same visual zone. Status overview cards at the top; detail tables at the bottom.

---

## 25 CHART TYPES — WHEN TO USE EACH

### Comparison Charts
**1. Bar Chart (Vertical)** — Compare categories of the same data type
- Use: Revenue by region, sales by product, users by plan
- Avoid: More than 12 bars (use horizontal bar or table)

**2. Horizontal Bar Chart** — Compare categories when labels are long
- Use: Survey responses, feature usage by name, competitor comparison
- Best for: Rankings, long category names

**3. Grouped Bar Chart** — Compare multiple data series across categories
- Use: This year vs last year by month, A/B test results by segment
- Avoid: More than 3 series (use faceted charts instead)

**4. Stacked Bar Chart** — Show part-to-whole within categories
- Use: Revenue breakdown by segment over time, support tickets by type per week
- Avoid: More than 4-5 segments (colors become indistinguishable)

### Trend Charts
**5. Line Chart** — Show change over time (continuous data)
- Use: Revenue over time, DAU/MAU, website traffic, NPS trend
- The default for any time-series data

**6. Area Chart** — Line chart with filled area for volume emphasis
- Use: When the volume under the curve matters (cumulative signups, storage used)
- Avoid: Multiple overlapping areas (use line chart instead)

**7. Sparkline** — Compressed trend indicator inside a metric card
- Use: Every KPI card should have a sparkline — 30-day trend at a glance
- Standard: 60–80px wide, 20–24px tall

**8. Step Line Chart** — For data that changes at discrete points
- Use: Pricing history, plan changes, feature flag toggles

### Distribution Charts
**9. Histogram** — Show distribution of a continuous variable
- Use: User session length distribution, purchase value distribution
- Not: A bar chart — bins represent ranges, not categories

**10. Box Plot** — Show statistical distribution (quartiles)
- Use: Performance benchmarking, support response time analysis
- For technical/statistical audiences only

**11. Dot Plot** — Show individual data points with distribution
- Use: When outliers matter, small to medium datasets

### Part-to-Whole Charts
**12. Pie Chart** — Show proportions of a whole (2–4 segments only)
- Use: Market share, budget allocation (max 4 slices)
- Avoid: More than 4 slices, or when values are similar

**13. Donut Chart** — Pie with center for key metric label
- Use: Same as pie, with the center displaying total or primary metric
- Prefer over pie for dashboard context (center adds data density)

**14. Treemap** — Show hierarchical part-to-whole relationships
- Use: File storage breakdown, budget hierarchy, revenue by category > subcategory
- Not for: Time series or comparison

**15. Waterfall Chart** — Show incremental changes to a total
- Use: Budget variance, revenue bridge (what changed between periods)

### Relationship Charts
**16. Scatter Plot** — Show correlation between two variables
- Use: Spend vs. revenue, engagement vs. churn, feature usage vs. NPS
- Always label axes with units

**17. Bubble Chart** — Scatter plot with a 3rd variable (bubble size)
- Use: Product portfolio analysis, customer segmentation
- Size legend is mandatory

**18. Heatmap** — Show intensity across two dimensions
- Use: GitHub contribution graph, hour-of-day x day-of-week activity, cohort retention
- Color scale legend required

### Flow / Process Charts
**19. Funnel Chart** — Show conversion/drop-off through stages
- Use: Marketing funnel, onboarding completion, checkout conversion
- Always show percentage at each stage

**20. Sankey Diagram** — Show flow and volume between nodes
- Use: User journey flows, referral source attribution, resource allocation

### Geographical Charts
**21. Choropleth Map** — Color regions by data value
- Use: Revenue by country, user density by state
- Always include legend with breaks

**22. Bubble Map** — Show point data on geographic canvas
- Use: Customer locations, store performance by location

### Progress / Status Charts
**23. Gauge / Speedometer** — Show single value against a range
- Use: NPS score, server health, target attainment
- Avoid: When trend matters (use KPI card + sparkline instead)

**24. Progress Bar** — Show completion against a target
- Use: Goal progress, milestone tracking, quota attainment

**25. KPI Card with Trend** — The most used dashboard component
- Use: Every key metric — show value, period comparison (%), sparkline
- Structure: Label → Primary Value → Delta vs. prior period → Sparkline

---

## COLOR USAGE IN DATA VISUALIZATION

### Rules
1. Color encodes meaning, not decoration — don't cycle rainbow for sequential data
2. Sequential data: use ONE color from light to dark (e.g., light blue → deep blue)
3. Diverging data: use TWO colors from center (e.g., red ← neutral → green)
4. Categorical data: max 7 distinct colors — after 7, human eye can't distinguish
5. Semantic colors: always consistent — success = green, warning = amber, error = red

### Colorblind-safe palettes
Most common: red-green colorblindness (affects ~8% of males)
- Never use red + green to encode opposing meanings
- Use blue + orange as the primary distinguishing pair instead
- Add patterns, shapes, or labels as secondary distinction

### Data color palette (chart-optimized)
```
Blue:      #3B82F6  (primary series)
Teal:      #14B8A6  (secondary series)
Amber:     #F59E0B  (warning / highlight)
Violet:    #8B5CF6  (tertiary series)
Rose:      #F43F5E  (negative / alert)
Slate:     #64748B  (neutral / comparison baseline)
Emerald:   #10B981  (positive / success)
```

---

## DASHBOARD LAYOUT PATTERNS

### Executive Summary (Top-row pattern)
```
[KPI Card] [KPI Card] [KPI Card] [KPI Card]
[   Large Chart — Primary Trend Line      ]
[Comparison Chart] [Distribution Chart]
[Data Table — Detail on demand            ]
```

### Operational Monitoring
```
[Status: OK/Alert/Warning] [Active Alerts]
[Real-time metric stream                  ]
[System health grid     ] [Event log table]
```

### Analytics Deep-Dive
```
[Date range picker] [Segment filters] [Metric selector]
[Primary trend chart — full width         ]
[Cohort analysis  ] [Funnel          ]
[Data export table                        ]
```

---

## DENSITY vs CLARITY BALANCE

**Too sparse:** Executive can't get the full picture in one session
**Too dense:** Analyst can't focus — everything competes for attention

**Rule:** Primary audience determines density
- CEO/CFO → 4–6 metrics visible without scroll
- Operations → 8–12 metrics, some requiring scroll
- Analyst → Unlimited depth with drill-down

**Visual density signal:** Minimum 16px between any two data elements. Below 16px = cognitive blur.

---

## DASHBOARD-SPECIFIC ANTI-PATTERNS

- KPI cards without period comparison ("Revenue: $142,000" is meaningless without vs. last period)
- Charts without labeled axes (forces user to infer units)
- Pie charts with more than 4 slices
- Rainbow-colored categorical data (more than 7 categories = unreadable)
- Red for negative AND red for warning AND red for error — semantic color collision
- No empty state for charts when data is 0 (blank chart = broken UI)
- Auto-refreshing data without user notification (jarring)
- "Last updated X minutes ago" without a manual refresh option
- Charts that truncate long category labels (rotate or abbreviate with tooltip)
- Mobile dashboard layout identical to desktop (density must adapt to screen size)
