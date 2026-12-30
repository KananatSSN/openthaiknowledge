"""Fuels of respiration, carbon steps, a cell with no oxygen, building blocks and protein drinks.

Drawn with the illustration kit from ``otk.sets._support.refuel_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.refuel_diagrams import DRINKS, STEPS

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

CARBON, PHOSPHATE, NITROGEN = "#5a6474", "#f0a030", "#4a78d0"


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _ball(c, x, y, r, tone, word="", size=0.0):
    c.solid(ellipse(x, y, r, r), tone, depth=r * 0.5, width=2.2, edge=_dark(tone))
    if word:
        c.text(x, y, word, size or r * 1.15, "#ffffff")


def _row(c, x, y, n, r=14, step=30, zig=0.0, tone=CARBON):
    """A chain of carbons centred on (x, y); returns the ends."""
    pts = [(x + step * (k - (n - 1) / 2), y + (zig if k % 2 else -zig)) for k in range(n)]
    c.line(pts, 6, _dark(tone))
    for a, b in pts:
        _ball(c, a, b, r, tone)
    return pts


# ---- Q3: four fuels --------------------------------------------------------------------------------------
def make_four_fuels_one_road(spec) -> Path:
    c = Canvas(1200, 960)
    c.solid(rounded(30, 30, 1170, 930, 24), "#fdf4ea", depth=0, width=2.4, edge="#d8c4a8")
    c.solid(rounded(330, 500, 1120, 900, 150), "#f0b078", depth=9, shadow=5, width=5, edge="#7a3410")
    c.solid(rounded(352, 522, 1098, 878, 132), "#fdf3dc", depth=5, width=4, edge="#c06a30")

    def stop(x, y, words, wide):
        c.solid(rounded(x - wide / 2, y - 27, x + wide / 2, y + 27, 14), "#ffffff", depth=3, shadow=3, width=2.8, edge="#4a5a70")
        c.text(x, y, words, 25)
    road = "#7a8694"
    for a, b in (((640, 160), (640, 262)), ((640, 328), (640, 420)), ((640, 480), (640, 566)), ((640, 628), (640, 690))):
        c.arrow([a, b], 11, road, 30)
    ring = [(640 + 112 * math.cos(math.radians(t)), 780 + 74 * math.sin(math.radians(t))) for t in range(-80, 268, 6)]
    c.arrow(ring, 13, "#4a9a5a", 36)
    c.text(640, 780, "Krebs cycle", 25)
    stop(640, 132, "6-carbon sugar", 246)
    stop(640, 296, "3-carbon sugar", 246)
    stop(640, 450, "pyruvate", 190)
    stop(640, 598, "acetyl CoA", 206)
    # glucose ring, glycerol, fatty acid and amino acid, each with its way in
    hexagon = [(226 + 52 * math.cos(math.radians(60 * k)), 132 + 46 * math.sin(math.radians(60 * k))) for k in range(6)]
    c.line([*hexagon, hexagon[0]], 7, _dark(CARBON))
    for k, (a, b) in enumerate(hexagon):
        _ball(c, a, b, 14, "#d9483a" if k == 5 else CARBON)
    x, y = hexagon[3]
    c.line([(x, y), (x - 30, y - 34)], 6, _dark(CARBON))
    _ball(c, x - 30, y - 34, 14, CARBON)
    c.arrow([(312, 132), (508, 132)], 7, INK, 25)
    pts = _row(c, 974, 296, 3, 15, 42)
    for a, b in pts:
        c.line([(a, b - 15), (a, b - 34)], 5, _dark(CARBON))
        _ball(c, a, b - 42, 11, "#d9483a")
    c.arrow([(900, 296), (772, 296)], 7, INK, 25)
    pts = _row(c, 190, 620, 10, 11, 24, 9)
    for dy in (-24, 24):
        c.line([pts[-1], (pts[-1][0] + 20, pts[-1][1] + dy)], 5, _dark(CARBON))
        _ball(c, pts[-1][0] + 20, pts[-1][1] + dy, 10, "#d9483a")
    c.arrow([(344, 606), (528, 598)], 7, INK, 25)
    pts = _row(c, 986, 690, 3, 14, 34)
    c.line([pts[0], (pts[0][0], pts[0][1] - 40)], 5, _dark(CARBON))
    _ball(c, pts[0][0], pts[0][1] - 46, 16, NITROGEN, "N", 20)
    for dy in (-26, 26):
        c.line([pts[-1], (pts[-1][0] + 22, pts[-1][1] + dy)], 5, _dark(CARBON))
        _ball(c, pts[-1][0] + 22, pts[-1][1] + dy, 10, "#d9483a")
    c.arrow([(930, 716), (772, 768)], 7, INK, 25)
    at = {"sugar": (110, 212), "glycerol": (1080, 392), "fat": (110, 540), "amino": (1044, 786)}
    tip = {"sugar": (hexagon[2][0] - 2, hexagon[2][1] + 2), "glycerol": (1016, 306), "fat": (96, 616), "amino": (988, 700)}
    for k, part in enumerate(spec.parts):
        c.label(tip[part], at[part], str(k + 1))
    for k, (tone, word) in enumerate(((CARBON, "carbon"), ("#d9483a", "oxygen"), (NITROGEN, "nitrogen"))):
        _ball(c, 82, 770 + 46 * k, 13, tone)
        c.text(168, 770 + 46 * k, word, 23)
    return c.save(spec.asset_id)


# ---- Q4: four reactions --------------------------------------------------------------------------------------
def make_four_carbon_reactions(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c)
    helper = {"ATP": "#d9483a", "ADP": "#e8a49a", "NAD+": "#a8c4e8", "NADH": "#2f62b0"}

    def carbons(x, y, n, spots):
        pts = [(x + 40 * (k - (n - 1) / 2), y) for k in range(n)]
        for k in spots:
            up = -1 if k in (1, 2) and n == 3 else 1
            up = -1
            c.line([pts[k], (pts[k][0], y + 46 * up)], 6, _dark(CARBON))
            _ball(c, pts[k][0], y + 50 * up, 18, PHOSPHATE, "P", 22)
        c.line(pts, 7, _dark(CARBON))
        for a, b in pts:
            _ball(c, a, b, 16, CARBON)

    def pill(x, y, word):
        tone = helper[word]
        c.solid(rounded(x - 56, y - 25, x + 56, y + 25, 25), tone, depth=8, shadow=2, width=2.6, edge=_dark(tone))
        c.text(x, y, word, 26, "#ffffff" if word in ("ATP", "NADH") else INK)
    spots = {"handover": ((0, 2), (2,)), "acid": ((), ()), "charge": ((5,), (0, 5)), "shift": ((2,), (1,))}
    for part, (px, py) in zip(spec.parts, corners):
        n, used, made, _, _ = STEPS[part]
        before, after = spots[part]
        carbons(px + 300, py + 98, n, before)
        c.arrow([(px + 300, py + 134), (px + 300, py + 268)], 9, INK, 28)
        carbons(px + 300, py + 346, n, after)
        if used:
            pill(px + 158, py + 200, used)
            pill(px + 454, py + 200, made)
            c.arrow(smooth([(px + 218, py + 192), (px + 270, py + 196), (px + 300, py + 200), (px + 330, py + 200), (px + 392, py + 200)]), 5, "#7a8694", 20)
    _ball(c, 420, 857, 15, CARBON)
    c.text(498, 857, "carbon", 25)
    _ball(c, 660, 857, 17, PHOSPHATE, "P", 21)
    c.text(768, 857, "phosphate", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q5: a cell with no oxygen --------------------------------------------------------------------------------
def make_steps_without_oxygen(spec) -> Path:
    c = Canvas(1200, 900)
    c.solid(rounded(30, 30, 1170, 870, 90), "#fdeee2", depth=8, width=8, edge="#c98a5a")
    c.solid(rounded(690, 300, 1130, 820, 150), "#f0b078", depth=9, shadow=5, width=5, edge="#7a3410")
    c.solid(rounded(712, 322, 1108, 798, 132), "#fdf3dc", depth=5, width=4, edge="#c06a30")
    chip = {"ATP": "#d9483a", "ADP": "#e8a49a", "NAD+": "#a8c4e8", "NADH": "#2f62b0", "CO2": "#7a8694"}

    def pill(x, y, word):
        c.solid(rounded(x - 50, y - 23, x + 50, y + 23, 23), chip[word], depth=7, shadow=2, width=2.4, edge=_dark(chip[word]))
        c.text(x, y, word, 24, "#ffffff" if word in ("ATP", "NADH", "CO2") else INK)

    def box(x, y, words, wide):
        c.solid(rounded(x - wide / 2, y - 27, x + wide / 2, y + 27, 13), "#ffffff", depth=3, shadow=3, width=2.8, edge="#4a5a70")
        c.text(x, y, words, 24)

    def turn(x, y, used, made):
        """Helpers swapped at the side of a downward arrow."""
        c.arrow(smooth([(x + 100, y - 34), (x + 36, y - 20), (x + 14, y), (x + 36, y + 20), (x + 100, y + 34)]), 5, "#7a8694", 20)
        pill(x + 154, y - 38, used)
        pill(x + 154, y + 38, made)
    x = 300
    box(x, 104, "glucose", 160)
    box(x, 282, "two 3-carbon sugars", 316)
    box(x, 460, "3-carbon acids", 240)
    box(x, 638, "pyruvate", 170)
    for y, used, made in ((193, "ATP", "ADP"), (371, "NAD+", "NADH"), (549, "ADP", "ATP")):
        c.arrow([(x, y - 60), (x, y + 60)], 10, INK, 28)
        turn(x, y, used, made)
    c.arrow([(x, 667), (x, 762)], 10, INK, 28)
    box(x, 792, "lactate", 150)
    c.arrow([(388, 638), (806, 638)], 10, "#b8bec8", 28)
    c.line([(556, 612), (608, 664)], 11, "#c0202c")
    c.line([(608, 612), (556, 664)], 11, "#c0202c")
    box(902, 638, "acetyl CoA", 188)
    pill(910, 552, "CO2")
    pill(910, 724, "NADH")
    c.solid(rounded(820, 84, 1090, 208, 24), "#ffffff", depth=3, shadow=3, width=2.8, edge="#4a5a70")
    for k in (-1, 1):
        c.solid(ellipse(890 + 21 * k, 146, 25, 25), "#f4f6f8", depth=6, width=3, edge="#a0a8b4")
    c.line([(846, 190), (934, 102)], 9, "#c0202c")
    c.text(1016, 146, "no O2", 27)
    c.arrow([(910 + 108 * math.cos(math.radians(t)), 430 + 58 * math.sin(math.radians(t))) for t in range(-80, 268, 6)], 10, "#b8bec8", 28)
    c.text(910, 430, "Krebs cycle", 22, "#6a7280")
    tips = {"prime": ((x, 180), (150, 193)), "oxidise": ((x, 358), (150, 371)), "pay": ((x, 536), (150, 549)), "enter": ((742, 638), (742, 520))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q9: building blocks -----------------------------------------------------------------------------------------
def make_what_each_is_built_from(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    beads = ("#d9483a", "#4a9a5a", "#e8b030", "#4a78d0", "#9a5ab0", "#40a8a8")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "amylose":
            pts = [(px + 118 + 29 * k, py + 204 + 82 * math.sin(k * 0.82)) for k in range(14)]
            c.line(smooth(pts), 7, _dark("#d9484a"))
            for a, b in pts:
                hexagon = [(a + 23 * math.cos(math.radians(60 * j)), b + 23 * math.sin(math.radians(60 * j))) for j in range(6)]
                c.solid(hexagon, "#f4a8a0", depth=5, width=2.8, edge="#8a2a24")
        elif part == "globin":
            path = smooth([(110, 110), (210, 74), (330, 92), (440, 74), (500, 130), (420, 176), (300, 166), (180, 196), (130, 262), (220, 318), (330, 262), (440, 246), (500, 302), (430, 344)])
            path = [(px + a, py + b) for a, b in path]
            c.line(path, 8, "#4a5a70")
            far, last = 0.0, path[0]
            count = 0
            for p in path:
                far += math.hypot(p[0] - last[0], p[1] - last[1])
                last = p
                if far >= 33 * count:
                    _ball(c, *p, 16, beads[(count * 5 + count // 3) % 6])
                    count += 1
        elif part == "rna":
            path = smooth([(px + 80, py + 160), (px + 200, py + 128), (px + 320, py + 160), (px + 440, py + 128), (px + 540, py + 150)])
            tones = {"A": "#6ab86a", "U": "#b06ac8", "G": "#f4c84a", "C": "#6a9ae0"}
            for k, letter in enumerate("AUGGCUAC"):
                x, y = path[int((k + 0.5) * len(path) / 8)]
                c.solid(rounded(x - 20, y + 18, x + 20, y + 98, 6), tones[letter], depth=6, width=2.6, edge=_dark(tones[letter]))
                c.text(x, y + 64, letter, 27)
            c.line(path, 9, _dark(PHOSPHATE))
            for k in range(8):
                x, y = path[int((k + 0.5) * len(path) / 8)]
                pent = [(x + 23 * math.cos(math.radians(72 * j - 90)), y + 23 * math.sin(math.radians(72 * j - 90))) for j in range(5)]
                c.solid(pent, "#fbe4c0", depth=5, width=2.6, edge="#7a5a24")
                if k < 7:
                    a, b = path[int((k + 1) * len(path) / 8)]
                    _ball(c, a, b, 11, PHOSPHATE)
        else:
            c.solid(rounded(px + 92, py + 92, px + 136, py + 342, 14), "#7ab88a", depth=9, shadow=2, width=3, edge="#2a5a38")
            for row in range(3):
                y = py + 130 + 86 * row
                pts = [(px + 160 + 26 * k, y + (10 if k % 2 else -10)) for k in range(15)]
                c.line([(px + 132, y), *pts], 7, _dark(CARBON))
                for a, b in pts:
                    _ball(c, a, b, 11, CARBON)
                _ball(c, pts[0][0], pts[0][1] - 24, 10, "#d9483a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q10: four drinks ----------------------------------------------------------------------------------------------
def make_four_drinks_close_up(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c)
    beads = ("#d9483a", "#4a9a5a", "#e8b030", "#4a78d0", "#9a5ab0", "#40a8a8")
    liquid = {"soy": "#f0e4c0", "peptone": "#e8c890", "single": "#dcecf4", "milk": "#fbfaf4"}
    for part, (px, py) in zip(spec.parts, corners):
        kind, pieces = DRINKS[part]
        # the glass
        c.solid([(px + 60, py + 130), (px + 184, py + 130), (px + 168, py + 340), (px + 76, py + 340)], "#eef6fb", depth=5, shadow=4, width=3.4, edge="#7a94a8")
        c.solid([(px + 66, py + 176), (px + 178, py + 176), (px + 166, py + 332), (px + 78, py + 332)], liquid[part], depth=7, width=2, edge=_dark(liquid[part]))
        c.solid(ellipse(px + 122, py + 176, 56, 10), mix(liquid[part], "#ffffff", 0.4), depth=0, width=1.8, edge=_dark(liquid[part]))
        cx, cy = px + 388, py + 198
        c.line([(px + 134, py + 236), (cx - 96, cy - 128)], 2.4, "#7a8694")
        c.line([(px + 134, py + 256), (cx - 96, cy + 128)], 2.4, "#7a8694")
        c.solid(ellipse(cx, cy, 164, 164), mix(liquid[part], "#ffffff", 0.55), depth=4, shadow=4, width=4.6, edge="#4a5a70")
        c.solid(ellipse(px + 134, py + 246, 11, 11), "#ffffff", depth=0, width=2.6, edge="#4a5a70")
        if kind == "sugar":
            for k, (a, b, turn) in enumerate(((-70, -84, 14), (58, -92, -20), (0, -8, 8), (-84, 62, -24), (74, 66, 20), (-6, 112, 0))):
                p, q = place([(-23, 0), (23, 0)], cx + a, cy + b, turn)
                c.line([p, q], 6, "#5a4a2a")
                for (x, y), tone in ((p, "#f4a8a0"), (q, "#f8e070")):
                    c.solid([(x + 20 * math.cos(math.radians(60 * j + turn)), y + 20 * math.sin(math.radians(60 * j + turn))) for j in range(6)], tone, depth=5, width=2.6, edge=_dark(tone))
        else:
            if pieces == 24:
                chains = [[(-128, -44), (-70, -96), (0, -74), (62, -112), (112, -62), (52, -20), (-20, -26), (-86, 2), (-128, 22)],
                          [(-104, 74), (-40, 36), (30, 34), (108, 14), (120, 70), (50, 84), (-14, 82), (-52, 118), (30, 132)]]
                chains = [smooth(p) for p in chains]
            elif pieces == 4:
                chains = [place(smooth([(-36, 7), (-12, -7), (12, 7), (36, -7)]), a, b, t) for a, b, t in ((-76, -80, 20), (44, -108, -12), (90, -34, 50), (-4, -26, 6), (-102, 8, 80), (-30, 54, -16), (72, 62, 14), (4, 118, -6))]
            else:
                chains = [[(a, b)] for a, b in ((-96, -76), (-34, -118), (34, -92), (98, -72), (-126, -10), (-62, -28), (2, -34), (66, -14), (126, 6), (-92, 48), (-28, 34), (36, 48), (100, 72), (-52, 100), (12, 110), (64, 118))]
            for n, chain in enumerate(chains):
                far, last, k = 0.0, chain[0], 0
                spots = []
                for p in chain:
                    far += math.hypot(p[0] - last[0], p[1] - last[1])
                    last = p
                    if far >= 25.4 * k and (pieces == 24 or k < pieces):
                        spots.append(p)
                        k += 1
                if len(chain) > 1:
                    c.line([(cx + a, cy + b) for a, b in chain], 6, "#4a5a70")
                for k, (a, b) in enumerate(spots):
                    _ball(c, cx + a, cy + b, 13, beads[(k * 5 + n * 2 + k // 3) % 6])
    for k in range(6):
        _ball(c, 246 + 27 * k, 857, 11, beads[k])
    c.text(500, 857, "amino acids", 25)
    for x, tone, word in ((700, "#f4a8a0", "glucose"), (898, "#f8e070", "galactose")):
        c.solid([(x + 17 * math.cos(math.radians(60 * j)), 857 + 17 * math.sin(math.radians(60 * j))) for j in range(6)], tone, depth=4, width=2.4, edge=_dark(tone))
        c.text(x + (82 if word == "glucose" else 98), 857, word, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
