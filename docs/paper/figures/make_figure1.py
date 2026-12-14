"""Pipeline figure, as SVG, in the paper's colour scheme (orange/teal, Times) shared with
make_figures_example_outcomes.py; the verifier is the one coloured box.

Two rows so the text stays readable at the width of a two-column page (about 8 to 9 pt):
row 1 turns the reports into a case, row 2 turns the case into a recommendation.
Render to PNG with Edge headless (see the commit that added this script).
"""
from pathlib import Path

W, H = 1020, 560
INK, LINE, MUTED = "#1a1a1a", "#555555", "#333333"
LIGHT_TEAL, DARK_TEAL, GREY = "#A9D9D2", "#11706C", "#EFEFEF"
TITLE, TEXT, STEP = 21, 19, 22
out = []


def box(x, y, w, h, title, lines=(), fill="#ffffff", stroke=LINE, sw=1.4, title_size=TITLE, ink=INK, muted=MUTED):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    total = title_size + 6 + STEP * len(lines)
    ty = y + (h - total) / 2 + title_size - 3
    out.append(f'<text x="{x + w / 2}" y="{ty}" text-anchor="middle" font-size="{title_size}" font-weight="700" fill="{ink}">{title}</text>')
    for i, t in enumerate(lines):
        out.append(f'<text x="{x + w / 2}" y="{ty + 6 + STEP * (i + 1)}" text-anchor="middle" font-size="{TEXT}" fill="{muted}">{t}</text>')


def arrow(points, dash=None, head=True):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = ' marker-end="url(#arr)"' if head else ""
    pts = " ".join(f"{x},{y}" for x, y in points)
    out.append(f'<polyline points="{pts}" fill="none" stroke="#444444" stroke-width="1.8"{d}{m}/>')


def label(x, y, text):
    out.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="16" font-style="italic" fill="{INK}">{text}</text>')


# Row 1: from reports to a case
bw, gap, y1, h1 = 232, 24, 10, 130
xs = [10 + i * (bw + gap) for i in range(4)]
box(xs[0], y1, bw, h1, "Six EGX disclosures", ["4 English text PDFs,", "2 Arabic scans"])
box(xs[1], y1, bw, h1, "Report reader", ["free model proposes figures", "(OCR first on Arabic scans);", "code marks each figure", "verified or ambiguous"])
box(xs[2], y1, bw, h1, "Evidence items", ["row as printed, unit,", "period, status, ID"])
box(xs[3], y1, bw, h1, "Case", ["investor, portfolio, prices,", "question, evidence"])
for i in range(3):
    arrow([(xs[i] + bw, y1 + h1 / 2), (xs[i + 1] - 2, y1 + h1 / 2)])

# Row 2: agents
box(40, 190, 240, 64, "Single agent", ["conditions A and B"], fill=GREY)
out.append('<rect x="40" y="280" width="250" height="225" rx="10" fill="#fafafa" stroke="#777777" stroke-width="1.3" stroke-dasharray="5 4"/>')
out.append(f'<text x="165" y="304" text-anchor="middle" font-size="{TEXT}" font-weight="700" fill="{INK}">Team: conditions C and D</text>')
box(50, 318, 112, 80, "Financial", ["analyst"], fill=GREY, title_size=18)
box(168, 318, 112, 80, "Suitability", ["analyst"], fill=GREY, title_size=18)
box(50, 425, 230, 66, "Decision agent", ["reads both reports"], fill=GREY)
arrow([(106, 398), (106, 423)])
arrow([(224, 398), (224, 423)])

# The case goes to both systems
cx = xs[3] + bw / 2
arrow([(cx, y1 + h1), (cx, 165), (22, 165), (22, 358), (48, 358)])
arrow([(22, 222), (38, 222)])

# Draft recommendation
box(320, 300, 220, 110, "Draft recommendation", ["action, explanation,", "claims with evidence IDs"], title_size=18)
arrow([(280, 222), (300, 222), (300, 330), (318, 330)])
arrow([(280, 458), (300, 458), (300, 380), (318, 380)])

# Verifier
box(570, 250, 240, 210, "Evidence verifier", ["B and D only; plain code", "1. each cited figure and", "each number in the text is", "compared with the evidence", "2. failures go back once", "3. what still fails is", "removed and disclosed"],
    fill=LIGHT_TEAL, stroke=DARK_TEAL, sw=2.4)
arrow([(540, 355), (568, 355)])
arrow([(690, 250), (690, 225), (430, 225), (430, 298)], dash="6 4")
label(560, 216, "failures sent back once; the agent revises")

# Portfolio checks and final answer
box(832, 300, 180, 110, "Portfolio checks", ["all conditions;", "an invalid trade", "is blocked"], title_size=18)
box(832, 450, 180, 66, "Final", ["recommendation"], fill=DARK_TEAL, stroke=DARK_TEAL, ink="#ffffff", muted="#ffffff")
arrow([(810, 355), (830, 355)])
arrow([(922, 410), (922, 448)])
arrow([(430, 410), (430, 535), (818, 535), (818, 395), (830, 395)], dash="6 4")
label(624, 527, "A and C: no verifier")

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Times New Roman, Times, serif">
<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#444444"/></marker></defs>
<rect width="{W}" height="{H}" fill="#ffffff"/>
{chr(10).join(out)}
</svg>
'''
p = Path(__file__).resolve().parent / "figure1_pipeline.svg"
p.parent.mkdir(parents=True, exist_ok=True)
p.write_text(svg, encoding="utf-8")
print(p)
