#!/usr/bin/env python3
"""Generate the README's SVG assets in light and dark variants.

Run:  python scripts/make_assets.py
Out:  docs/assets/{banner,loops,system-map}-{light,dark}.svg

These are committed. Regenerate and commit whenever the roadmap or the
current phase changes -- the banner rail and the system map both encode
real project state.
"""

from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs" / "assets"

SANS = "ui-sans-serif,-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'Cascadia Mono',Menlo,Consolas,'Liberation Mono',monospace"

THEMES = {
    "light": dict(bg="#FFFFFF", ink="#12161C", mid="#5B6572", mute="#8A929C",
                  line="#12161C", accent="#C2410C", faint="#12161C"),
    "dark":  dict(bg="#0D1117", ink="#E9EEF4", mid="#9BA6B2", mute="#6E7781",
                  line="#E9EEF4", accent="#FB923C", faint="#E9EEF4"),
}

PHASES = ["architecture", "n8n", "python rag", "framework", "agent", "second brain",
          "recommend", "build", "evaluate", "fine-tune", "production"]
CURRENT = 0


def head(w, h, title):
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}" role="img" aria-label="{title}">\n'
            f'<title>{title}</title>\n')


# ---------------------------------------------------------------- banner

def banner(t):
    W, H = 1200, 330
    s = [head(W, H, "Personal Research Intelligence")]
    s.append(f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>')
    s.append(f'<rect x="0" y="0" width="5" height="{H}" fill="{t["accent"]}"/>')

    s.append(f'<text x="64" y="104" font-family="{SANS}" font-size="43" font-weight="640" '
             f'letter-spacing="5.6" fill="{t["ink"]}">PERSONAL RESEARCH INTELLIGENCE</text>')
    s.append(f'<text x="66" y="142" font-family="{SANS}" font-size="18" '
             f'fill="{t["mid"]}">A research second brain, built ten times over.</text>')

    s.append(f'<line x1="64" y1="184" x2="1136" y2="184" stroke="{t["line"]}" '
             f'stroke-opacity="0.14" stroke-width="1"/>')
    s.append(f'<text x="64" y="214" font-family="{MONO}" font-size="10.5" letter-spacing="2.4" '
             f'fill="{t["mute"]}">ROADMAP</text>')

    x0, bw, gap = 64, 88, 10
    for i in range(11):
        x = x0 + i * (bw + gap)
        on = i <= CURRENT
        op = "" if on else ' fill-opacity="0.13"'
        s.append(f'<rect x="{x}" y="228" width="{bw}" height="7" rx="3.5" '
                 f'fill="{t["accent"] if on else t["faint"]}"{op}/>')
        cx = x + bw / 2
        s.append(f'<text x="{cx}" y="256" text-anchor="middle" font-family="{MONO}" '
                 f'font-size="11" fill="{t["accent"] if on else t["mute"]}">{i:02d}</text>')
        lop = "" if on else ' fill-opacity="0.75"'
        s.append(f'<text x="{cx}" y="272" text-anchor="middle" font-family="{MONO}" '
                 f'font-size="8.5" letter-spacing="0.3" fill="{t["mute"]}"{lop}>{PHASES[i]}</text>')

    s.append(f'<line x1="64" y1="294" x2="1136" y2="294" stroke="{t["line"]}" '
             f'stroke-opacity="0.08" stroke-width="1"/>')
    s.append(f'<text x="64" y="316" font-family="{MONO}" font-size="11.5" letter-spacing="0.6" '
             f'fill="{t["mid"]}">research → knowledge → recommendation → build</text>')
    s.append(f'<text x="1136" y="316" text-anchor="end" font-family="{MONO}" font-size="11.5" '
             f'letter-spacing="0.6" fill="{t["mute"]}">MIT  ·  self-hosted  ·  $0–10 / mo</text>')
    s.append("</svg>\n")
    return "\n".join(s)


# ----------------------------------------------------------------- loops

def box(t, x, y, w, h, label, sub, accent=False):
    stroke = t["accent"] if accent else t["line"]
    op = "1" if accent else "0.28"
    sw = "1.6" if accent else "1"
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="none" '
         f'stroke="{stroke}" stroke-opacity="{op}" stroke-width="{sw}"/>']
    cx = x + w / 2
    ty = y + h / 2 + (-4 if sub else 5)
    o.append(f'<text x="{cx}" y="{ty}" text-anchor="middle" font-family="{MONO}" font-size="12.5" '
             f'letter-spacing="1.6" fill="{t["accent"] if accent else t["ink"]}">{label}</text>')
    if sub:
        o.append(f'<text x="{cx}" y="{ty + 19}" text-anchor="middle" font-family="{SANS}" '
                 f'font-size="11.5" fill="{t["mute"]}">{sub}</text>')
    return o


