#!/usr/bin/env python3
"""Generate every SVG in the README, in light and dark variants.

Run:  python scripts/make_assets.py
Out:  docs/assets/*-{light,dark}.svg

Designed at 1000px wide to match GitHub's content column, so the artwork
renders close to 1:1 and the type stays crisp. All figures share one visual
language: hairline boxes, monospace labels, a single accent colour.

The banner rail and the system map encode real project state -- bump CURRENT
and regenerate when a phase completes.
"""

from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs" / "assets"
W = 1000
PAD = 26

SANS = "ui-sans-serif,-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'Cascadia Mono',Menlo,Consolas,'Liberation Mono',monospace"

THEMES = {
    "light": dict(bg="#FFFFFF", ink="#12161C", mid="#4E5864", mute="#7B8592",
                  rule="#12161C", accent="#C2410C", soft="#C2410C"),
    "dark":  dict(bg="#0D1117", ink="#E9EEF4", mid="#A6B1BD", mute="#7D8894",
                  rule="#E9EEF4", accent="#FB923C", soft="#FB923C"),
}

PHASES = ["architecture", "n8n", "python rag", "framework", "agent", "second brain",
          "recommend", "build", "evaluate", "fine-tune", "production"]
CURRENT = 0


# --------------------------------------------------------------- primitives

def head(h, title):
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" '
            f'width="{W}" height="{h}" role="img" aria-label="{title}">\n<title>{title}</title>')


def defs(t):
    return (f'<defs>'
            f'<marker id="ar" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" '
            f'markerHeight="6.5" orient="auto-start-reverse">'
            f'<path d="M0,1 L9,5 L0,9 z" fill="{t["mid"]}" fill-opacity="0.75"/></marker>'
            f'<marker id="aa" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" '
            f'markerHeight="6.5" orient="auto-start-reverse">'
            f'<path d="M0,1 L9,5 L0,9 z" fill="{t["accent"]}"/></marker>'
            f'</defs>')


def bg(t, h):
    return f'<rect width="{W}" height="{h}" fill="{t["bg"]}"/>'


def eyebrow(t, text, y=30, x=PAD):
    return (f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="10.5" letter-spacing="2.2" '
            f'fill="{t["mute"]}">{text.upper()}</text>')


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def nbox(t, x, y, w, h, label, sub=None, accent=False, dashed=False):
    stroke = t["accent"] if accent else t["rule"]
    op = "0.95" if accent else "0.26"
    sw = "1.5" if accent else "1"
    dash = ' stroke-dasharray="4 3"' if dashed else ""
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="none" stroke="{stroke}" '
         f'stroke-opacity="{op}" stroke-width="{sw}"{dash}/>']
    cx = x + w / 2
    if sub:
        o.append(f'<text x="{cx}" y="{y + h/2 - 2}" text-anchor="middle" font-family="{MONO}" '
                 f'font-size="11.5" letter-spacing="1.2" fill="{t["accent"] if accent else t["ink"]}">'
                 f'{esc(label)}</text>')
        o.append(f'<text x="{cx}" y="{y + h/2 + 15}" text-anchor="middle" font-family="{SANS}" '
                 f'font-size="10.5" fill="{t["mute"]}">{esc(sub)}</text>')
    else:
        o.append(f'<text x="{cx}" y="{y + h/2 + 4}" text-anchor="middle" font-family="{MONO}" '
                 f'font-size="11.5" letter-spacing="1.2" fill="{t["accent"] if accent else t["ink"]}">'
                 f'{esc(label)}</text>')
    return o


def arrow(t, x1, y1, x2, y2, accent=False):
    m = "aa" if accent else "ar"
    c = t["accent"] if accent else t["mid"]
    op = "0.9" if accent else "0.5"
    return [f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-opacity="{op}" '
            f'stroke-width="1.2" marker-end="url(#{m})"/>']


def curve(t, d, accent=False):
    m = "aa" if accent else "ar"
    c = t["accent"] if accent else t["mid"]
    op = "0.9" if accent else "0.5"
    return [f'<path d="{d}" fill="none" stroke="{c}" stroke-opacity="{op}" stroke-width="1.2" '
            f'marker-end="url(#{m})"/>']


