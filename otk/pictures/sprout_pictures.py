"""Underground stores, a shoot tip, cell walls, potometers and seedlings in light.

Drawn with the illustration kit from ``otk.sets._support.sprout_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

LEAF, STEM = "#6fae4a", "#3f6e2a"


def _leaf(c: Canvas, x: float, y: float, turn: float, size: float = 1.0, colour: str = LEAF) -> None:
    c.solid(place(smooth([(0, 0), (26, -20), (66, -17), (98, 0), (66, 17), (26, 20)], True), x, y, turn, size), colour, depth=12 * size, shadow=2, width=2.2, edge=STEM)
    c.line(place([(4, 0), (84, 0)], x, y, turn, size), 2, STEM)


# ---- Q41: underground stores ------------------------------------------------
def make_underground_stores(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eaf5fb")
    for part, (px, py) in zip(spec.parts, corners):
        cx, ground = px + 295, py + 128
        c.solid(rounded(px + 6, ground, px + 570, py + 384, 20), "#cfa677", depth=0, width=1.6, edge="#a87c4c")
        if part == "potato":
            for k, (x, y, r) in enumerate(((cx - 128, ground + 110, 1.0), (cx + 128, ground + 146, 1.2), (cx + 6, ground + 176, 0.9))):
                line = smooth([(cx, ground + 14), ((cx + x) / 2, ground + 44 + 18 * k), (x, y - 26)])
                c.line(line, 12, "#8a7a4a")
                c.tube(line, 8, "#e6dcb0", depth=3)
                c.solid(place(smooth([(-64, 0), (-44, -38), (6, -44), (54, -30), (66, 4), (44, 38), (-10, 42), (-52, 28)], True), x, y, 14 * k - 10, r), "#d9b36a", depth=30, shadow=5, width=3, edge="#7a5a24")
                for dx, dy in ((-34, -8), (2, -22), (36, -4), (-10, 18), (28, 20)):
                    a, b = place([(dx - 8, dy), (dx + 8, dy)], x, y, 14 * k - 10, r)
                    c.line(smooth([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 6), b]), 3.4, "#6a4a1a")
        elif part == "ginger":
            lumps = [(-150, 100, 46, 34), (-86, 88, 48, 38), (-20, 96, 48, 37), (48, 86, 47, 38), (116, 98, 47, 35), (-54, 136, 32, 33), (80, 138, 32, 34), (164, 78, 26, 28)]
            for x, y, rx, ry in lumps:
                c.shape(ellipse(cx + x, ground + y, rx + 3, ry + 3), "#7a5a24", depth=0)
            for x, y, rx, ry in lumps:
                c.shape(ellipse(cx + x, ground + y, rx, ry), "#e0bd7c", depth=22)
            for x, y, rx, ry in lumps[:5]:
                for d in (-0.4, 0.15, 0.6):
                    c.line(smooth([(cx + x + rx * d, ground + y - ry * 0.75), (cx + x + rx * d + 8, ground + y), (cx + x + rx * d, ground + y + ry * 0.75)]), 2.4, "#a8803c")
            for x in (-150, -70, 20, 110):
                c.tube(smooth([(cx + x, ground + 128), (cx + x + 8, ground + 170), (cx + x - 4, ground + 214)]), 5, "#efe3c4", depth=2)
            for x in (-86, 48):
                c.tube([(cx + x, ground + 60), (cx + x, ground + 2)], 13, "#a9cf7a", depth=5)
        elif part == "taro":
            for k in range(9):
                x = cx - 68 + 17 * k
                c.tube(smooth([(x, ground + 190), (x + 6 * (k - 4), ground + 212), (x + 10 * (k - 4), ground + 240)]), 5, "#efe3c4", depth=2)
            c.solid(smooth([(cx - 30, ground + 22), (cx + 30, ground + 22), (cx + 80, ground + 74), (cx + 92, ground + 136), (cx + 60, ground + 196), (cx, ground + 210), (cx - 60, ground + 196), (cx - 92, ground + 136), (cx - 80, ground + 74)], True), "#a5784e",
                    depth=36, shadow=6, width=3.2, edge="#5a3a1c")
            for k, half in enumerate((56, 78, 86, 82, 66)):
                y = ground + 54 + 32 * k
                c.line(smooth([(cx - half, y - 6), (cx, y + 8), (cx + half, y - 6)]), 3, "#6a4524")
            c.solid(ellipse(cx + 106, ground + 158, 26, 32), "#a5784e", depth=14, shadow=3, width=2.8, edge="#5a3a1c")
        else:
            for k, (x, y, turn, r) in enumerate(((cx - 100, ground + 128, 118, 0.96), (cx + 14, ground + 126, 88, 0.94), (cx + 122, ground + 120, 58, 0.9))):
                a = place([(-86, 0)], x, y, turn, r)[0]
                c.tube(smooth([(cx, ground + 6), ((cx + a[0]) / 2, ground + 24), a]), 8, "#c98a8a", depth=3)
                end = place([(84, 0), (112, 8), (128, -4)], x, y, turn, r)
                c.tube(smooth(end), 5, "#b8646a", depth=2)
                c.solid(place(smooth([(-90, 0), (-50, -30), (10, -40), (64, -22), (92, 0), (64, 24), (8, 38), (-52, 28)], True), x, y, turn, r), "#c05a68", depth=28, shadow=5, width=3, edge="#6a2430")
                for d, s in ((-40, 1), (10, -1), (44, 1)):
                    c.tube(smooth(place([(d, 32 * s), (d + 8, 46 * s), (d + 4, 60 * s)], x, y, turn, r)), 3, "#d9a0a0", depth=1)
        if part in ("potato", "sweet_potato"):
            c.tube(smooth([(cx, ground + 16), (cx - 4, ground - 40), (cx, ground - 84)]), 11, "#8cbf5a", depth=4)
            for turn, y in ((-28, -66), (208, -58), (-10, -30), (190, -22)):
                _leaf(c, cx, ground + y, turn, 0.82)
        elif part == "taro":
            for dx, turn in ((-70, 186), (0, -90), (70, -6)):
                c.tube(smooth([(cx + dx * 0.2, ground + 30), (cx + dx * 0.6, ground - 24), (cx + dx, ground - 62)]), 11, "#8cbf5a", depth=4)
            for dx, dy, turn in ((-70, -58, 200), (70, -58, -20)):
                c.solid(place(smooth([(-24, 0), (-34, -34), (10, -40), (86, 0), (10, 40), (-34, 34)], True), cx + dx, ground + dy, turn, 0.8), LEAF, depth=14, shadow=2, width=2.4, edge=STEM)
        else:
            for x in (-86, 48):
                c.tube([(cx + x, ground + 6), (cx + x, ground - 96)], 12, "#8cbf5a", depth=5)
                for turn, y in ((-24, -30), (204, -50), (-34, -78)):
                    _leaf(c, cx + x, ground + y, turn, 0.72)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q42: parts of a shoot tip ----------------------------------------------
def make_shoot_tip_parts(spec) -> Path:
    c = Canvas(1200, 900)
    c.solid(rounded(12, 12, 1188, 888, 30), "#f4f8fb", depth=0, width=2.2, edge="#c3ced9")
    cx, top = 600, 190

    def dome(half, lift):
        """Outline of a tip ``half`` wide whose top is at ``lift``."""
        return smooth([(cx - half, 866), (cx - half, 620), (cx - half * 0.94, 440), (cx - half * 0.7, lift + 90), (cx - half * 0.32, lift + 14), (cx, lift), (cx + half * 0.32, lift + 14), (cx + half * 0.7, lift + 90), (cx + half * 0.94, 440), (cx + half, 620), (cx + half, 866)])
    for s in (-1, 1):                                      # young leaves around the tip
        c.solid(smooth([(cx + s * 180, 560), (cx + s * 290, 420), (cx + s * 310, 220), (cx + s * 210, 60), (cx + s * 236, 230), (cx + s * 200, 360), (cx + s * 150, 440)], True), "#9ccb6c", depth=30, shadow=6, width=3.2, edge=STEM)
    outer, inner = dome(196, top), dome(164, top + 34)
    c.solid(outer + [outer[0]], "#6fae4a", depth=0, shadow=6, width=3.4, edge=STEM)
    c.solid(inner + [inner[0]], "#f3ecc2", depth=0, width=2.4, edge=STEM)
    for s in (-1, 1):                                      # procambium
        c.solid(smooth([(cx + s * 86, 866), (cx + s * 86, 620), (cx + s * 78, 470), (cx + s * 58, 390), (cx + s * 80, 384), (cx + s * 112, 470), (cx + s * 124, 620), (cx + s * 124, 866)]) + [(cx + s * 86, 866)], "#e58a4a", depth=0, width=2.4, edge="#8a4410")
        for k in range(8):
            y = 470 + 54 * k
            c.line([(cx + s * 86, y + 10), (cx + s * 122, y)], 2, "#a85a20")
        c.line(smooth([(cx + s * 98, 440), (cx + s * 105, 600), (cx + s * 105, 866)]), 2, "#a85a20")
    c.solid(smooth([(cx - 104, top + 100), (cx - 62, top + 48), (cx, top + 34), (cx + 62, top + 48), (cx + 104, top + 100), (cx + 58, top + 150), (cx, top + 164), (cx - 58, top + 150)], True), "#c9a0dc", depth=0, width=2.6, edge="#6a3f8a")
    for row in range(3):                                   # small cells, each with a nucleus
        for k in range(-3 + (row == 2), 4 - (row == 2)):
            c.solid(ellipse(cx + 25 * k, top + 66 + 34 * row + abs(k) * 5, 11, 13), "#e6d3f0", depth=5, width=1.6, edge="#6a3f8a")
            c.solid(ellipse(cx + 25 * k, top + 66 + 34 * row + abs(k) * 5, 5, 5), "#7a4fa0", depth=0, width=1)
    for row in range(9):                                  # larger ground cells between the strands
        for k in range(-2, 3):
            y = 402 + 48 * row
            c.solid(rounded(cx + 32 * k - 15, y, cx + 32 * k + 15, y + 42, 8), "#fbf6da", depth=4, width=1.6, edge="#b9a86a")
        for s in (-1, 1):
            c.solid(rounded(cx + s * 144 - 13, 470 + 42 * row, cx + s * 144 + 13, 508 + 42 * row, 7), "#fbf6da", depth=4, width=1.6, edge="#b9a86a")
    for s in (-1, 1):                                      # cell walls across the skin layer
        for k in range(10):
            y = 480 + 42 * k
            c.line([(cx + s * 164, y), (cx + s * 196, y)], 2.2, STEM)
    places = {"apical": ((cx + 24, top + 96), (1040, 200)), "protoderm": ((cx + 180, 640), (1040, 640)), "procambium": ((cx - 105, 600), (170, 560)), "ground": ((cx, 760), (170, 790))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q43: cell walls --------------------------------------------------------
PRIMARY, SECONDARY = "#8fc26a", "#b5562f"


def make_four_cell_walls(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 200
        if part == "collenchyma":                          # living, thick at the corners only
            for dx, dy in ((-92, -78), (92, -78), (-92, 84), (92, 84)):
                box = (cx + dx - 92, cy + dy - 82, cx + dx + 92, cy + dy + 82)
                c.solid(rounded(*box, 12), PRIMARY, depth=0, width=2.6, edge="#3f6e2a")
                c.solid(ellipse(cx + dx, cy + dy, 87, 77), "#f4fae6", depth=12, width=2.2, edge="#3f6e2a")
                c.solid(ellipse(cx + dx + 26, cy + dy + 14, 20, 18), "#a58ad0", depth=10, width=2, edge="#5f4a94")
        elif part == "sclereid":                           # short, dead, wall nearly fills the cell
            blob = [(-150, -30), (-104, -112), (-10, -138), (92, -122), (152, -46), (146, 52), (84, 122), (-20, 138), (-112, 104)]
            c.solid(smooth([(cx + x, cy + y) for x, y in blob], True), PRIMARY, depth=0, shadow=5, width=3)
            c.solid(smooth([(cx + 0.95 * x, cy + 0.95 * y) for x, y in blob], True), SECONDARY, depth=24, width=2.2)
            for r in (0.76, 0.58):
                c.line(smooth([(cx + r * x, cy + r * y) for x, y in blob], True), 2.2, mix(SECONDARY, "#ffffff", 0.45))
            for k in range(9):
                a = math.radians(40 * k + 8)
                c.line([(cx + 34 * math.cos(a), cy + 30 * math.sin(a)), (cx + 132 * math.cos(a), cy + 122 * math.sin(a))], 7, "#f7ede4")
            c.solid(smooth([(cx + 0.27 * x, cy + 0.27 * y) for x, y in blob], True), "#f7ede4", depth=0, width=2)
        elif part == "vessel":                             # wide, dead, open ends, banded wall
            for dy in (-92, 92):
                c.solid(rounded(cx - 74, cy + dy - 90, cx + 74, cy + dy + 90, 10), PRIMARY, depth=0, width=2.8)
                c.solid(rounded(cx - 60, cy + dy - 92, cx + 60, cy + dy + 92, 4), "#f7f3ee", depth=0, width=0.1, edge="#f7f3ee")
                for k in range(5):
                    y = cy + dy - 70 + 35 * k
                    c.solid(rounded(cx - 66, y - 8, cx + 66, y + 8, 7), SECONDARY, depth=7, width=2)
            c.arrow([(cx + 134, cy + 116), (cx + 134, cy - 116)], 9, "#3f7fc4", 28)
        else:                                              # living, thin wall, sieve plates, companion cell
            for dy in (-96, 96):
                c.solid(rounded(cx - 98, cy + dy - 92, cx + 30, cy + dy + 92, 10), PRIMARY, depth=0, width=2.6, edge="#3f6e2a")
                c.solid(rounded(cx - 88, cy + dy - 84, cx + 20, cy + dy + 84, 6), "#fdf3d8", depth=8, width=1.8, edge="#3f6e2a")
            c.solid(rounded(cx + 30, cy - 86, cx + 84, cy + 90, 10), PRIMARY, depth=0, width=2.6, edge="#3f6e2a")
            c.solid(rounded(cx + 38, cy - 78, cx + 76, cy + 82, 6), "#f6dcc0", depth=6, width=1.8, edge="#3f6e2a")
            c.solid(ellipse(cx + 57, cy + 4, 14, 22), "#a58ad0", depth=8, width=2, edge="#5f4a94")
            for k in range(6):                             # pores of the plate between two members
                c.shape(rounded(cx - 82 + 18 * k, cy - 14, cx - 74 + 18 * k, cy + 14, 3), "#fdf3d8", depth=0)
            for dy in (-116, -52, 48, 120):
                c.arrow([(cx - 34, cy + dy - 18), (cx - 34, cy + dy + 20)], 6, "#d9822a", 18)
    for x, colour, words, gap in ((270, PRIMARY, "primary wall", 156), (680, SECONDARY, "secondary wall", 172)):
        c.solid(rounded(x, 840, x + 50, 874, 8), colour, depth=8, width=2.4)
        c.text(x + gap, 857, words, 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q44: potometers --------------------------------------------------------
def make_potometers(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        bx, by = px + 268, py + 240
        if part == "fan":
            c.solid([(px + 60, py + 316), (px + 128, py + 316), (px + 104, py + 296), (px + 84, py + 296)], "#6f7f8f", depth=8, width=2.4)
            c.tube([(px + 94, py + 296), (px + 94, py + 176)], 9, "#6f7f8f", depth=3)
            for k in range(3):
                c.solid(place(smooth([(0, 0), (20, -17), (49, -9), (45, 9), (18, 9)], True), px + 94, py + 150, 120 * k - 60), "#8fb8dc", depth=9, width=2.2)
            c.line(ellipse(px + 94, py + 150, 58, 58), 4, "#4a5663")
            c.solid(ellipse(px + 94, py + 150, 11, 11), "#4a5663", depth=5, width=1.8)
        c.tube(smooth([(bx, by + 30), (bx + 2, by - 60), (bx, by - 172)]), 11, "#8a6a3a", depth=4)
        if part == "bagged":
            c.shape(smooth([(bx - 14, by - 20), (bx - 112, by - 60), (bx - 116, by - 170), (bx - 50, by - 218), (bx + 56, by - 218), (bx + 116, by - 170), (bx + 112, by - 60), (bx + 14, by - 20)], True), "#dbe9f3", depth=14)
        if part != "no_leaves":
            for turn, y, s in ((-30, -160, 0.8), (210, -150, 0.8), (-12, -104, 0.92), (192, -92, 0.92), (6, -52, 0.8), (174, -42, 0.8)):
                _leaf(c, bx, by + y, turn, s)
        else:
            for y, s in ((-150, -1), (-104, 1), (-92, -1), (-52, 1), (-134, 1)):
                c.solid(ellipse(bx + s * 7, by + y, 6, 5), "#d9c08a", depth=2, width=1.6)
        if part == "fan":                                  # wind, drawn over the leaves
            for dy in (-46, 0, 46):
                c.arrow([(px + 158, py + 142 + dy), (px + 222, py + 142 + dy)], 6, "#2f78b8", 20)
        if part == "bagged":
            c.line(smooth([(bx - 14, by - 20), (bx - 112, by - 60), (bx - 116, by - 170), (bx - 50, by - 218), (bx + 56, by - 218), (bx + 116, by - 170), (bx + 112, by - 60), (bx + 14, by - 20)], True), 3.4, "#5f86a8")
            for dx, dy in ((-96, -86), (-100, -140), (98, -90), (100, -146), (-58, -200), (62, -202), (-74, -44), (78, -46)):
                c.solid(ellipse(bx + dx, by + dy, 5, 7), "#9fd0f0", depth=3, width=1.4, edge="#4f86b0")
        c.solid([(bx - 34, by - 6), (bx + 34, by - 6), (bx + 27, by + 28), (bx - 27, by + 28)], "#b98a5a", depth=10, shadow=3, width=2.6)
        c.solid(rounded(bx - 42, by + 28, bx + 42, by + 116, 16), "#a9d6f2", depth=12, shadow=4, width=3, edge="#4f7596")
        tube = [(bx + 40, by + 84), (px + 540, by + 84)]
        c.line(tube, 28, "#4f7596")
        c.line(tube, 21, "#a9d6f2")
        c.solid(rounded(px + 480, by + 75, px + 506, by + 93, 8), "#ffffff", depth=0, width=2, edge="#4f7596")
        for k in range(8):
            c.line([(bx + 74 + 28 * k, by + 100), (bx + 74 + 28 * k, by + (120 if k % 2 == 0 else 112))], 3, INK)
        c.line([(bx + 74, by + 101), (bx + 74 + 196, by + 101)], 3, INK)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q47: seedlings and light -----------------------------------------------
def make_seedling_light(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        cx, base = px + 330, py + 330
        bent = part == "side_light"
        if bent:
            line = smooth([(cx, base), (cx, base - 90), (cx - 12, base - 150), (cx - 46, base - 200), (cx - 92, base - 230)])
        elif part == "tip_cut":
            line = [(cx, base), (cx, base - 176)]
        else:
            line = [(cx, base), (cx, base - (206 if part == "top_light" else 236))]
        if part == "tip_cut":                              # flat top, no rounded tip
            c.solid([(cx - 22, base + 10), (cx - 22, base - 180), (cx + 22, base - 180), (cx + 22, base + 10)], "#b6dc86", depth=0, width=3.4, edge=STEM)
            c.solid(ellipse(cx, base - 180, 22, 8), "#eef6d8", depth=0, width=3, edge=STEM)
        else:
            c.line(line, 47, STEM)
            c.line(line, 40, "#b6dc86")
        c.solid(rounded(cx - 120, base - 6, cx + 120, base + 48, 12), "#a5784e", depth=14, shadow=4, width=2.8, edge="#5a3a1c")
        if part == "tip_capped":
            c.solid(smooth([(cx - 30, base - 184), (cx - 30, base - 246), (cx, base - 276), (cx + 30, base - 246), (cx + 30, base - 184)]) + [(cx - 30, base - 184)], "#3a4552", depth=16, shadow=4, width=3)
        # auxin: many dots on the side that grows more
        if bent:
            spots = [(-74, -210), (-46, -188), (-22, -156), (-54, -176), (-30, -142), (0, -136), (-10, -118), (12, -110), (6, -88), (-88, -232), (-60, -218), (12, -66), (10, -40)]
            for dx, dy in spots:
                c.solid(ellipse(cx + dx + (8 if dy > -130 else 6), base + dy + (0 if dy > -130 else 6), 5, 5), "#d9543f", depth=2, width=1.2)
        elif part != "tip_cut":
            for k in range(6 if part == "top_light" else 4):
                for s in (-1, 1):
                    c.solid(ellipse(cx + s * 9, base - 40 - 29 * k - (4 if s > 0 else 0), 5, 5), "#d9543f", depth=2, width=1.2)
        if part == "top_light":
            for dx in (-70, 0, 70):
                c.arrow([(cx + dx, py + 22), (cx + dx, py + 74)], 12, "#f2b52a", 32)
        else:
            for dy in (-226, -166, -106):
                c.arrow([(px + 84, base + dy), (px + 166, base + dy)], 12, "#f2b52a", 32)
    _letters(c, corners)
    return c.save(spec.asset_id)
