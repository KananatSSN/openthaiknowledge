"""Mendel's ideas, gametes, hair and ear lobes, four-o'clock flowers and rabbit coats.

Drawn with the illustration kit from ``otk.sets._support.progeny_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels
from .seedbed_pictures import _pea

GREEN, GREEN_EDGE = "#8cc26e", "#2f6a2a"
PURPLE, PALE = "#9a4fb8", "#fbfbf6"


def _rod(c: Canvas, x, y, long, tone, bands=(), wide=30):
    """An upright chromosome with coloured bands at fractions of its length."""
    c.solid(rounded(x - wide / 2, y - long, x + wide / 2, y + long, wide / 2), tone, depth=8, width=2.6, edge="#2f3a48")
    for share, band in bands:
        v = y - long + 2 * long * share
        c.solid([(x - wide / 2, v - 11), (x + wide / 2, v - 11), (x + wide / 2, v + 11), (x - wide / 2, v + 11)], band, depth=0, width=2, edge="#2f3a48")


# ---- Q81: what Mendel's ideas say -------------------------------------------
def make_pea_allele_ideas(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f7fb")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "versions":
            for y, tone in ((py + 118, PURPLE), (py + 278, PALE)):
                _rod(c, px + 176, y, 66, "#c3d0de", ((0.5, tone),), 38)
                c.arrow([(px + 224, y), (px + 330, y)], 8, INK, 24)
                _pea(c, px + 440, y - 6, 0.62, purple=tone == PURPLE, anthers=False, opened=False)
        elif part == "pairs":
            c.solid(rounded(px + 122, py + 34, px + 502, py + 362, 34), "#dcecc4", depth=18, shadow=4, width=3.6, edge=GREEN_EDGE)
            c.solid(ellipse(px + 312, py + 198, 128, 122), "#efe6f7", depth=8, width=3, edge="#6a4f94")
            _rod(c, px + 276, py + 198, 74, "#c3d0de", ((0.5, PURPLE),), 38)
            _rod(c, px + 348, py + 198, 74, "#e8c9b8", ((0.5, PALE),), 38)
        elif part == "gamete":
            for x, tone, rod in ((px + 180, PURPLE, "#c3d0de"), (px + 432, PALE, "#e8c9b8")):
                c.solid(ellipse(x, py + 204, 104, 132), "#f7e3a0", depth=20, shadow=4, width=3.4, edge="#8a6414")
                for k in range(16):
                    a = k * math.pi / 8
                    c.solid(ellipse(x + 104 * math.cos(a), py + 204 + 132 * math.sin(a), 6, 6), "#e0b84a", depth=2, width=1.4, edge="#8a6414")
                _rod(c, x, py + 204, 74, rod, ((0.5, tone),), 38)
        else:                                              # one of each, yet the flower is purple
            _rod(c, px + 134, py + 208, 74, "#c3d0de", ((0.5, PURPLE),), 38)
            _rod(c, px + 200, py + 208, 74, "#e8c9b8", ((0.5, PALE),), 38)
            c.arrow([(px + 240, py + 208), (px + 316, py + 208)], 8, INK, 24)
            _pea(c, px + 436, py + 196, 1.08, anthers=False)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q82: how many kinds of gamete ------------------------------------------
def make_gamete_counts(spec) -> Path:
    from otk.sets._support.progeny_diagrams import PAIRS
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7faf4")
    tones = ("#4f8fd0", "#e8762a", "#4fa05a", "#c0407a", "#8a5fc0")
    for part, (px, py) in zip(spec.parts, corners):
        count = PAIRS[part]
        cx, cy = px + 318, py + 200
        c.solid(rounded(px + 90, py + 24, px + 548, py + 374, 40), "#dcecc4", depth=20, shadow=4, width=3.6, edge=GREEN_EDGE)
        c.solid(ellipse(cx, cy, 206, 150), "#f3edf9", depth=9, width=3, edge="#6a4f94")
        for k in range(count):
            x = cx + (k - (count - 1) / 2) * 69
            long = 74 - 7 * k
            for s in (-1, 1):
                _rod(c, x + s * 16, cy, long, mix(tones[k], "#ffffff", 0.66), ((0.5, tones[k] if s < 0 else "#ffffff"),), 26)
                c.text(x + s * 16, cy, "ABDEG"[k] if s < 0 else "abdeg"[k], 21, "#ffffff" if s < 0 else INK)
    _letters(c, corners)
    return c.save(spec.asset_id)


def _hair_and_ear(c: Canvas, x, y, genes, size=1.0):
    """A lock of hair and an ear, as the genes make them."""
    hair, lobe = genes.split()
    for k in range(6):
        u = x - 66 * size + 17 * size * k
        pts = []
        for j in range(61):
            t = j / 60
            v = y - 76 * size + 152 * size * t
            if hair == "SS":
                pts.append((u, v))
            elif hair in ("CS", "SC"):
                pts.append((u + 6 * size * math.sin(t * 13), v))
            else:
                pts.append((u + 10 * size * math.sin(t * 38), v + 8 * size * math.cos(t * 38)))
        c.line(pts, 7 * size, "#2a1a10")
        c.line(pts, 3.6 * size, "#7a4a2a")
    ex = x + 74 * size
    if "E" in lobe:                                        # the lobe hangs free below the notch
        shape = smooth([(-14, 34), (-20, -20), (4, -58), (36, -48), (40, -8), (24, 24), (16, 50), (2, 66), (-14, 56), (-12, 42)], True)
    else:                                                  # the ear runs straight into the cheek
        shape = smooth([(-18, 50), (-20, -20), (4, -58), (36, -48), (40, -8), (22, 22), (2, 42)], True)
    c.solid(place(shape, ex, y, 0, size), "#f0c4a0", depth=11 * size, shadow=2, width=2.8, edge="#8a4f2a")
    c.line(place(smooth([(2, -34), (24, -32), (26, -8), (12, 8), (4, 22)]), ex, y, 0, size), 4 * size, "#b9764a")


# ---- Q83: hair and ear lobes ------------------------------------------------
def make_hair_and_lobes(spec) -> Path:
    from otk.sets._support.progeny_diagrams import FAMILIES
    c = Canvas(1200, 830)
    corners = _panels(c, "#fbf8f4")
    for part, (px, py) in zip(spec.parts, corners):
        for x, genes in zip((px + 156, px + 446), FAMILIES[part]):
            c.solid(rounded(x - 112, py + 90, x + 124, py + 288, 22), "#ffffff", depth=0, shadow=3, width=2.4, edge="#c3ced9")
            _hair_and_ear(c, x, py + 189, genes, 1.02)
            c.text(x + 6, py + 334, genes.replace(" ", "  "), 36)
        c.text(px + 307, py + 189, "×", 40)
    _letters(c, corners)
    return c.save(spec.asset_id)


def _four_oclock(c: Canvas, x, ground, genes):
    colour, height = genes.split()
    tone = {"RR": "#d9303a", "RW": "#f58fae", "WW": "#ffffff"}[colour]
    tall = 210 if "T" in height else 112
    c.line(smooth([(x, ground), (x + 5, ground - tall / 2), (x, ground - tall)]), 11, GREEN_EDGE)
    c.line(smooth([(x, ground), (x + 5, ground - tall / 2), (x, ground - tall)]), 7, GREEN)
    leaf = [(0, 0), *smooth([(0, 0), (24, -17), (58, 0)])[1:], *smooth([(58, 0), (24, 17), (0, 0)])[1:-1]]
    for k in range(4 if tall > 150 else 2):
        s = 1 if k % 2 else -1
        c.solid(place(leaf, x + 2, ground - 28 - 36 * k, -24 if s > 0 else 204), GREEN, depth=6, width=2.2, edge=GREEN_EDGE)
    for dx, dy, r in ((0, -tall - 10, 30), (-34, -tall + 26, 22), (36, -tall + 22, 22)):
        if dx:
            c.line([(x, ground - tall + 46), (x + dx, ground + dy)], 5, GREEN_EDGE)
        petals = [(r * (1 + 0.16 * math.cos(5 * a)) * math.cos(a - 1.57), r * (1 + 0.16 * math.cos(5 * a)) * math.sin(a - 1.57)) for a in [2 * math.pi * k / 60 for k in range(60)]]
        c.solid(place(petals, x + dx, ground + dy), tone, depth=8, shadow=1, width=2.4, edge="#8a3a4a")
        c.solid(ellipse(x + dx, ground + dy, r * 0.24, r * 0.24), "#f7d24a", depth=2, width=1.4, edge="#8a6414")


# ---- Q86: four-o'clock flowers ----------------------------------------------
def make_four_oclock_crosses(spec) -> Path:
    from otk.sets._support.progeny_diagrams import FLOWERS
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef7fb")
    for part, (px, py) in zip(spec.parts, corners):
        ground = py + 312
        c.solid(rounded(px + 70, ground, px + 560, ground + 18, 8), "#a57a4a", depth=5, width=2.2, edge="#5a3a1c")
        for x, genes in zip((px + 186, px + 446), FLOWERS[part]):
            _four_oclock(c, x, ground, genes)
            c.text(x, py + 358, genes.replace(" ", "  "), 33)
        c.text(px + 316, py + 210, "×", 46)
    _letters(c, corners)
    return c.save(spec.asset_id)


def _rabbit(c: Canvas, x, y, coat, face=1):
    body = {"+": "#a5703f", "k": "#a9b0ba", "h": "#fbf7f0", "c": "#ffffff"}[coat]
    ends = "#4a3a34" if coat == "h" else body
    edge = "#4a3018" if coat == "+" else "#4f5864"

    def p(points):
        return [(x + face * u, y + v) for u, v in points]
    c.solid(p(ellipse(-84, 16, 21, 20)), "#ffffff" if coat != "h" else ends, depth=6, width=2.4, edge=edge)
    c.solid(p(smooth([(-84, 20), (-70, -34), (-14, -50), (34, -26), (52, 14), (34, 54), (-60, 56)], True)), body, depth=18, shadow=3, width=2.8, edge=edge)
    if coat == "k":
        for k in range(16):
            u, v = -60 + 92 * ((k * 0.618) % 1), -28 + 66 * ((k * 0.7549) % 1)
            c.line(p([(u, v), (u - 8, v + 6)]), 2.4, "#5f6874")
    c.solid(p(ellipse(-34, 52, 34, 13)), ends, depth=6, width=2.4, edge=edge)
    c.solid(p(ellipse(38, 54, 20, 11)), ends, depth=5, width=2.4, edge=edge)
    for u, a in ((44, -16), (64, 6)):
        c.solid(p(place(ellipse(0, -36, 11, 38), u, -44, a)), ends, depth=6, width=2.4, edge=edge)
        c.solid(p(place(ellipse(0, -34, 4.6, 26), u, -44, a)), "#f2b9b4" if coat != "h" else "#7a625a", depth=0, width=1)
    c.solid(p(smooth([(26, -26), (46, -56), (80, -50), (98, -22), (84, 2), (48, 6)], True)), body, depth=11, width=2.8, edge=edge)
    if coat == "h":
        c.solid(p(ellipse(90, -20, 11, 12)), ends, depth=3, width=1.6, edge=edge)
    c.solid(p(ellipse(70, -32, 6, 6)), "#c0304a" if coat in "hc" else "#1f1a18", depth=2, width=1.4)
    c.solid(p(ellipse(97, -22, 5, 4)), "#e88a94", depth=0, width=1)


# ---- Q87: coats of rabbits --------------------------------------------------
def make_rabbit_coat_crosses(spec) -> Path:
    from otk.sets._support.progeny_diagrams import RABBITS, coat
    c = Canvas(1200, 885)
    corners = _panels(c, "#f1f8ea")
    names = {"+": "C⁺", "k": "Cᶜʰ", "h": "Cʰ", "c": "c"}
    for part, (px, py) in zip(spec.parts, corners):
        for x, pair, face in zip((px + 176, px + 440), RABBITS[part], (1, -1)):
            _rabbit(c, x, py + 210, coat(pair), face)
            c.text(x, py + 326, " ".join(names[a] for a in pair), 38)
        c.text(px + 308, py + 250, "×", 46)
    c.text(600, 857, "C⁺ brown   >   Cᶜʰ chinchilla   >   Cʰ Himalayan   >   c white", 28)
    _letters(c, corners)
    return c.save(spec.asset_id)
