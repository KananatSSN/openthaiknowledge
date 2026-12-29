"""Vitamins crossing the gut wall, flytraps, cuttings, day length and pairs of plant hormones.

Drawn with the illustration kit from ``otk.sets._support.tropic_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

LEAF, LEAF_EDGE = "#7dbb62", "#2f6a2a"
SOIL = "#8a6446"


def _leaf(c: Canvas, x: float, y: float, angle: float, size: float = 1.0, colour: str = LEAF, edge: str = LEAF_EDGE) -> None:
    shape = [(0, 0), *smooth([(0, 0), (22, -15), (54, -15), (88, 0)])[1:], *smooth([(88, 0), (54, 15), (22, 15), (0, 0)])[1:-1]]
    c.solid(place(shape, x, y, angle, size), colour, depth=7 * size, shadow=1, width=2.4, edge=edge)
    c.line(place([(4, 0), (78, 0)], x, y, angle, size), 2, edge)


# ---- Q21: vitamins across the gut wall --------------------------------------
def make_vitamin_routes(spec) -> Path:
    from otk.sets._support.tropic_diagrams import UPTAKE
    c = Canvas(1200, 885)
    corners = _panels(c, "#fdf8ee")
    for part, (px, py) in zip(spec.parts, corners):
        entry, packed, vessel = UPTAKE[part]
        left, right, top, base = px + 176, px + 448, py + 104, py + 270
        for k in range(12):                                # microvilli
            x = left + 13 + 22.4 * k
            c.solid(rounded(x - 8, top - 30, x + 8, top + 12, 8), "#f3b8a8", depth=5, width=1.8, edge="#9a4f40")
        c.solid(rounded(left, top, right, base, 14), "#f9d3c6", depth=16, shadow=3, width=3, edge="#9a4f40")
        c.solid(ellipse(left + 48, base - 36, 31, 22), "#9a7fc4", depth=12, width=2.2, edge="#5a3f84")
        for x0, x1, tone, edge in ((px + 60, px + 296, "#d9564a", "#7a1f1c"), (px + 326, px + 562, "#e6efc2", "#7a8f3a")):
            c.solid(rounded(x0, py + 298, x1, py + 372, 32), tone, depth=16, width=3, edge=edge)
        for x in (px + 92, px + 142, px + 262):
            c.solid(ellipse(x, py + 335, 19, 14), "#b8342a", depth=7, width=1.8, edge="#7a1f1c")
        x = px + (384 if vessel == "lymph" else 306)
        goal = (px + 430, py + 334) if vessel == "lymph" else (px + 212, py + 334)
        colour = {"fat_vitamin": "#e8a02a", "b_vitamin": "#3f8fd0", "helped": "#d0489a", "short_fat": "#8a6a2a"}[part]

        def bit(bx, by, part=part, colour=colour):
            if part == "short_fat":
                c.line([(bx - 13, by + 5), (bx, by - 4), (bx + 13, by + 5)], 5, colour)
                c.solid(ellipse(bx - 14, by + 5, 6, 6), colour, depth=3, width=1.4)
            elif part == "fat_vitamin":
                c.line(smooth([(bx + 4, by), (bx + 14, by - 6), (bx + 23, by + 4), (bx + 32, by - 2)]), 4, colour)
                c.solid(ellipse(bx, by, 9, 9), colour, depth=4, width=1.8)
            else:
                c.solid(ellipse(bx, by, 11, 11), colour, depth=5, width=1.8)
                if part == "helped":
                    c.solid(place(smooth([(-20, -4), (-13, 17), (13, 17), (20, -4), (11, 6), (-11, 6)], True), bx, by + 2), "#8fc0a0", depth=5, width=1.8, edge="#2f6a4a")
        for bx, by in ((-130, -78), (-84, -52), (-36, -80), (56, -58), (104, -78)):
            bit(px + 306 + bx, top + by + 12)
        c.arrow([(x, top - 44), (x, top + 74)], 7, INK, 22)
        if entry != "through the lipid":
            for s in (-1, 1):
                c.solid(smooth([(x + s * 9, top - 16), (x + s * 27, top - 20), (x + s * 29, top + 26), (x + s * 9, top + 22), (x + s * 14, top + 3)], True), "#7a9fd0" if entry == "carrier" else "#8a6fc0", depth=8, width=2.2, edge="#2a4a7a")
        c.arrow([(x, base - 52), (goal[0] + (0 if vessel == "lymph" else 38), base + 4), goal], 7, INK, 22)
        if packed:
            bx, by = px + 366, top + 100
            c.solid(ellipse(bx, by, 32, 32), "#fff3c4", depth=8, width=2, edge="#a5842a")
            for k in range(14):
                a = k * math.pi / 7
                c.solid(ellipse(bx + 32 * math.cos(a), by + 32 * math.sin(a), 6, 6), "#e8c04a", depth=3, width=1.4, edge="#a5842a")
            bit(bx - 12, by)
            c.solid(ellipse(px + 486, py + 334, 23, 23), "#fff3c4", depth=8, width=5, edge="#d0a02a")
        else:
            bit(x, top + 92)
    c.solid(rounded(250, 844, 306, 870, 12), "#d9564a", depth=6, width=2.2, edge="#7a1f1c")
    c.text(430, 857, "blood capillary", 26)
    c.solid(rounded(640, 844, 696, 870, 12), "#e6efc2", depth=6, width=2.2, edge="#7a8f3a")
    c.text(808, 857, "lymph vessel", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q22: flytrap leaves ----------------------------------------------------
def make_flytrap_states(spec) -> Path:
    from otk.sets._support.tropic_diagrams import TRAPS
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef6ea")

    def fly(x, y, angle=0.0, size=1.0):
        for s in (-1, 1):
            for lx in (-12, 2, 14):
                c.line(place([(lx, s * 8), (lx + 4, s * 24), (lx + 12, s * 30)], x, y, angle, size), 3, "#1c2430")
        c.solid(place(ellipse(-12, 0, 24, 14), x, y, angle, size), "#4a5563", depth=8, width=2.2)
        c.solid(place(ellipse(16, 0, 13, 12), x, y, angle, size), "#39424e", depth=6, width=2.2)
        c.solid(place(ellipse(32, 0, 9, 10), x, y, angle, size), "#a5352a", depth=5, width=2)
        for s in (-1, 1):
            c.solid(place(ellipse(-16, s * 15, 26, 9, s * 16), x, y, angle, size), "#dbe8f2", depth=3, width=1.6, edge="#6a7a8a")
    for part, (px, py) in zip(spec.parts, corners):
        touches, state, juice = TRAPS[part]
        cx, low = px + 306, py + 306
        tilt = {"open": 62, "caged": 22, "sealed": 7}[state]
        c.line([(cx, low + 6), (cx, py + 380)], 30, LEAF_EDGE)
        c.line([(cx, low + 6), (cx, py + 380)], 22, LEAF)
        lobes = {}
        for s in (-1, 1):
            bow = {"open": -22, "caged": 40, "sealed": 14}[state]
            spine = smooth([(0, 0), (bow * 0.8 + 4, -66), (bow + 4, -132), (bow * 0.25 + 4, -204)])
            lobes[s] = [(cx + s * (x * math.cos(math.radians(tilt)) - y * math.sin(math.radians(tilt))), low + (x * math.sin(math.radians(tilt)) + y * math.cos(math.radians(tilt)))) for x, y in spine]
        if juice:
            c.solid([*lobes[-1][4:34], *lobes[1][4:34][::-1]], "#cfe08a", depth=0, width=0.1, edge="#cfe08a")
        if state != "open":
            fly(cx, low - 112, -90, 0.86 if state == "caged" else 0.66)
        for s in (-1, 1):
            lobe = lobes[s]
            tx, ty = lobe[-1][0] - lobe[-5][0], lobe[-1][1] - lobe[-5][1]
            n = math.hypot(tx, ty)
            tx, ty = tx / n, ty / n
            inward = {"open": 0.15, "caged": 0.9, "sealed": -0.75}[state] * -s
            for k in range(4 if state == "caged" else 5):  # teeth along the rim; caged ones cross
                q = lobe[-1 - 2 * k]
                ex, ey = q[0] + 56 * (tx + inward * abs(ty) * 0.8), q[1] + 56 * ty
                if state == "caged":
                    ex, ey = q[0] - s * 92, q[1] - 34 + 5 * k + (6 if s > 0 else 0)
                c.line([q, (ex, ey)], 6.4, LEAF_EDGE)
                c.line([q, (ex, ey)], 3.4, "#b9dc8a")
            c.line(lobe, 29, LEAF_EDGE)
            c.line(lobe, 23, LEAF)
            inner = [(x - s * 7 * math.cos(math.radians(tilt)), y - 7 * math.sin(math.radians(tilt))) for x, y in lobe]
            c.line(inner[4:-3], 8, "#d9564a")
            for k in (15, 22, 29):                         # trigger hairs
                x, y = inner[k]
                reach = {"open": 40, "caged": 24, "sealed": 13}[state]
                hx, hy = x - s * reach * math.cos(math.radians(tilt * 0.9)), y - reach * math.sin(math.radians(tilt * 0.9))
                c.line([(x, y), (hx, hy)], 4, "#5a1f2a")
                if touches == 1 and s == 1 and k == 22:
                    fly(hx - 14, hy - 26, 140, 0.8)
        if touches == 0:
            fly(px + 306, py + 84, 12, 0.8)
        c.solid(rounded(px + 446, py + 318, px + 562, py + 372, 14), "#ffffff", depth=0, width=2, edge="#9fb0a0")
        c.text(px + 504, py + 345, f"× {touches}" if touches < 9 else "× 10+", 28)
        c.line([(px + 424, py + 368), (px + 412, py + 322)], 5, "#5a1f2a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q23: cuttings in hormone solutions -------------------------------------
def make_cutting_roots(spec) -> Path:
    from otk.sets._support.tropic_diagrams import CUTTINGS
    c = Canvas(1200, 885)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        auxin, cytokinin, roots, shoots = CUTTINGS[part]
        cx, level = px + 306, py + 214
        c.solid(rounded(cx - 150, level, cx + 150, py + 372, 14), "#dcedf7", depth=0, width=0.1, edge="#dcedf7")
        for k in range(roots):
            s = 1 if k % 2 else -1
            y = level + 40 + 7.2 * k
            reach = 62 + 34 * ((k * 0.618) % 1)
            c.line(smooth([(cx + s * 9, y), (cx + s * reach * 0.5, y + 7), (cx + s * reach, y + 26 + 10 * ((k * 0.37) % 1))]), 6.4, "#a58a5a")
            c.line(smooth([(cx + s * 9, y), (cx + s * reach * 0.5, y + 7), (cx + s * reach, y + 26 + 10 * ((k * 0.37) % 1))]), 3.6, "#f7ecd0")
        stem = [(cx, py + 82), (cx, py + 346)]
        c.line(stem, 25, "#4a6a2a")
        c.tube(stem, 19, "#93b56a", depth=7)
        for k, (y, s) in enumerate(((py + 98, 1), (py + 98, -1), (py + 148, 1), (py + 148, -1))):
            _leaf(c, cx + s * 8, y, -22 if s > 0 else 202, 1.1, mix(LEAF, "#c9b24a", 0.55) if part == "too_strong" else LEAF)
        for k in range(shoots):
            s = 1 if k % 2 else -1
            y = py + 124 + 34 * (k // 2) + (72 if k > 1 else 0)
            c.line([(cx + s * 8, y), (cx + s * 40, y - 30)], 8, "#5fa84a")
            for t in (-70, -25):
                _leaf(c, cx + s * 40, y - 30, t if s > 0 else 180 - t, 0.42, "#a8dc7a")
        for count, colour, seed in ((auxin, "#e8762a", 0.13), (cytokinin, "#3f7fc0", 0.41)):
            for k in range(count):
                s = 1 if k % 2 else -1
                x = cx + s * (36 + 98 * ((k * 0.618 + seed) % 1))
                y = level + 24 + 116 * ((k * 0.382 * 1.7 + seed) % 1)
                c.solid(ellipse(x, y, 8, 8), colour, depth=4, width=1.6)
        c.line([(cx - 150, py + 188), (cx - 150, py + 360), (cx - 138, py + 374), (cx + 138, py + 374), (cx + 150, py + 360), (cx + 150, py + 188)], 5, "#7d93a5")
        c.line([(cx - 150, level), (cx + 150, level)], 3, "#7fb0cf")
    for x, colour, words, gap in ((400, "#e8762a", "auxin", 62), (650, "#3f7fc0", "cytokinin", 88)):
        c.solid(ellipse(x, 857, 11, 11), colour, depth=5, width=2)
        c.text(x + gap, 857, words, 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q24: day length --------------------------------------------------------
def make_day_length_plants(spec) -> Path:
    from otk.sets._support.tropic_diagrams import CRITICAL_HOURS, DAYS
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7faf4")
    for part, (px, py) in zip(spec.parts, corners):
        kind, light, flowers = DAYS[part]
        x0, width, y0 = px + 84, 470, py + 32
        cut = x0 + width * light / 24
        c.solid([(x0, y0), (cut, y0), (cut, y0 + 40), (x0, y0 + 40)], "#ffe07a", depth=5, width=2.4)
        c.solid([(cut, y0), (x0 + width, y0), (x0 + width, y0 + 40), (cut, y0 + 40)], "#2a3550", depth=5, width=2.4)
        mark = x0 + width * CRITICAL_HOURS / 24
        for k in range(5):
            c.line([(mark, y0 - 10 + 13 * k), (mark, y0 - 3 + 13 * k)], 4, "#d02a2a")
        cx, ground = px + 400, py + 350
        c.solid([(cx - 118, ground), (cx + 118, ground), (cx + 96, ground + 30), (cx - 96, ground + 30)], SOIL, depth=8, width=2.4, edge="#4a3020")
        tall = 210 if flowers else 176
        c.line([(cx, ground), (cx, ground - tall)], 13, LEAF_EDGE)
        c.line([(cx, ground), (cx, ground - tall)], 8, LEAF)
        for k in range(4 if flowers else 5):
            for s in (-1, 1):
                y = ground - 24 - 34 * k - (9 if s > 0 else 0)
                size = 1.22 - 0.15 * k
                if kind == "tobacco":
                    _leaf(c, cx + s * 4, y, -16 if s > 0 else 196, size)
                else:                                      # henbane: lobed, grey green
                    lobes = [(0, 0), (16, -8), (22, -22), (32, -9), (42, -24), (52, -8), (62, -18), (68, -4), (86, 0), (68, 4), (62, 18), (52, 8), (42, 24), (32, 9), (22, 22), (16, 8)]
                    c.solid(place(lobes, cx + s * 4, y, -16 if s > 0 else 196, size), "#a5bf95", depth=6, shadow=1, width=2.4, edge="#4a6a44")
                    c.line(place([(3, 0), (74, 0)], cx + s * 4, y, -16 if s > 0 else 196, size), 2, "#4a6a44")
        top = ground - tall
        if flowers:
            tone, centre = ("#f0a0bc", "#fbe0ea") if kind == "tobacco" else ("#f2e6a8", "#6a2a5a")
            for dx, dy in ((-44, 4), (44, 4), (-24, -24), (24, -24), (0, -38)) if kind == "tobacco" else ((-24, 26), (24, 14), (-22, -8), (18, -22)):
                c.line([(cx, top + 20), (cx + dx, top + dy)], 5, LEAF_EDGE)
                for k in range(5):
                    a = math.radians(72 * k - 90)
                    c.solid(ellipse(cx + dx + 11 * math.cos(a), top + dy + 11 * math.sin(a), 9, 9), tone, depth=4, width=1.6, edge=mix(tone, "#5a1f3a", 0.5))
                c.solid(ellipse(cx + dx, top + dy, 6.5, 6.5), centre, depth=0, width=1.2)
        else:
            for t in (-120, -60, -90):
                _leaf(c, cx, top + 4, t, 0.46, "#a8d88a")
        c.text(px + 160, py + 232, kind, 32, italic=True)
        c.text(px + 160, py + 278, f"{light} h light", 27, "#4a5a69")
    for k in range(3):
        c.line([(456, 844 + 11 * k), (456, 850 + 11 * k)], 4, "#d02a2a")
    c.text(626, 857, "critical day length", 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q25: two hormones, one process -----------------------------------------
def make_hormone_teams(spec) -> Path:
    from otk.sets._support.tropic_diagrams import TEAMS
    c = Canvas(1200, 885)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        _, first, second = TEAMS[part]
        cx, ground = px + 306, py + 352
        if part in ("branching", "stretching"):
            c.line([(cx - 104, ground), (cx + 104, ground)], 7, SOIL)
        if part == "branching":
            c.line([(cx, ground), (cx, py + 84)], 13, LEAF_EDGE)
            c.line([(cx, ground), (cx, py + 84)], 8, LEAF)
            for k in range(3):
                for s in (-1, 1):
                    y, reach = ground - 40 - 62 * k, 84 - 20 * k
                    c.line([(cx, y), (cx + s * reach, y - 44)], 10, LEAF_EDGE)
                    c.line([(cx, y), (cx + s * reach, y - 44)], 6, "#a8dc7a")
                    for t in (-85, -10):
                        _leaf(c, cx + s * reach, y - 44, t if s > 0 else 180 - t, 0.4, "#a8dc7a")
            for t in (-125, -90, -55):
                _leaf(c, cx, py + 88, t, 0.44)
        elif part == "stretching":
            for x, tall in ((cx - 62, 104), (cx + 50, 262)):
                c.line([(x, ground), (x, ground - tall)], 13, LEAF_EDGE)
                c.line([(x, ground), (x, ground - tall)], 8, LEAF)
                for k in range(3):
                    y = ground - tall * (0.32 + 0.26 * k)
                    s = 1 if k % 2 else -1
                    _leaf(c, x, y, -20 if s > 0 else 200, 0.5)
                for t in (-125, -55):
                    _leaf(c, x, ground - tall, t, 0.44)
            c.arrow([(cx - 8, ground - 40), (cx - 8, ground - 236)], 7, "#6a7a8a", 24)
        elif part == "sprouting":
            c.solid(rounded(cx - 118, py + 214, cx + 118, py + 372, 12), "#c9a57f", depth=0, width=2.2, edge=SOIL)
            c.line(smooth([(cx - 8, py + 296), (cx - 12, py + 330), (cx - 2, py + 362)]), 11, "#a58a5a")
            c.line(smooth([(cx - 8, py + 296), (cx - 12, py + 330), (cx - 2, py + 362)]), 7, "#f7ecd0")
            c.line(smooth([(cx + 10, py + 268), (cx + 28, py + 210), (cx + 8, py + 150)]), 13, LEAF_EDGE)
            c.line(smooth([(cx + 10, py + 268), (cx + 28, py + 210), (cx + 8, py + 150)]), 8, "#b9dc8a")
            for t in (-150, -30):
                _leaf(c, cx + 8, py + 150, t, 0.72)
            c.solid(smooth([(cx - 44, py + 280), (cx - 20, py + 252), (cx + 24, py + 258), (cx + 40, py + 284), (cx + 18, py + 306), (cx - 26, py + 306)], True), "#b98a4a", depth=17, shadow=2, width=2.8, edge="#5a3a14")
        else:
            c.line([(cx + 74, py + 40), (cx + 74, py + 372)], 25, "#5a4030")
            c.tube([(cx + 74, py + 40), (cx + 74, py + 372)], 19, "#9a7a5a", depth=7)
            c.line([(cx + 70, py + 128), (cx + 18, py + 106)], 9, "#8a6a2a")
            c.line([(cx + 62, py + 110), (cx + 48, py + 134)], 5, "#c02a2a")
            _leaf(c, cx + 16, py + 106, 198, 1.0, "#e0b03a", "#8a5a14")
            _leaf(c, cx + 34, py + 268, 142, 1.0, "#c9762a", "#7a3a14")
            c.arrow([(cx - 50, py + 176), (cx - 40, py + 236)], 6, "#6a7a8a", 20)
        for s, helps, colour, name in ((-1, first, "#8a5fc0", "1"), (1, second, "#d9822a", "2")):
            hx, hy = cx + s * 220, py + 214
            c.solid(place([(0, -38), (34, -19), (34, 19), (0, 38), (-34, 19), (-34, -19)], hx, hy), colour, depth=13, shadow=3, width=3)
            c.text(hx, hy, name, 36, "#ffffff")
            tone = "#2f8a3a" if helps else "#c02a2a"
            if helps:
                c.arrow([(hx - s * 42, hy), (hx - s * 98, hy)], 9, tone, 26)
            else:
                c.line([(hx - s * 42, hy), (hx - s * 92, hy)], 9, tone)
                c.line([(hx - s * 92, hy - 24), (hx - s * 92, hy + 24)], 9, tone)
    c.arrow([(330, 857), (390, 857)], 8, "#2f8a3a", 22)
    c.text(474, 857, "promotes", 26)
    c.line([(640, 857), (694, 857)], 8, "#c02a2a")
    c.line([(694, 842), (694, 872)], 8, "#c02a2a")
    c.text(772, 857, "inhibits", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)
