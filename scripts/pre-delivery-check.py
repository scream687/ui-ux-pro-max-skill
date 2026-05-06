#!/usr/bin/env python3
"""
UI UX Pro Max — Pre-Delivery Quality Check
Validates UI/UX output against core quality standards.
Run before delivering any UI work to catch common issues.
"""

import sys
import re

def check_contrast(fg_hex: str, bg_hex: str) -> dict:
    """
    Check WCAG contrast ratio between two hex colors.
    Returns ratio and compliance level.
    """
    def hex_to_rgb(hex_color: str):
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

    def relative_luminance(rgb):
        def linearize(c):
            c = c / 255
            return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
        r, g, b = [linearize(c) for c in rgb]
        return 0.2126 * r + 0.7152 * g + 0.0722 * b

    try:
        fg_rgb = hex_to_rgb(fg_hex)
        bg_rgb = hex_to_rgb(bg_hex)
        l1 = relative_luminance(fg_rgb)
        l2 = relative_luminance(bg_rgb)
        lighter = max(l1, l2)
        darker = min(l1, l2)
        ratio = (lighter + 0.05) / (darker + 0.05)

        return {
            "ratio": round(ratio, 2),
            "AA_normal": ratio >= 4.5,
            "AA_large": ratio >= 3.0,
            "AAA_normal": ratio >= 7.0,
            "AAA_large": ratio >= 4.5,
        }
    except Exception as e:
        return {"error": str(e)}


def check_css_anti_patterns(css_content: str) -> list:
    """
    Check CSS for common anti-patterns.
    """
    issues = []

    # Check for transition: all
    if re.search(r'transition:\s*all', css_content):
        issues.append({
            "severity": "HIGH",
            "issue": "transition: all detected",
            "fix": "Specify exact properties: transition: transform 200ms ease-out, opacity 200ms ease"
        })

    # Check for animating layout properties
    layout_props = ['width', 'height', 'top', 'left', 'right', 'bottom', 'padding', 'margin']
    for prop in layout_props:
        pattern = rf'transition:\s*[^;]*\b{prop}\b'
        if re.search(pattern, css_content):
            issues.append({
                "severity": "HIGH",
                "issue": f"Animating layout property: {prop}",
                "fix": f"Use transform instead of {prop}. Animating {prop} triggers layout reflow."
            })

    # Check for scale(0) animation start
    if re.search(r'scale\(0\)', css_content):
        issues.append({
            "severity": "MEDIUM",
            "issue": "scale(0) detected in animation start state",
            "fix": "Use scale(0.95) or scale(0.9) — nothing in the real world appears from nothing"
        })

    # Check for missing will-change
    if 'animation' in css_content and 'will-change' not in css_content:
        issues.append({
            "severity": "LOW",
            "issue": "Animation without will-change hint",
            "fix": "Consider will-change: transform, opacity for complex animations. Remove after animation completes."
        })

    # Check for pure black text
    if re.search(r'color:\s*#000000|color:\s*black\b', css_content):
        issues.append({
            "severity": "LOW",
            "issue": "Pure black (#000000) text detected",
            "fix": "Use #111827 or #0F172A for softer, more readable dark text"
        })

    # Check for pure white background
    if re.search(r'background(-color)?:\s*#ffffff|background(-color)?:\s*white\b', css_content, re.IGNORECASE):
        issues.append({
            "severity": "LOW",
            "issue": "Pure white (#FFFFFF) background detected",
            "fix": "Consider #FAFAFA or #F9FAFB for softer backgrounds. Pure white can cause eye strain."
        })

    return issues


