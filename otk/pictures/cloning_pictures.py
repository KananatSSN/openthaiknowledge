"""A PCR template, a gel for GMOs, a plasmid's cutting places and restriction maps.

Drawn with the illustration kit from ``otk.sets._support.cloning_diagrams``. Every picture
is original; the sequences are made up.
"""

from __future__ import annotations

import math
from pathlib import Path

from .gene_pictures import BASES, _ring
from .illustration import INK, Canvas, mix, rounded
from .process_pictures import _letters, _panels


# ---- Q32: where two primers meet the template -------------------------------

def make_pcr_template(spec) -> Path:
    c = Canvas(1200, 480)
    c.solid(rounded(14, 14, 1186, 466, 30), "#f6f9fb", depth=0, edge="#c3ced9", width=2)

    def at(k):
        return 162 + 31 * (k % 30) + 26 * (k % 30 // 10)
    for row in range(5):
        y = 74 + 82 * row
        for block in range(3):
            x = at(10 * block)
            c.solid(rounded(x - 18, y - 27, x + 297, y + 27, 12), "#ffffff", depth=0, edge="#d7e0e8", width=1.6)
        c.text(92, y, str(30 * row + 1), 25, "#6a7886")
        for k in range(30):
            base = spec.sequence[30 * row + k]
            c.text(at(k), y, base, 29, mix(BASES[base], "#1c2430", 0.22))
    c.text(40, 74, "5′", 29)
    c.text(1172 - 12, 74 + 82 * 4, "3′", 29)
    return c.save(spec.asset_id)


# ---- Q33: a gel that looks for GMOs -----------------------------------------

def make_gmo_gel(spec) -> Path:
    from otk.sets._support.cloning_diagrams import GEL_LANES
    c = Canvas(1200, 800)
    c.solid(rounded(150, 90, 1010, 780, 26), "#24324d", depth=22, shadow=8, edge="#121a2b", width=3, light=0.2)

    def level(size):
        return 210 + 500 * math.log(500 / size) / math.log(10)

    def band(x, size, amount, colour="#dff3ff"):
        y, half = level(size), 3 + 3.1 * amount
        for grow, alpha in ((13, 0.10), (7, 0.18)):
            c.shape(rounded(x - 46 - grow, y - half - grow, x + 46 + grow, y + half + grow, half + grow), colour, depth=0, alpha=alpha)
        c.shape(rounded(x - 46, y - half, x + 46, y + half, min(half, 8)), colour, depth=6)
    lanes = [230] + [372 + 138 * k for k in range(4)] + [926]
    for x in lanes:
        c.shape(rounded(x - 48, 118, x + 48, 142, 5), "#0f1728", depth=0)
        c.outline(rounded(x - 48, 118, x + 48, 142, 5), 2, "#7f93b3")
    for size in (500, 400, 350, 300, 250, 200, 150, 100, 50):
        band(lanes[0], size, 0.9, "#ffffff")
        c.text(92, level(size), str(size), 25)
        c.line([(130, level(size)), (150, level(size))], 3, INK)
    c.text(92, 60, "bp", 25)
    for i, (x, part) in enumerate(zip(lanes[1:], spec.parts)):
        for size, amount in zip((250, 150), GEL_LANES[part]):
            if amount:
                band(x, size, amount)
        c.badge(x, 48, str(i + 1), 29)
    for size in (250, 150):
        band(lanes[5], size, 2)
    c.text(lanes[5], 48, "+", 44)
    for size, words in ((250, "gene A"), (150, "GMO")):
        c.line([(1010, level(size)), (1036, level(size))], 3, INK)
        c.text(1104, level(size), words, 27)
    return c.save(spec.asset_id)


# ---- Q34: a plasmid and four places to cut it -------------------------------

def make_plasmid_sites(spec) -> Path:
    from otk.sets._support.cloning_diagrams import PLASMID_SITES
    c = Canvas(1200, 800)
    x, y, r = 600, 400, 252

    def at(turn, far):
        a = math.radians(turn - 90)
        return x + far * math.cos(a), y + far * math.sin(a)
    for start, stop, colour in ((0, 360, "#9aa7b4"), (262, 338, "#e08a3c"), (22, 78, "#3f78c4"), (156, 204, "#3f9d6b")):
        path = [at(start + (stop - start) * k / 60, r) for k in range(61)]
        c.tube(path, 46, colour, depth=24, shadow=5)
    for turn, words, colour, far in ((300, "ampR", "#a85a14", 162), (50, "lacZ", "#24569c", 166), (180, "ori", "#23704a", 186)):
        c.text(*at(turn, far), words, 34, colour)
    c.text(x, y, "Plasmid", 36)
    for i, part in enumerate(spec.parts):
        turn = PLASMID_SITES[part]
        c.line([at(turn, r - 34), at(turn, r + 34)], 7, "#1c2430")
        c.line([at(turn, r + 34), at(turn, r + 66)], 3, "#1c2430")
        c.badge(*at(turn, r + 96), str(i + 1), 31)
    return c.save(spec.asset_id)


# ---- Q36: four restriction maps ---------------------------------------------

SITE_COLOURS = {"NotI": "#8a4fb0", "HindIII": "#c9443c", "EcoRI": "#2f7d4f"}


def make_restriction_maps(spec) -> Path:
    from otk.sets._support.cloning_diagrams import PLASMID_SIZE, RESTRICTION_MAPS
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        x, y, r = px + 304, py + 203, 104
        _ring(c, x, y, r, "#6f8fc0")
        c.text(x, y - 15, f"{PLASMID_SIZE:,}", 26)
        c.text(x, y + 16, "bp", 24)
        for name, places in RESTRICTION_MAPS[part].items():
            for place in places:
                a = 2 * math.pi * place / PLASMID_SIZE - math.pi / 2
                ux, uy = math.cos(a), math.sin(a)
                c.line([(x + (r - 20) * ux, y + (r - 20) * uy), (x + (r + 24) * ux, y + (r + 24) * uy)], 6, SITE_COLOURS[name])
                tx = x + (r + 32) * ux + math.copysign(min(1, 1.7 * abs(ux)), ux) * 50
                ty = y + (r + 34) * uy + (20 * uy if abs(uy) > 0.8 else 0)
                c.text(tx, ty - 12, name, 23, SITE_COLOURS[name])
                c.text(tx, ty + 13, f"{place:,}", 22, "#4b5866")
    _letters(c, corners)
    return c.save(spec.asset_id)