def cap(t, x, y, text, anchor="middle", accent=False):
    return [f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{MONO}" font-size="10" '
            f'letter-spacing="0.8" fill="{t["accent"] if accent else t["mute"]}">{esc(text)}</text>']


def bus(t, sx, sy, targets, by, accent=False):
    """Orthogonal fan-out: drop from source, run along a bus line, drop into targets."""
    c = t["accent"] if accent else t["mid"]
    op = "0.85" if accent else "0.45"
    m = "aa" if accent else "ar"
    xs = [c0 for c0, _ in targets]
    o = [f'<path d="M{sx} {sy} V{by}" fill="none" stroke="{c}" stroke-opacity="{op}" stroke-width="1.2"/>',
         f'<path d="M{min(xs+[sx])} {by} H{max(xs+[sx])}" fill="none" stroke="{c}" '
         f'stroke-opacity="{op}" stroke-width="1.2"/>']
    for cx, ty in targets:
        o.append(f'<path d="M{cx} {by} V{ty}" fill="none" stroke="{c}" stroke-opacity="{op}" '
                 f'stroke-width="1.2" marker-end="url(#{m})"/>')
    return o


def chain(t, nodes, y, h=58, x0=PAD, x1=W - PAD, gap=30):
    """Row of boxes joined by arrows. Returns (svg, xs) with xs = [(x,w),...]."""
    n = len(nodes)
    bw = (x1 - x0 - gap * (n - 1)) / n
    o, xs = [], []
    for i, nd in enumerate(nodes):
        x = x0 + i * (bw + gap)
        xs.append((x, bw))
        o += nbox(t, x, y, bw, h, nd[0], nd[1] if len(nd) > 1 else None,
                  accent=(len(nd) > 2 and nd[2]))
        if i:
            px = xs[i - 1][0] + xs[i - 1][1]
            o += arrow(t, px + 5, y + h / 2, x - 4, y + h / 2)
    return o, xs


def figure(name, t, h, body):
    return "\n".join([head(h, name), defs(t), bg(t, h)] + body + ["</svg>\n"])


# ------------------------------------------------------------------ banner

def banner(t):
    H = 262
    s = [bg(t, H), f'<rect x="0" y="0" width="4" height="{H}" fill="{t["accent"]}"/>']
    s.append(f'<text x="{PAD+16}" y="78" font-family="{SANS}" font-size="35" font-weight="650" '
             f'letter-spacing="4.2" fill="{t["ink"]}">PERSONAL RESEARCH INTELLIGENCE</text>')
    s.append(f'<text x="{PAD+18}" y="107" font-family="{SANS}" font-size="16" '
             f'fill="{t["mid"]}">A research second brain, built ten times over.</text>')
    s.append(f'<line x1="{PAD+16}" y1="140" x2="{W-PAD}" y2="140" stroke="{t["rule"]}" '
             f'stroke-opacity="0.13"/>')

    x0 = PAD + 16
    span = (W - PAD) - x0
    bw = (span - 10 * 7) / 11
    for i in range(11):
        x = x0 + i * (bw + 7)
        on = i <= CURRENT
        op = "" if on else ' fill-opacity="0.15"'
        s.append(f'<rect x="{x}" y="164" width="{bw}" height="6" rx="3" '
                 f'fill="{t["accent"] if on else t["rule"]}"{op}/>')
        cx = x + bw / 2
        s.append(f'<text x="{cx}" y="190" text-anchor="middle" font-family="{MONO}" font-size="11.5" '
                 f'fill="{t["accent"] if on else t["mid"]}">{i:02d}</text>')
        s.append(f'<text x="{cx}" y="205" text-anchor="middle" font-family="{MONO}" font-size="8" '
                 f'fill="{t["mute"]}">{PHASES[i]}</text>')

    s.append(f'<line x1="{PAD+16}" y1="228" x2="{W-PAD}" y2="228" stroke="{t["rule"]}" '
             f'stroke-opacity="0.08"/>')
    s.append(f'<text x="{PAD+16}" y="249" font-family="{MONO}" font-size="11" letter-spacing="0.5" '
             f'fill="{t["mid"]}">research → knowledge → recommendation → build</text>')
    s.append(f'<text x="{W-PAD}" y="249" text-anchor="end" font-family="{MONO}" font-size="11" '
             f'fill="{t["mute"]}">MIT · self-hosted · $0–10 / mo</text>')
    return figure("Personal Research Intelligence", t, H, s)