def check_html_anti_patterns(html_content: str) -> list:
    """
    Check HTML for common UX anti-patterns.
    """
    issues = []

    # Check for form inputs without labels
    inputs = re.findall(r'<input[^>]*>', html_content)
    labels = re.findall(r'<label[^>]*>', html_content)
    if len(inputs) > len(labels):
        issues.append({
            "severity": "HIGH",
            "issue": f"Found {len(inputs)} inputs but only {len(labels)} labels",
            "fix": "Every form input needs an associated <label> element. Placeholder is not a label."
        })

    # Check for images without alt
    imgs_without_alt = re.findall(r'<img(?![^>]*alt=)[^>]*>', html_content)
    if imgs_without_alt:
        issues.append({
            "severity": "HIGH",
            "issue": f"{len(imgs_without_alt)} images missing alt attribute",
            "fix": "Add alt='description' for meaningful images, alt='' for decorative images"
        })

    # Check for buttons with generic text
    bad_buttons = re.findall(r'<button[^>]*>\s*(Submit|Click Here|Click|Next)\s*</button>', html_content, re.IGNORECASE)
    if bad_buttons:
        issues.append({
            "severity": "MEDIUM",
            "issue": f"Generic button text detected: {bad_buttons}",
            "fix": "Use outcome-oriented copy: 'Get My Report', 'Start Free Trial', 'Schedule a Call'"
        })

    # Check for outline: none without replacement
    if 'outline: none' in html_content or 'outline:none' in html_content:
        if 'focus' in html_content and 'outline' in html_content:
            # Might have a replacement
            pass
        else:
            issues.append({
                "severity": "HIGH",
                "issue": "outline: none detected without visible focus replacement",
                "fix": "Never remove focus outline without replacing with a custom focus ring. Keyboard users need this."
            })

    return issues


def run_checklist() -> dict:
    """
    Interactive pre-delivery checklist.
    Returns pass/fail status for each item.
    """
    checklist = {
        "Visual": [
            "Single primary CTA with highest visual weight",
            "Maximum 3 typeface families",
            "Color hierarchy: 60% dominant, 30% secondary, 10% accent",
            "No more than 3 levels of visual hierarchy per section",
            "Sufficient whitespace between sections (40px+ between major sections)",
        ],
        "UX": [
            "Value proposition clear above fold without scrolling",
            "Social proof adjacent to primary CTA",
            "Every form input has a visible label",
            "Error states designed for all form inputs",
            "Empty states designed for all dynamic content areas",
            "Loading states for all async operations",
        ],
        "Mobile": [
            "Primary CTA accessible without scrolling on mobile viewport",
            "Tap targets minimum 44px",
            "No hover-only interactions",
            "Font size minimum 14px on mobile",
            "Line length maximum 65 characters on mobile",
        ],
        "Accessibility": [
            "Color contrast WCAG AA (4.5:1 normal text, 3:1 large text)",
            "Focus states visible and styled",
            "Alt text on all meaningful images",
            "prefers-reduced-motion implemented for animations",
            "Tab order follows visual reading order",
        ],
        "Performance": [
            "Images optimized (WebP/AVIF, appropriate resolution)",
            "No transition: all in CSS",
            "Layout properties not animated (width, height, top, left)",
            "Will-change only on actively-animating elements",
            "Fonts loaded via font-display: swap",
        ],
        "Conversion": [
            "CTA copy is outcome-oriented (not 'Submit')",
            "Trust signals near risk points (forms, pricing)",
            "Price/key metric visually dominant",
            "Single clear next step per section",
            "No false scarcity or manipulative urgency",
        ]
    }

    results = {}
    total_checks = sum(len(items) for items in checklist.values())
    passed = 0

    print("\n" + "="*60)
    print("UI UX PRO MAX — PRE-DELIVERY QUALITY CHECK")
    print("="*60 + "\n")

    for category, items in checklist.items():
        print(f"\n📋 {category.upper()}")
        print("-" * 40)
        category_results = []
        for item in items:
            # In production: would check against actual code
            # For now: returns checklist for manual verification
            category_results.append({"check": item, "status": "MANUAL_VERIFY"})
            print(f"  ☐ {item}")

        results[category] = category_results

    print("\n" + "="*60)
    print("CONTRAST CHECK UTILITY")
    print("="*60)
    print("\nCommon combinations to verify:")

    common_pairs = [
        ("#111827", "#FFFFFF", "Dark text on white"),
        ("#6B7280", "#FFFFFF", "Muted text on white"),
        ("#FFFFFF", "#C2512B", "White text on terracotta CTA"),
        ("#FAFAF7", "#3D3D3D", "Warm white text on slate"),
        ("#FFFFFF", "#2563EB", "White on blue CTA button"),
    ]

    for fg, bg, label in common_pairs:
        result = check_contrast(fg, bg)
        if "error" not in result:
            aa_status = "✅ AA" if result["AA_normal"] else "❌ FAIL AA"
            aaa_status = "✅ AAA" if result["AAA_normal"] else "⚠️ Below AAA"
            print(f"  {label}: {result['ratio']}:1 — {aa_status} | {aaa_status}")

    print("\n" + "="*60)
    print("MOTION AUDIT CHECKLIST")
    print("="*60)
    motion_checks = [
        "All animations use transform and opacity only",
        "Exit animations are 60-70% duration of entry",
        "No animation on keyboard-triggered actions",
        "prefers-reduced-motion media query implemented",
        "Stagger delays between 30-80ms per item",
        "No transition: all in codebase",
        "Easing matches context (ease-out for entrances, ease-in for exits)",
    ]
    for check in motion_checks:
        print(f"  ☐ {check}")

    print("\n" + "="*60)
    print("ANTI-PATTERN QUICK SCAN")
    print("="*60)
    antipatterns = [
        "No 'Submit' button copy",
        "No placeholder-only form labels",
        "No color-only error indicators",
        "No hover-only interactions",
        "No auto-play audio/video with sound",
        "No multiple equal-weight competing CTAs",
        "No transition: all in CSS",
        "No animating layout properties (width/height/top/left)",
        "No outline: none without replacement",
        "No pure black (#000000) or pure white (#FFFFFF) text",
    ]
    for item in antipatterns:
        print(f"  ☐ {item}")

    print("\n" + "="*60)
    print("✅ Complete checklist before delivering any UI work.")
    print("="*60 + "\n")

    return results


