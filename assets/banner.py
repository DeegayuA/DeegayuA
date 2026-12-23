"""Draws the profile banner: a simplified single-line diagram of a microgrid.

Run:  pip install fonttools && python3 assets/banner.py path/to/Kanit-Regular.ttf
Makes assets/banner-light.svg and assets/banner-dark.svg.

Text is saved as outlines, so it looks the same on every device and needs no web font.
"""
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

W, H = 1280, 452
BUS_X, BUS_END, BUS_Y = 48, 806, 214

THEMES = {
    "light": dict(ink="#1A1D22", soft="#5A626C", line="#B9C0C8", red="#D92D20", yellow="#D99A00", blue="#1F5FD0", go="#12805C"),
    "dark": dict(ink="#E6EDF3", soft="#9AA5B1", line="#3D4650", red="#FF6B5E", yellow="#F2BD42", blue="#6AA6FF", go="#4BD3A0"),
}

font = TTFont(sys.argv[1])
glyphs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm


def text(x, y, s, size, fill, anchor="start"):
    scale = size / upm
    width = sum(glyphs[cmap[ord(c)]].width for c in s) * scale
    x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
    pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for c in s:
        g = glyphs[cmap[ord(c)]]
        g.draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
        x += g.width * scale
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'


def draw(t):
    out = []
    add = out.append
    ink, soft, line = t["ink"], t["soft"], t["line"]

    def stroke(d, color=ink, w=2.5, extra=""):
        add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')

    def flow(d, color):
        stroke(d, color, 4, 'class="flow" stroke-dasharray="7 9"')

    # Sources: symbol, breaker, feeder to the bus
    sources = [("Solar", 110), ("Batteries", 262), ("Wind", 414), ("Grid", 566), ("Generator", 718)]
    top, bus_top = 108, BUS_Y - 10
    for name, x in sources:
        add(text(x, 30, name, 21, ink, "middle"))
        standby = name == "Generator"
        if name == "Solar":
            stroke(f"M{x-28} 96 L{x-18} 58 H{x+28} L{x+18} 96 Z M{x-23} 77 H{x+23} M{x-2} 58 L{x-8} 96 M{x+13} 58 L{x+5} 96")
        elif name == "Batteries":
            stroke(f"M{x-26} 62 H{x+26} M{x-13} 72 H{x+13} M{x-26} 84 H{x+26} M{x-13} 94 H{x+13} M{x} 94 V{top}")
        elif name == "Wind":
            stroke(f"M{x} 74 V{top}")
            add(f'<g class="spin" style="transform-origin:{x}px 72px">')
            for a in (0, 120, 240):
                stroke(f"M{x} 72 C{x+6} 62 {x+4} 50 {x} 44", extra=f'transform="rotate({a} {x} 72)"')
            add(f'</g><circle cx="{x}" cy="72" r="3.5" fill="{ink}"/>')
        elif name == "Grid":  # transformer: two linked windings
            add(f'<g fill="none" stroke="{ink}" stroke-width="2.5"><circle cx="{x}" cy="66" r="15"/><circle cx="{x}" cy="87" r="15"/></g>')
            stroke(f"M{x} 102 V{top}")
        else:
            add(f'<circle cx="{x}" cy="78" r="23" fill="none" stroke="{soft}" stroke-width="2.5"/>')
            add(text(x, 86, "G", 23, soft, "middle"))
            stroke(f"M{x} 101 V{top}", soft)
        if standby:  # open breaker: the generator waits
            stroke(f"M{x} {top} V134 M{x} 160 L{x-15} 137 M{x} 160 V{bus_top}", soft)
            add(text(x + 16, 156, "standby", 16, soft))
        else:
            stroke(f"M{x} {top} V{bus_top}", line)
            flow(f"M{x} {top} V{bus_top}", t["go"])
            stroke(f"M{x-6} 140 L{x+6} 152 M{x+6} 140 L{x-6} 152", w=3)

    # Three-phase bus: red, yellow, blue
    for i, c in enumerate(("red", "yellow", "blue")):
        y = BUS_Y - 8 + i * 8
        stroke(f"M{BUS_X} {y} H{BUS_END}", t[c], 5)

    # Loads: meter, feeder, arrow
    bottom = BUS_Y + 12
    for name, x in (("Main building", 186), ("Air conditioning", 414), ("Workshop", 642)):
        stroke(f"M{x} {bottom} V312", line)
        flow(f"M{x} {bottom} V308", t["go"])
        add(f'<path d="M{x-10} 304 H{x+10} L{x} 322 Z" fill="{ink}"/>')
        add(f'<circle cx="{x}" cy="262" r="13" fill="none" stroke="{ink}" stroke-width="2.5"/>')
        add(text(x + 24, 269, "meter", 16, soft))
        add(text(x, 350, name, 21, ink, "middle"))

    # Energy manager: reads everything, switches nothing
    px, pw = 914, 326
    add(f'<rect x="{px}" y="48" width="{pw}" height="246" fill="none" stroke="{ink}" stroke-width="2.5"/>')
    add(text(px + 20, 86, "AI energy manager", 25, ink))
    x0, now, x1, base = px + 20, px + 128, px + pw - 20, 226
    add(f'<path d="M{now} 131 C{now+18} 112 {now+44} 104 {now+66} 122 C{now+100} 146 {now+128} 190 {x1} 216 L{x1} {base} C{now+130} 226 {now+100} 216 {now+70} 180 C{now+44} 154 {now+20} 150 {now} 131 Z" fill="{t["go"]}" opacity=".22"/>')
    stroke(f"M{x0} {base} H{x1}", line, 2)
    stroke(f"M{x0} 224 C{x0+40} 222 {x0+62} 168 {now} 131", t["go"], 4)
    stroke(f"M{now} 131 C{now+22} 124 {now+44} 126 {now+68} 148 C{now+98} 178 {now+126} 208 {x1} 222", t["go"], 3.5, 'stroke-dasharray="7 8"')
    stroke(f"M{now} 106 V{base}", soft, 2, 'stroke-dasharray="3 6"')
    add(f'<circle cx="{now}" cy="131" r="5.5" fill="{t["go"]}"/>')
    add(text(now - 8, 120, "now", 16, soft, "end"))
    add(text(x0, 252, "Forecasts solar and load for 48 hours.", 16, soft))
    add(text(x0, 276, "Writes a new plan every 15 minutes.", 16, soft))

    # Readings in, advice out, and a lock on the way back
    stroke(f"M{BUS_END+8} 176 H{px-12} M{px-20} 169 L{px-11} 176 L{px-20} 183", t["blue"], 2.5, 'class="read" stroke-dasharray="7 7"')
    add(text(BUS_END + 10, 163, "readings", 17, soft))
    stroke(f"M{px-2} 254 H{BUS_END+68}", line, 2.5, 'stroke-dasharray="7 7"')
    lx, ly = BUS_END + 46, 252
    add(f'<rect x="{lx-14}" y="{ly-8}" width="28" height="22" rx="3" fill="{t["yellow"]}"/>')
    stroke(f"M{lx-8} {ly-9} V{ly-16} a8 8 0 0 1 16 0 V{ly-9}", t["yellow"], 3.5)
    add(text(lx, ly + 38, "advice only,", 16, soft, "middle"))
    add(text(lx, ly + 57, "people switch", 16, soft, "middle"))

    # Title block, as on an engineering drawing
    add(f'<path d="M{BUS_X} 382 H{px+pw} V440 H{BUS_X} Z M452 382 V440 M{px} 382 V440" fill="none" stroke="{line}" stroke-width="2"/>')
    add(text(BUS_X + 20, 420, "Deeghayu Adhikari", 27, ink))
    add(text(472, 420, "AI + industrial IoT tech lead", 27, ink))
    add(text(px + 20, 418, "From the PLC to the screen", 22, soft))

    css = (
        ".flow{animation:f 1.6s linear infinite}.read{animation:r 1.4s linear infinite}.spin{animation:s 7s linear infinite}"
        "@keyframes f{to{stroke-dashoffset:-32}}@keyframes r{to{stroke-dashoffset:-28}}@keyframes s{to{transform:rotate(360deg)}}"
        "@media(prefers-reduced-motion:reduce){.flow,.read,.spin{animation:none}}"
    )
    title = "Single-line diagram of a microgrid. An AI energy manager reads it and gives advice; people do the switching."
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"><title>{title}</title><style>{css}</style>{"".join(out)}</svg>\n'


here = Path(__file__).parent
for name, theme in THEMES.items():
    (here / f"banner-{name}.svg").write_text(draw(theme), encoding="utf8")
    print(f"banner-{name}.svg", (here / f"banner-{name}.svg").stat().st_size, "bytes")
