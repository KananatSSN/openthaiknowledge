"""Skin in heat and cold, collecting ducts, sodium in the nephron, copying, codons and DNA tools.

Drawn with the illustration kit from ``otk.sets._support.recipe_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.recipe_diagrams import DUCTS, SKINS, STRANDS

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

RED, BLUE, VIOLET = "#d0304a", "#3f8fd0", "#a884c8"
LETTERS = {"A": "#4fae54", "T": "#e08a2e", "G": "#5a62c4", "C": "#2f9fc0"}


# ---- Q45: skin and body heat -----------------------------------------------------
def make_heat_and_skin(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fbf7f4")
    for part, (px, py) in zip(spec.parts, corners):
        wide, sweat = SKINS[part]
        x0, x1 = px + 80, px + 558
        c.solid([(x0, py + 118), *smooth([(x0, py + 118), (px + 200, py + 112), (px + 330, py + 120), (px + 450, py + 112), (x1, py + 118)])[1:], (x1, py + 366), (x0, py + 366)], "#f8d2be", depth=0, width=2.6, edge="#a5705a")
        c.solid([(x0, py + 118), *smooth([(x0, py + 118), (px + 200, py + 112), (px + 330, py + 120), (px + 450, py + 112), (x1, py + 118)])[1:], (x1, py + 152), (x0, py + 152)], "#e8a98a", depth=0, width=2, edge="#a5705a")
        c.solid([(x0, py + 318), (x1, py + 318), (x1, py + 366), (x0, py + 366)], "#fbe9b8", depth=0, width=1.4, edge="#c9a860")
        for k in range(9):
            c.solid(ellipse(x0 + 28 + 53 * k, py + 343, 22, 17), "#fdf3d4", depth=5, width=1.6, edge="#c9a860")
        for x in (px + 176, px + 470):                     # hairs
            c.solid(smooth([(x - 11, py + 116), (x - 13, py + 240), (x, py + 262), (x + 13, py + 240), (x + 11, py + 116)], True), "#c98a6a", depth=5, width=2.2, edge="#7a4a34")
            c.line(smooth([(x, py + 244), (x, py + 130), (x + (26 if wide else 3), py + 58)]), 6, "#4a2f1c")
        w = 25 if wide else 8                              # loop of vessel near the surface
        loop = smooth([(px + 214, py + 336), (px + 220, py + 230), (px + 262, py + 188), (px + 318, py + 182), (px + 370, py + 190), (px + 412, py + 230), (px + 420, py + 336)])
        c.line(loop, w + 6, "#6a141c")
        c.tube(loop, w, "#e0505a", depth=w * 0.35)
        for dx in (-44, 0, 44):
            c.line(smooth([(px + 318 + dx, py + 184), (px + 318 + dx, py + 162)]), w * 0.55 + 4, "#6a141c")
            c.line(smooth([(px + 318 + dx, py + 184), (px + 318 + dx, py + 162)]), w * 0.55, "#e0505a")
        gx = px + 318                                      # coiled gland and its duct
        coil = [(gx + 27 * math.sin(t * 0.62), py + 284 + 21 * math.sin(t * 0.94 + 0.6)) for t in range(40)]
        duct = smooth([(gx, py + 262), (gx + 9, py + 226), (gx - 7, py + 190), (gx + 6, py + 154), (gx, py + 116)])
        for line, a in ((smooth(coil), 12), (duct, 11)):
            c.line(line, a, "#1f4a7a")
            c.line(line, a - 5, "#8fc4ee")
        if sweat:
            for dx, dy, r in ((0, 88, 1.25), (-34, 100, 0.8), (36, 100, 0.8), (-6, 50, 0.95)):
                c.solid(smooth([(gx + dx, py + dy - 21 * r), (gx + dx + 14 * r, py + dy + 5 * r), (gx + dx, py + dy + 18 * r), (gx + dx - 14 * r, py + dy + 5 * r)], True), "#6fb8e8", depth=6, shadow=1, width=2, edge="#1f5a8a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q46: what makes urine strong --------------------------------------------------
def make_duct_gradients(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7f9fb")
    for part, (px, py) in zip(spec.parts, corners):
        salty, adh = DUCTS[part]
        for k in range(6):
            tone = mix("#fdeedd", "#d9823a", 0.14 * k + 0.05) if salty else "#fdeedd"
            c.solid([(px + 80, py + 44 + 53 * k), (px + 558, py + 44 + 53 * k), (px + 558, py + 98 + 53 * k), (px + 80, py + 98 + 53 * k)], tone, depth=0, width=0.4, edge=tone)
        if salty:
            for k in range(26):
                r = (0, 1, 1, 2, 2, 2, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 4, 5, 5, 5, 5, 5, 5, 5, 5)[k]
                before = (0, 1, 3, 6, 11, 18)[r]
                total = (1, 2, 3, 5, 7, 8)[r]
                j = k - before
                side = -1 if j % 2 == 0 else 1
                x = px + 318 + side * (104 + 38 * (j // 2) + 9 * (r % 2) + (12 if total < 4 else 0))
                c.solid(ellipse(x, py + 70 + 53 * r + (7 if j % 4 < 2 else -7), 8, 8), "#8a4ab0", depth=3, width=1.6, edge="#3f1a5a")
        else:
            for x, y in ((150, 110), (196, 230), (474, 160), (440, 300), (140, 330)):
                c.solid(ellipse(px + x, py + y, 8, 8), "#8a4ab0", depth=3, width=1.6, edge="#3f1a5a")
        gx = px + 318
        for s in (-1, 1):
            for k in range(7):
                y = py + 46 + 46 * k
                c.solid(rounded(gx + s * 49 - 19, y, gx + s * 49 + 19, y + 43, 6), "#f6d9a8", depth=7, width=2.2, edge="#8a6424")
                c.solid(ellipse(gx + s * 49, y + 21, 7, 9), "#8a5a9a", depth=2, width=1.2)
        out = salty and adh
        c.solid([(gx - 29, py + 46), (gx + 29, py + 46), (gx + 29, py + 367), (gx - 29, py + 367)], "#fbf2a8" if not out else "#f2c02a", depth=0, width=1.6, edge="#a58a1a")
        if out:
            for k in range(6):                             # paler at the top
                c.solid([(gx - 28, py + 47 + 26 * k), (gx + 28, py + 47 + 26 * k), (gx + 28, py + 74 + 26 * k), (gx - 28, py + 74 + 26 * k)], mix("#fbf2a8", "#f2c02a", k / 6), depth=0, width=0.4, edge=mix("#fbf2a8", "#f2c02a", k / 6))
        if adh:
            for s in (-1, 1):
                for k in range(7):
                    y = py + 67 + 46 * k
                    c.solid(ellipse(gx + s * 70, y, 7, 11), "#3f8fd0", depth=3, width=1.8, edge="#123f6a")
        if out:
            for s in (-1, 1):
                for k in range(4):
                    y = py + 112 + 62 * k
                    c.arrow([(gx + s * 20, y), (gx + s * 98, y)], 7, "#2f7fd0", 22)
        c.arrow([(gx, py + 318), (gx, py + 362)], 6 if out else 14, "#8a6a0a", 18 if out else 34)
    c.solid(ellipse(296, 857, 9, 9), "#8a4ab0", depth=3, width=1.6, edge="#3f1a5a")
    c.text(346, 857, "salt", 25)
    c.solid(ellipse(480, 857, 8, 13), "#3f8fd0", depth=3, width=1.8, edge="#123f6a")
    c.text(690, 857, "water door opened by ADH", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q47: sodium taken back along the nephron -----------------------------------------
def make_sodium_shares(spec) -> Path:
    c = Canvas(1240, 900)
    c.solid(rounded(12, 12, 1228, 888, 30), "#fbf6ef", depth=0, width=2.2, edge="#c3ced9")
    c.solid(rounded(20, 440, 1220, 880, 26), "#f6e3cc", depth=0, width=0.4, edge="#f6e3cc")
    tube = {
        "proximal": smooth([(268, 176), (340, 150), (380, 220), (322, 268), (372, 318), (450, 270), (470, 330), (440, 400)]),
        "loop": smooth([(440, 396), (436, 520), (436, 700), (474, 790), (516, 700), (520, 520), (524, 380)]),
        "distal": smooth([(524, 384), (530, 290), (596, 236), (656, 282), (616, 338), (686, 372), (762, 312), (846, 300)]),
        "collecting": smooth([(850, 110), (850, 300), (850, 600), (850, 850)]),
    }
    tones = {"proximal": ("#f0a05a", "#7a4210"), "loop": ("#7fb8e0", "#1f4a7a"), "distal": ("#8fc86a", "#2f5a1f"), "collecting": ("#e8c84a", "#7a5c0a")}
    for name in ("collecting", "distal", "loop", "proximal"):
        w = 54 if name == "collecting" else 42 if name != "loop" else 34
        c.line(tube[name], w + 8, tones[name][1])
        c.tube(tube[name], w, tones[name][0], depth=14)
    c.solid(ellipse(206, 190, 88, 84), "#f8dcc0", depth=16, shadow=4, width=4, edge="#8a5a34")
    for k in range(4):
        loop = [(196 + 21 * (k - 1.5) + 25 * math.sin(t * 0.5 + k), 190 + 45 * math.sin(t * 0.29 + 1.7 * k)) for t in range(23)]
        c.line(smooth(loop), 13, "#7a141c")
        c.line(smooth(loop), 8, "#e0505a")
    for (x0, y0), (x1, y1) in (((64, 122), (146, 162)), ((146, 224), (64, 262))):
        c.line([(x0, y0), (x1, y1)], 27, "#7a141c")
        c.tube([(x0, y0), (x1, y1)], 19, "#e0505a", depth=6)
    flows = {"proximal": ((318, 282), (236, 390), 26), "loop": ((522, 590), (630, 590), 14), "distal": ((700, 372), (720, 462), 7), "collecting": ((878, 560), (960, 560), 4.5)}
    for name, (a, b, w) in flows.items():                  # arrow as thick as its share
        c.arrow([a, b], w, "#8a3fb0", max(24, w * 2.3))
    places = {"proximal": ((450, 292), (610, 130)), "loop": ((436, 640), (260, 720)), "distal": ((610, 238), (740, 160)), "collecting": ((850, 720), (1040, 780))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    c.arrow([(1010, 380), (1070, 380)], 11, "#8a3fb0", 30)
    c.text(1128, 380, "Na⁺", 30)
    return c.save(spec.asset_id)


# ---- Q48: copying a gene into RNA --------------------------------------------------------
def make_copying_dna(spec) -> Path:
    c = Canvas(1240, 760)
    c.solid(rounded(12, 12, 1228, 748, 30), "#f6f9fc", depth=0, width=2.2, edge="#c3ced9")
    y = 330
    top = lambda x: y - (46 if x < 260 or x > 980 else 46 + 74 * min(1, (x - 260) / 90, (980 - x) / 90))
    low = lambda x: y + (46 if x < 260 or x > 980 else 46 + 34 * min(1, (x - 260) / 90, (980 - x) / 90))
    c.solid(smooth([(560, 330), (600, 196), (740, 150), (900, 176), (980, 270), (992, 380), (920, 486), (760, 520), (610, 480)], True), "#c8b4e8", depth=44, shadow=6, width=4, edge="#4a2f8a")
    tones = "ATGCCGATTGCAAGTCGATCCGTA"
    pair = {"A": "T", "T": "A", "G": "C", "C": "G"}
    for k in range(38):
        x = 72 + 30 * k
        letter = tones[k % len(tones)]
        for edge, tone, s in ((top(x), LETTERS[letter], 1), (low(x), LETTERS[pair[letter]], -1)):
            c.solid([(x - 8, edge), (x + 8, edge), (x + 8, edge + s * 42), (x - 8, edge + s * 42)], tone, depth=3, width=1.5)
        if 520 < x < 900:
            c.solid([(x - 8, low(x) - 45), (x + 8, low(x) - 45), (x + 8, low(x) - 82), (x - 8, low(x) - 82)], LETTERS[letter], depth=3, width=1.5)
    for edge in (top, low):
        line = [(56 + 8 * k, edge(56 + 8 * k)) for k in range(142)]
        c.line(line, 20, "#1f3f6a")
        c.line(line, 13, "#6f9fd8")
    strand = smooth([(900, low(700) - 88), (700, low(700) - 88), (530, low(700) - 88), (440, 420), (410, 540), (320, 640), (170, 640)])
    c.line(strand, 19, "#7a1f1f")
    c.line(strand, 12, "#f0705a")
    c.text(128, 640, "5′", 34)
    places = {"polymerase": ((800, 176), (1010, 110)), "rna": ((408, 548), (560, 640)), "template": ((420, low(420)), (250, 520)), "coding": ((420, top(420)), (330, 100))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q49: strands to be read -------------------------------------------------------------
def make_coding_strands(spec) -> Path:
    c = Canvas(1240, 620)
    c.solid(rounded(12, 12, 1228, 608, 30), "#fbfcfd", depth=0, width=2.2, edge="#c3ced9")
    for i, part in enumerate(spec.parts):
        y = 92 + 145 * i
        c.badge(74, y, str(i + 1), 28)
        c.text(142, y, "5′", 28)
        c.text(1184, y, "3′", 28)
        for k, letter in enumerate(STRANDS[part]):
            x = 206 + 65.5 * k
            c.solid(rounded(x - 28, y - 32, x + 28, y + 32, 10), LETTERS[letter], depth=10, shadow=2, width=2.2)
            c.text(x, y, letter, 34, "#ffffff")
    return c.save(spec.asset_id)


# ---- Q50: tools that work on DNA -----------------------------------------------------------
def _double(c: Canvas, x0: float, x1: float, y: float, upto: float | None = None, low_from: float | None = None) -> None:
    """Two strands with coloured letters; the ends of each strand can differ."""
    top_end, low_start = upto or x1, low_from or x0
    n = int((x1 - x0) // 24)
    for k in range(n):
        x = x0 + 12 + 24 * k
        a = "GAATTCCATGAC"[k % 12]
        b = {"A": "T", "T": "A", "G": "C", "C": "G"}[a]
        if x < top_end:
            c.solid([(x - 7, y - 32), (x + 7, y - 32), (x + 7, y), (x - 7, y)], LETTERS[a], depth=2, width=1.2)
        if x > low_start:
            c.solid([(x - 7, y), (x + 7, y), (x + 7, y + 32), (x - 7, y + 32)], LETTERS[b], depth=2, width=1.2)
    for a, b, yy in ((x0, top_end, y - 36), (low_start, x1, y + 36)):
        c.line([(a, yy), (b, yy)], 14, "#1f3f6a")
        c.line([(a + 1, yy), (b - 1, yy)], 8, "#6f9fd8")


def make_dna_tools(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7f9fb")
    for part, (px, py) in zip(spec.parts, corners):
        y = py + 214
        if part == "cutter":                               # staggered cut with scissors
            _double(c, px + 84, px + 324, y, upto=px + 228)
            _double(c, px + 330, px + 556, y, low_from=px + 426)
            hub = (px + 276, py + 98)
            for s in (-1, 1):
                c.line([(hub[0] + s * 26, hub[1] - 32), (hub[0] - s * 18, hub[1] + 52)], 13, "#4a5562")
                c.line([(hub[0] + s * 26, hub[1] - 32), (hub[0] - s * 18, hub[1] + 52)], 8, "#c3ced9")
                c.outline(ellipse(hub[0] + s * 32, hub[1] - 48, 19, 19), 9, "#c0303a")
            c.solid(ellipse(*hub, 6, 6), INK, depth=1, width=1)
        elif part == "joiner":
            _double(c, px + 84, px + 324, y, upto=px + 300)
            _double(c, px + 324, px + 556, y)
            c.solid(ellipse(px + 312, y - 36, 66, 58), "#f2c03a", depth=26, shadow=4, width=3.4, edge="#7a5a0a")
            c.line([(px + 270, y - 36), (px + 354, y - 36)], 14, "#1f3f6a")
            c.line([(px + 270, y - 36), (px + 354, y - 36)], 8, "#6f9fd8")
            for k in range(5):
                a = math.radians(-150 + 30 * k)
                c.line([(px + 312 + 80 * math.cos(a), y - 36 + 72 * math.sin(a)), (px + 312 + 104 * math.cos(a), y - 36 + 94 * math.sin(a))], 6, "#e0901a")
        elif part == "copier":
            c.solid(ellipse(px + 352, y - 6, 84, 92), "#a8d8a0", depth=32, shadow=4, width=3.4, edge="#2f6a34")
            _double(c, px + 84, px + 556, y, upto=px + 372)
            c.line([(px + 85, y - 36), (px + 182, y - 36)], 14, "#7a1f1f")   # primer
            c.line([(px + 86, y - 36), (px + 181, y - 36)], 8, "#f0705a")
            c.arrow([(px + 386, y - 36), (px + 462, y - 36)], 8, INK, 25)
            for x, yy, letter in ((444, 92, "A"), (496, 116, "G"), (528, 74, "C"), (410, 62, "T")):
                c.solid(rounded(px + x - 14, py + yy - 16, px + x + 14, py + yy + 16, 5), LETTERS[letter], depth=5, shadow=1, width=2)
        else:
            _double(c, px + 84, px + 300, y)
            for s in (-1, 1):
                arm = smooth([(px + 298, y + s * 36), (px + 380, y + s * 58), (px + 460, y + s * 102), (px + 552, y + s * 128)])
                for k in range(5, len(arm) - 2, 4):
                    x, yy = arm[k]
                    c.solid(place([(-7, 0), (7, 0), (7, -s * 32), (-7, -s * 32)], x, yy, s * 20), LETTERS["ATGC"[(k // 4 + (s > 0)) % 4]], depth=2, width=1.2)
                c.line(arm, 14, "#1f3f6a")
                c.line(arm, 8, "#6f9fd8")
            c.solid(smooth([(px + 262, y), (px + 308, y - 60), (px + 372, y - 40), (px + 404, y), (px + 372, y + 40), (px + 308, y + 60)], True), "#e88a9a", depth=24, shadow=4, width=3.4, edge="#7a2438")
            c.arrow([(px + 252, y - 84), (px + 176, y - 84)], 8, INK, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