def check_specific(args):
    """Handle specific check commands."""
    if len(args) < 2:
        return

    command = args[1]

    if command == "contrast" and len(args) == 4:
        fg = args[2]
        bg = args[3]
        result = check_contrast(fg, bg)
        if "error" not in result:
            print(f"\nContrast check: {fg} on {bg}")
            print(f"Ratio: {result['ratio']}:1")
            print(f"AA Normal (4.5:1): {'✅ PASS' if result['AA_normal'] else '❌ FAIL'}")
            print(f"AA Large (3:1):   {'✅ PASS' if result['AA_large'] else '❌ FAIL'}")
            print(f"AAA Normal (7:1): {'✅ PASS' if result['AAA_normal'] else '❌ FAIL'}")
        else:
            print(f"Error: {result['error']}")

    elif command == "css" and len(args) == 3:
        try:
            with open(args[2], 'r') as f:
                css_content = f.read()
            issues = check_css_anti_patterns(css_content)
            if issues:
                print(f"\nFound {len(issues)} CSS issues:")
                for issue in issues:
                    print(f"\n  [{issue['severity']}] {issue['issue']}")
                    print(f"  Fix: {issue['fix']}")
            else:
                print("\n✅ No CSS anti-patterns detected.")
        except FileNotFoundError:
            print(f"File not found: {args[2]}")

    elif command == "html" and len(args) == 3:
        try:
            with open(args[2], 'r') as f:
                html_content = f.read()
            issues = check_html_anti_patterns(html_content)
            if issues:
                print(f"\nFound {len(issues)} HTML/UX issues:")
                for issue in issues:
                    print(f"\n  [{issue['severity']}] {issue['issue']}")
                    print(f"  Fix: {issue['fix']}")
            else:
                print("\n✅ No HTML anti-patterns detected.")
        except FileNotFoundError:
            print(f"File not found: {args[2]}")

    else:
        print_usage()


def print_usage():
    print("""
UI UX Pro Max — Pre-Delivery Check

Usage:
  python pre-delivery-check.py                    # Run full checklist
  python pre-delivery-check.py contrast #FG #BG   # Check contrast ratio
  python pre-delivery-check.py css path/to/file.css  # Check CSS anti-patterns
  python pre-delivery-check.py html path/to/file.html # Check HTML anti-patterns

Examples:
  python pre-delivery-check.py contrast #FFFFFF #C2512B
  python pre-delivery-check.py css src/styles/main.css
  python pre-delivery-check.py html src/index.html
    """)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        run_checklist()
    elif sys.argv[1] in ['--help', '-h', 'help']:
        print_usage()
    else:
        check_specific(sys.argv)