def loops(t):
    W, H = 1200, 400
    s = [head(W, H, "The four loops")]
    s.append(f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>')
    s.append(f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
             f'markerHeight="7" orient="auto-start-reverse">'
             f'<path d="M0,0 L10,5 L0,10 z" fill="{t["mid"]}"/></marker>'
             f'<marker id="b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
             f'markerHeight="7" orient="auto-start-reverse">'
             f'<path d="M0,0 L10,5 L0,10 z" fill="{t["accent"]}"/></marker></defs>')

    ar = (f'stroke="{t["mid"]}" stroke-opacity="0.55" stroke-width="1.3" fill="none" '
          f'marker-end="url(#a)"')
    arA = (f'stroke="{t["accent"]}" stroke-opacity="0.85" stroke-width="1.3" fill="none" '
           f'marker-end="url(#b)"')

    s += box(t, 52, 168, 168, 66, "WORLD", "papers · web · code")
    s += box(t, 284, 168, 168, 66, "RESEARCH", "find · read · analyse")
    s += box(t, 516, 146, 208, 110, "KNOWLEDGE", "extract · verify · connect", accent=True)
    s += box(t, 800, 92, 200, 60, "RECOMMEND", None)
    s += box(t, 800, 171, 200, 60, "YOU", None)
    s += box(t, 800, 250, 200, 60, "BUILD", None)

    s.append(f'<path d="M220 201 H278" {ar}/>')
    s.append(f'<path d="M452 201 H510" {ar}/>')
    s.append(f'<path d="M724 190 C762 190, 762 122, 794 122" {ar}/>')
    s.append(f'<path d="M724 201 H794" {ar}/>')
    s.append(f'<path d="M724 212 C762 212, 762 280, 794 280" {ar}/>')

    s.append(f'<path d="M900 86 C900 38, 660 30, 618 140" {arA}/>')
    s.append(f'<path d="M900 316 C900 364, 660 372, 618 262" {arA}/>')

    s.append(f'<text x="756" y="26" text-anchor="middle" font-family="{MONO}" font-size="10.5" '
             f'letter-spacing="1.2" fill="{t["accent"]}">what you react to sharpens it</text>')
    s.append(f'<text x="756" y="390" text-anchor="middle" font-family="{MONO}" font-size="10.5" '
             f'letter-spacing="1.2" fill="{t["accent"]}">results become new knowledge</text>')
    s.append(f'<text x="52" y="34" font-family="{MONO}" font-size="10.5" letter-spacing="2.4" '
             f'fill="{t["mute"]}">THE FOUR LOOPS</text>')
    s.append("</svg>\n")
    return "\n".join(s)


# ------------------------------------------------------------ system map

ROWS = [
    ("orchestration",   {1: "n", 2: "r", 3: "r", 4: "r", 10: "r"}),
    ("sources",         {1: "n", 6: "r"}),
    ("document parsing", {2: "n", 5: "r"}),
    ("chunk + embed",   {1: "n", 2: "r"}),
    ("retrieval",       {1: "n", 2: "r", 3: "r"}),
    ("reranking",       {2: "n"}),
    ("vector store",    {1: "n"}),
    ("structured store", {1: "n", 5: "r", 10: "r"}),
    ("knowledge model", {5: "n"}),
    ("provenance + trust", {5: "n"}),
    ("human interface", {5: "n"}),
    ("recommendation",  {6: "n"}),
    ("build bridge",    {7: "n"}),
    ("model routing",   {2: "n"}),
    ("evaluation",      {2: "n", 8: "r"}),
    ("observability",   {4: "n", 10: "r"}),
    ("fine-tuned model", {9: "n"}),
    ("delivery",        {1: "n", 6: "r"}),
    ("deployment",      {10: "n"}),
]


def system_map(t):
    LX, X0, CW, RH = 60, 258, 82, 25
    top = 96
    W = 1200
    H = top + len(ROWS) * RH + 74
    s = [head(W, H, "What each phase rebuilds")]
    s.append(f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>')

    s.append(f'<text x="{LX}" y="34" font-family="{MONO}" font-size="10.5" letter-spacing="2.4" '
             f'fill="{t["mute"]}">WHAT EACH PHASE REBUILDS</text>')
    s.append(f'<text x="{LX}" y="60" font-family="{SANS}" font-size="15" fill="{t["mid"]}">'
             f'One system. Every column is the same product, re-implemented.</text>')

    for i in range(11):
        cx = X0 + i * CW + CW / 2
        s.append(f'<text x="{cx}" y="{top - 16}" text-anchor="middle" font-family="{MONO}" '
                 f'font-size="11.5" fill="{t["accent"] if i == CURRENT else t["mid"]}">{i:02d}</text>')
    s.append(f'<line x1="{LX}" y1="{top - 6}" x2="{X0 + 11 * CW}" y2="{top - 6}" '
             f'stroke="{t["line"]}" stroke-opacity="0.16"/>')

    for r, (name, marks) in enumerate(ROWS):
        y = top + r * RH
        if r % 2 == 0:
            s.append(f'<rect x="{LX}" y="{y}" width="{X0 + 11 * CW - LX}" height="{RH}" '
                     f'fill="{t["faint"]}" fill-opacity="0.035"/>')
        s.append(f'<text x="{LX}" y="{y + 17}" font-family="{MONO}" font-size="11.5" '
                 f'fill="{t["mid"]}">{name}</text>')

        first = min(marks) if marks else None
        if first is not None:
            x1 = X0 + first * CW + CW / 2
            x2 = X0 + 10 * CW + CW / 2
            s.append(f'<line x1="{x1}" y1="{y + 12.5}" x2="{x2}" y2="{y + 12.5}" '
                     f'stroke="{t["line"]}" stroke-opacity="0.20" stroke-width="1"/>')
        for i in range(11):
            cx = X0 + i * CW + CW / 2
            cy = y + 12.5
            m = marks.get(i)
            if m == "n":
                s.append(f'<rect x="{cx - 7}" y="{cy - 7}" width="14" height="14" rx="2.5" '
                         f'fill="{t["accent"]}"/>')
            elif m == "r":
                s.append(f'<rect x="{cx - 7}" y="{cy - 7}" width="14" height="14" rx="2.5" '
                         f'fill="none" stroke="{t["accent"]}" stroke-width="1.8"/>')
            elif first is not None and i > first:
                s.append(f'<circle cx="{cx}" cy="{cy}" r="2.6" fill="{t["line"]}" '
                         f'fill-opacity="0.30"/>')

    ly = top + len(ROWS) * RH + 34
    s.append(f'<line x1="{LX}" y1="{ly - 20}" x2="{X0 + 11 * CW}" y2="{ly - 20}" '
             f'stroke="{t["line"]}" stroke-opacity="0.16"/>')
    items = [("fill", "introduced here"), ("stroke", "rebuilt here"), ("dot", "carried unchanged")]
    x = LX
    for kind, label in items:
        if kind == "fill":
            s.append(f'<rect x="{x}" y="{ly - 8}" width="12" height="12" rx="2.5" fill="{t["accent"]}"/>')
        elif kind == "stroke":
            s.append(f'<rect x="{x}" y="{ly - 8}" width="12" height="12" rx="2.5" fill="none" '
                     f'stroke="{t["accent"]}" stroke-width="1.8"/>')
        else:
            s.append(f'<circle cx="{x + 6}" cy="{ly - 2}" r="2.6" fill="{t["line"]}" fill-opacity="0.30"/>')
        s.append(f'<text x="{x + 22}" y="{ly + 2}" font-family="{MONO}" font-size="11" '
                 f'fill="{t["mute"]}">{label}</text>')
        x += 40 + len(label) * 7.2
    s.append("</svg>\n")
    return "\n".join(s)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in (("banner", banner), ("loops", loops), ("system-map", system_map)):
        for variant, t in THEMES.items():
            p = OUT / f"{name}-{variant}.svg"
            p.write_text(fn(t), encoding="utf-8", newline="\n")
            print("wrote", p.relative_to(OUT.parent.parent))


if __name__ == "__main__":
    main()
