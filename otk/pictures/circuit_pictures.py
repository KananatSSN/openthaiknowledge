"""Smooth and swirling blood, the volume of a beating heart, four circuits and lymph.

Drawn with the illustration kit from ``otk.sets._support.circuit_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from .illustration import INK, Canvas, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels

RED, BLUE = "#c0392b", "#4a6fb0"
WALL, FAT = "#d98677", "#f0cf6a"


def _red_cell(c: Canvas, x, y, r, angle=0.0) -> None:
    c.solid(ellipse(x, y, r, r * 0.72, angle), "#d8483a", depth=r * 0.6, shadow=1, width=1.6, edge="#7d1f16")
    c.shape(ellipse(x, y, r * 0.42, r * 0.28, angle), "#b5342a", depth=0)


# ---- Q71: smooth and swirling flow ------------------------------------------

def make_blood_flows(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        x0, x1, y = px + 40, px + 548, py + 214
        half = 36 if part == "capillary" else 104
        c.shape(rounded(x0, y - half - 24, x1, y + half + 24, 8), WALL, depth=16, shadow=5)
        c.shape([(x0, y - half), (x1, y - half), (x1, y + half), (x0, y + half)], "#f9dcd6", depth=0)
        c.line([(x0, y - half - 24), (x1, y - half - 24)], 3, "#8a3a2c")
        c.line([(x0, y + half + 24), (x1, y + half + 24)], 3, "#8a3a2c")
        for side in (-1, 1):
            c.line([(x0, y + side * half), (x1, y + side * half)], 3, "#a8503f")
        if part == "healthy_artery":
            for k, off in enumerate((-78, -39, 0, 39, 78)):
                reach = 380 - 0.034 * off * off
                c.arrow([(x0 + 30, y + off), (x0 + 30 + reach, y + off)], 6, RED, 28)
        elif part == "capillary":
            for k in range(6):
                c.solid(ellipse(x0 + 52 + 82 * k, y, 32, 24), "#d8483a", depth=16, shadow=1, width=2, edge="#7d1f16")
                c.shape(ellipse(x0 + 52 + 82 * k, y, 14, 9), "#b5342a", depth=0)
            for k in range(7):                             # the wall is one thin cell thick
                c.line([(x0 + 72 * k + 36, y - half - 24), (x0 + 72 * k + 36, y - half)], 2.4, "#a8503f")
                c.solid(ellipse(x0 + 72 * k + 72 if k < 6 else x0 + 20, y + half + 12, 15, 7), "#8c6bb8", depth=4, width=1.4)
            c.arrow([(px + 236, y - 92), (px + 340, y - 92)], 7, RED, 30)
        else:
            if part == "fatty_artery":
                for side in (-1, 1):
                    c.solid(smooth([(x0 + 92, y + side * half), (x0 + 150, y + side * 52), (x0 + 206, y + side * 40), (x0 + 262, y + side * 54),
                                    (x0 + 316, y + side * half)]) + [(x0 + 92, y + side * half)], FAT, depth=18, width=2.8, edge="#a8803a")
                    for dx, dy in ((150, 74), (186, 62), (214, 78), (246, 72), (274, 86)):
                        c.solid(ellipse(x0 + dx, y + side * dy, 10, 8), "#fbe7a8", depth=5, width=1.2, edge="#c9a43c")
            else:                                          # stiff flaps that hardly open
                for side in (-1, 1):
                    c.solid(smooth([(x0 + 150, y + side * half), (x0 + 176, y + side * 62), (x0 + 232, y + side * 21), (x0 + 252, y + side * 26), (x0 + 214, y + side * 76),
                                    (x0 + 206, y + side * half)]) + [(x0 + 150, y + side * half)], "#f2e0c4", depth=14, shadow=2, width=2.8, edge="#8a6a3a")
                    for dx, dy in ((196, 56), (222, 38), (180, 74)):
                        c.solid(ellipse(x0 + dx, y + side * dy, 9, 7), "#d9d2c4", depth=5, width=1.3, edge="#8a806a")
            for off in (-72, -36, 36, 72):
                c.line(smooth([(x0 + 20, y + off), (x0 + 100, y + off * 0.86), (x0 + 200, y + off * 0.26), (x0 + 292, y + off * 0.22), (x0 + 330, y + off * 0.34)]), 5, RED)
            c.arrow([(x0 + 20, y), (x0 + 356, y)], 6, RED, 26)
            for cx, cy, r, turn in ((x0 + 372, y - 58, 30, 1), (x0 + 372, y + 58, 30, -1), (x0 + 446, y - 34, 27, -1), (x0 + 450, y + 40, 29, 1)):
                curl = [(cx + r * (1 - k / 46) * math.cos(turn * k * 0.21 - 2.4 * turn), cy + r * (1 - k / 46) * math.sin(turn * k * 0.21 - 2.4 * turn)) for k in range(36)]
                c.arrow(curl[::-1], 5, RED, 20)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q72: how much the heart pumps ------------------------------------------

def make_heart_volumes(spec) -> Path:
    from otk.sets._support.circuit_diagrams import HEART_VOLUMES
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        full, empty, rate = HEART_VOLUMES[part]
        x0, x1, base = px + 104, px + 546, py + 322

        def at(second, volume):
            return x0 + (x1 - x0) * second / 3, base - 1.12 * volume
        for value in (0, 50, 100, 150, 200):
            c.line([at(0, value), at(3, value)], 1.8 if value else 4, "#d5dbe2" if value else INK)
            c.text(x0 - 34, at(0, value)[1], str(value), 21, "#5b6876")
        for second in range(4):
            c.line([at(second, 0), (at(second, 0)[0], base + 8)], 3, INK)
            c.text(at(second, 0)[0], base + 28, str(second), 21, "#5b6876")
        beat = 60 / rate
        path, t = [], 0.0
        while t < 3:
            u = (t % beat) / beat                          # empties fast, fills slowly
            volume = full - (full - empty) * (1 - math.cos(math.pi * u / 0.34)) / 2 if u < 0.34 else empty + (full - empty) * (1 - (1 - (u - 0.34) / 0.66) ** 2.2)
            path.append(at(t, volume))
            t += 0.006
        c.line(path, 5.5, RED)
        c.text(px + 218, py + 36, "ventricle volume (mL)", 21, "#5b6876")
        c.text(px + 472, py + 36, f"{rate} beats/min", 23)
        c.text(px + 324, base + 50, "seconds", 20, "#5b6876")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q73: circuits of four vertebrates --------------------------------------

def _bed(c: Canvas, x, y, left, right) -> None:
    """Capillaries between two vessels, changing colour half way."""
    c.solid(rounded(x - 92, y - 34, x + 92, y + 34, 30), "#fbf1ea", depth=8, shadow=2, width=2, edge="#b89a86")
    for k in range(5):
        yy = y - 24 + 12 * k
        c.line(smooth([(x - 92, y), (x - 52, yy), (x, yy)]), 4.6, left)
        c.line(smooth([(x, yy), (x + 52, yy), (x + 92, y)]), 4.6, right)


def _pipe(c: Canvas, points, colour, head=None) -> None:
    path = smooth(points)
    c.line(path, 19, mix(colour, "#101820", 0.45))
    c.tube(path, 13, colour, depth=7)
    if head is not None:
        k = max(2, int(len(path) * head))
        (ax, ay), (bx, by) = path[k - 2], path[k]
        size = math.hypot(bx - ax, by - ay) or 1
        ux, uy = (bx - ax) / size, (by - ay) / size
        c.shape([(bx + 11 * ux, by + 11 * uy), (bx - 6 * ux - 9 * uy, by - 6 * uy + 9 * ux), (bx - 6 * ux + 9 * uy, by - 6 * uy - 9 * ux)], "#ffffff", depth=0)


def make_vertebrate_circuits(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    violet = mix(RED, BLUE, 0.5)
    for part, (px, py) in zip(spec.parts, corners):
        x, top, low = px + 300, py + 62, py + 336
        words = {"fish": "Gills", "frog": "Lungs and skin", "lizard": "Lungs", "bird": "Lungs"}[part]
        if part == "fish":                                 # one loop: heart, gills, body
            _pipe(c, [(x + 92, top), (x + 176, top + 20), (x + 190, py + 200), (x + 176, low - 20), (x + 92, low)], RED, 0.52)
            _pipe(c, [(x - 92, low), (x - 170, low - 16), (x - 182, py + 246)], BLUE, 0.6)
            _pipe(c, [(x - 182, py + 150), (x - 170, top + 16), (x - 92, top)], BLUE, 0.4)
            c.solid(ellipse(x - 182, py + 238, 34, 29), mix(BLUE, "#ffffff", 0.18), depth=18, shadow=3, width=2.8)
            c.solid(ellipse(x - 182, py + 180, 39, 38), BLUE, depth=22, shadow=3, width=2.8)
            _bed(c, x, top, BLUE, RED)
            _bed(c, x, low, BLUE, RED)
        else:
            out = {"frog": violet, "lizard": mix(RED, BLUE, 0.22), "bird": RED}[part]
            back = {"frog": violet, "lizard": mix(BLUE, RED, 0.2), "bird": BLUE}[part]
            _pipe(c, [(x - 92, low), (x - 178, low - 10), (x - 186, py + 210), (x - 120, py + 162), (x - 44, py + 172)], BLUE, 0.42)
            _pipe(c, [(x + 92, top), (x + 178, top + 12), (x + 172, py + 142), (x + 120, py + 166), (x + 44, py + 172)], RED, 0.42)
            _pipe(c, [(x - 26, py + 214), (x - 22, py + 146), (x - 104, py + 122), (x - 142, top + 16), (x - 92, top)], back, 0.66)
            _pipe(c, [(x + 26, py + 214), (x + 22, py + 146), (x + 96, py + 132), (x + 208, py + 190), (x + 196, low - 14), (x + 92, low)], out, 0.70)
            c.solid(ellipse(x - 42, py + 178, 35, 25), mix(BLUE, "#ffffff", 0.18), depth=14, shadow=3, width=2.8)
            c.solid(ellipse(x + 42, py + 178, 35, 25), mix(RED, "#ffffff", 0.18), depth=14, shadow=3, width=2.8)
            if part == "frog":
                c.solid(smooth([(x - 78, py + 206), (x, py + 198), (x + 78, py + 206), (x + 58, py + 262), (x, py + 296), (x - 58, py + 262)], True), violet, depth=26,
                        shadow=3, width=3)
            else:
                for side, colour in ((-1, back), (1, out)):
                    c.solid(smooth([(x + side * 3, py + 203), (x + side * 78, py + 206), (x + side * 58, py + 262), (x + side * 3, py + 296)], True), colour, depth=20,
                            shadow=3, width=2.8)
                if part == "bird":
                    c.line([(x, py + 202), (x, py + 298)], 9, "#5a1f18")
                else:                                      # a wall that does not reach the top
                    c.shape(rounded(x - 11, py + 212, x + 11, py + 246, 6), violet, depth=0)
                    c.line([(x, py + 250), (x, py + 298)], 9, "#5a1f18")
            _bed(c, x, top, back, RED)
            _bed(c, x, low, BLUE, out)
        c.text(px + 486 if part != "frog" else px + 474, py + 26, words, 22, "#5b6876")
        c.text(px + 502, py + 364, "Body", 22, "#5b6876")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q74: how fluid gets back to the blood ----------------------------------

def make_lymph_route(spec) -> Path:
    c = Canvas(1200, 860)
    lymph = "#8fc4a0"
    c.solid(rounded(20, 330, 800, 838, 40), "#fdf0e2", depth=10, shadow=6, width=2.4, edge="#d3b08a")
    rng = Random(74)
    for row in range(6):
        for k in range(9):
            x, y = 82 + 84 * k + (38 if row % 2 else 0), 376 + 84 * row
            if x < 770 and abs(y - 560 - 18 * math.sin(x / 90)) > 92 and not (430 < x < 760 and y > 610 and y < 800):
                c.solid(ellipse(x, y, 33, 26, rng.uniform(-20, 20)), "#f6cfa8", depth=14, width=1.8, edge="#b98a5a")
                c.solid(ellipse(x, y, 10, 9), "#a06a4a", depth=5, width=1)
    for k in range(5):                                     # a bed of blood capillaries
        yy = 560 + 34 * (k - 2) * 0.8
        c.line(smooth([(20, 560), (120, yy), (300, yy + 10), (520, yy - 6), (690, 560), (800, 560)]), 17, "#7a2f28")
        c.line(smooth([(20, 560), (120, yy), (300, yy + 10), (410, yy + 2)]), 11, RED)
        c.line(smooth([(410, yy + 2), (520, yy - 6), (690, 560), (800, 560)]), 11, BLUE)
    c.line([(32, 560), (52, 560)], 22, RED)
    # Blind-ended lymph capillaries in the tissue join and climb to the node and the vein.
    for path in ([(470, 700), (560, 716), (660, 760), (770, 760)], [(520, 800), (600, 790), (690, 768), (770, 760)], [(600, 652), (660, 690), (700, 750), (770, 760)]):
        c.line(smooth(path), 29, "#3f7a52")
        c.tube(smooth(path), 23, lymph, depth=12)
    main = smooth([(750, 762), (880, 760), (960, 700), (980, 560), (980, 300), (980, 170)])
    c.line(main, 39, "#3f7a52")
    c.tube(main, 32, lymph, depth=16)
    for x, y in ((884, 757), (978, 640), (980, 270)):      # valves
        turn = x < 900
        for side in (-1, 1):
            c.line([(x, y + 14 * side), (x + 14, y + 3 * side)] if turn else [(x + 14 * side, y + 8), (x + 3 * side, y - 8)], 3.4, "#2f5f3f")
    c.solid(smooth([(980, 380), (1050, 400), (1074, 460), (1046, 526), (980, 542), (914, 522), (888, 460), (912, 400)], True), "#6fae86", depth=36, shadow=5, width=3,
            edge="#2f5f3f")
    for a in range(0, 360, 60):
        c.solid(ellipse(980 + 48 * math.cos(math.radians(a)), 460 + 40 * math.sin(math.radians(a)), 17, 15), "#e3f1e4", depth=8, width=1.8, edge="#3f7a52")
    c.solid(ellipse(980, 460, 17, 15), "#e3f1e4", depth=8, width=1.8, edge="#3f7a52")
    c.line([(690, 130), (1128, 130)], 86, "#22386a")
    c.tube([(690, 130), (1128, 130)], 78, BLUE, depth=36)
    c.shape(ellipse(980, 168, 24, 10), mix(lymph, BLUE, 0.4), depth=0)
    c.arrow([(1020, 128), (1130, 128)], 9, "#ffffff", 34)
    c.arrow([(980, 350), (980, 300)], 7, "#ffffff", 26)
    for tail, head in (((240, 610), (250, 664)), ((350, 606), (372, 664)), ((420, 640), (462, 690))):   # fluid leaves the blood
        c.arrow([tail, head], 6, "#e0902a", 24)
    c.arrow([(120, 100), (176, 100)], 6, "#e0902a", 24)
    c.text(326, 100, "fluid from the blood", 26)
    tips = {"blood_capillary": ((262, 543), (262, 262)), "lymph_capillary": ((570, 718), (700, 640)), "lymph_node": ((1052, 460), (1140, 460)), "vein": ((820, 112), (820, 40))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    return c.save(spec.asset_id)
