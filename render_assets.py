#!/usr/bin/env python3
"""Stamp solution overlays onto the locked floor-plan template.

Reads assets/museum_floorplan_template.svg as text and changes exactly two
things per hour: the "HOUR ____" header text, and a <g id="layer-solution">
inserted immediately before the closing </svg>. Every other byte of the
template is copied through unchanged.

    python3 render_assets.py        # writes svg/solution_hour1.svg .. hour6.svg
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT / "assets" / "museum_floorplan_template.svg"
DATA = ROOT / "puzzle_data.json"
OUT = ROOT / "svg"

OX, OY, CELL = 175, 98, 80
PLACEHOLDER = "HOUR ____"


def center(row, col):
    return OX + col * CELL + CELL / 2, OY + row * CELL + CELL / 2


def overlay(placements, holder):
    parts = ['<g id="layer-solution" font-family="Inter, Arial, sans-serif">']
    for s in sorted(placements):
        x, y = center(*placements[s])
        if s == holder:
            parts.append(
                f'  <circle cx="{x:g}" cy="{y:g}" r="31" fill="#f6e7b0" fill-opacity="0.55" '
                f'stroke="#b8860b" stroke-width="3"/>')
            parts.append(
                f'  <path d="M {x + 22:g} {y - 34:g} l 8 9 l -8 11 l -8 -11 Z" '
                f'fill="#b8860b" stroke="#1a1a1a" stroke-width="1.2"/>')
        parts.append(
            f'  <text x="{x:g}" y="{y:g}" text-anchor="middle" dominant-baseline="central" '
            f'font-size="38" font-weight="800" fill="#1a1a1a" stroke="#ffffff" '
            f'stroke-width="5" paint-order="stroke">{s}</text>')
    parts.append("</g>")
    return "\n".join(parts) + "\n"


def render(template, hour, placements, holder):
    if template.count(PLACEHOLDER) != 1:
        raise SystemExit(f"expected exactly one '{PLACEHOLDER}' in template")
    cut = template.rstrip().rfind("</svg>")
    if cut < 0:
        raise SystemExit("template has no closing </svg>")
    body = template[:cut].replace(PLACEHOLDER, f"HOUR {hour}")
    return body + overlay(placements, holder) + template[cut:]


def main():
    template = TEMPLATE.read_text()
    data = json.loads(DATA.read_text())
    OUT.mkdir(exist_ok=True)
    for ev in data["jewel_timeline"]:
        h = ev["hour"]
        placements = {s: tuple(p) for s, p in data["schedule"][str(h)].items()}
        svg = render(template, h, placements, ev["holder_after"])
        path = OUT / f"solution_hour{h}.svg"
        path.write_text(svg)
        print(f"wrote {path.relative_to(ROOT)}  (Jewel holder: {ev['holder_after'] or 'none yet'})")


if __name__ == "__main__":
    main()
