"""figure_models.svg: share of recommendations with a wrong figure, in the first draft and in the
answer shown to the investor, for both models (Qwen3.8-27B with the self-check condition E, and
MiniMax M3.1 Flash). Values are per-case means read from docs/results/stats_selfcheck.json and
docs/results/stats_minimax.json.

Render to PNG with Edge headless, for example:
    msedge --headless --disable-gpu --hide-scrollbars --force-device-scale-factor=3
           --window-size=600,H --screenshot=figure_models.png figure_models.svg
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
DARK_ORANGE, LIGHT_ORANGE, DARK_TEAL = "#E2876B", "#F8D5C6", "#11706C"
INK = "#1a1a1a"
FONT = "font-family=\"Times New Roman, Times, serif\""
NAMES = {"A": "A single", "E": "E single + self-check", "B": "B single + verifier",
         "C": "C team", "D": "D team + verifier"}


def means(path):
    m = json.loads((ROOT / path).read_text(encoding="utf-8"))["measures"]
    return m["wrong_figure_before_verifier"]["per_condition_mean"], m["wrong_figure"]["per_condition_mean"]


def figure():
    groups = [("Qwen3.8-27B (main runs)", "docs/results/stats_selfcheck.json", "AEBCD"),
              ("MiniMax M3.1 Flash (second model)", "docs/results/stats_minimax.json", "ABCD")]
    W, b = 600, []
    x0, x1, bar, gap, vmax = 214, 560, 19, 4, 50
    # legend
    b.append(f'<rect x="8" y="8" width="20" height="18" fill="{LIGHT_ORANGE}" stroke="#555" stroke-width="0.8"/>')
    b.append(f'<text x="36" y="23" font-size="19" fill="{INK}">Wrong in first draft</text>')
    b.append(f'<rect x="250" y="8" width="20" height="18" fill="{DARK_ORANGE}" stroke="#555" stroke-width="0.8"/>')
    b.append(f'<text x="278" y="23" font-size="19" fill="{INK}">Wrong figure shown</text>')
    y = 44
    for head, path, conds in groups:
        draft, final = means(path)
        b.append(f'<text x="8" y="{y + 16}" font-size="19" font-weight="700" fill="{INK}">{head}</text>')
        y += 26
        for c in conds:
            d, f = 100 * draft[c], 100 * final[c]
            b.append(f'<text x="{x0 - 8}" y="{y + bar - 6}" font-size="19" text-anchor="end" fill="{INK}">{NAMES[c]}</text>')
            wd, wf = (x1 - x0) * d / vmax, (x1 - x0) * f / vmax
            b.append(f'<rect x="{x0}" y="{y}" width="{wd:.1f}" height="{bar}" fill="{LIGHT_ORANGE}" stroke="#555" stroke-width="0.6"/>')
            if wf:
                b.append(f'<rect x="{x0}" y="{y + 4}" width="{wf:.1f}" height="{bar - 8}" fill="{DARK_ORANGE}"/>')
            label, colour = (f"{f:.0f}%", INK) if f else ("0%", DARK_TEAL)
            b.append(f'<text x="{x0 + max(wd, wf) + 6:.1f}" y="{y + bar - 6}" font-size="17" font-weight="700" fill="{colour}">{label}</text>')
            y += bar + gap
        y += 8
    for v in (0, 10, 20, 30, 40, 50):
        x = x0 + (x1 - x0) * v / vmax
        b.append(f'<line x1="{x:.1f}" y1="{y - 6}" x2="{x:.1f}" y2="{y}" stroke="#444" stroke-width="1"/>')
        b.append(f'<text x="{x:.1f}" y="{y + 18}" font-size="16" text-anchor="middle" fill="{INK}">{v}%</text>')
    b.append(f'<line x1="{x0}" y1="{y - 6}" x2="{x1}" y2="{y - 6}" stroke="#444" stroke-width="1"/>')
    h = y + 26
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" {FONT}>'
            f'<rect width="{W}" height="{h}" fill="#ffffff"/>' + "".join(b) + "</svg>"), h


if __name__ == "__main__":
    text, h = figure()
    (OUT / "figure_models.svg").write_text(text, encoding="utf-8")
    print("height", h)
