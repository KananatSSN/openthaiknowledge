"""Guard cells in a dry spell, the walls water meets in a root, and an aphid's meal.

Drawn with the illustration kit from ``otk.sets._support.parch_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.parch_diagrams import PORES

from .illustration import Canvas, ellipse, rounded, smooth
from .process_pictures import _letters, _panels


# ---- Q61: guard cells ------------------------------------------------------------
def make_guard_cell_states(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f3f8ec")
    for part, (px, py) in zip(spec.parts, corners):
        opened, hormone, potassium = PORES[part]
        cx, cy = px + 317, py + 204
        gap = 34 if opened else 2
        if opened:
            c.solid(ellipse(cx, cy, 44, 92), "#33402c", depth=0, width=2)
        for s in (-1, 1):
            bulge = 128 if opened else 96
            half = smooth([(cx + s * 4, cy - 146), (cx + s * bulge * 0.72, cy - 122), (cx + s * bulge, cy), (cx + s * bulge * 0.72, cy + 122), (cx + s * 4, cy + 146), (cx + s * (gap * 0.7 + 2), cy + 84), (cx + s * gap, cy), (cx + s * (gap * 0.7 + 2), cy - 84)], True)
            c.solid(half, "#a8d870" if opened else "#c3d896", depth=24, shadow=4, width=4, edge="#2f6a1c")
            c.line(smooth([(cx + s * (gap * 0.7 + 3), cy - 84), (cx + s * (gap + 1), cy), (cx + s * (gap * 0.7 + 3), cy + 84)]), 9, "#2f6a1c")
            mid = (gap + bulge) / 2
            for y in (-88, -30, 34, 88):
                c.solid(ellipse(cx + s * (mid - (10 if abs(y) > 60 else -14)), cy + y, 12, 9), "#3f9a3a", depth=4, width=1.6, edge="#1f5a1c")
            if potassium:
                for y in (-58, 4, 62):
                    inner, outer = cx + s * (mid - 6), cx + s * (bulge + 74)
                    a, b = ((outer, cy + y), (cx + s * (bulge - 12), cy + y)) if potassium > 0 else ((cx + s * (bulge - 24), cy + y), (outer - s * 6, cy + y))
                    c.arrow([a, b], 7, "#2f7fd0", 24)
                    dot = inner if potassium > 0 else cx + s * (bulge + 34)
                    c.solid(ellipse(dot, cy + y - (0 if potassium > 0 else 25), 11, 11), "#a04ac0", depth=4, width=2, edge="#4a1a5f")
            elif opened:
                for y in (-60, 2, 62):
                    c.solid(ellipse(cx + s * (mid - 8), cy + y, 11, 11), "#a04ac0", depth=4, width=2, edge="#4a1a5f")
            else:
                for y in (-70, 66):
                    c.solid(ellipse(cx + s * 142, cy + y, 11, 11), "#a04ac0", depth=4, width=2, edge="#4a1a5f")
        if hormone:
            for x, y in ((-216, -138), (-172, -160), (178, -158), (218, -130), (-206, 142), (200, 146)):
                c.solid([(cx + x, cy + y - 15), (cx + x + 14, cy + y + 10), (cx + x - 14, cy + y + 10)], "#f0902a", depth=4, width=2.2, edge="#7a3f0a")
    c.solid([(206, 842), (220, 868), (192, 868)], "#f0902a", depth=4, width=2.2, edge="#7a3f0a")
    c.text(336, 857, "abscisic acid", 25)
    c.solid(ellipse(510, 857, 11, 11), "#a04ac0", depth=4, width=2, edge="#4a1a5f")
    c.text(566, 857, "K⁺", 25)
    c.arrow([(690, 857), (736, 857)], 7, "#2f7fd0", 22)
    c.text(860, 857, "K⁺ and water", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q62: walls that water meets in a root --------------------------------------------
def make_root_water_walls(spec) -> Path:
    c = Canvas(1240, 760)
    c.solid(rounded(12, 12, 1228, 748, 30), "#b9905e", depth=0, width=2.2, edge="#8a6434")
    for k in range(46):                                    # soil grains, far left
        x, y = 36 + 200 * ((k * 0.618) % 1), 50 + 14.4 * k
        c.solid(ellipse(x, y, 9 + k % 5 * 2, 8 + k % 4 * 2), ("#8a6434", "#d0a874", "#6f4c24")[k % 3], depth=3, width=1.4)
    c.solid(rounded(258, 60, 1214, 700, 16), "#f0dfb0", depth=0, width=3, edge="#7a5a24")
    rows = [68 + 158 * j for j in range(4)]
    bands = ((262, 366, "#dcecc0"), (372, 512, "#f6f0d4"), (518, 658, "#f6f0d4"), (664, 790, "#f6c890"), (796, 890, "#c4e0a4"))
    for x0, x1, tone in bands:
        for j, y in enumerate(rows):
            if x0 == 262 and j == 1:
                hair = [(x1, y), (x1, y + 150), (x0 + 10, y + 150), *smooth([(x0, y + 110), (180, y + 104), (76, y + 112), (48, y + 84), (76, y + 58), (180, y + 58), (x0, y + 46)]), (x0 + 10, y)]
                c.solid(hair, tone, depth=16, shadow=2, width=3.4, edge="#5a7a2a")
            else:
                c.solid(rounded(x0, y, x1, y + 150, 16), tone, depth=16, width=3.4, edge="#8a6a34" if x0 > 262 else "#5a7a2a")
            c.solid(ellipse((x0 + x1) / 2 + 14, y + 98, 15, 15), "#b08ac8", depth=5, width=2, edge="#5a3a7a")
    for y in rows + [702]:                                 # strip in the side walls of one layer
        c.solid(rounded(700, y - 12, 754, y + 4 if y < 700 else y - 2, 4), "#c0282e", depth=0, width=2.2, edge="#5a0f14")
    for j in range(16):                                    # wide pipe
        c.line([(906, 78 + 40 * j), (1130, 90 + 40 * j)], 11, "#a5502a")
    c.outline([(900, 66), (1136, 66), (1136, 694), (900, 694)], 14, "#a5502a")
    for y in (145, 303, 461, 619):
        c.arrow([(960, y + 44), (960, y - 34)], 10, "#2f7fd0", 30)
        c.arrow([(1076, y + 44), (1076, y - 34)], 10, "#2f7fd0", 30)
    blue = "#2f7fd0"
    c.arrow(smooth([(180, 380), (300, 381), (440, 381), (580, 381), (686, 381)]), 8, blue, 26)     # in the walls
    c.line([(690, 362), (690, 400)], 7, "#c0282e")
    c.arrow(smooth([(90, 312), (240, 312), (320, 318), (440, 306), (580, 316), (720, 304), (840, 312), (944, 306)]), 8, "#58b0f0", 26)
    places = {"hair": ((120, 300), (110, 160)), "wall_path": ((515, 381), (460, 560)), "strip": ((727, 536), (610, 640)), "pericycle": ((842, 530), (842, 722))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q63: an aphid drinks ------------------------------------------------------------------
def make_aphid_meal(spec) -> Path:
    c = Canvas(1240, 840)
    c.solid(rounded(12, 12, 1228, 828, 30), "#eef6fa", depth=0, width=2.2, edge="#c3ced9")
    c.solid(rounded(20, 380, 1220, 820, 26), "#e3f0cc", depth=0, width=0.6, edge="#7a9a4a")
    for k in range(13):                                    # skin
        if k != 5:
            c.solid(rounded(24 + 92 * k, 384, 112 + 92 * k, 440, 14), "#f3f7dc", depth=9, width=2.8, edge="#7a9a4a")
    c.solid(rounded(484, 384, 526, 440, 12), "#f3f7dc", depth=9, width=2.8, edge="#7a9a4a")
    c.solid(rounded(536, 384, 572, 440, 12), "#f3f7dc", depth=9, width=2.8, edge="#7a9a4a")
    for r in range(2):
        for k in range(15):
            x, y = 62 + 82 * k + 34 * (r % 2), 482 + 66 * r
            if abs(x - 530) > 52 and x < 1180:
                c.solid(ellipse(x, y, 38, 31), "#c9e89a", depth=10, width=2.4, edge="#5a8a2a")
    c.solid(rounded(24, 598, 1216, 682, 8), "#f6efd2", depth=9, width=4.4, edge="#7a8a3a")
    for x in (260, 760, 1080):                             # plates with holes
        for k in range(4):
            c.solid(rounded(x - 8, 602 + 21 * k, x + 8, 614 + 21 * k, 3), "#a5b45a", depth=0, width=2, edge="#5a6a1a")
    for k in range(34):
        x, y = 56 + 34.6 * k, 622 + 38 * ((k * 0.618) % 1)
        if min(abs(x - p) for p in (260, 760, 1080)) > 16:
            c.solid([(x + 9 * math.cos(math.radians(60 * j)), y + 9 * math.sin(math.radians(60 * j))) for j in range(6)], "#f0b42a", depth=3, width=1.8, edge="#7a5a0a")
    c.solid(rounded(24, 704, 1216, 800, 6), "#cfe8f8", depth=0, width=10, edge="#a5502a")
    for k in range(24):
        c.line([(50 + 50 * k, 710), (62 + 50 * k, 794)], 8, "#d9804a")
    c.arrow([(560, 752), (740, 752)], 10, "#2f7fd0", 30)
    beak = smooth([(486, 306), (516, 350), (531, 410), (531, 520), (526, 636)])
    c.line(beak, 13, "#3f2a14")
    c.line(beak, 7, "#c98a4a")
    for a, b, d in (((560, 296), (588, 336), (580, 380)), ((640, 304), (676, 340), (668, 380)), ((716, 296), (768, 330), (776, 380))):
        c.line([a, b, d], 11, "#2f5a1f")
        c.line([a, b, d], 6, "#8fc86a")
    c.solid(smooth([(478, 262), (520, 214), (610, 172), (730, 158), (826, 196), (848, 256), (800, 310), (690, 326), (570, 318), (496, 304)], True), "#8fd06a", depth=48, shadow=6, width=4, edge="#2f5a1f")
    for k in range(5):
        x = 640 + 38 * k
        c.line(smooth([(x, 172 + 4 * abs(k - 2)), (x + 13, 240), (x, 312 - 3 * abs(k - 2))]), 3, "#5a9a3a")
    c.solid(ellipse(530, 254, 14, 14), "#5a1420", depth=5, width=2.4)
    for dx, dy in ((-46, -78), (6, -92)):
        c.line(smooth([(524, 218), (524 + dx * 0.4, 170), (524 + dx * 2.2, 218 + dy)]), 6, "#2f5a1f")
    for x in (776, 806):
        c.line([(x, 184), (x + 26, 146)], 13, "#2f5a1f")
        c.line([(x, 184), (x + 26, 146)], 7, "#8fd06a")
    c.solid(smooth([(870, 250), (908, 262), (912, 294), (882, 308), (856, 292), (852, 264)], True), "#f6d878", depth=13, shadow=3, width=3, edge="#a57a14")
    c.solid(ellipse(873, 272, 7, 9), "#ffffff", depth=0, width=0.6, edge="#ffffff")
    places = {"sieve": ((420, 640), (300, 520)), "wood": ((900, 752), (1040, 520)), "drop": ((890, 286), (1030, 220)), "skin": ((200, 410), (180, 290))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)
