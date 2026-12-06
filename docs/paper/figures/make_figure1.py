"""Figure 1: the pipeline, as SVG (grey-scale friendly, for print)."""
from pathlib import Path

W, H = 1280, 600
INK, LINE, MUTED = "#1a1a1a", "#333333", "#555555"
out = []


def box(x, y, w, h, title, lines=(), fill="#ffffff", stroke=LINE, dash=None, sw=1.6, title_size=17):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
    n = len(lines)
    total = 22 + 19 * n
    ty = y + (h - total) / 2 + 16
    out.append(f'<text x="{x + w / 2}" y="{ty}" text-anchor="middle" font-size="{title_size}" font-weight="700" fill="{INK}">{title}</text>')
    for i, t in enumerate(lines):
        out.append(f'<text x="{x + w / 2}" y="{ty + 24 + 19 * i}" text-anchor="middle" font-size="14.5" fill="{MUTED}">{t}</text>')


def arrow(points, dash=None, label=None, lx=None, ly=None, anchor="middle"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    pts = " ".join(f"{x},{y}" for x, y in points)
    out.append(f'<polyline points="{pts}" fill="none" stroke="{LINE}" stroke-width="1.8"{d} marker-end="url(#arr)"/>')
    if label:
        out.append(f'<text x="{lx}" y="{ly}" text-anchor="{anchor}" font-size="14" font-style="italic" fill="{INK}">{label}</text>')


# Column 1: from reports to a case
box(20, 20, 240, 76, "Six EGX disclosures", ["4 English text PDFs, 2 Arabic scans"])
box(20, 126, 240, 118, "Report reader", ["a free model proposes figures", "(OCR first on Arabic scans);", "plain-code checks mark each", "verified or ambiguous"])
box(20, 274, 240, 76, "Evidence items", ["printed row, unit, period, status, ID"])
box(20, 380, 240, 96, "Case", ["investor profile, portfolio,", "prices, question, evidence"])
arrow([(140, 96), (140, 124)])
arrow([(140, 244), (140, 272)])
arrow([(140, 350), (140, 378)])

# Agents
box(310, 160, 250, 72, "Single agent", ["conditions A and B"], fill="#f2f2f2")
out.append('<rect x="310" y="270" width="250" height="230" rx="10" fill="#fafafa" stroke="#777777" stroke-width="1.3" stroke-dasharray="5 4"/>')
out.append(f'<text x="435" y="294" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">Team: conditions C and D</text>')
box(322, 308, 110, 84, "Financial", ["analyst"], fill="#f2f2f2", title_size=15)
box(438, 308, 110, 84, "Suitability", ["analyst"], fill="#f2f2f2", title_size=15)
box(322, 420, 226, 66, "Decision agent", ["reads both reports"], fill="#f2f2f2")
arrow([(377, 392), (377, 418)])
arrow([(493, 392), (493, 418)])
arrow([(260, 410), (285, 410), (285, 196), (308, 196)])
arrow([(260, 440), (290, 440), (290, 350), (320, 350)])

# Draft recommendation
box(600, 300, 220, 104, "Draft recommendation", ["action, explanation,", "claims with evidence IDs"])
arrow([(560, 196), (585, 196), (585, 330), (598, 330)])
arrow([(548, 453), (585, 453), (585, 374), (598, 374)])

# Verifier
box(860, 250, 210, 200, "Evidence verifier", ["conditions B and D; plain code", "1. every claim and every", "number in the text is compared", "with the evidence (within 0.5%)", "2. failures go back once", "3. what still fails is removed", "and disclosed"], fill="#e6eef8", stroke="#1f4e79", sw=2.2)
arrow([(820, 352), (858, 352)])
arrow([(965, 250), (965, 200), (710, 200), (710, 298)], dash="6 4", label="failures sent back once; the agent revises", lx=838, ly=190)

# Portfolio checks and final answer
box(1110, 300, 150, 104, "Portfolio checks", ["all conditions;", "an invalid trade", "is blocked"])
box(1110, 450, 150, 80, "Final", ["recommendation"], fill="#f2f2f2")
arrow([(1070, 352), (1108, 352)])
arrow([(1185, 404), (1185, 448)])
arrow([(710, 404), (710, 560), (1090, 560), (1090, 380), (1108, 380)], dash="6 4",
      label="A and C: no verifier", lx=900, ly=552)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Arial, Helvetica, sans-serif">
<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{LINE}"/></marker></defs>
<rect width="{W}" height="{H}" fill="#ffffff"/>
{chr(10).join(out)}
</svg>
'''
p = Path("docs/paper/figures/figure1_pipeline.svg")
p.parent.mkdir(parents=True, exist_ok=True)
p.write_text(svg, encoding="utf-8")
print(p)
