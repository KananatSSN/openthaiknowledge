"""A chloroplast's rooms, blocked light flow, leaf sugars, pores by the clock and climbing water.

Drawn with the illustration kit from ``otk.sets._support.lamella_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.lamella_diagrams import CLOCKS, FLOWERS, FLOWS, LEAF_SUGARS

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


GREEN, LEAF_EDGE = "#7ab85a", "#2a5a1f"


# ---- Q54: rooms of a chloroplast -------------------------------------------------------------------
def make_chloroplast_address(spec) -> Path:
    c = Canvas(1200, 800)
    c.solid(smooth([(110, 400), (170, 220), (380, 110), (640, 90), (880, 130), (1050, 250), (1090, 410), (1020, 580), (820, 690), (560, 710), (300, 670), (150, 550)], True), "#7ab84a", depth=30, shadow=9, width=4.6, edge="#1f4a10")
    c.solid(smooth([(148, 400), (204, 246), (396, 144), (640, 126), (868, 164), (1018, 270), (1052, 408), (988, 558), (804, 656), (560, 674), (316, 636), (184, 532)], True), "#e4f4c4", depth=11, width=3, edge="#1f4a10")
    # single sheets joining the stacks
    for path in ([(300, 300), (420, 316), (560, 268)], [(330, 500), (450, 478), (570, 462)], [(640, 268), (760, 310), (860, 330)], [(650, 500), (760, 490), (860, 450)], [(380, 540), (470, 566), (570, 550)]):
        pts = smooth(path)
        c.line(pts, 25, "#1f4a10")
        c.line(pts, 18, "#4a9a34")
        c.line(pts, 7, "#f4d87a")
    for x, y, n in ((290, 250, 7), (300, 470, 5), (610, 210, 9), (610, 450, 6), (890, 280, 8)):
        for k in range(n):
            yy = y + 27 * k
            c.solid(rounded(x - 82, yy - 13, x + 82, yy + 13, 13), "#4a9a34", depth=8, shadow=1, width=2.6, edge="#1f4a10")
            c.solid(rounded(x - 68, yy - 4, x + 68, yy + 4, 4), "#f4d87a", depth=1, width=1.2, edge="#8a7414")
    for x, y in ((190, 420), (452, 220), (460, 390), (740, 210), (752, 400), (740, 590), (1006, 460), (480, 626), (440, 170)):
        for a, b in ((0, 0), (13, 4), (4, 13), (-8, 9)):
            c.solid(ellipse(x + a, y + b, 7, 7), "#d98a3a", depth=2, width=1.6, edge="#5a2f08")
    c.solid(ellipse(784, 570, 33, 19), "#ffffff", depth=6, shadow=1, width=2.4, edge="#7a8a5a")
    tips = {"stack": ((676, 210), (860, 54)), "bridge": ((800, 481), (980, 748)), "fluid": ((520, 598), (430, 756)), "inside": ((250, 304), (80, 130))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q55: light flow, whole and blocked -----------------------------------------------------------------
def make_light_flow_blocked(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8fbf5")

    def bolt(x, y):
        c.solid([(x + 7, y - 28), (x - 12, y + 3), (x - 1, y + 3), (x - 8, y + 28), (x + 14, y - 5), (x + 2, y - 5)], "#f8d03a", depth=2, width=2, edge="#7a5208")
    for part, (px, py) in zip(spec.parts, corners):
        oxygen, atp, nadph = FLOWS[part]
        c.solid([(px + 80, py + 196), (px + 560, py + 196), (px + 560, py + 252), (px + 80, py + 252)], "#d8ecb8", depth=4, width=2, edge="#6a9a44")
        for x, name, tone in ((148, "II", "#5aa84a"), (288, "", "#e0a04a"), (420, "I", "#3f8a5a"), (520, "", "#8a7ad0")):
            wide = 41 if name else 27
            c.solid(rounded(px + x - wide, py + 172, px + x + wide, py + 276, 21), tone, depth=13, shadow=2, width=3, edge=_dark(tone))
            if name:
                c.text(px + x, py + 224, name, 31, "#ffffff")
        active = "#1f5ac0"
        if part in ("whole", "leaky"):
            c.arrow(smooth([(px + 150, py + 160), (px + 210, py + 122), (px + 270, py + 160)]), 5.6, active, 21)
            c.arrow(smooth([(px + 300, py + 160), (px + 356, py + 126), (px + 404, py + 158)]), 5.6, active, 21)
            c.arrow(smooth([(px + 430, py + 160), (px + 450, py + 112), (px + 476, py + 88)]), 5.6, active, 21)
        elif part == "ring":
            c.arrow(smooth([(px + 432, py + 160), (px + 410, py + 96), (px + 330, py + 98), (px + 292, py + 158)]), 5.6, active, 21)
            c.arrow(smooth([(px + 292, py + 288), (px + 350, py + 322), (px + 412, py + 288)]), 5.6, active, 21)
        if part in ("ring", "cut"):
            for s in (-1, 1):
                c.line([(px + 112, py + 224 - 60 * s), (px + 184, py + 224 + 60 * s)], 8, "#c0202a")
        if part == "cut":
            for s in (-1, 1):
                c.line([(px + 384, py + 224 - 60 * s), (px + 456, py + 224 + 60 * s)], 8, "#c0202a")
        if part in ("whole", "leaky"):
            bolt(px + 98, py + 132)
        if part != "cut":
            bolt(px + 402, py + 90) if part != "ring" else bolt(px + 474, py + 134)
        if oxygen:
            c.arrow([(px + 148, py + 282), (px + 148, py + 316)], 5, INK, 18)
            for s in (-1, 1):
                c.solid(ellipse(px + 148 + 14 * s, py + 342, 17, 17), "#d9343a", depth=6, shadow=1, width=2.4, edge="#5a0f14")
        if nadph:
            c.solid(rounded(px + 474, py + 56, px + 560, py + 94, 12), "#5a9ad8", depth=6, shadow=1, width=2.4, edge="#1f3f6a")
            c.text(px + 517, py + 75, "NADPH", 19, "#ffffff")
        if part == "leaky":
            for x in (218, 354):
                c.arrow([(px + x, py + 184), (px + x, py + 270)], 4, "#c0302a", 15)
            c.text(px + 340, py + 322, "membrane leaks protons", 21, "#8a1f1a")
        if atp:
            c.arrow([(px + 520, py + 282), (px + 520, py + 306)], 5, INK, 17)
            c.solid([(px + 520 + (37 if j % 2 else 25) * math.cos(math.pi * j / 10), py + 336 + (28 if j % 2 else 20) * math.sin(math.pi * j / 10)) for j in range(20)], "#f8dc3a", depth=5, shadow=1, width=2.2, edge="#7a5a08")
            c.text(px + 520, py + 336, "ATP", 18)
    c.solid(rounded(50, 842, 90, 872, 9), "#5aa84a", depth=6, width=2.4, edge=_dark("#5aa84a"))
    c.text(192, 857, "photosystem", 25)
    c.arrow([(312, 857), (362, 857)], 5.6, "#1f5ac0", 21)
    c.text(434, 857, "electron", 25)
    bolt(548, 850)
    c.text(604, 857, "light", 25)
    for s in (-1, 1):
        c.solid(ellipse(706 + 12 * s, 857, 14, 14), "#d9343a", depth=5, width=2.2, edge="#5a0f14")
    c.text(796, 857, "oxygen", 25)
    c.line([(910, 842), (934, 872)], 6, "#c0202a")
    c.line([(934, 842), (910, 872)], 6, "#c0202a")
    c.text(1006, 857, "blocked", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q56: carbon chains of the leaf -----------------------------------------------------------------------------
def make_sugars_of_the_leaf(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fafbf7")

    def carbon(x, y):
        c.solid(ellipse(x, y, 25, 25), "#4a5666", depth=9, shadow=2, width=2.8, edge="#161c26")
        c.text(x, y, "C", 25, "#ffffff")

    def phosphate(x, y):
        c.solid(ellipse(x, y, 23, 23), "#f8c83a", depth=7, shadow=2, width=2.8, edge="#7a5208")
        c.text(x, y, "P", 25)

    def ringed(cx, cy, r=76):
        pts = [(cx + r * math.cos(math.radians(60 * j + 30)), cy + r * math.sin(math.radians(60 * j + 30))) for j in range(6)]
        c.line([*pts, pts[0]], 8, "#7a8694")
        c.solid(ellipse(*pts[5], 21, 21), "#d9443a", depth=7, shadow=1, width=2.6, edge="#5a100c")
        c.text(*pts[5], "O", 22, "#ffffff")
        extra = (pts[4][0], pts[4][1] - 58)
        c.line([pts[4], extra], 8, "#7a8694")
        for p in (*pts[:5], extra):
            carbon(*p)
        return pts
    for part, (px, py) in zip(spec.parts, corners):
        n, p = LEAF_SUGARS[part]
        cx, cy = px + 318, py + 206
        if n < 6:
            step = 78 if n == 3 else 66
            xs = [cx - (36 if p == 1 else 0) + step * (k - (n - 1) / 2) for k in range(n)]
            ys = [cy + (18 if k % 2 else -18) for k in range(n)]
            ends = [(xs[-1] + step, cy + (18 if n % 2 else -18))]
            if p == 2:
                ends.append((xs[0] - step, cy + 18))
            c.line([*zip(xs, ys), ends[0]], 8, "#7a8694")
            if p == 2:
                c.line([(xs[0], ys[0]), ends[1]], 8, "#7a8694")
            for x, y in zip(xs, ys):
                carbon(x, y)
            for x, y in ends:
                phosphate(x, y)
        elif n == 6:
            ringed(cx, cy + 34)
        else:
            left = ringed(cx - 118, cy + 34, 70)
            r, qx, qy = 64, cx + 122, cy + 40
            pts = [(qx + r * math.cos(math.radians(72 * j - 162)), qy + r * math.sin(math.radians(72 * j - 162))) for j in range(5)]
            c.line([left[0], ((left[0][0] + pts[0][0]) / 2, cy + 104), pts[4]], 8, "#7a8694")
            c.line([*pts, pts[0]], 8, "#7a8694")
            c.solid(ellipse((left[0][0] + pts[4][0]) / 2, cy + 104, 18, 18), "#d9443a", depth=6, shadow=1, width=2.4, edge="#5a100c")
            c.solid(ellipse(*pts[0], 19, 19), "#d9443a", depth=6, shadow=1, width=2.4, edge="#5a100c")
            c.text(*pts[0], "O", 20, "#ffffff")
            arms = [(pts[1][0] + 10, pts[1][1] - 60), (pts[4][0] - 8, pts[4][1] + 60)]
            c.line([pts[1], arms[0]], 8, "#7a8694")
            c.line([pts[4], arms[1]], 8, "#7a8694")
            for q in (left[0], *pts[1:], *arms):
                carbon(*q)
    c.solid(ellipse(150, 857, 17, 17), "#4a5666", depth=6, width=2.4, edge="#161c26")
    c.text(150, 857, "C", 19, "#ffffff")
    c.text(236, 857, "carbon", 25)
    c.solid(ellipse(400, 857, 17, 17), "#f8c83a", depth=5, width=2.4, edge="#7a5208")
    c.text(400, 857, "P", 19)
    c.text(502, 857, "phosphate", 25)
    c.solid(ellipse(680, 857, 17, 17), "#d9443a", depth=5, width=2.4, edge="#5a100c")
    c.text(680, 857, "O", 19, "#ffffff")
    c.text(860, 857, "oxygen in the ring", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q57: pores by day and by night --------------------------------------------------------------------------------
def make_pores_by_day_and_night(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8fafb")
    for part, (px, py) in zip(spec.parts, corners):
        day, night, first = CLOCKS[part]
        for x0, x1, sky, light, is_open in ((82, 318, "#cfeafb", True, day), (322, 558, "#2f3f6a", False, night)):
            c.solid([(px + x0, py + 40), (px + x1, py + 40), (px + x1, py + 372), (px + x0, py + 372)], sky, depth=0, width=1.6, edge="#7a8aa0")
            mx = px + (x0 + x1) / 2
            if light:
                for j in range(12):
                    a = math.tau * j / 12
                    c.line([(px + x0 + 42 + 27 * math.cos(a), py + 82 + 27 * math.sin(a)), (px + x0 + 42 + 36 * math.cos(a), py + 82 + 36 * math.sin(a))], 4, "#e8a01e")
                c.solid(ellipse(px + x0 + 42, py + 82, 21, 21), "#f8d03a", depth=7, width=2.2, edge="#a86a08")
            else:
                c.solid(smooth([(px + x1 - 30, py + 60), (px + x1 - 56, py + 66), (px + x1 - 64, py + 88), (px + x1 - 46, py + 106), (px + x1 - 26, py + 104), (px + x1 - 44, py + 88)], True), "#f8f0c0", depth=5, width=2, edge="#a89a5a")
                for a, b in ((30, 30), (74, 62), (110, 28), (46, 84)):
                    c.solid(ellipse(px + x0 + a, py + 40 + b, 3, 3), "#ffffff", depth=0, width=0.6, edge="#ffffff")
            # two guard cells
            y = py + 206
            gap = 31 if is_open else 3
            for s in (-1, 1):
                shape = [(gap * 0.35, -72), (gap + 26, -66), (gap + 48, -20), (gap + 48, 20), (gap + 26, 66), (gap * 0.35, 72), (gap, 30), (gap + 2, 0), (gap, -30)]
                c.solid([(mx + s * a, y + b) for a, b in smooth(shape, True)], "#7ac04e", depth=11, shadow=3, width=3, edge=LEAF_EDGE)
                for b in (-38, 0, 38):
                    c.solid(ellipse(mx + s * (gap + 26), y + b, 8, 6), "#3f8a2a", depth=2, width=1.6, edge="#143f10")
            if is_open:
                for a, b in ((0, -26), (0, 8), (0, 40)):
                    c.solid(ellipse(mx - 9 + a, y + b, 6, 6), "#e05a4a", depth=2, width=1.4, edge="#5a1512")
                    c.solid(ellipse(mx + 9 + a, y + b, 6, 6), "#e05a4a", depth=2, width=1.4, edge="#5a1512")
                    c.solid(ellipse(mx + a, y + b, 7, 7), "#4a5260", depth=2, width=1.4, edge="#1a1f28")
                xs = [mx + 34 * (k - (first - 1) / 2) for k in range(first)]
                c.line([(xs[0], py + 326), (xs[-1], py + 326)], 5, "#4a5666" if light else "#ffffff")
                for x in xs:
                    c.solid(ellipse(x, py + 326, 13, 13), "#f0a03a", depth=5, shadow=1, width=2.4, edge="#6a3a08")
    c.solid(ellipse(88, 857, 6, 6), "#e05a4a", depth=2, width=1.4, edge="#5a1512")
    c.solid(ellipse(106, 857, 6, 6), "#e05a4a", depth=2, width=1.4, edge="#5a1512")
    c.solid(ellipse(97, 857, 7, 7), "#4a5260", depth=2, width=1.4, edge="#1a1f28")
    c.text(236, 857, "carbon dioxide", 25)
    c.line([(420, 857), (454, 857)], 5, "#4a5666")
    for x in (420, 454):
        c.solid(ellipse(x, 857, 12, 12), "#f0a03a", depth=4, width=2.2, edge="#6a3a08")
    c.text(772, 857, "first product (one ball for one carbon)", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q59: white flowers in coloured water ------------------------------------------------------------------------------
def make_dyed_white_flowers(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6f9fc")
    shades = {"white": "#fdfdfb", "red": "#e8606a", "blue": "#6a94e0"}
    for part, (px, py) in zip(spec.parts, corners):
        colours = FLOWERS[part][0]
        cx, fy = px + 318, py + 108
        glasses = {"plain": ((0, "#cfeaf8"),), "red": ((0, "#e0404a"),), "split": ((-70, "#e0404a"), (70, "#3f6fd0")), "waxed": ((0, "#e0404a"),)}[part]
        for dx, liquid in glasses:
            x = cx + dx
            c.solid([(x - 58, py + 240), (x + 58, py + 240), (x + 48, py + 372), (x - 48, py + 372)], "#f4fafc", depth=4, shadow=3, width=2.8, edge="#5a7484")
            c.solid([(x - 54, py + 276), (x + 54, py + 276), (x + 46, py + 368), (x - 46, py + 368)], liquid, depth=4, width=1.4, edge=_dark(liquid))
        if part == "split":
            for s, tone in ((-1, "#e0404a"), (1, "#3f6fd0")):
                path = smooth([(cx + 3 * s, fy + 40), (cx + 4 * s, py + 210), (cx + 36 * s, py + 256), (cx + 68 * s, py + 348)])
                c.line(path, 11, LEAF_EDGE)
                c.line(path, 6, GREEN)
                c.line(path, 2.6, tone)
        else:
            path = [(cx, fy + 40), (cx, py + 350)]
            c.line(path, 17, LEAF_EDGE)
            c.line(path, 11, GREEN)
            if part == "red":
                c.line(path, 4, "#e0404a")
            if part == "waxed":
                c.solid(rounded(cx - 17, py + 322, cx + 17, py + 358, 8), "#f8e8a0", depth=6, width=2.6, edge="#8a6a14")
        for ring, r, count in ((0, 66, 14), (1, 46, 11), (2, 26, 7)):
            for k in range(count):
                a = math.tau * (k + 0.5 * ring) / count
                x, y = cx + r * math.cos(a), fy + r * 0.86 * math.sin(a)
                tone = colours[0] if len(colours) == 1 or x < cx else colours[1]
                c.solid(place(smooth([(-17, 0), (-4, -17), (17, -13), (21, 0), (17, 13), (-4, 17)], True), x, y, math.degrees(a)), shades[tone], depth=6, shadow=1, width=2, edge="#8a5a68" if tone == "red" else "#6a7488")
        c.solid(smooth([(cx - 25, fy + 66), (cx + 25, fy + 66), (cx + 11, fy + 104), (cx - 11, fy + 104)], True), GREEN, depth=6, width=2.4, edge=LEAF_EDGE)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q60: four ways water climbs ------------------------------------------------------------------------------------------------
def make_four_ways_water_climbs(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f5fafd")
    water = "#8accec"

    def drop(x, y, k=1.0):
        c.solid(smooth([(x, y - 14 * k), (x + 9 * k, y + 3 * k), (x, y + 12 * k), (x - 9 * k, y + 3 * k)], True), "#6ab4e8", depth=3, shadow=1, width=1.8, edge="#1f5a80")
    for part, (px, py) in zip(spec.parts, corners):
        x = px + 300
        if part == "leaves":
            c.solid([(px + 82, py + 318), (px + 560, py + 318), (px + 560, py + 372), (px + 82, py + 372)], "#c49a6a", depth=3, width=2, edge="#7a5428")
            c.solid([(x - 27, py + 324), (x - 15, py + 170), (x + 15, py + 170), (x + 27, py + 324)], "#a8784a", depth=9, shadow=2, width=3, edge="#4a2a10")
            c.solid(smooth([(x - 122, py + 176), (x - 142, py + 108), (x - 80, py + 52), (x, py + 36), (x + 80, py + 52), (x + 142, py + 108), (x + 122, py + 176), (x, py + 206)], True), "#7ab85a", depth=22, shadow=4, width=3.2, edge=LEAF_EDGE)
            c.arrow([(x, py + 310), (x, py + 112)], 9, "#2f86c8", 29)
            for s in (-1, 1):
                for a, b in ((156, 126), (196, 92), (182, 164)):
                    drop(x + a * s, py + b)
                c.line(smooth([(x, py + 324), (x + 40 * s, py + 344), (x + 86 * s, py + 358)]), 8, "#4a2a10")
        elif part == "roots":
            c.solid([(px + 82, py + 250), (px + 560, py + 250), (px + 560, py + 372), (px + 82, py + 372)], "#c49a6a", depth=3, width=2, edge="#7a5428")
            c.solid([(x - 34, py + 262), (x - 29, py + 160), (x + 29, py + 160), (x + 34, py + 262)], "#a8784a", depth=10, shadow=2, width=3, edge="#4a2a10")
            c.solid(ellipse(x, py + 160, 29, 11), "#f0dcb0", depth=3, width=2.6, edge="#4a2a10")
            for a in (-14, 0, 14):
                drop(x + a, py + 142 - (8 if a == 0 else 0), 1.1)
            drop(x + 46, py + 186, 1.1)
            for s in (-1, 1):
                for reach, low in ((130, 296), (92, 340), (36, 356)):
                    c.line(smooth([(x + 14 * s, py + 258), (x + reach * 0.56 * s, py + 280 + (low - 290) * 0.4), (x + reach * s, py + low)]), 9, "#4a2a10")
                    c.line(smooth([(x + 14 * s, py + 258), (x + reach * 0.56 * s, py + 280 + (low - 290) * 0.4), (x + reach * s, py + low)]), 5, "#c89a6a")
                c.arrow([(x + 70 * s, py + 330), (x + 22 * s, py + 268)], 6, "#2f86c8", 21)
        elif part == "tubes":
            c.solid([(px + 104, py + 268), (px + 540, py + 268), (px + 540, py + 360), (px + 104, py + 360)], water, depth=3, width=1.6, edge="#2f7a9a")
            c.line([(px + 104, py + 238), (px + 104, py + 362), (px + 540, py + 362), (px + 540, py + 238)], 5, "#5a7484")
            for a, wide, top in ((170, 29, 246), (276, 18, 206), (370, 10, 148), (458, 5, 62)):
                c.solid([(px + a - wide, py + top), (px + a + wide, py + top), (px + a + wide, py + 338), (px + a - wide, py + 338)], water, depth=0, width=1, edge=water)
                c.line(smooth([(px + a - wide, py + top - 6), (px + a, py + top + 3), (px + a + wide, py + top - 6)]), 3, "#2f7a9a")
                for s in (-1, 1):
                    c.line([(px + a + wide * s, py + 42), (px + a + wide * s, py + 338)], 3.6, "#5a7484")
        else:
            c.solid([(px + 104, py + 290), (px + 470, py + 290), (px + 470, py + 364), (px + 104, py + 364)], water, depth=3, width=1.6, edge="#2f7a9a")
            c.line([(px + 104, py + 262), (px + 104, py + 366), (px + 470, py + 366), (px + 470, py + 262)], 5, "#5a7484")
            c.solid([(x - 17, py + 126), (x + 17, py + 126), (x + 17, py + 344), (x - 17, py + 344)], water, depth=0, width=1, edge=water)
            for s in (-1, 1):
                c.line([(x + 17 * s, py + 84), (x + 17 * s, py + 344)], 4, "#5a7484")
            c.line(smooth([(x, py + 90), (x, py + 58), (x + 60, py + 50), (x + 150, py + 62)]), 18, "#5a6a78")
            c.line(smooth([(x, py + 90), (x, py + 58), (x + 60, py + 50), (x + 150, py + 62)]), 11, "#b8c4ce")
            c.solid(rounded(px + 440, py + 40, px + 556, py + 128, 14), "#d9604a", depth=14, shadow=3, width=3, edge="#5a1a10")
            c.solid(ellipse(px + 498, py + 84, 27, 27), "#f4f0ea", depth=5, width=2.6, edge="#5a1a10")
            c.line([(px + 498, py + 84), (px + 512, py + 68)], 4, "#5a1a10")
            for a in (168, 220, 400):
                c.arrow([(px + a, py + 218), (px + a, py + 278)], 6, "#7a8694", 22)
    _letters(c, corners)
    return c.save(spec.asset_id)
