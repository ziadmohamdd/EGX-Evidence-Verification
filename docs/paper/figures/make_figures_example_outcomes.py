"""Two figures in one colour scheme (dark orange = wrong ... dark teal = right):

- figure_example.svg: a real run (condition B, case test_017, run 20261128T060542Z) in which the
  verifier caught a cited figure at the wrong scale and the revised answer fixed it;
- figure_outcomes.svg: every test run, by condition and kind of case, split by what happened to
  wrong cited figures. The counts are computed from the three runs' scores.json files.

Render to PNG with Edge headless, for example:
    msedge --headless --disable-gpu --hide-scrollbars --force-device-scale-factor=3
           --window-size=600,640 --screenshot=figure_example.png figure_example.svg
"""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
RUNS = ["20261128T015731Z", "20261128T040238Z", "20261128T060542Z"]

DARK_ORANGE, LIGHT_ORANGE, LIGHT_TEAL, DARK_TEAL = "#E2876B", "#F8D5C6", "#A9D9D2", "#11706C"
GREY, INK, WHITE = "#EFEFEF", "#1a1a1a", "#ffffff"
FONT = "font-family=\"Times New Roman, Times, serif\""


HATCH = ('<defs><pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         f'<rect width="7" height="7" fill="{LIGHT_ORANGE}"/><line x1="0" y1="0" x2="0" y2="7" stroke="{DARK_ORANGE}" stroke-width="1.6"/>'
         '</pattern></defs>')


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" {FONT}>' + HATCH +
            f'<rect width="{w}" height="{h}" fill="#ffffff"/>' + "".join(body) + "</svg>")


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ---------------------------------------------------------------- figure: example
def example():
    W, b = 600, []
    pad, size, step = 9, 21, 25

    def card(y, title, lines, fill, ink, mark=None):
        h = pad * 2 + step * (len(lines) + 1) - 6
        b.append(f'<rect x="4" y="{y}" width="{W - 8}" height="{h}" rx="10" fill="{fill}" stroke="#555" stroke-width="1.2"/>')
        b.append(f'<text x="{4 + pad}" y="{y + pad + size - 3}" font-size="{size}" font-weight="700" fill="{ink}">{esc(title)}</text>')
        for i, t in enumerate(lines):
            b.append(f'<text x="{4 + pad}" y="{y + pad + size - 3 + step * (i + 1)}" font-size="{size}" fill="{ink}">{esc(t)}</text>')
        if mark:
            cx, cy, r = W - 34, y + h / 2, 15
            b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" stroke="{ink}" stroke-width="1.5"/>')
            if mark == "ok":
                b.append(f'<polyline points="{cx-7},{cy} {cx-2},{cy+6} {cx+8},{cy-6}" fill="none" stroke="{DARK_TEAL}" stroke-width="3.2"/>')
            else:
                b.append(f'<path d="M{cx-6},{cy-6} L{cx+6},{cy+6} M{cx+6},{cy-6} L{cx-6},{cy+6}" stroke="#C0392B" stroke-width="3.2"/>')
        return y + h

    def down(y):
        b.append(f'<path d="M{W/2-7},{y+2} L{W/2},{y+9} L{W/2+7},{y+2} Z" fill="#444"/>')
        return y + 11

    y = card(4, "Question", ["Which company earned more in 2025, CIB or Edita,", "and by how much?"], WHITE, INK)
    y = down(y)
    y = card(y, "Evidence item (verified), CIB statement p. 5",
             ["Net profit for the year | 82,258,815 | 55,256,732", "unit: EGP thousands, so 82,258,815,000 EGP"], GREY, INK)
    y = down(y)
    y = card(y, "First draft", ["cites it as CIB net profit = 82,258,815"], DARK_ORANGE, INK, "bad")
    y = down(y)
    y = card(y, "Verifier", ["stated 8.23e7, evidence 8.23e10: looks like a", "scale error by 1,000; draft sent back once"],
             LIGHT_TEAL, INK)
    y = down(y)
    y = card(y, "Revised answer", ["cites CIB net profit = 82,258,815,000", "action unchanged: buy 117 CIB shares"],
             DARK_TEAL, WHITE, "ok")
    return svg(W, y + 6, b)


