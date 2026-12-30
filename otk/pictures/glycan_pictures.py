"""Fates of glucose, chromatid counts, sugar chains, cells in two beakers and lipid shapes.

Drawn with the illustration kit from ``otk.sets._support.glycan_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.glycan_diagrams import BEAKERS, FATES

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _hexagon(x, y, r, turn=30.0):
    return [(x + r * math.cos(math.radians(60 * j + turn)), y + r * math.sin(math.radians(60 * j + turn))) for j in range(6)]


# ---- Q6: what one glucose becomes -------------------------------------------------------------
def make_what_glucose_becomes(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f9faf6")

    def carbons(x, y, count, tone, r=11):
        for j in range(count):
            c.solid(ellipse(x + 21 * (j - (count - 1) / 2), y + (4 if j % 2 else -4), r, r), tone, depth=4, shadow=1, width=2, edge=_dark(tone))

    def gas(x, y):
        c.solid(ellipse(x - 14, y, 9, 9), "#e05a4a", depth=3, width=1.8, edge="#5a1512")
        c.solid(ellipse(x + 14, y, 9, 9), "#e05a4a", depth=3, width=1.8, edge="#5a1512")
        c.solid(ellipse(x, y, 10, 10), "#4a5260", depth=3, width=1.8, edge="#1a1f28")

    def star(x, y, k=1.0):
        c.solid([(x + k * (21 if j % 2 else 13) * math.cos(math.pi * j / 9), y + k * (21 if j % 2 else 13) * math.sin(math.pi * j / 9)) for j in range(18)], "#f8dc3a", depth=4, width=1.8, edge="#7a5a08")
    for part, (px, py) in zip(spec.parts, corners):
        left, gases, atp = FATES[part]
        c.solid(smooth([(px + 86, py + 212), (px + 104, py + 112), (px + 186, py + 74), (px + 266, py + 116), (px + 282, py + 210), (px + 254, py + 304), (px + 180, py + 338), (px + 106, py + 302)], True), "#f4e8c4" if part != "boiled" else "#e0dcd4", depth=18, shadow=5, width=3.6, edge="#8a6f30" if part != "boiled" else "#7a766c")
        carbons(px + 184, py + 206, 6, "#5a9ad8")
        c.solid(ellipse(px + 226, py + 278, 25, 23), "#c8b0e4", depth=8, width=2.6, edge="#4a2a7a")
        if part == "boiled":
            for s in (-1, 1):
                c.line([(px + 184 - 54, py + 206 - 60 * s), (px + 184 + 54, py + 206 + 60 * s)], 8, "#c0302a")
            carbons(px + 460, py + 200, 6, "#5a9ad8")
            c.arrow([(px + 300, py + 206), (px + 366, py + 206)], 8, INK, 26)
            continue
        c.arrow([(px + 300, py + 206), (px + 356, py + 206)], 8, INK, 26)
        if left == "ethanol":
            for y in (72, 112):
                carbons(px + 456, py + y, 2, "#9a5ac0", 13)
        elif left == "lactate":
            for y in (72, 116):
                carbons(px + 456, py + y, 3, "#d9843a", 13)
        else:
            for x, y in ((396, 74), (456, 74), (516, 74), (396, 118), (456, 118), (516, 118)):
                c.solid(ellipse(px + x, py + y - 4, 11, 11), "#e05a4a", depth=4, width=1.8, edge="#5a1512")
                for s in (-1, 1):
                    c.solid(ellipse(px + x + 10 * s, py + y + 7, 7, 7), "#ffffff", depth=2, width=1.6, edge="#5a6672")
        for j in range(gases):
            gas(px + 396 + 60 * (j % 3) + (30 if gases == 2 else 0), py + 178 + 38 * (j // 3))
        for j in range(atp):
            if atp > 4:
                star(px + 382 + 18.4 * (j % 10), py + 272 + 38 * (j // 10), 0.42)
            else:
                star(px + 426 + 60 * j, py + 292, 1.0)
    for x, kind, name, at in ((24, "g", "glucose", 144), (244, "e", "ethanol", 330), (424, "l", "lactate", 526), (628, "w", "water", 690), (782, "c", "carbon dioxide", 924), (1082, "a", "ATP", 1138)):
        if kind == "g":
            carbons(x + 26, 857, 3, "#5a9ad8", 10)
        elif kind == "e":
            carbons(x, 857, 2, "#9a5ac0", 10)
        elif kind == "l":
            carbons(x + 8, 857, 3, "#d9843a", 10)
        elif kind == "w":
            c.solid(ellipse(x, 854, 11, 11), "#e05a4a", depth=4, width=1.8, edge="#5a1512")
            for s in (-1, 1):
                c.solid(ellipse(x + 10 * s, 865, 7, 7), "#ffffff", depth=2, width=1.6, edge="#5a6672")
        elif kind == "c":
            gas(x, 857)
        else:
            star(x, 857)
        c.text(at, 857, name, 24)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q7: chromatids in dividing cells ------------------------------------------------------------------
def make_count_the_chromatids(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7f8fb")
    red, blue = "#d9484a", "#3f7fd0"

    def double(x, y, tone, long, tilt):
        for s in (-1, 1):
            pts = place(smooth([(-long, 13 * s), (0, 4 * s), (long, 13 * s)]), x, y, tilt)
            c.line(pts, 16, _dark(tone))
            c.line(pts, 10, tone)
        c.solid(ellipse(x, y, 8, 8), "#f6e05a", depth=2, width=2, edge="#5a4a08")

    def single(x, y, tone, long, bend=0.0, tilt=90.0):
        pts = place(smooth([(-long, bend), (0, 0), (long, bend)]), x, y, tilt)
        c.line(pts, 17, _dark(tone))
        c.line(pts, 11, tone)
        c.solid(ellipse(x, y, 7, 7), "#f6e05a", depth=2, width=1.8, edge="#5a4a08")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 206
        wide = 236 if part in ("parting", "second") else 168
        tall = 158 if part != "gamete" else 120
        if part == "gamete":
            wide = 126
        c.solid(ellipse(cx, cy, wide, tall), "#eef4e4", depth=17, shadow=5, width=3.6, edge="#5a7a4a")
        if part in ("ready", "gamete"):
            c.solid(ellipse(cx, cy, wide * 0.84, tall * 0.82), "#f8f4fc", depth=6, width=2.6, edge="#8a7ab0")
        else:
            for k in range(-3, 4):
                c.line(smooth([(cx - 206, cy), (cx - 90, cy + 30 * k), (cx + 90, cy + 30 * k), (cx + 206, cy)]), 1.8, "#b4c0ae")
            for s in (-1, 1):
                c.solid(ellipse(cx + 206 * s, cy, 8, 13), "#7a9a6a", depth=3, width=2, edge="#3a5a2a")
        if part == "ready":
            for x, y, tone, long, tilt in ((-72, -24, red, 41, 70), (30, -58, blue, 41, 20), (-22, 62, red, 25, -20), (74, 34, blue, 25, 80)):
                double(cx + x, cy + y, tone, long, tilt)
        elif part == "second":
            double(cx, cy - 46, red, 41, 90)
            double(cx, cy + 50, blue, 25, 90)
        elif part == "parting":
            for s in (-1, 1):
                for y, tone, long in ((-96, red, 25), (-24, blue, 25), (42, red, 14), (96, blue, 14)):
                    single(cx + 106 * s, cy + y, tone, long, 11 * s)
        else:
            single(cx - 28, cy, blue, 45, 8, 90)
            single(cx + 32, cy + 4, red, 26, -5, 90)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q8: chains of sugar units -------------------------------------------------------------------------------
def make_four_sugar_chains(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8f9f7")
    tone, edge = "#7ab4e4", "#1f4a74"

    def unit(x, y, r=25, turn=30.0, flag=None, shade=tone):
        c.solid(_hexagon(x, y, r, turn), shade, depth=6, shadow=1, width=2.6, edge=edge)
        if flag:
            c.line([(x, y + 0.6 * r * flag), (x, y + 1.55 * r * flag)], 4, "#5a3a08")
            c.solid(ellipse(x, y + 1.8 * r * flag, 11, 11), "#f0a83a", depth=4, shadow=1, width=2.2, edge="#7a4a08")

    def bond(a, b):
        c.line([a, b], 6, edge)
    for part, (px, py) in zip(spec.parts, corners):
        if part in ("chitin", "cellulose"):
            for row, y in enumerate((92, 206, 320)):
                xs = [px + 98 + 72 * k for k in range(7)]
                for a, b in zip(xs, xs[1:]):
                    s = 1 if xs.index(a) % 2 else -1
                    bond((a + 18, py + y + 9 * s), (b - 18, py + y - 9 * s))
                for k, x in enumerate(xs):
                    way = 1 if k % 2 else -1
                    unit(x, py + y, 25, 0, way if part == "chitin" else None)
                    if part == "cellulose":
                        c.line([(x, py + y + 22 * way), (x, py + y + 37 * way)], 4, "#c0302a")
                        c.solid(ellipse(x, py + y + 41 * way, 5.4, 5.4), "#c0302a", depth=1, width=1.4, edge="#5a1512")
        elif part == "amylose":
            fine = [(px + 100 + 0.44 * t, py + 206 + 92 * math.sin(t * 0.0189)) for t in range(1001)]
            pts, run = [fine[0]], 0.0
            for a, b in zip(fine, fine[1:]):
                run += math.hypot(b[0] - a[0], b[1] - a[1])
                if run >= 39:
                    pts.append(b)
                    run = 0.0
            for a, b in zip(pts, pts[1:]):
                bond(a, b)
            for k, (x, y) in enumerate(pts):
                unit(x, y, 17, 30 * k)
        else:
            cx, cy = px + 318, py + 206
            spots = []
            for arm in range(5):
                a = math.radians(72 * arm - 90)
                stem = [(cx + (26 + 33 * j) * math.cos(a), cy + (26 + 33 * j) * math.sin(a)) for j in range(5)]
                for p, q in zip(stem, stem[1:]):
                    bond(p, q)
                spots += stem
                for w in (-1, 1):
                    root = stem[2]
                    twig = [root, *[(root[0] + 33 * j * math.cos(a + 0.92 * w), root[1] + 33 * j * math.sin(a + 0.92 * w)) for j in (1, 2)]]
                    for p, q in zip(twig, twig[1:]):
                        bond(p, q)
                    spots += twig[1:]
            for k, (x, y) in enumerate(spots):
                unit(x, y, 15, 30)
            unit(cx, cy, 19, 30, None, "#f0c83a")
    unit(196, 857, 17)
    c.text(320, 857, "glucose unit", 25)
    c.line([(520, 857), (550, 857)], 4, "#5a3a08")
    c.solid(ellipse(560, 857, 11, 11), "#f0a83a", depth=4, width=2.2, edge="#7a4a08")
    c.text(844, 857, "side group with nitrogen (N-acetyl)", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q9: red cells and water-weed cells in two liquids --------------------------------------------------------------
def make_cells_in_two_beakers(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fafbfc")
    for part, (px, py) in zip(spec.parts, corners):
        kind, liquid = BEAKERS[part]
        tone = "#f4e2b4" if liquid == "sucrose" else "#d4ecf8"
        left, right, low = px + 92, px + 548, py + 368
        c.solid([(left, py + 40), (left, low - 20), (left + 20, low), (right - 20, low), (right, low - 20), (right, py + 40)], "#f6fafc", depth=5, shadow=4, width=1, edge="#f6fafc")
        c.solid([(left + 4, py + 78), (left + 4, low - 20), (left + 22, low - 4), (right - 22, low - 4), (right - 4, low - 20), (right - 4, py + 78)], tone, depth=0, width=2, edge=_dark(tone))
        c.line([(left, py + 36), (left, low - 20), (left + 6, low - 6), (left + 20, low), (right - 20, low), (right - 6, low - 6), (right, low - 20), (right, py + 36)], 5, "#6a8a9a")
        if liquid == "sucrose":
            for k in range(38):
                x, y = left + 22 + 412 * (k * 0.618 % 1), py + 98 + 252 * (k * 0.7549 % 1)
                c.solid(_hexagon(x, y, 7), "#e08a2a", depth=2, width=1.4, edge="#7a3a08")
        if part == "shrunk":
            for x, y, s in ((206, 156, 1), (330, 254, 2), (446, 158, 3), (188, 296, 4), (470, 300, 5)):
                cell = [(px + x + (36 if j % 2 else 49) * math.cos(math.tau * j / 20 + s), py + y + (32 if j % 2 else 44) * math.sin(math.tau * j / 20 + s)) for j in range(20)]
                c.solid(smooth(cell, True, 3), "#c8302e", depth=12, shadow=3, width=2.8, edge="#5a0f10")
        elif part == "burst":
            for x, y, a in ((190, 156, 90), (456, 166, 178), (300, 296, 4)):
                ghost = [(px + x + 58 * math.cos(math.radians(t + a)), py + y + 52 * math.sin(math.radians(t + a))) for t in range(30, 336, 12)]
                c.line(smooth(ghost), 6, "#8a1f1f")
                c.line(smooth(ghost), 2.6, "#f0a8a0")
                for j in range(13):
                    r = 14 + 9.4 * j
                    t = math.radians(a + 5 + 13 * math.sin(j * 2.2))
                    c.solid(ellipse(px + x + r * math.cos(t), py + y + r * math.sin(t) * 0.9, 6, 6), "#d9484a", depth=2, width=1.2, edge="#7a1518")
        else:
            x0, y0, x1, y1 = px + 156, py + 108, px + 484, py + 338
            c.solid(rounded(x0, y0, x1, y1, 16), "#8fc46a", depth=9, shadow=4, width=3.6, edge="#2f5a1a")
            c.solid(rounded(x0 + 17, y0 + 17, x1 - 17, y1 - 17, 10), "#f8fcf2" if part == "firm" else tone, depth=0, width=2.4, edge="#5a8a3a")
            mx, my = (x0 + x1) / 2, (y0 + y1) / 2
            if part == "firm":
                c.solid(rounded(x0 + 20, y0 + 20, x1 - 20, y1 - 20, 10), "#dff0c4", depth=4, width=2.4, edge="#3f7a2a")
                c.solid(rounded(x0 + 62, y0 + 58, x1 - 62, y1 - 58, 34), "#c4e4f6", depth=9, width=2.6, edge="#3f7fa0")
                spots = [(x0 + 40 + 41 * j, y) for j in range(7) for y in (y0 + 39, y1 - 39)] + [(x0 + 40, my), (x1 - 40, my)]
            else:
                c.solid(smooth([(mx - 92, my - 40), (mx - 30, my - 62), (mx + 58, my - 52), (mx + 96, my - 4), (mx + 56, my + 52), (mx - 20, my + 60), (mx - 86, my + 36)], True), "#dff0c4", depth=11, shadow=2, width=2.8, edge="#3f7a2a")
                c.solid(ellipse(mx + 4, my, 37, 25), "#c4e4f6", depth=6, width=2.4, edge="#3f7fa0")
                spots = [(mx + 68 * math.cos(math.tau * j / 9), my + 41 * math.sin(math.tau * j / 9)) for j in range(9)]
            for x, y in spots:
                c.solid(ellipse(x, y, 13, 9), "#4a9a34", depth=4, width=2, edge="#1a4a10")
    c.solid(_hexagon(196, 857, 9), "#e08a2a", depth=2, width=1.6, edge="#7a3a08")
    c.text(268, 857, "sucrose", 25)
    c.solid(rounded(420, 843, 472, 871, 6), "#d4ecf8", depth=2, width=2, edge="#6a8a9a")
    c.text(584, 857, "distilled water", 25)
    c.solid(ellipse(766, 857, 13, 9), "#4a9a34", depth=4, width=2, edge="#1a4a10")
    c.text(880, 857, "chloroplast", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q10: shapes of four lipids -------------------------------------------------------------------------------------------
def make_four_lipid_shapes(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfaf6")
    gold, rim = "#e8b43a", "#7a5208"

    def tail(x, y, long, kink=False):
        pts = [(x + 15 * j, y + (7 if j % 2 else -7)) for j in range(long)]
        if kink:
            pts = [(a, b + max(0, j - 7) * 5) for j, (a, b) in enumerate(pts)]
        c.line(pts, 9, rim)
        c.line(pts, 5, gold)
    for part, (px, py) in zip(spec.parts, corners):
        if part == "sterol":
            tone = "#e0906a"
            x, y = px + 200, py + 246
            for a, b in ((0, 0), (60.6, 0), (90.9, -52.5)):
                c.solid(_hexagon(x + a, y + b, 35), tone, depth=8, shadow=2, width=3.2, edge="#6a2f14")
            c.solid([(x + 146 + 31 * math.cos(math.radians(72 * j + 198)), y - 65 + 31 * math.sin(math.radians(72 * j + 198))) for j in range(5)], tone, depth=8, shadow=2, width=3.2, edge="#6a2f14")
            c.line([(x - 30, y + 17), (x - 66, y + 38)], 5, INK)
            c.text(x - 92, y + 46, "OH", 27)
            c.line([(x + 156, y - 94), (x + 186, y - 126), (x + 222, y - 112), (x + 254, y - 142), (x + 290, y - 126)], 9, rim)
            c.line([(x + 156, y - 94), (x + 186, y - 126), (x + 222, y - 112), (x + 254, y - 142), (x + 290, y - 126)], 5, gold)
            continue
        rows = (106, 206, 306) if part == "fat" else (176, 276)
        c.solid(rounded(px + 188, py + rows[0] - 42, px + 232, py + rows[-1] + 42, 14), "#7ab86a" if part != "sugary" else "#8a9ad8", depth=10, shadow=3, width=3.2, edge="#234a1a" if part != "sugary" else "#2a326a")
        for k, y in enumerate(rows):
            c.line([(px + 232, py + y), (px + 262, py + y)], 6, INK)
            tail(px + 262, py + y, 18, k == 1 and part == "phospho")
        if part == "phospho":
            c.line([(px + 188, py + 150), (px + 158, py + 142)], 6, INK)
            c.solid(ellipse(px + 134, py + 136, 29, 29), "#f0703a", depth=9, shadow=2, width=3, edge="#6a2408")
            c.text(px + 134, py + 136, "P", 29)
        elif part == "sugary":
            c.line([(px + 188, py + 150), (px + 164, py + 142)], 6, INK)
            c.solid(_hexagon(px + 128, py + 132, 41), "#6ab4e4", depth=9, shadow=2, width=3.2, edge="#1f4a74")
            for a in (90, 150, 210, 270):
                t = math.radians(a)
                c.line([(px + 128 + 41 * math.cos(t), py + 132 + 41 * math.sin(t)), (px + 128 + 57 * math.cos(t), py + 132 + 57 * math.sin(t))], 4, INK)
    for x, name, at in ((40, "fatty tail", 186), (300, "glycerol", 402), (512, "sphingosine", 640), (770, "phosphate", 882), (1010, "sugar", 1088)):
        if x == 40:
            tail(x, 857, 5)
        elif x == 300:
            c.solid(rounded(x, 842, x + 30, 872, 7), "#7ab86a", depth=4, width=2.4, edge="#234a1a")
        elif x == 512:
            c.solid(rounded(x, 842, x + 30, 872, 7), "#8a9ad8", depth=4, width=2.4, edge="#2a326a")
        elif x == 770:
            c.solid(ellipse(x + 14, 857, 15, 15), "#f0703a", depth=4, width=2.4, edge="#6a2408")
        else:
            c.solid(_hexagon(x + 14, 857, 17), "#6ab4e4", depth=4, width=2.4, edge="#1f4a74")
        c.text(at, 857, name, 24)
    _letters(c, corners)
    return c.save(spec.asset_id)