# ------------------------------------------------------------------- loops

def loops(t):
    H = 322
    s = [eyebrow(t, "the four loops")]
    y, h = 118, 62
    s += nbox(t, PAD, y, 150, h, "WORLD", "papers · web · code")
    s += nbox(t, PAD + 182, y, 150, h, "RESEARCH", "find · read · analyse")
    s += nbox(t, PAD + 364, y - 16, 180, h + 32, "KNOWLEDGE", "extract · verify · connect", accent=True)
    rx = PAD + 594
    s += nbox(t, rx, 78, 154, 50, "RECOMMEND")
    s += nbox(t, rx, 149, 154, 50, "YOU")
    s += nbox(t, rx, 220, 154, 50, "BUILD")

    s += arrow(t, PAD + 155, y + h / 2, PAD + 177, y + h / 2)
    s += arrow(t, PAD + 337, y + h / 2, PAD + 359, y + h / 2)
    s += curve(t, f"M{PAD+549} {y+h/2-14} C{rx-30} {y+h/2-14}, {rx-30} 103, {rx-5} 103")
    s += arrow(t, PAD + 549, y + h / 2, rx - 5, y + h / 2)
    s += curve(t, f"M{PAD+549} {y+h/2+14} C{rx-30} {y+h/2+14}, {rx-30} 245, {rx-5} 245")

    s += curve(t, f"M{rx+77} 74 C{rx+77} 34, {PAD+500} 26, {PAD+454} 96", accent=True)
    s += curve(t, f"M{rx+77} 274 C{rx+77} 298, {PAD+500} 298, {PAD+454} 228", accent=True)
    s += cap(t, PAD + 520, 22, "what you react to sharpens it", accent=True)
    s += cap(t, PAD + 520, 318, "results become new knowledge", accent=True)
    return figure("The four loops", t, H, s)


# -------------------------------------------------------------- system map

ROWS = [
    ("orchestration",     {1: "n", 2: "r", 3: "r", 4: "r", 10: "r"}),
    ("sources",           {1: "n", 6: "r"}),
    ("document parsing",  {2: "n", 5: "r"}),
    ("chunk + embed",     {1: "n", 2: "r"}),
    ("retrieval",         {1: "n", 2: "r", 3: "r"}),
    ("reranking",         {2: "n"}),
    ("vector store",      {1: "n"}),
    ("structured store",  {1: "n", 5: "r", 10: "r"}),
    ("knowledge model",   {5: "n"}),
    ("provenance + trust", {5: "n"}),
    ("human interface",   {5: "n"}),
    ("recommendation",    {6: "n"}),
    ("build bridge",      {7: "n"}),
    ("model routing",     {2: "n"}),
    ("evaluation",        {2: "n", 8: "r"}),
    ("observability",     {4: "n", 10: "r"}),
    ("fine-tuned model",  {9: "n"}),
    ("delivery",          {1: "n", 6: "r"}),
    ("deployment",        {10: "n"}),
]


