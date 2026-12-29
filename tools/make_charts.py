"""Make images/progress-light.svg and images/progress-dark.svg from data/*/run.json: completed quests by hours of the model."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BENCHES = [("compact-claustrophobia", "Compact Claustrophobia", 30, 10), ("divine-journey-2", "Divine Journey 2 (partial)", 60, 20)]
THEMES = {"light": {"ink": "#1b1d17", "soft": "#5f6157", "line": "#d8d5ca", "mark": "#8f7720", "ground": "#ffffff"},
          "dark": {"ink": "#eeede6", "soft": "#a0a297", "line": "#34362f", "mark": "#d4ba5c", "ground": "#0d1117"}}
WIDTH, HEIGHT, TOP, BOTTOM, PANEL, LEFT, GAP, HIGH = 860, 330, 74, 280, 350, 44, 76, 200


def panel(name, title, end, step, left, c):
    run = json.loads((ROOT / "data" / name / "run.json").read_text(encoding="utf-8"))
    when = sorted(q["done"]["model"] for chapter in run["chapters"] for q in chapter["quests"] if "done" in q)
    x = lambda hours: left + PANEL * hours / end
    y = lambda quests: BOTTOM - (BOTTOM - TOP) * quests / HIGH
    out = [f'<text x="{left}" y="28" font-size="16" font-weight="600" fill="{c["ink"]}">{title}</text>',
           f'<text x="{left}" y="49" font-size="13" fill="{c["soft"]}">{run["done"]} of {run["total"]:,} quests, {run["date"]}</text>']
    for n in range(0, HIGH + 1, 50):
        out.append(f'<line x1="{left}" x2="{left + PANEL}" y1="{y(n):.1f}" y2="{y(n):.1f}" stroke="{c["line"]}"/>'
                   f'<text x="{left - 9}" y="{y(n) + 4:.1f}" text-anchor="end" font-size="13" fill="{c["soft"]}">{n}</text>')
    for h in range(0, end + 1, step):
        out.append(f'<text x="{x(h):.1f}" y="{BOTTOM + 21}" text-anchor="middle" font-size="13" fill="{c["soft"]}">{h} h</text>')
    path = f"M{x(0):.1f},{y(0):.1f}" + "".join(f"H{x(h):.1f}V{y(i):.1f}" for i, h in enumerate(when, 1)) + f'H{x(run["model_hours"]):.1f}'
    out.append(f'<path d="{path}" fill="none" stroke="{c["mark"]}" stroke-width="2" stroke-linejoin="round"/>'
               f'<circle cx="{x(run["model_hours"]):.1f}" cy="{y(len(when)):.1f}" r="4.5" fill="{c["mark"]}" stroke="{c["ground"]}" stroke-width="2"/>')
    return "\n".join(out)


for theme, c in THEMES.items():
    parts = [panel(*bench, LEFT + i * (PANEL + GAP), c) for i, bench in enumerate(BENCHES)]
    (ROOT / "images" / f"progress-{theme}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}" role="img" '
        f'aria-label="Completed quests by hours of model time" font-family="-apple-system,BlinkMacSystemFont,\'Segoe UI\',Helvetica,Arial,sans-serif">\n'
        + "\n".join(parts) + f'\n<text x="{LEFT}" y="{HEIGHT - 6}" font-size="13" fill="{c["soft"]}">Completed quests by hours of model time</text>\n</svg>\n',
        encoding="utf-8")
