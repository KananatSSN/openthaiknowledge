"""Plasmids, copying DNA, the light reactions, the Calvin cycle and sugars.

Drawn with the illustration kit from ``otk.sets._support.stroma_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.stroma_diagrams import COPIES

from .illustration import INK, Canvas, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels

BLUE, SKY, GENE, RNA = "#2f6ac0", "#7aa4e4", "#e0862a", "#d9484a"


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _ring(c, x, y, r, gap=0.0, gene=False, wide=1.0):
    """A plasmid: two strands in a circle, with a gap (degrees) at the top or a gene there."""
    arc = lambda q, a, b: [(x + q * math.cos(math.radians(t)), y + q * math.sin(math.radians(t))) for t in [a + (b - a) * k / 60 for k in range(61)]]
    half = max(gap, 46 if gene else 0) / 2
    for q, tone in ((r, BLUE), (r - 13 * wide, SKY)):
        c.line(arc(q, -90 + half, 270 - half), 9 * wide, tone)
        if gene:
            c.line(arc(q, -90 - half, -90 + half), 9 * wide, GENE)
    c.line(arc(r - 6.5 * wide, 100, 150), 21 * wide, "#4a9a5a")


# ---- Q51: what a plasmid is used for ------------------------------------------------------
def make_plasmid_uses(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8f9fb")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 212
        if part == "cut":
            _ring(c, cx, cy + 14, 124, gap=40)
            for s in (-1, 1):
                blade = [(cx + s * 8, py + 118), (cx + s * 30, py + 52), (cx + s * 16, py + 46), (cx - s * 6, py + 112)]
                c.solid(blade, "#c8d2dc", depth=5, shadow=2, width=2.6, edge="#3a4652")
                c.solid(ellipse(cx + s * 34, py + 34, 17, 15), "#fbfcfd", depth=0, width=7, edge="#8a3a5a")
        elif part == "join":
            _ring(c, cx, cy + 14, 124, gene=True)
            for s in (-1, 1):
                t = math.radians(-90 + 23 * s)
                x, y = cx + 118 * math.cos(t), cy + 14 + 118 * math.sin(t)
                c.solid(ellipse(x, y, 25, 21, 30 * s), "#b8a0e0", depth=8, shadow=2, width=2.6, edge="#4a2f7a")
                c.line([(x - 10, y), (x + 10, y)], 5, "#4a2f7a")
        elif part == "enter":
            c.solid(rounded(px + 238, py + 98, px + 548, py + 322, 104), "#c8e0b0", depth=16, shadow=4, width=3.6, edge="#3a6a2a")
            c.solid(rounded(px + 254, py + 114, px + 532, py + 306, 90), "#f2f9e8", depth=5, width=2.4, edge="#7aa05a")
            loop = smooth([(px + 372, py + 164), (px + 420, py + 144), (px + 452, py + 184), (px + 500, py + 176), (px + 506, py + 226), (px + 462, py + 236), (px + 440, py + 274), (px + 396, py + 252), (px + 372, py + 270), (px + 350, py + 222)], True)
            c.line([*loop, loop[0]], 7, "#8a96a8")
            _ring(c, px + 134, py + 206, 54, gene=True, wide=0.62)
            c.arrow([(px + 200, py + 206), (px + 322, py + 206)], 10, INK, 29)
        else:
            c.solid(ellipse(cx, cy + 6, 216, 144), "#dfe7ec", depth=10, shadow=5, width=3.6, edge="#5a6a74")
            c.solid(ellipse(cx, cy, 200, 130), "#f8e8b8", depth=6, width=2.6, edge="#a58a4a")
            for a, b, r in ((-116, -44, 17), (-38, -76, 14), (64, -58, 18), (128, 6, 15), (-70, 36, 19), (22, 14, 15), (78, 66, 17), (-10, 88, 13), (-142, 16, 12)):
                c.solid(ellipse(cx + a, cy + b, r, r * 0.92), "#5ab06a", depth=7, shadow=1, width=2.4, edge="#1f5a2f")
    c.line([(56, 852), (112, 852)], 9, BLUE)
    c.line([(56, 864), (112, 864)], 9, SKY)
    c.text(180, 857, "plasmid", 25)
    c.solid([(320, 846), (376, 846), (376, 868), (320, 868)], GENE, depth=2, width=1.6, edge=_dark(GENE))
    c.text(464, 857, "new gene", 25)
    c.solid([(590, 846), (646, 846), (646, 868), (590, 868)], "#4a9a5a", depth=2, width=1.6, edge="#1a4a24")
    c.text(818, 857, "gene against antibiotic", 24)
    c.solid(ellipse(1010, 857, 14, 13), "#5ab06a", depth=5, width=2.2, edge="#1f5a2f")
    c.text(1086, 857, "colony", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q52: copying DNA in a tube and in a cell ------------------------------------------------------
def make_copying_in_a_tube(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f9fafb")

    def strand(x0, x1, y, tone, way, teeth=19.0):
        c.line([(x0, y), (x1, y)], 11, tone)
        for k in range(int((x1 - x0 - 8) / teeth) + 1):
            c.line([(x0 + 8 + teeth * k, y), (x0 + 8 + teeth * k, y + 19 * way)], 4.4, tone)

    def enzyme(x, y):
        c.solid(smooth([(x - 40, y - 26), (x, y - 40), (x + 40, y - 24), (x + 44, y + 16), (x + 8, y + 36), (x - 38, y + 24)], True), "#f0d28a", depth=11, shadow=3, width=2.8, edge="#7a5410")
    for part, (px, py) in zip(spec.parts, corners):
        temp = COPIES[part][0]
        left, right = px + 92, px + 544
        c.text(px + 486, py + 38, f"{temp} °C", 30, "#b0303a" if temp > 90 else INK)
        if part == "part":
            strand(left, right, py + 128, BLUE, 1)
            strand(left, right, py + 302, SKY, -1)
            for x in (px + 200, px + 318, px + 436):
                c.arrow([(x, py + 206), (x, py + 168)], 6, "#d9582a", 20)
                c.arrow([(x, py + 222), (x, py + 262)], 6, "#d9582a", 20)
        elif part in ("sit", "build"):
            strand(left, right, py + 104, BLUE, 1)
            strand(left, right, py + 322, SKY, -1)
            reach = 236 if part == "build" else 0
            if reach:
                strand(right - 96 - reach, right - 90, py + 148, SKY, -1)
                strand(left + 90, left + 96 + reach, py + 278, BLUE, 1)
                enzyme(right - 96 - reach, py + 132)
                enzyme(left + 96 + reach, py + 294)
                c.arrow([(right - 150 - reach, py + 186), (left + 14, py + 186)], 6, INK, 19)
                c.arrow([(left + 150 + reach, py + 240), (right - 14, py + 240)], 6, INK, 19)
            strand(right - 90, right, py + 148, GENE, -1)
            strand(left, left + 90, py + 278, GENE, 1)
        else:
            c.line(smooth([(left, py + 192), (px + 210, py + 192), (px + 290, py + 122), (right, py + 104)]), 11, BLUE)
            c.line(smooth([(left, py + 226), (px + 210, py + 226), (px + 290, py + 296), (right, py + 316)]), 11, SKY)
            for k in range(6):
                c.line([(left + 10 + 20 * k, py + 194), (left + 10 + 20 * k, py + 224)], 4, "#9aa6c0")
            c.solid(ellipse(px + 226, py + 209, 25, 32), "#a8d8c0", depth=9, shadow=2, width=2.8, edge="#1f5a44")
            c.line([(px + 322, py + 156), (px + 478, py + 144)], 11, SKY)
            c.line([(px + 484, py + 143), (right, py + 140)], 11, RNA)
            for x0, y0, x1, y1 in ((px + 292, 256, px + 336, 268), (px + 396, 275, px + 448, 280)):
                c.line([(x0 + 40, py + y0 + 7), (x1 + 34, py + y1 + 3)], 11, BLUE)
                c.line([(x0, py + y0), (x0 + 36, py + y0 + 6)], 11, RNA)
            enzyme(px + 322, py + 144)
            c.arrow([(px + 186, py + 146), (px + 104, py + 146)], 7, INK, 21)
    c.line([(50, 850), (104, 850)], 9, BLUE)
    c.line([(50, 866), (104, 866)], 9, SKY)
    c.text(152, 857, "DNA", 25)
    c.line([(256, 857), (310, 857)], 11, GENE)
    c.text(414, 857, "DNA primer", 25)
    c.line([(526, 857), (580, 857)], 11, RNA)
    c.text(684, 857, "RNA primer", 25)
    c.solid(smooth([(816, 850), (840, 840), (864, 850), (866, 866), (844, 876), (818, 868)], True), "#f0d28a", depth=6, width=2.4, edge="#7a5410")
    c.text(1000, 857, "building enzyme", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q56: the light reactions ----------------------------------------------------------------------------
def make_water_splitting(spec) -> Path:
    c = Canvas(1200, 830)
    c.solid(rounded(30, 60, 1170, 800, 24), "#eaf6e2", depth=0, width=2.6, edge="#9ac08a")
    c.solid(rounded(30, 486, 1170, 800, 24), "#d3ebc4", depth=0, width=2.6, edge="#9ac08a")
    for k in range(47):
        x = 46 + 24.1 * k
        for y, s in ((372, 1), (486, -1)):
            for d in (-4, 4):
                c.line([(x + d, y + 8 * s), (x + d, y + 48 * s)], 3, "#c8a04a")
            c.solid(ellipse(x, y, 10.5, 10.5), "#a8d07a", depth=3, width=1.8, edge="#3a6a1a")
    path = smooth([(250, 430), (330, 390), (430, 420), (520, 474), (610, 440), (690, 420), (790, 380), (842, 356)])
    for x, tone, wide in ((250, "#3f9a4a", 72), (640, "#2f8a6a", 66)):
        c.solid(smooth([(x - wide, 372), (x - wide * 0.6, 338), (x + wide * 0.6, 338), (x + wide, 372), (x + wide * 0.86, 486), (x + wide * 0.5, 524), (x - wide * 0.5, 524), (x - wide * 0.86, 486)], True, 8), tone, depth=22, shadow=4, width=3.4, edge=_dark(tone))
        for a in (-40, 0):
            sx, sy = x + a - 74, 130 + a * 0.2
            wave = [(sx + 0.5 * k + 9 * math.sin(k / 6.2), sy + 1.42 * k) for k in range(0, 131)]
            c.line(wave, 6, "#e8a820")
            c.arrow([wave[-9], (wave[-1][0] + 6, wave[-1][1] + 16)], 6, "#e8a820", 21)
    c.solid(smooth([(404, 386), (470, 370), (522, 388), (528, 482), (468, 502), (402, 484)], True), "#d9b04a", depth=15, shadow=3, width=3.2, edge="#6a4a08")
    c.solid(ellipse(842, 344, 62, 35), "#c87ab0", depth=14, shadow=3, width=3.2, edge="#5a1f4a")
    c.line(path, 5, INK)
    for k in (8, 22, 36, 50):
        if k < len(path):
            c.solid(ellipse(*path[k], 11, 11), "#fff6c8", depth=3, width=2.4, edge="#8a6a08")
            c.text(path[k][0], path[k][1], "e", 19)
    c.solid(rounded(1002, 356, 1066, 504, 9), "#8a9ad8", depth=11, shadow=3, width=3.2, edge="#2f3a7a")
    c.solid(rounded(1018, 262, 1050, 362, 6), "#b0bcec", depth=6, width=2.8, edge="#2f3a7a")
    for a in (-46, 0, 46):
        c.solid(ellipse(1034 + a, 246, 33, 41), "#8a9ad8", depth=13, shadow=2, width=3, edge="#2f3a7a")
    c.arrow([(1034, 640), (1034, 526)], 10, "#d9582a", 29)
    for a, b in ((980, 600), (1090, 612), (968, 670), (1100, 680), (1034, 690), (900, 650), (820, 690)):
        c.solid(ellipse(a, b, 20, 20), "#f28a5a", depth=5, width=2.4, edge="#7a2a08")
        c.text(a, b, "H⁺", 21)
    c.arrow([(1118, 292), (1140, 220), (1128, 150)], 8, INK, 24)
    c.text(1098, 118, "ATP", 30)
    c.text(844, 236, "NADP⁺", 27)
    c.arrow([(846, 258), (846, 300)], 7, INK, 22)
    c.arrow([(906, 334), (946, 300), (940, 200)], 7, INK, 22)
    c.text(912, 166, "NADPH", 27)
    c.solid(ellipse(136, 640, 27, 27), "#d9484a", depth=8, shadow=2, width=2.8, edge="#6a1218")
    for a in (-24, 24):
        c.solid(ellipse(136 + a, 664, 15, 15), "#ffffff", depth=4, width=2.4, edge="#5a6672")
    c.text(136, 712, "water", 27)
    c.arrow([(176, 620), (222, 540)], 8, INK, 25)
    c.arrow([(280, 540), (336, 616)], 8, INK, 25)
    for a in (350, 386):
        c.solid(ellipse(a, 648, 25, 25), "#d9484a", depth=8, shadow=2, width=2.8, edge="#6a1218")
    c.text(368, 706, "oxygen", 27)
    c.text(96, 96, "light", 27)
    tips = {"water": ((236, 500), (520, 650)), "second": ((636, 396), (716, 210)), "carrier": ((824, 344), (740, 110)), "atp": ((1034, 430), (1140, 560))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q57: the Calvin cycle ------------------------------------------------------------------------------------
def make_calvin_products(spec) -> Path:
    c = Canvas(1200, 830)
    cx, cy, r = 470, 420, 250
    at = lambda a, q=r: (cx + q * math.cos(math.radians(a)), cy + q * math.sin(math.radians(a)))
    arc = lambda a, b: [at(a + (b - a) * k / 30) for k in range(31)]
    for a, b in ((-112, -22), (14, 100), (132, 226)):
        c.line(arc(a, b), 21, "#8ac07a")
        c.arrow([at(b - 4), at(b + 5)], 21, "#8ac07a", 50)

    def carbons(x, y, count, tone, tag=True, ring=False):
        spots = [(x + (k - (count - 1) / 2) * 43, y) for k in range(count)] if not ring else [(x + 46 * math.cos(math.radians(60 * k - 90)), y + 46 * math.sin(math.radians(60 * k - 90))) for k in range(6)]
        c.line([*spots, *(spots[:1] if ring else [])], 8, INK)
        for q in spots:
            c.solid(ellipse(*q, 19, 19), tone, depth=6, shadow=1, width=2.6, edge=_dark(tone))
            c.text(*q, "C", 20, "#ffffff")
        ends = [spots[0], spots[-1]] if count == 5 else ([spots[-1]] if tag and not ring else [])
        for q in ends:
            s = -1 if q[0] < x else 1
            c.solid(ellipse(q[0] + 32 * s, q[1], 13, 13), "#f2c23a", depth=4, width=2.2, edge="#7a5208")
    carbons(*at(-128), 5, "#3f7fd0")
    for d in (-24, 24):
        x, y = at(-4)
        carbons(x + 8, y + d, 3, "#8a5ac0")
    for d in (-24, 24):
        x, y = at(116)
        carbons(x, y + d, 3, "#e0702a")
    c.text(566, 62, "CO₂", 32)
    c.arrow([(566, 86), (556, 160)], 9, INK, 28)
    c.text(916, 606, "ATP + NADPH", 28)
    c.arrow([(786, 606), (704, 596)], 9, INK, 28)
    c.text(116, 330, "ATP", 28)
    c.arrow([(150, 344), (212, 372)], 9, INK, 28)
    c.arrow([(452, 690), (600, 748), (742, 740)], 12, "#8ac07a", 34)
    carbons(850, 730, 6, "#3a9a5a", ring=True)
    c.solid(ellipse(1000, 92, 13, 13), "#f2c23a", depth=4, width=2.2, edge="#7a5208")
    c.text(1094, 92, "phosphate", 25)
    tips = {"rubp": (at(-128), (110, 100)), "pga": ((at(-4)[0] + 10, at(-4)[1] - 24), (930, 300)), "gal": ((at(116)[0] - 40, at(116)[1] + 24), (150, 720)), "glucose": ((890, 706), (1080, 640))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q58: four carbohydrates -------------------------------------------------------------------------------------
def make_sugar_in_the_sieve(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfaf5")
    six, five, red = "#f0c04a", "#7ac08a", "#d9484a"

    def ring(x, y, r, sides, tone, turn=0.0):
        pts = [(x + r * math.cos(math.radians(360 / sides * k + turn)), y + r * 0.88 * math.sin(math.radians(360 / sides * k + turn))) for k in range(sides)]
        c.solid(pts, tone, depth=10, shadow=2, width=3.4, edge=_dark(tone))
        return pts
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 206
        if part == "triose":
            spots = [(cx - 104, cy + 20), (cx, cy - 34), (cx + 104, cy + 20)]
            c.line(spots, 11, INK)
            for q in spots:
                c.solid(ellipse(*q, 35, 35), "#4a5260", depth=12, shadow=3, width=3, edge="#14181e")
                c.text(*q, "C", 32, "#ffffff")
            c.line([(cx + 134, cy + 34), (cx + 176, cy + 54)], 9, INK)
            c.solid(ellipse(cx + 192, cy + 62, 25, 25), "#e8923a", depth=9, shadow=2, width=2.8, edge="#7a3a08")
            c.text(cx + 192, cy + 62, "P", 27, "#ffffff")
        elif part == "glucose":
            pts = ring(cx, cy + 4, 106, 6, six)
            c.solid(ellipse(*pts[5], 19, 19), red, depth=6, width=2.6, edge="#6a1218")
            c.line([pts[4], (pts[4][0] - 8, pts[4][1] - 48)], 9, INK)
        elif part == "sucrose":
            c.line([(cx - 40, cy + 4), (cx - 8, cy + 48), (cx + 28, cy + 48), (cx + 56, cy + 4)], 10, INK)
            a = ring(cx - 112, cy, 82, 6, six)
            b = ring(cx + 124, cy, 76, 5, five, -90)
            c.solid(ellipse(cx + 10, cy + 50, 19, 19), red, depth=6, width=2.6, edge="#6a1218")
            c.solid(ellipse(*a[5], 15, 15), red, depth=5, width=2.4, edge="#6a1218")
            c.solid(ellipse(*b[0], 15, 15), red, depth=5, width=2.4, edge="#6a1218")
        else:
            coil = [(px + 100 + 30.5 * k + 0, cy + 6 + 62 * math.sin(k * 0.9)) for k in range(15)]
            c.line(smooth(coil), 9, INK)
            for q in coil:
                c.solid([(q[0] + 21 * math.cos(math.radians(60 * j)), q[1] + 19 * math.sin(math.radians(60 * j))) for j in range(6)], six, depth=6, shadow=1, width=2.6, edge=_dark(six))
            branch = [(px + 344, cy - 70), (px + 372, cy - 110), (px + 412, cy - 134), (px + 456, cy - 142)]
            c.line([coil[8], *branch], 7, INK)
            for q in branch:
                c.solid([(q[0] + 21 * math.cos(math.radians(60 * j)), q[1] + 19 * math.sin(math.radians(60 * j))) for j in range(6)], six, depth=6, shadow=1, width=2.6, edge=_dark(six))
    c.solid([(150 + 19 * math.cos(math.radians(60 * j)), 857 + 17 * math.sin(math.radians(60 * j))) for j in range(6)], six, depth=5, width=2.4, edge=_dark(six))
    c.text(292, 857, "ring of glucose", 25)
    c.solid([(560 + 19 * math.cos(math.radians(72 * j - 90)), 857 + 18 * math.sin(math.radians(72 * j - 90))) for j in range(5)], five, depth=5, width=2.4, edge=_dark(five))
    c.text(706, 857, "ring of fructose", 25)
    c.solid(ellipse(980, 857, 12, 12), red, depth=4, width=2.2, edge="#6a1218")
    c.text(1058, 857, "oxygen", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
