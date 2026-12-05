#!/usr/bin/env python3
"""Generates the profile SVG images (dark + light) into ../assets.

Edit the DATA section below, run `python scripts/generate.py`, commit the result.
"""
import math
from pathlib import Path

# ----------------------------------------------------------------- DATA ----
NAME = "Sliman Khan"
ROLE = "Android | iOS | Flutter Developer"
STACK_LINE = "Kotlin  ·  Java  ·  Dart  ·  Firebase"
PLACE = "Khost, Afghanistan"
WORK = "Nibras Creative"

SKILLS = {  # rated 1-10
    "Android": 9, "iOS": 8, "Flutter": 9, "UI Design": 9,
    "Firebase": 8, "APIs": 8, "Database": 8,
}
LANGS = {  # rated 1-10  (Kotlin = assumed 8, edit if needed)
    "Dart": 9, "Kotlin": 8, "Java": 8,
}
STATS = [  # (big number, label)
    ("3", "Projects"),
    ("3", "Platforms"),
    ("7", "Skills"),
    ("9/10", "Top rating"),
]

# --------------------------------------------------------------- THEMES ----
THEMES = {
    "dark": dict(bg="#0D1117", panel="#161B22", border="#30363D", text="#E6EDF3",
                 muted="#8B949E", accent="#FF6A1A", accent2="#E8300A", glow="#FF4D00",
                 glow_op="0.30"),
    "light": dict(bg="#FFFFFF", panel="#FFF6F0", border="#F3D3C2", text="#1F2328",
                  muted="#6A737D", accent="#E8590C", accent2="#C92A00", glow="#FF7A33",
                  glow_op="0.22"),
}
FONT = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
OUT = Path(__file__).resolve().parent.parent / "assets"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def wrap(w, h, body, defs="", style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" font-family="{FONT}">'
            f'<defs>{defs}</defs><style>{style}</style>{body}</svg>')


# --------------------------------------------------------------- BANNER ----
def banner(t):
    w, h = 1200, 320
    defs = f'''
    <radialGradient id="glow" cx="0.82" cy="0.5" r="0.7">
      <stop offset="0" stop-color="{t['glow']}" stop-opacity="{t['glow_op']}"/>
      <stop offset="1" stop-color="{t['glow']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="bar" x1="0" x2="1">
      <stop offset="0" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent2']}"/>
    </linearGradient>
    <clipPath id="r"><rect x="0" y="0" width="{w}" height="{h}" rx="18"/></clipPath>'''
    style = f'''
    .fade{{opacity:0;animation:in .7s ease forwards}}
    .d1{{animation-delay:.2s}} .d2{{animation-delay:.7s}} .d3{{animation-delay:1.2s}} .d4{{animation-delay:1.7s}}
    .cur{{animation:blink 1s steps(2,start) infinite}}
    @keyframes in{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:none}}}}
    @keyframes blink{{to{{visibility:hidden}}}}'''
    body = f'''
    <g clip-path="url(#r)">
      <rect width="{w}" height="{h}" fill="{t['bg']}"/>
      <rect width="{w}" height="{h}" fill="url(#glow)"/>
      <rect x="0" y="0" width="{w}" height="44" fill="{t['panel']}"/>
      <line x1="0" y1="44" x2="{w}" y2="44" stroke="{t['border']}"/>
      <circle cx="28" cy="22" r="6" fill="#FF5F56"/><circle cx="50" cy="22" r="6" fill="#FFBD2E"/>
      <circle cx="72" cy="22" r="6" fill="#27C93F"/>
      <text x="{w/2}" y="27" text-anchor="middle" font-size="13" fill="{t['muted']}">sliman@khost: ~/profile</text>
      <text class="fade d1" x="60" y="100" font-size="18" fill="{t['muted']}"><tspan fill="{t['accent']}">$</tspan> whoami</text>
      <text class="fade d2" x="60" y="172" font-size="64" font-weight="700" fill="{t['text']}">{esc(NAME)}</text>
      <rect class="fade d2" x="60" y="190" width="150" height="5" rx="2.5" fill="url(#bar)"/>
      <text class="fade d3" x="60" y="236" font-size="26" font-weight="600" fill="{t['accent']}">{esc(ROLE)}</text>
      <text class="fade d4" x="60" y="274" font-size="16" fill="{t['muted']}">{esc(STACK_LINE)}   |   {esc(PLACE)}<tspan class="cur" fill="{t['accent']}"> ▌</tspan></text>
    </g>
    <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="18" fill="none" stroke="{t['border']}"/>'''
    return wrap(w, h, body, defs, style)