def system_map(t):
    LX, X0, RH = PAD, 214, 27
    CW = (W - PAD - X0) / 11
    top = 92
    H = int(top + len(ROWS) * RH + 62)
    s = [eyebrow(t, "what each phase rebuilds")]
    s.append(f'<text x="{LX}" y="54" font-family="{SANS}" font-size="14" fill="{t["mid"]}">'
             f'One system. Every column is the same product, re-implemented.</text>')

    for i in range(11):
        cx = X0 + i * CW + CW / 2
        s.append(f'<text x="{cx}" y="{top-14}" text-anchor="middle" font-family="{MONO}" '
                 f'font-size="11.5" fill="{t["accent"] if i == CURRENT else t["mid"]}">{i:02d}</text>')
    s.append(f'<line x1="{LX}" y1="{top-4}" x2="{W-PAD}" y2="{top-4}" stroke="{t["rule"]}" '
             f'stroke-opacity="0.16"/>')

    for r, (name, marks) in enumerate(ROWS):
        y = top + r * RH
        if r % 2 == 0:
            s.append(f'<rect x="{LX}" y="{y}" width="{W-PAD-LX}" height="{RH}" fill="{t["rule"]}" '
                     f'fill-opacity="0.032"/>')
        s.append(f'<text x="{LX}" y="{y+18}" font-family="{MONO}" font-size="11.5" '
                 f'fill="{t["mid"]}">{name}</text>')
        first = min(marks)
        x1 = X0 + first * CW + CW / 2
        x2 = X0 + 10 * CW + CW / 2
        s.append(f'<line x1="{x1}" y1="{y+13.5}" x2="{x2}" y2="{y+13.5}" stroke="{t["rule"]}" '
                 f'stroke-opacity="0.18"/>')
        for i in range(11):
            cx, cy = X0 + i * CW + CW / 2, y + 13.5
            m = marks.get(i)
            if m == "n":
                s.append(f'<rect x="{cx-7}" y="{cy-7}" width="14" height="14" rx="2.5" fill="{t["accent"]}"/>')
            elif m == "r":
                s.append(f'<rect x="{cx-7}" y="{cy-7}" width="14" height="14" rx="2.5" fill="none" '
                         f'stroke="{t["accent"]}" stroke-width="1.8"/>')
            elif i > first:
                s.append(f'<circle cx="{cx}" cy="{cy}" r="2.5" fill="{t["rule"]}" fill-opacity="0.32"/>')

    ly = top + len(ROWS) * RH + 30
    s.append(f'<line x1="{LX}" y1="{ly-18}" x2="{W-PAD}" y2="{ly-18}" stroke="{t["rule"]}" '
             f'stroke-opacity="0.16"/>')
    x = LX
    for kind, label in (("f", "introduced here"), ("s", "rebuilt here"), ("d", "carried unchanged")):
        if kind == "f":
            s.append(f'<rect x="{x}" y="{ly-7}" width="12" height="12" rx="2.5" fill="{t["accent"]}"/>')
        elif kind == "s":
            s.append(f'<rect x="{x}" y="{ly-7}" width="12" height="12" rx="2.5" fill="none" '
                     f'stroke="{t["accent"]}" stroke-width="1.8"/>')
        else:
            s.append(f'<circle cx="{x+6}" cy="{ly-1}" r="2.5" fill="{t["rule"]}" fill-opacity="0.32"/>')
        s.append(f'<text x="{x+21}" y="{ly+3}" font-family="{MONO}" font-size="11" '
                 f'fill="{t["mute"]}">{label}</text>')
        x += 38 + len(label) * 7
    return figure("What each phase rebuilds", t, H, s)


# ------------------------------------------------------------ phase figures

def p01(t):
    H = 252
    s = [eyebrow(t, "phase 01 · the n8n pipeline")]
    c, xs = chain(t, [("TRIGGER", "manual or cron"), ("SEARCH", "arXiv API"),
                      ("DE-DUPE", "by arXiv id"), ("ANALYSE", "summarise + score"),
                      ("EXTRACT", "claims · methods")], 62)
    s += c
    fx = xs[-1][0] + xs[-1][1] / 2
    outs, tg = [], []
    for i, (lab, sub) in enumerate([("SQLITE", "records"), ("QDRANT", "embeddings"),
                                    ("TELEGRAM", "digest")]):
        bx = PAD + 26 + i * 306
        outs += nbox(t, bx, 178, 280, 50, lab, sub)
        tg.append((bx + 140, 174))
    s += bus(t, fx, 124, tg, 152)
    s += outs
    return figure("Phase 1 pipeline", t, H, s)


