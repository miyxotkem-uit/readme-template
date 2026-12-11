#!/usr/bin/env python3
"""Generate the README banner (assets/banner.svg). Standard library only.

Example:
  python tools/make_banner.py --code SE999 --title "My Project" \
      --tagline "One line about what it does" --chips ".NET 9" "WPF" "SQL Server" \
      --accent "#60a5fa" --motif cards
"""
import math, os, sys
from xml.sax.saxutils import escape

FONT = "Segoe UI, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
W, H = 1200, 320

def chips(items, accent, x=64, y=244):
    out = []
    for t in items:
        w = int(len(t) * 8.4) + 28
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="32" rx="16" fill="#111827" stroke="#273244"/>'
                   f'<text x="{x + w / 2}" y="{y + 21}" text-anchor="middle" font-size="14" fill="#c9d1d9">{escape(t)}</text>')
        x += w + 10
    return "".join(out)

def motif_nodes(a):  # microservices: gateway + 7 services
    cx, cy, r = 965, 160, 112
    pts = [(cx + r * math.cos(math.radians(-90 + i * 360 / 7)), cy + r * math.sin(math.radians(-90 + i * 360 / 7))) for i in range(7)]
    s = "".join(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{a}" stroke-opacity=".35" stroke-width="2"/>' for x, y in pts)
    s += "".join(f'<line x1="{pts[i][0]:.1f}" y1="{pts[i][1]:.1f}" x2="{pts[(i + 1) % 7][0]:.1f}" y2="{pts[(i + 1) % 7][1]:.1f}" stroke="#273244" stroke-width="1.5" stroke-dasharray="4 6"/>' for i in range(7))
    s += "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="#0b0f17" stroke="{a}" stroke-width="2.5"/>' for x, y in pts)
    s += f'<rect x="{cx - 26}" y="{cy - 26}" width="52" height="52" rx="14" fill="{a}"/><path d="M{cx - 10} {cy - 8}h20M{cx - 10} {cy}h20M{cx - 10} {cy + 8}h20" stroke="#0b0f17" stroke-width="3" stroke-linecap="round"/>'
    return s

def motif_seats(a):  # cinema: screen + seat map
    s = f'<path d="M800 78 Q 965 52 1130 78" fill="none" stroke="{a}" stroke-width="4" stroke-linecap="round"/>'
    taken = {(1, 3), (1, 4), (2, 6), (3, 2), (3, 3), (3, 4), (4, 7), (5, 5), (5, 6)}
    for row in range(6):
        for col in range(10):
            x, y = 806 + col * 32 + (16 if col >= 5 else 0) - 8, 104 + row * 30
            fill = a if (row, col) in taken else "#1c2431"
            s += f'<rect x="{x}" y="{y}" width="24" height="20" rx="6" fill="{fill}"/>'
    return s

def motif_chat(a, b):  # chat bubbles + call waves
    s = f'<rect x="800" y="70" width="230" height="64" rx="20" fill="#1c2431"/><path d="M826 134 l-6 22 l26 -22z" fill="#1c2431"/>'
    s += '<rect x="826" y="94" width="140" height="10" rx="5" fill="#3a4658"/><rect x="826" y="112" width="90" height="8" rx="4" fill="#2c3646"/>'
    s += f'<rect x="900" y="170" width="200" height="56" rx="20" fill="{a}"/><path d="M1076 226 l8 20 l-30 -20z" fill="{a}"/>'
    s += '<rect x="924" y="190" width="120" height="9" rx="4.5" fill="#ffffff" fill-opacity=".85"/><rect x="924" y="206" width="70" height="7" rx="3.5" fill="#ffffff" fill-opacity=".55"/>'
    for i, r in enumerate((26, 44, 62)):
        s += f'<path d="M{1090 - r * .7:.1f} {118 - r * .7:.1f} A {r} {r} 0 0 1 {1090 + r * .7:.1f} {118 - r * .7:.1f}" fill="none" stroke="{b}" stroke-opacity="{1 - i * .3:.1f}" stroke-width="4" stroke-linecap="round" transform="rotate(45 1090 118)"/>'
    s += f'<circle cx="1090" cy="118" r="8" fill="{b}"/>'
    return s

def motif_cards(a):  # e-learning: stacked exam cards with a check
    s = '<rect x="860" y="66" width="250" height="170" rx="18" fill="#141b26" stroke="#273244" transform="rotate(6 985 151)"/>'
    s += '<rect x="830" y="76" width="250" height="170" rx="18" fill="#1a2230" stroke="#2d394b"/>'
    for i in range(3):
        y = 112 + i * 40
        done = i < 2
        s += f'<circle cx="864" cy="{y}" r="11" fill="{a if done else "none"}" stroke="{a}" stroke-width="2.5"/>'
        if done:
            s += f'<path d="M858 {y} l4 4 l8 -8" fill="none" stroke="#0b0f17" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
        s += f'<rect x="888" y="{y - 6}" width="{150 - i * 30}" height="12" rx="6" fill="#3a4658"/>'
    s += f'<rect x="1000" y="214" width="64" height="20" rx="10" fill="{a}" fill-opacity=".2"/><text x="1032" y="228" text-anchor="middle" font-size="12" font-weight="700" fill="{a}">9.5</text>'
    return s

def motif_code(a):  # generic: editor window with code lines
    s = '<rect x="810" y="62" width="320" height="196" rx="16" fill="#141b26" stroke="#273244"/>'
    s += "".join(f'<circle cx="{836 + i * 18}" cy="86" r="5" fill="{c}"/>' for i, c in enumerate(("#f87171", "#fbbf24", "#34d399")))
    rows = [(0, 120, a), (1, 170, "#3a4658"), (1, 90, "#2c3646"), (2, 140, "#3a4658"), (1, 60, a), (0, 100, "#2c3646")]
    for i, (indent, w, c) in enumerate(rows):
        s += f'<rect x="{836 + indent * 24}" y="{112 + i * 22}" width="{w}" height="10" rx="5" fill="{c}"/>'
    return s

def motif_calendar(a):  # bookings: month grid with non-overlapping stays + house badge
    s = '<rect x="820" y="58" width="310" height="204" rx="16" fill="#141b26" stroke="#273244"/>'
    s += '<rect x="844" y="80" width="96" height="12" rx="6" fill="#3a4658"/>'
    s += "".join(f'<rect x="{839 + c * 40 + 8}" y="108" width="16" height="6" rx="3" fill="#2c3646"/>' for c in range(7))
    for r in range(4):
        for c in range(7):
            s += f'<rect x="{839 + c * 40}" y="{126 + r * 32}" width="32" height="24" rx="6" fill="#1c2431"/>'
    def stay(r, c0, c1, fill, op):  # one pill from check-in cell to check-out cell
        x, y = 839 + c0 * 40, 126 + r * 32
        return (f'<rect x="{x}" y="{y}" width="{(c1 - c0) * 40 + 32}" height="24" rx="12" fill="{fill}" fill-opacity="{op}"/>'
                f'<circle cx="{x + 12}" cy="{y + 12}" r="4" fill="#0b0f17" fill-opacity="{op}"/>')
    s += stay(1, 1, 4, a, 1) + stay(1, 5, 6, a, .45) + stay(2, 0, 2, a, .45) + stay(3, 3, 5, a, 1)
    s += f'<circle cx="1122" cy="66" r="28" fill="{a}"/>'
    s += '<path d="M1108 68 L1122 55 L1136 68 M1112 66 V80 H1132 V66" fill="none" stroke="#0b0f17" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
    s += '<rect x="1119" y="71" width="6" height="9" rx="1.5" fill="#0b0f17"/>'
    return s

MOTIFS = {"code": motif_code, "nodes": motif_nodes, "cards": motif_cards, "seats": motif_seats, "calendar": motif_calendar,
          "chat": lambda a: motif_chat(a, "#22d3ee"), "none": lambda a: ""}


def render(code, title, tagline, chip_list, accent, motif):
    a = accent
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(title)} — {escape(tagline)}">
<defs><radialGradient id="g" cx="80%" cy="50%" r="55%"><stop offset="0" stop-color="{a}" stop-opacity=".22"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient></defs>
<g font-family="{FONT}">
<rect width="{W}" height="{H}" rx="20" fill="#0b0f17"/>
<rect width="{W}" height="{H}" rx="20" fill="url(#g)"/>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="19.5" fill="none" stroke="#1f2937"/>
<text x="64" y="88" font-size="16" font-weight="600" letter-spacing="3" fill="{a}">UIT · {escape(code)}</text>
<text x="62" y="156" font-size="54" font-weight="700" fill="#f8fafc">{escape(title)}</text>
<text x="64" y="200" font-size="22" fill="#94a3b8">{escape(tagline)}</text>
{chips(chip_list, a)}
{MOTIFS[motif](a)}
</g>
</svg>
'''


if __name__ == "__main__":
    import argparse, re
    p = argparse.ArgumentParser(description="Generate assets/banner.svg for a README.")
    p.add_argument("--code", required=True, help="course code, e.g. SE104")
    p.add_argument("--title", required=True, help="project name (keep it under ~22 characters)")
    p.add_argument("--tagline", required=True, help="one short line (under ~55 characters)")
    p.add_argument("--chips", nargs="*", default=[], help="3-5 main technologies")
    p.add_argument("--accent", default="#60a5fa", help="accent colour as #rrggbb")
    p.add_argument("--motif", choices=sorted(MOTIFS), default="code", help="illustration on the right")
    p.add_argument("-o", "--out", default="assets/banner.svg")
    args = p.parse_args()
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", args.accent):
        p.error("--accent must look like #60a5fa")
    if len(args.title) > 24 or len(args.tagline) > 60:
        print("warning: long title/tagline may overlap the illustration", file=sys.stderr)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    open(args.out, "w", encoding="utf-8").write(render(args.code, args.title, args.tagline, args.chips, args.accent, args.motif))
    print("wrote", args.out)