# ---------------------------------------------------------------- figure: outcomes
def outcome_counts():
    trap = {}
    for f in (ROOT / "data/cases/specs").glob("test_*.json"):
        trap[f.stem] = json.loads(f.read_text(encoding="utf-8")).get("trap") is not None
    cnt = {}
    for run in RUNS:
        for r in json.loads((ROOT / "runs/test" / run / "scores.json").read_text(encoding="utf-8"))["records"]:
            draft_bad, final_bad = r["proposed"]["n_incorrect"] > 0, r["final"]["n_incorrect"] > 0
            cat = ("shown" if final_bad else "removed" if draft_bad and r["verifier_dropped"] > 0
                   else "fixed" if draft_bad else "clean")
            cnt.setdefault((r["condition"], trap[r["case_id"]]), Counter())[cat] += 1
    return cnt


def outcomes():
    cnt = outcome_counts()
    cats = [("shown", DARK_ORANGE, INK, "Wrong figure shown"),
            ("removed", "url(#hatch)", INK, "Wrong in draft, figure removed"),
            ("fixed", LIGHT_TEAL, INK, "Wrong in draft, corrected"),
            ("clean", DARK_TEAL, WHITE, "No wrong figure in draft")]
    names = {"A": "A single", "B": "B single + verifier", "C": "C team", "D": "D team + verifier"}
    W, b = 600, []
    x0, x1, bar, gap = 196, 588, 24, 7
    # legend, two rows
    for i, (_, fill, _, label) in enumerate(cats):
        lx, ly = 8 + (i % 2) * 292, 8 + (i // 2) * 28
        b.append(f'<rect x="{lx}" y="{ly}" width="20" height="18" fill="{fill}" stroke="#555" stroke-width="0.8"/>')
        b.append(f'<text x="{lx + 28}" y="{ly + 15}" font-size="19" fill="{INK}">{label}</text>')
    y = 74
    for is_trap, head in ((False, "Natural cases (45 runs per bar)"), (True, "Trap cases (45 runs per bar)")):
        b.append(f'<text x="8" y="{y + 16}" font-size="19" font-weight="700" fill="{INK}">{head}</text>')
        y += 26
        for c in "ABCD":
            n = cnt[(c, is_trap)]
            total = sum(n.values())
            b.append(f'<text x="{x0 - 8}" y="{y + bar - 6}" font-size="19" text-anchor="end" fill="{INK}">{names[c]}</text>')
            x = x0
            for key, fill, ink, _ in cats:
                w = (x1 - x0) * n[key] / total
                if w:
                    b.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{bar}" fill="{fill}" stroke="#ffffff" stroke-width="1"/>')
                    if w >= 16:
                        b.append(f'<text x="{x + w / 2:.1f}" y="{y + bar - 6}" font-size="17" text-anchor="middle" fill="{ink}">{n[key]}</text>')
                x += w
            y += bar + gap
        y += 8
    # axis
    for v in (0, 15, 30, 45):
        x = x0 + (x1 - x0) * v / 45
        b.append(f'<line x1="{x:.1f}" y1="{y - 6}" x2="{x:.1f}" y2="{y}" stroke="#444" stroke-width="1"/>')
        b.append(f'<text x="{x:.1f}" y="{y + 18}" font-size="16" text-anchor="middle" fill="{INK}">{v}</text>')
    b.append(f'<line x1="{x0}" y1="{y - 6}" x2="{x1}" y2="{y - 6}" stroke="#444" stroke-width="1"/>')
    return svg(W, y + 26, b), cnt


if __name__ == "__main__":
    (OUT / "figure_example.svg").write_text(example(), encoding="utf-8")
    text, cnt = outcomes()
    (OUT / "figure_outcomes.svg").write_text(text, encoding="utf-8")
    for k in sorted(cnt):
        print(k, dict(cnt[k]))