def p02(t):
    H = 244
    s = [eyebrow(t, "phase 02 · the same pipeline, in python")]
    c, xs = chain(t, [("INGESTION", "arxiv · pdf · clean"), ("INDEX", "chunk · embed"),
                      ("RETRIEVAL", "search · rerank"), ("GENERATION", "summarise · extract"),
                      ("OUTPUT", "store · digest")], 74)
    s += c
    for (x, w), lab in zip(xs, ["arxiv.py", "chunker.py", "retriever.py", "prompts.py", "store.py"]):
        s += cap(t, x + w / 2, 152, lab)
    ex = xs[3][0] + xs[3][1] / 2
    s += nbox(t, W / 2 - 130, 178, 260, 46, "EVALUATION", "Recall@K · MRR · faithfulness", accent=True)
    s += curve(t, f"M{ex} 132 C{ex} 160, {W/2} 155, {W/2} 173", accent=True)
    s += cap(t, PAD, 232, "no framework — every box is a function you wrote and tested", anchor="start")
    return figure("Phase 2 pipeline", t, H, s)


def p03(t):
    H = 234
    s = [eyebrow(t, "phase 03 · state, branching, and a place to pause")]
    c, xs = chain(t, [("PLAN", "sub-questions"), ("RETRIEVE", "vector + rerank"),
                      ("GRADE", "good enough?"), ("SYNTHESISE", "compare · score"),
                      ("APPROVE", "human gate", True)], 66)
    s += c
    gx = xs[2][0] + xs[2][1] / 2
    rx = xs[1][0] + xs[1][1] / 2
    s += curve(t, f"M{gx} 130 C{gx} 172, {rx} 172, {rx} 132")
    s += cap(t, (gx + rx) / 2, 190, "retrieval weak → reformulate and retry")
    ax = xs[4][0] + xs[4][1] / 2
    s += nbox(t, ax - 90, 176, 180, 44, "KNOWLEDGE STORE", None, accent=True)
    s += cap(t, PAD, 226, "the workflow genuinely has state, loops and approval points — "
                          "that, not fashion, is why a graph earns its place", anchor="start")
    return figure("Phase 3 pipeline", t, H, s)


def p04(t):
    H = 356
    s = [eyebrow(t, "phase 04 · the system chooses its own path")]
    qx, ax, bx, tx = PAD, PAD + 170, PAD + 392, PAD + 428
    s += nbox(t, qx, 106, 140, 56, "QUESTION", "a research goal")
    s += nbox(t, ax, 90, 182, 88, "AGENT", "plan · act · observe", accent=True)
    s += arrow(t, qx + 143, 134, ax - 5, 134)

    tools = [("SEARCH", "arXiv · web"), ("RETRIEVE", "vector + rerank"),
             ("ANALYSE", "extract claims"), ("CRITIQUE", "challenge it"),
             ("STORE", "propose knowledge")]
    ys = [44 + i * 42 for i in range(5)]
    s.append(f'<path d="M{bx} {ys[0]+16} V{ys[-1]+16}" fill="none" stroke="{t["mid"]}" '
             f'stroke-opacity="0.45" stroke-width="1.2"/>')
    s.append(f'<path d="M{ax+182} 134 H{bx}" fill="none" stroke="{t["mid"]}" '
             f'stroke-opacity="0.45" stroke-width="1.2"/>')
    for (lab, sub), y in zip(tools, ys):
        s += nbox(t, tx, y, 260, 32, lab)
        s += cap(t, tx + 274, y + 20, sub, anchor="start")
        s.append(f'<path d="M{bx} {y+16} H{tx-5}" fill="none" stroke="{t["mid"]}" '
                 f'stroke-opacity="0.45" stroke-width="1.2" marker-end="url(#ar)"/>')

    by_ = 272
    s += nbox(t, ax, by_, 182, 46, "STATE", "sub-questions · budget")
    s += arrow(t, ax + 91, 182, ax + 91, by_ - 4)
    s += nbox(t, tx, by_, 260, 46, "APPROVAL", "you decide", accent=True)
    s += nbox(t, tx + 280, by_, 240, 46, "KNOWLEDGE", "trusted", accent=True)
    s += arrow(t, tx + 130, ys[-1] + 32, tx + 130, by_ - 4, accent=True)
    s += arrow(t, tx + 260, by_ + 23, tx + 275, by_ + 23, accent=True)
    s += cap(t, PAD, 340, "one agent and tools — multi-agent only if evaluation proves "
                          "a single agent cannot cope", anchor="start")
    return figure("Phase 4 agent", t, H, s)