# ---------------------------------------------------------------- RADAR ----
def radar(t, title, data):
    w, h = 520, 460
    cx, cy, R = 260, 250, 140
    names, vals = list(data), list(data.values())
    n = len(names)
    ang = [-math.pi / 2 + 2 * math.pi * i / n for i in range(n)]
    pt = lambda a, r: (cx + r * math.cos(a), cy + r * math.sin(a))
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{t["bg"]}" stroke="{t["border"]}"/>',
            f'<text x="{w/2}" y="38" text-anchor="middle" font-size="18" font-weight="700" fill="{t["text"]}">{esc(title)}</text>']
    for lvl in (2, 4, 6, 8, 10):
        pts = " ".join("%.1f,%.1f" % pt(a, R * lvl / 10) for a in ang)
        body.append(f'<polygon points="{pts}" fill="none" stroke="{t["border"]}" stroke-width="1"/>')
    for a in ang:
        x, y = pt(a, R)
        body.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{t["border"]}"/>')
    poly = " ".join("%.1f,%.1f" % pt(a, R * v / 10) for a, v in zip(ang, vals))
    body.append(f'<polygon points="{poly}" fill="{t["accent"]}" fill-opacity="0.28" stroke="{t["accent"]}" stroke-width="2.5" stroke-linejoin="round"/>')
    for a, v, nm in zip(ang, vals, names):
        x, y = pt(a, R * v / 10)
        body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{t["accent"]}" stroke="{t["bg"]}" stroke-width="2"/>')
        lx, ly = pt(a, R + 30)
        c = math.cos(a)
        anchor = "middle" if abs(c) < 0.3 else ("start" if c > 0 else "end")
        body.append(f'<text x="{lx:.1f}" y="{ly - 2:.1f}" text-anchor="{anchor}" font-size="14" font-weight="600" fill="{t["text"]}">{esc(nm)}</text>')
        body.append(f'<text x="{lx:.1f}" y="{ly + 14:.1f}" text-anchor="{anchor}" font-size="12" fill="{t["accent"]}">{v}/10</text>')
    return wrap(w, h, "".join(body))


# ----------------------------------------------------------------- CARDS ----
def langs_card(t):
    w, h = 480, 190
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{t["bg"]}" stroke="{t["border"]}"/>',
            f'<text x="28" y="40" font-size="18" font-weight="700" fill="{t["text"]}">Main languages</text>']
    y = 76
    for nm, v in LANGS.items():
        bw = 270
        body.append(f'<text x="28" y="{y+5}" font-size="14" fill="{t["text"]}">{esc(nm)}</text>')
        body.append(f'<rect x="120" y="{y-8}" width="{bw}" height="16" rx="8" fill="{t["panel"]}" stroke="{t["border"]}"/>')
        body.append(f'<rect x="120" y="{y-8}" width="{bw*v/10:.0f}" height="16" rx="8" fill="{t["accent"]}"/>')
        body.append(f'<text x="{120+bw+14}" y="{y+5}" font-size="13" fill="{t["muted"]}">{v}/10</text>')
        y += 38
    return wrap(w, h, "".join(body))


def stats_card(t):
    w, h = 480, 190
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{t["bg"]}" stroke="{t["border"]}"/>',
            f'<text x="28" y="40" font-size="18" font-weight="700" fill="{t["text"]}">Developer snapshot</text>',
            f'<text x="{w-28}" y="40" text-anchor="end" font-size="12" fill="{t["muted"]}">{esc(WORK)}</text>']
    tw, gap = 97, 10
    x0 = 28
    for i, (num, label) in enumerate(STATS):
        x = x0 + i * (tw + gap)
        body.append(f'<rect x="{x}" y="64" width="{tw}" height="96" rx="12" fill="{t["panel"]}" stroke="{t["border"]}"/>')
        body.append(f'<text x="{x+tw/2}" y="108" text-anchor="middle" font-size="28" font-weight="700" fill="{t["accent"]}">{esc(num)}</text>')
        body.append(f'<text x="{x+tw/2}" y="136" text-anchor="middle" font-size="11" fill="{t["muted"]}">{esc(label)}</text>')
    return wrap(w, h, "".join(body))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for mode, t in THEMES.items():
        (OUT / f"banner-{mode}.svg").write_text(banner(t), encoding="utf-8")
        (OUT / f"radar-{mode}.svg").write_text(radar(t, "Skill radar", SKILLS), encoding="utf-8")
        (OUT / f"langs-{mode}.svg").write_text(langs_card(t), encoding="utf-8")
        (OUT / f"stats-{mode}.svg").write_text(stats_card(t), encoding="utf-8")
    print("done:", sorted(p.name for p in OUT.glob("*.svg")))
