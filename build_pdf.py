#!/usr/bin/env python3
"""Build the printable player packets.

    python3 build_pdf.py

jewel_heist_packet.pdf
  1. Instructions          (instructions.md, as hand-edited)
  2. Clues, all hours      (clues_all_hours.md)
  3. Six blank maps, 3 rows x 2 columns, with one shared legend at the bottom

jewel_heist_packet_split.pdf
  1. Instructions
  2. Detective A clues     (clues_detective_a.md: Hours 1, 3, 5)
  3. Detective B clues     (clues_detective_b.md: Hours 2, 4, 6)
  4. Six blank maps, as above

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
OUT_SPLIT = ROOT / "jewel_heist_packet_split.pdf"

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
.single { font-size: 13pt; line-height: 1.4; }
.single h2 { font-size: 15pt; }
.single .hour { margin-bottom: 22pt; }
.single .hour ol { padding-left: 24pt; }
.single .hour li { margin: 6pt 0; }

.maps { height: 9.75in; display: flex; flex-direction: column; }
.grid { flex: 1; display: grid; grid-template-columns: 1fr 1fr;
        grid-template-rows: repeat(3, 1fr); gap: 0.12in 0.22in; }
.grid img { width: 100%; height: 100%; object-fit: contain; }
.legend { height: 0.62in; border-top: 0.75pt solid #bbb; padding-top: 0.06in; }
.legend img { width: 100%; height: 100%; object-fit: contain; }
"""


def hour_blocks(path):
    blocks = []
    for block in re.split(r"^# ", path.read_text(), flags=re.M)[1:]:
        title, body = block.split("\n", 1)
        blocks.append(f'<div class="hour"><h2>{title.strip()}</h2>'
                      f'{markdown.markdown(body, extensions=["sane_lists"])}</div>')
    return blocks


def all_hours_page():
    blocks = hour_blocks(ROOT / "clues_all_hours.md")
    half = (len(blocks) + 1) // 2
    return (f'<section class="page clues"><h1>Jewel Heist — Clues</h1><div class="hours">'
            f'<div>{"".join(blocks[:half])}</div><div>{"".join(blocks[half:])}</div>'
            f'</div></section>')


def detective_page(letter):
    blocks = hour_blocks(ROOT / f"clues_detective_{letter.lower()}.md")
    return (f'<section class="page clues single"><h1>Jewel Heist — Detective {letter}</h1>'
            f'{"".join(blocks)}</section>')


def maps_page():
    svg = TEMPLATE.read_text()
    map_src = svg_variant(svg, MAP_VIEWBOX, drop_legend=True)
    legend_src = svg_variant(svg, LEGEND_VIEWBOX, drop_legend=False)
    maps = "".join(f'<img src="{map_src}" alt="Museum floor plan">' for _ in range(6))
    return (f'<section class="page maps"><div class="grid">{maps}</div>'
            f'<div class="legend"><img src="{legend_src}" alt="Legend"></div></section>')


def build_html(clue_pages):
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Jewel Heist</title><style>{CSS}</style></head>
<body>
<section class="page instructions">{md_html(ROOT / "instructions.md")}</section>
{clue_pages}
{maps_page()}
</body></html>"""


def print_pdf(chrome, html_text, out):
    with tempfile.TemporaryDirectory() as tmp:
        html = Path(tmp) / "packet.html"
        html.write_text(html_text)
        subprocess.run([chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        f"--user-data-dir={tmp}/profile", f"--print-to-pdf={out}",
                        html.as_uri()], check=True, capture_output=True)
    print(f"wrote {out.relative_to(ROOT)}")


def main():
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    if not chrome:
        sys.exit("google-chrome not found")
    print_pdf(chrome, build_html(all_hours_page()), OUT)
    print_pdf(chrome, build_html(detective_page("A") + detective_page("B")), OUT_SPLIT)


if __name__ == "__main__":
    main()