def p05(t):
    H = 264
    s = [eyebrow(t, "phase 05 · evidence becomes knowledge")]
    c, xs = chain(t, [("PAPER", "analysed"), ("EXTRACT", "claims · methods · results"),
                      ("PROVENANCE", "source · section · date"),
                      ("TRUST", "AI → cross-checked → human", True)], 66)
    s += c
    fx = xs[-1][0] + xs[-1][1] / 2
    outs, tg = [], []
    for i, (lab, sub) in enumerate([("VECTOR DB", "semantic search"),
                                    ("STRUCTURED DB", "relations · experiments"),
                                    ("OBSIDIAN", "human-readable")]):
        bx = PAD + 26 + i * 306
        outs += nbox(t, bx, 176, 280, 50, lab, sub)
        tg.append((bx + 140, 172))
    s += bus(t, fx, 128, tg, 152, accent=True)
    s += outs
    s += cap(t, PAD, 250, "every claim resolves to a real identifier and a verifiable span — "
                          "verified against the source, not against the model", anchor="start")
    return figure("Phase 5 knowledge core", t, H, s)


def p06(t):
    H = 250
    s = [eyebrow(t, "phase 06 · it comes to you")]
    c, xs = chain(t, [("SCAN", "feeds · listings"), ("SCORE", "against your model"),
                      ("DECIDE", "threshold"), ("DELIVER", "labelled"),
                      ("FEEDBACK", "your reaction", True)], 66)
    s += c
    dx = xs[2][0] + xs[2][1] / 2
    for i, lab in enumerate(["notify now", "weekly digest", "stay quiet"]):
        s += cap(t, dx, 152 + i * 16, lab)
    fx = xs[4][0] + xs[4][1] / 2
    sx = xs[1][0] + xs[1][1] / 2
    s += curve(t, f"M{fx} 132 C{fx} 212, {sx} 212, {sx} 134", accent=True)
    s += cap(t, (fx + sx) / 2, 232, "preference model updates the weights", accent=True)
    return figure("Phase 6 recommendation loop", t, H, s)


def p07(t):
    H = 218
    s = [eyebrow(t, "phase 07 · knowledge becomes code")]
    c, xs = chain(t, [("IDEA", None), ("CONTEXT", "what we already know"),
                      ("SPEC", "with provenance"), ("CODING AGENT", None),
                      ("EXPERIMENT", None), ("RESULT", None)], 66, gap=22)
    s += c
    rx = xs[-1][0] + xs[-1][1] / 2
    kx = xs[1][0] + xs[1][1] / 2
    s += curve(t, f"M{rx} 132 C{rx} 186, {kx} 186, {kx} 134", accent=True)
    s += cap(t, (rx + kx) / 2, 206, "results, decisions and dead ends all become knowledge", accent=True)
    return figure("Phase 7 build loop", t, H, s)


def p08(t):
    H = 268
    s = [eyebrow(t, "phase 08 · quality becomes a number")]
    items = [("RETRIEVAL", "Recall@K · nDCG"), ("ANSWERS", "faithfulness"),
             ("AGENT", "tool calls · cost"), ("RECOMMEND", "precision · novelty"),
             ("KNOWLEDGE", "provenance")]
    n = len(items)
    bw = (W - 2 * PAD - (n - 1) * 14) / n
    tops, tg = [], []
    for i, (lab, sub) in enumerate(items):
        bx = PAD + i * (bw + 14)
        tops += nbox(t, bx, 96, bw, 56, lab, sub)
        tg.append((bx + bw / 2, 92))
    s += nbox(t, W / 2 - 130, 44, 260, 34, "BENCHMARK SETS", None, accent=True)
    s += bus(t, W / 2, 80, tg, 88, accent=True)
    s += tops
    tg2 = [(W / 2, 196)]
    for i in range(n):
        bx = PAD + i * (bw + 14) + bw / 2
        s.append(f'<path d="M{bx} 154 V172" fill="none" stroke="{t["mid"]}" stroke-opacity="0.45" '
                 f'stroke-width="1.2"/>')
    s.append(f'<path d="M{PAD+bw/2} 172 H{W-PAD-bw/2}" fill="none" stroke="{t["mid"]}" '
             f'stroke-opacity="0.45" stroke-width="1.2"/>')
    s.append(f'<path d="M{W/2} 172 V196" fill="none" stroke="{t["mid"]}" stroke-opacity="0.45" '
             f'stroke-width="1.2" marker-end="url(#ar)"/>')
    s += nbox(t, W / 2 - 190, 200, 380, 44, "A/B HARNESS", "version N against N−1", accent=True)
    s += cap(t, PAD, 260, "evaluation starts in phase 02 — here it stops being ad hoc", anchor="start")
    return figure("Phase 8 evaluation", t, H, s)


