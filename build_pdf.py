#!/usr/bin/env python3
"""Build the printable player packet: jewel_heist_packet.pdf

    python3 build_pdf.py

Pages:
  1. Instructions          (instructions.md, as hand-edited)
  2. Clues, all hours      (clues_all_hours.md)
  3. Six blank maps, 3 rows x 2 columns, with one shared legend at the bottom

The maps come from assets/museum_floorplan_template.svg. The template file
itself is never modified: each map is an in-memory copy with the legend
group removed and the viewBox cropped, and the legend is a second copy cropped
to just the legend. Rendering is HTML -> PDF via headless Chrome, so the maps
stay vector. Needs the `markdown` Python package and google-chrome.
"""
import base64
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT / "assets" / "museum_floorplan_template.svg"
OUT = ROOT / "jewel_heist_packet.pdf"

MAP_VIEWBOX = "52 22 900 724"      # header + floor plan + room labels, no legend
LEGEND_VIEWBOX = "60 770 870 76"   # legend icons and captions only


def svg_variant(svg, viewbox, drop_legend):
    if drop_legend:
        svg, n = re.subn(r'<g id="layer-legend">.*?</g>\s*', "", svg, flags=re.S)
        if n != 1:
            sys.exit("expected exactly one <g id=\"layer-legend\"> in the template")
    head = re.search(r"<svg\b[^>]*>", svg).group(0)
    new_head = re.sub(r'viewBox="[^"]*"', f'viewBox="{viewbox}"', head)
    new_head = re.sub(r'\s(width|height)="[^"]*"', "", new_head)
    svg = svg.replace(head, new_head, 1)
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


def md_html(path):
    text = path.read_text()
    # Python-Markdown nests lists only at 4-space indents; the source uses 3.
    text = re.sub(r"^ {3}- ", "    - ", text, flags=re.M)
    return markdown.markdown(text, extensions=["tables", "sane_lists"])


CSS = """
@page { size: Letter; margin: 0.55in 0.6in; }
* { box-sizing: border-box; }
body { font-family: "Inter", "Noto Sans", "DejaVu Sans", Arial, sans-serif;
       color: #1a1a1a; font-size: 9.9pt; line-height: 1.36; margin: 0; }
.page { break-after: page; }
.page:last-child { break-after: auto; }
h1, h2 { font-family: "Noto Serif", "DejaVu Serif", Georgia, serif; font-weight: 700;
         letter-spacing: 0.02em; }
h1 { font-size: 22pt; margin: 0 0 4pt; padding-bottom: 6pt;
     border-bottom: 2.5pt double #1a1a1a; }
h2 { font-size: 12.5pt; margin: 12pt 0 5pt; text-transform: uppercase;
     letter-spacing: 0.12em; border-bottom: 0.75pt solid #999; padding-bottom: 2pt; }
p { margin: 5pt 0; }
ol, ul { margin: 4pt 0; padding-left: 20pt; }
li { margin: 2.5pt 0; }
li ul { margin: 2pt 0; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0; font-size: 9.4pt; }
th, td { border-bottom: 0.6pt solid #cfcfcf; padding: 3.5pt 6pt; text-align: left;
         vertical-align: top; }
th { font-family: "Noto Serif", Georgia, serif; border-bottom: 1.2pt solid #1a1a1a; }
td:first-child { width: 46%; }
em { color: #333; }

.clues h1 { margin-bottom: 14pt; }
.clues { font-size: 10.6pt; line-height: 1.33; }
.clues h2 { font-size: 13.5pt; }
.hours { display: grid; grid-template-columns: 1fr 1fr; column-gap: 0.45in; }
.hour { break-inside: avoid; margin: 0 0 12pt; }
.hour h2 { margin-top: 0; }
.hour ol { padding-left: 18pt; }
.hour li { margin: 3.5pt 0; }

.maps { height: 9.75in; display: flex; flex-direction: column; }
.grid { flex: 1; display: grid; grid-template-columns: 1fr 1fr;
        grid-template-rows: repeat(3, 1fr); gap: 0.12in 0.22in; }
.grid img { width: 100%; height: 100%; object-fit: contain; }
.legend { height: 0.62in; border-top: 0.75pt solid #bbb; padding-top: 0.06in; }
.legend img { width: 100%; height: 100%; object-fit: contain; }
"""


def build_html():
    svg = TEMPLATE.read_text()
    map_src = svg_variant(svg, MAP_VIEWBOX, drop_legend=True)
    legend_src = svg_variant(svg, LEGEND_VIEWBOX, drop_legend=False)

    clue_md = (ROOT / "clues_all_hours.md").read_text()
    hours = re.split(r"^# ", clue_md, flags=re.M)[1:]
    hour_blocks = []
    for block in hours:
        title, body = block.split("\n", 1)
        hour_blocks.append(f'<div class="hour"><h2>{title.strip()}</h2>'
                           f'{markdown.markdown(body, extensions=["sane_lists"])}</div>')

    half = (len(hour_blocks) + 1) // 2
    hours_html = (f'<div>{"".join(hour_blocks[:half])}</div>'
                  f'<div>{"".join(hour_blocks[half:])}</div>')
    maps = "".join(f'<img src="{map_src}" alt="Museum floor plan">' for _ in range(6))
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Jewel Heist</title><style>{CSS}</style></head>
<body>
<section class="page instructions">{md_html(ROOT / "instructions.md")}</section>
<section class="page clues"><h1>Jewel Heist — Clues</h1>
<div class="hours">{hours_html}</div></section>
<section class="page maps"><div class="grid">{maps}</div>
<div class="legend"><img src="{legend_src}" alt="Legend"></div></section>
</body></html>"""


def main():
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    if not chrome:
        sys.exit("google-chrome not found")
    with tempfile.TemporaryDirectory() as tmp:
        html = Path(tmp) / "packet.html"
        html.write_text(build_html())
        subprocess.run([chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        f"--user-data-dir={tmp}/profile", f"--print-to-pdf={OUT}",
                        html.as_uri()], check=True, capture_output=True)
    print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