def p09(t):
    H = 230
    s = [eyebrow(t, "phase 09 · one proven weak spot")]
    c, xs = chain(t, [("FAILURE MODE", "isolated in phase 08"), ("DATASET", "curated from your vault"),
                      ("FINE-TUNE", "LoRA / QLoRA", True)], 66, x1=W / 2 + 130)
    s += c
    lx, lw = xs[-1]
    for i, lab in enumerate(["base + prompt", "RAG + prompt", "RAG + LoRA", "RAG + QLoRA"]):
        by = 58 + i * 40
        s += nbox(t, W / 2 + 178, by, 220, 32, lab.upper())
        s += curve(t, f"M{lx+lw+6} 99 C{W/2+150} 99, {W/2+150} {by+16}, {W/2+173} {by+16}")
    s += cap(t, PAD, 218, "roughly 500 clean examples beat 5,000 noisy ones — which is why "
                          "this phase cannot come earlier", anchor="start")
    return figure("Phase 9 fine-tuning", t, H, s)


def p10(t):
    H = 236
    s = [eyebrow(t, "phase 10 · someone else can use it")]
    s += nbox(t, PAD, 92, 158, 58, "CLIENTS", "obsidian · web · cli")
    s += nbox(t, PAD + 200, 92, 168, 58, "FASTAPI", "auth · rate limit", accent=True)
    s += nbox(t, PAD + 410, 62, 190, 52, "CORE + AGENT")
    s += nbox(t, PAD + 410, 130, 190, 52, "WORKERS", "scans · digests")
    s += nbox(t, PAD + 642, 92, 190, 58, "OBSERVABILITY", "traces · cost", accent=True)
    s += arrow(t, PAD + 161, 121, PAD + 195, 121)
    s += curve(t, f"M{PAD+371} 112 C{PAD+392} 112, {PAD+386} 88, {PAD+405} 88")
    s += curve(t, f"M{PAD+371} 130 C{PAD+392} 130, {PAD+386} 156, {PAD+405} 156")
    s += curve(t, f"M{PAD+603} 88 C{PAD+624} 88, {PAD+618} 112, {PAD+637} 112")
    s += curve(t, f"M{PAD+603} 156 C{PAD+624} 156, {PAD+618} 130, {PAD+637} 130")
    s += nbox(t, PAD + 642, 172, 190, 40, "CI / CD")
    s += arrow(t, PAD + 737, 152, PAD + 737, 168)
    s += cap(t, PAD, 226, "all research, knowledge, recommendation and build logic is unchanged — "
                          "it is now behind an API", anchor="start")
    return figure("Phase 10 production", t, H, s)


FIGURES = {
    "banner": banner, "loops": loops, "system-map": system_map,
    "phase-01": p01, "phase-02": p02, "phase-03": p03, "phase-04": p04, "phase-05": p05,
    "phase-06": p06, "phase-07": p07, "phase-08": p08, "phase-09": p09, "phase-10": p10,
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in FIGURES.items():
        for variant, t in THEMES.items():
            (OUT / f"{name}-{variant}.svg").write_text(fn(t), encoding="utf-8", newline="\n")
    print(f"wrote {len(FIGURES)*2} files to {OUT}")


if __name__ == "__main__":
    main()
