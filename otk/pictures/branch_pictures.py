"""Vascular plants, embryos, bodies cut across, ways out for waste and steps with a plasmid.

Drawn with the illustration kit from ``otk.sets._support.branch_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

GREEN, GREEN_EDGE = "#8cc26e", "#2f6a2a"


# ---- Q41: vascular plants ---------------------------------------------------
def make_vascular_groups(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7faf4")
    for part, (px, py) in zip(spec.parts, corners):
        ax, bx, by = px + 196, px + 450, py + 200
        c.solid(ellipse(bx, by, 112, 148), "#ffffff", depth=0, shadow=3, width=3, edge="#9fb0a0")
        if part == "clubmoss":
            for x, tall, lean in ((-54, 176, -22), (0, 230, 0), (54, 168, 24)):
                axis = smooth([(ax, py + 356), (ax + x * 0.7, py + 356 - tall * 0.5), (ax + x + lean, py + 356 - tall)])
                c.line(axis, 9, GREEN_EDGE)
                for k in range(4, len(axis), 2):
                    for s in (-1, 1):
                        c.solid(place([(0, 0), (9, -5), (25, 0), (9, 5)], *axis[k], -48 if s > 0 else 228), GREEN, depth=2, width=1.4, edge=GREEN_EDGE)
                tip = axis[-1]
                c.solid(ellipse(tip[0], tip[1] - 26, 11, 32), "#e0c06a", depth=8, width=2.2, edge="#7a5a14")
            c.solid([*smooth([(bx, by + 112), (bx - 24, by + 40), (bx - 14, by - 50), (bx, by - 116)]), *smooth([(bx, by - 116), (bx + 14, by - 50), (bx + 24, by + 40), (bx, by + 112)])[1:-1]], GREEN, depth=10, width=3, edge=GREEN_EDGE)
            c.line([(bx, by + 110), (bx, by - 88)], 5, "#f3f7d8")
        elif part == "fern":
            axis = smooth([(ax - 24, py + 368), (ax - 14, py + 230), (ax + 30, py + 84)])
            c.line(axis, 8, GREEN_EDGE)
            for k in range(3, len(axis) - 1, 2):
                size = 2.0 * math.sin(math.pi * (0.2 + 0.76 * k / len(axis)))
                for s in (-1, 1):
                    c.solid(place([(0, 0), (12, -6), (44, 0), (12, 6)], *axis[k], 8 + (-20 if s > 0 else 200), size), GREEN, depth=4, width=1.7, edge=GREEN_EDGE)
            c.line([(bx, by + 116), (bx, by - 112)], 7, GREEN_EDGE)
            for k in range(6):
                for s in (-1, 1):
                    q = (bx, by + 92 - 36 * k)
                    lobe = place(smooth([(0, -8), (36, -20), (66 - 7 * abs(k - 2), -4), (36, 14), (0, 10)], True), *q, -16 if s > 0 else 196)
                    c.solid(lobe, GREEN, depth=5, width=2.2, edge=GREEN_EDGE)
                    c.line(place([(0, 0), (54 - 7 * abs(k - 2), -4)], *q, -16 if s > 0 else 196), 2, "#f3f7d8")
                    c.solid(ellipse(q[0] + s * 30, q[1] - 14, 8, 7), "#a5682a", depth=3, width=1.6, edge="#5a2f0a")
        elif part == "ginkgo":
            c.line([(ax - 88, py + 122), (ax + 92, py + 98)], 15, "#6a4a30")
            for x, a, size in ((-64, 100, 1.0), (4, 78, 1.1), (66, 92, 0.94)):
                fan = [(0, 0), (34, 0), *smooth([(58, -52), (92, -46), (108, -22), (94, -2), (108, 20), (92, 46), (58, 52)]), (34, 0)]
                c.solid(place(fan, ax + x, py + 112, a, size), "#c9d25a", depth=6, shadow=1, width=2.4, edge="#6a7a14")
            for x, y in ((-26, 256), (40, 280)):
                c.line([(ax + x * 0.4, py + 112), (ax + x, py + y - 20)], 5, "#6a7a14")
                c.solid(ellipse(ax + x, py + y, 27, 30), "#f0c25a", depth=13, shadow=2, width=2.8, edge="#8a6414")
            fan = [(0, 0), (56, 0), *smooth([(96, -92), (156, -84), (186, -40), (160, -4), (186, 34), (156, 82), (96, 92)]), (56, 0)]
            c.solid(place(fan, bx, by + 122, -90), "#c9d25a", depth=10, width=3, edge="#6a7a14")
            for t in (-56, -42, -28, -14, 0, 14, 28, 42, 56):
                a = math.radians(t - 90)
                start = (bx, by + 66)
                mid = (bx + 58 * math.cos(a), by + 66 + 58 * math.sin(a))
                c.line([start, mid], 2.2, "#6a7a14")
                for d in (-4, 4):
                    b = math.radians(t + d - 90)
                    c.line([mid, (bx + 104 * math.cos(b), by + 66 + 104 * math.sin(b))], 2, "#6a7a14")
        else:
            c.line([(ax, py + 366), (ax, py + 74)], 9, GREEN_EDGE)
            for y, s in ((308, -1), (252, 1), (194, -1), (138, 1)):
                c.solid(place(smooth([(0, 0), (34, -24), (82, 0), (34, 24)], True), ax, py + y, -20 if s > 0 else 200), GREEN, depth=7, width=2.4, edge=GREEN_EDGE)
            c.solid(place(smooth([(0, -7), (54, -17), (112, -12), (134, 0), (112, 13), (54, 17), (0, 8)], True), ax + 6, py + 210, 64), "#a8c86a", depth=9, shadow=2, width=2.6, edge="#4a6a14")
            for k in range(4):
                c.solid(ellipse(*place([(28 + 27 * k, 0)], ax + 6, py + 210, 64)[0], 11, 10), "#f0e6b0", depth=5, width=2, edge="#7a6a24")
            for dx, dy in ((-24, 78), (22, 66), (0, 44)):
                c.solid(ellipse(ax + dx, py + dy + 8, 20, 16), "#f2a0bc", depth=8, width=2.2, edge="#a53a6a")
            leaf = [(bx, by + 112), *smooth([(bx, by + 112), (bx - 82, by + 36), (bx - 60, by - 60), (bx, by - 122)])[1:], *smooth([(bx, by - 122), (bx + 60, by - 60), (bx + 82, by + 36), (bx, by + 112)])[1:-1]]
            c.solid(leaf, GREEN, depth=12, width=3, edge=GREEN_EDGE)
            c.line([(bx, by + 110), (bx, by - 104)], 5, "#f3f7d8")
            for k in range(5):
                for s in (-1, 1):
                    y = by + 74 - 34 * k
                    reach = 58 - 7 * k
                    c.line([(bx, y), (bx + s * reach, y - 28)], 3, "#f3f7d8")
                    for q in (0.4, 0.75):
                        c.line([(bx + s * reach * q, y - 28 * q), (bx + s * reach * q + s * 9, y - 28 * q + 13)], 2, "#f3f7d8")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q42: which opening comes first -----------------------------------------
def make_first_openings(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f5f7fb")
    outer, inner, middle = "#8fbbe0", "#f2cf6a", "#e0786a"
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 204
        if part in ("spiral", "radial"):
            turn = 45 if part == "spiral" else 0
            for k in range(4):                             # lower tier, larger
                a = math.radians(90 * k + 45)
                c.solid(ellipse(cx + 78 * math.cos(a), cy + 78 * math.sin(a), 74, 74), "#a5c8e6", depth=26, shadow=4, width=3.2, edge="#2f5a84")
            r = 45 if part == "spiral" else 62
            for k in range(4):                             # upper tier: in the furrows, or straight above
                a = math.radians(90 * k + 45 + turn)
                q = 66 if part == "spiral" else 78
                c.solid(ellipse(cx + q * math.cos(a), cy + q * math.sin(a), r, r), "#f6dc9a", depth=18, shadow=3, width=3, edge="#8a6414")
            if part == "spiral":
                for k in range(4):
                    a0 = 90 * k + 52
                    path = [(cx + 128 * math.cos(math.radians(t)), cy + 128 * math.sin(math.radians(t))) for t in range(a0, a0 + 31, 5)]
                    c.arrow(path, 6, "#c0392b", 20)
        else:
            flip = part == "anus_first"
            c.solid(ellipse(cx, cy, 206, 142), outer, depth=24, shadow=5, width=3.4, edge="#2f5a84")
            c.solid(ellipse(cx, cy, 178, 114), "#eef4fa", depth=0, width=2.4, edge="#2f5a84")
            tube_ = [(cx - 199, cy - 34), *smooth([(cx - 199, cy - 34), (cx - 90, cy - 40), (cx + 60, cy - 42), (cx + 150, cy - 30)])[1:], (cx + 150, cy + 30), *smooth([(cx + 150, cy + 30), (cx + 60, cy + 42), (cx - 90, cy + 40), (cx - 199, cy + 34)])[1:]]
            c.solid(tube_, inner, depth=14, width=3, edge="#8a6414")
            c.solid([(cx - 206, cy - 17), (cx + 126, cy - 19), (cx + 134, cy), (cx + 126, cy + 19), (cx - 206, cy + 17)], "#fdf8e8", depth=0, width=2.2, edge="#8a6414")
            c.solid([(cx - 216, cy - 15), (cx - 197, cy - 15), (cx - 197, cy + 15), (cx - 216, cy + 15)], "#f5f7fb", depth=0, width=0.1, edge="#f5f7fb")
            for s in (-1, 1):
                c.solid(ellipse(cx + 20, cy + s * 76, 76, 21), middle, depth=9, width=2.6, edge="#7a2a24")
            for k in range(5):                             # the second opening still to break through
                c.line([(cx + 158 + 11 * k, cy), (cx + 163 + 11 * k, cy)], 5, "#c0392b")
            mouth, anus = ("mouth", "anus")
            left, right = (anus, mouth) if flip else (mouth, anus)
            c.text(px + 74 + (6 if left == "mouth" else 0), py + 352, left, 27)
            c.arrow([(px + 78, py + 332), (px + 92, cy + 30)], 5, INK, 17)
            c.text(px + 516, py + 352, right, 27)
            c.arrow([(px + 526, py + 332), (px + 524, cy + 22)], 5, INK, 17)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q43: bodies cut across -------------------------------------------------
def make_body_sections(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfbf8")
    skin, flesh, gut, edge = "#8fbbe0", "#e0887a", "#f2cf6a", "#3a4a5a"
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 200
        if part == "hydra":
            c.solid(ellipse(cx, cy, 156, 156), skin, depth=12, shadow=5, width=3.2, edge=edge)
            c.solid(ellipse(cx, cy, 126, 126), "#e6ecef", depth=0, width=2.2, edge=edge)
            c.solid(ellipse(cx, cy, 116, 116), gut, depth=10, width=2.2, edge=edge)
            c.solid(ellipse(cx, cy, 80, 80), "#fbfbf8", depth=0, width=2.6, edge=edge)
            for k in range(26):
                a = k * math.pi / 13
                c.line([(cx + 128 * math.cos(a), cy + 128 * math.sin(a)), (cx + 154 * math.cos(a), cy + 154 * math.sin(a))], 1.8, edge)
                c.line([(cx + 82 * math.cos(a), cy + 82 * math.sin(a)), (cx + 114 * math.cos(a), cy + 114 * math.sin(a))], 1.8, "#8a6414")
        elif part == "flatworm":
            c.solid(ellipse(cx, cy, 236, 96), skin, depth=16, shadow=5, width=3.2, edge=edge)
            c.solid(ellipse(cx, cy, 216, 78), flesh, depth=10, width=2.4, edge=edge)
            for k in range(40):
                x, y = cx - 196 + 392 * ((k * 0.7549) % 1), cy - 66 + 132 * ((k * 0.5698 + 0.2) % 1)
                if ((x - cx) / 200) ** 2 + ((y - cy) / 64) ** 2 < 1 and ((x - cx) / 92) ** 2 + ((y - cy) / 44) ** 2 > 1:
                    c.solid(ellipse(x, y, 6, 5), "#c9665a", depth=0, width=1.2, edge="#8a3a30")
            c.solid(ellipse(cx, cy, 80, 36), gut, depth=9, width=2.6, edge=edge)
            c.solid(ellipse(cx, cy, 56, 17), "#fbfbf8", depth=0, width=2.2, edge=edge)
            for s in (-1, 1):
                c.solid(ellipse(cx + s * 112, cy + 48, 13, 10), "#7a5fc0", depth=5, width=2, edge="#3a2f7a")
        else:
            tall = part == "lamprey"
            rx, ry = (122, 172) if tall else (166, 160)
            if tall:
                c.solid([(cx - 15, cy - 160), (cx, cy - 186), (cx + 15, cy - 160)], skin, depth=3, width=2.8, edge=edge)
            c.solid(ellipse(cx, cy, rx, ry), skin, depth=14, shadow=5, width=3.2, edge=edge)
            c.solid(ellipse(cx, cy, rx - 15, ry - 15), flesh, depth=10, width=2.4, edge=edge)
            if tall:
                for s in (-1, 1):
                    for k in range(5):
                        y = cy - 108 + 32 * k
                        reach = (rx - 22) * math.sqrt(1 - ((y - cy) / (ry - 15)) ** 2)
                        c.line(smooth([(cx + s * 38, y - 6), (cx + s * (38 + reach) / 2, y + 7), (cx + s * reach, y - 4)]), 2, "#a5483a")
                c.solid(ellipse(cx, cy + 76, 72, 64), "#fbfbf8", depth=0, width=2.6, edge=edge)
                c.solid(ellipse(cx, cy + 78, 37, 33), gut, depth=9, width=2.4, edge=edge)
                c.solid(ellipse(cx, cy + 78, 18, 15), "#fbfbf8", depth=0, width=2, edge=edge)
                c.solid(ellipse(cx, cy - 40, 34, 34), "#8fd0a5", depth=14, width=3, edge="#1f5a3a")
                c.solid(ellipse(cx, cy - 100, 19, 17), "#7a5fc0", depth=7, width=2.4, edge="#3a2f7a")
                c.solid(ellipse(cx, cy - 100, 4, 4), "#ffffff", depth=0, width=1)
            else:
                c.solid(ellipse(cx, cy, 116, 110), "#fbfbf8", depth=0, width=2.8, edge=edge)
                c.solid(ellipse(cx, cy - 6, 62, 58), "#e0887a", depth=8, width=2.4, edge=edge)
                c.solid(ellipse(cx, cy - 6, 50, 46), gut, depth=8, width=2, edge=edge)
                c.solid(ellipse(cx, cy + 4, 30, 24), "#fbfbf8", depth=0, width=2, edge=edge)
                c.solid(ellipse(cx, cy + 88, 23, 13), "#7a5fc0", depth=6, width=2.2, edge="#3a2f7a")
                for y in (-82, 66):
                    c.solid(ellipse(cx, cy + y, 11, 9), "#d0342a", depth=4, width=1.8, edge="#7a1414")
    for x, colour, words, gap in ((120, skin, "outer", 66), (290, flesh, "middle", 76), (482, gut, "inner", 66), (650, "#7a5fc0", "nerve cord", 102), (888, "#8fd0a5", "supporting rod", 132)):
        c.solid(rounded(x - 16, 844, x + 16, 870, 7), colour, depth=5, width=2, edge=edge)
        c.text(x + gap, 857, words, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q44: ways out for nitrogen waste ---------------------------------------
def make_waste_organs(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f4f8f6")
    tones = {"ammonia": "#2f8fd0", "uric acid": "#e8a51a", "urea": "#8a4fb0"}

    def bit(x, y, kind):
        if kind == "uric acid":
            c.solid(place([(-9, -6), (3, -10), (10, 2), (1, 9), (-8, 6)], x, y), tones[kind], depth=3, width=1.6)
        else:
            c.solid(ellipse(x, y, 7, 7), tones[kind], depth=3, width=1.4)
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 312
        if part == "flame_cell":                           # cap cell with beating tuft on a fine tube
            path = smooth([(cx - 60, py + 186), (cx + 60, py + 206), (cx + 126, py + 270), (cx + 236, py + 322)])
            c.line(path, 50, "#4a6a7a")
            c.line(path, 42, "#e6f2f6")
            c.solid(smooth([(cx - 60, py + 146), (cx - 126, py + 112), (cx - 188, py + 140), (cx - 200, py + 196), (cx - 160, py + 244), (cx - 90, py + 246), (cx - 50, py + 226), (cx - 82, py + 186)], True), "#b9d8c8", depth=20, shadow=3, width=3, edge="#2f6a54")
            c.solid(ellipse(cx - 150, py + 182, 25, 25), "#8a6fc0", depth=9, width=2.2, edge="#4a2f7a")
            for k in range(7):
                y = py + 168 + 6 * k
                c.line(smooth([(cx - 84, y), (cx - 40, y + 7 * (-1) ** k), (cx, y + 2), (cx + 44, py + 190 + 5 * k + 5)]), 3, "#d9762a")
            for q in (30, 38, 46):
                x, y = path[min(q, len(path) - 1)]
                bit(x, y, "ammonia")
            for x, y in ((-20, 128), (30, 140), (-94, 278), (-10, 276)):
                bit(cx + x, py + y, "ammonia")
                c.arrow([(cx + x, py + y + (12 if y < 200 else -12)), (cx + x + 6, py + y + (34 if y < 200 else -36))], 4, INK, 13)
        elif part == "tubules":
            body = smooth([(px + 110, py + 210), (cx - 70, py + 201), (cx + 70, py + 211), (px + 518, py + 206)])
            c.line(body, 86, "#8a5a24")
            c.tube(body, 78, "#f0c890", depth=26)
            for k in range(6):
                s = 1 if k % 2 else -1
                x = cx - 74 + 27 * k
                path = smooth([(x, py + 206 + s * 38), (x - 34, py + 206 + s * 88), (x + 26 - 9 * k, py + 206 + s * 128), (x - 74 + 18 * k, py + 206 + s * 150)])
                c.line(path, 17, "#7a6a14")
                c.tube(path, 11, "#f0e27a", depth=4)
            for k in range(7):
                bit(cx - 40 + 38 * k, py + 196 + 24 * (k % 2), "uric acid")
            c.arrow([(cx + 134, py + 306), (cx + 216, py + 306)], 7, INK, 22)
        elif part == "funnel":                             # open funnel, coiled tube, bladder, pore
            c.solid(rounded(px + 74, py + 66, px + 566, py + 340, 18), "#fdf3ee", depth=0, width=3, edge="#a5745a")
            c.line([(cx - 88, py + 68), (cx - 88, py + 338)], 6, "#a5745a")
            coil = smooth([(cx - 128, py + 186), (cx - 60, py + 190), (cx - 20, py + 120), (cx + 60, py + 108), (cx + 92, py + 152), (cx + 22, py + 178), (cx - 14, py + 214), (cx + 42, py + 236), (cx + 116, py + 204), (cx + 156, py + 170)])
            for pts in ([(cx + 226, py + 104), (cx + 150, py + 84), (cx + 70, py + 76), (cx - 24, py + 88), (cx - 58, py + 150), (cx + 10, py + 150), (cx + 60, py + 156)],
                        [(cx + 60, py + 156), (cx + 112, py + 172), (cx + 66, py + 208), (cx - 10, py + 246), (cx + 40, py + 268), (cx + 128, py + 252)]):
                c.line(smooth(pts), 10, "#7a1f1c")       # capillary round the coil, behind it
                c.line(smooth(pts), 6, "#d9564a")
            c.line(coil, 25, "#7a3a5a")
            c.tube(coil, 18, "#f0b8d0", depth=6)
            c.solid([*smooth([(cx - 128, py + 176), (cx - 156, py + 154), (cx - 188, py + 144)]), *smooth([(cx - 188, py + 232), (cx - 156, py + 220), (cx - 128, py + 198)])], "#f0b8d0", depth=9, width=2.8, edge="#7a3a5a")
            for k in range(7):
                c.line([(cx - 188, py + 148 + 13 * k), (cx - 204, py + 145 + 14 * k)], 3, "#7a3a5a")
            c.solid(smooth([(cx + 146, py + 160), (cx + 196, py + 150), (cx + 214, py + 214), (cx + 190, py + 288), (cx + 158, py + 276), (cx + 142, py + 214)], True), "#f0b8d0", depth=15, width=2.8, edge="#7a3a5a")
            c.solid([(cx + 162, py + 276), (cx + 188, py + 276), (cx + 184, py + 352), (cx + 166, py + 352)], "#f0b8d0", depth=4, width=2.4, edge="#7a3a5a")
            c.arrow([(cx + 175, py + 340), (cx + 175, py + 378)], 7, INK, 19)
            for x, y in ((168, 200), (190, 222), (172, 250), (190, 184), (60, 233), (74, 110)):
                bit(cx + x, py + y, "urea")
        else:                                              # gill: arch, filaments, water going past
            arch = smooth([(cx - 150, py + 60), (cx - 186, py + 200), (cx - 150, py + 340)])
            c.line(arch, 40, "#8a7a6a")
            c.tube(arch, 32, "#efe6da", depth=11)
            for k in range(9):
                y = py + 82 + 30 * k
                x = cx - 160 - 15 * math.sin(math.pi * k / 8)
                blade = [(x, y - 11), (x + 200, y - 6), (x + 222, y), (x + 200, y + 6), (x, y + 11)]
                c.solid(blade, "#e0604f", depth=7, shadow=1, width=2.4, edge="#7a1f1c")
                for j in range(9):
                    c.line([(x + 26 + 20 * j, y - 14), (x + 26 + 20 * j, y + 14)], 2.4, "#f7b0a5")
            for k in range(8):
                bit(cx + 92 + 100 * ((k * 0.7549) % 1), py + 76 + 250 * ((k * 0.5698) % 1), "ammonia")
            for y in (120, 200, 280):
                c.arrow([(cx + 76, py + y), (cx + 214, py + y)], 6, "#5f9fc0", 22)
    for x, kind, gap in ((330, "ammonia", 84), (560, "urea", 54), (760, "uric acid", 84)):
        bit(x, 857, kind)
        c.text(x + gap, 857, kind, 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q50: from plasmid to colony --------------------------------------------
def make_plasmid_steps(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    ring, gene, mark = "#2f6fb0", "#e8762a", "#4fae5a"

    def plasmid(x, y, r, gap=False, insert=False, wide=15):
        def arc(t0, t1, rr=r):
            return [(x + rr * math.cos(math.radians(t)), y + rr * math.sin(math.radians(t))) for t in range(int(t0), int(t1) + 1, 4)]
        full = arc(-60, 240) if gap or insert else arc(0, 360)
        c.line(full, wide + 5, mix(ring, "#101418", 0.45))
        c.line(full, wide, ring)
        c.line(arc(60, 120), wide, mark)
        if insert:
            top = arc(-120, -60)
            c.line(top, wide + 5, mix(gene, "#101418", 0.45))
            c.line(top, wide, gene)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 206
        if part == "cut":
            plasmid(cx - 40, cy + 14, 126, gap=True)
            for x, y, a in ((cx - 40, cy - 112, 90),):
                for s in (-1, 1):                          # scissors for the cutting enzyme
                    c.line([(x + s * 10, y - 4), (x - s * 26, y + 54)], 9, "#7d8b99")
                    c.line([(x + s * 9, y - 10), (x + s * 20, y - 26)], 8, "#c0392b")
                    c.line([(x + s * 30 + 14 * math.cos(math.radians(t)), y - 38 + 14 * math.sin(math.radians(t))) for t in range(0, 361, 15)], 7, "#c0392b")
            c.line([(cx + 138, cy - 60), (cx + 230, cy - 60)], 20, mix(gene, "#101418", 0.45))
            c.line([(cx + 138, cy - 60), (cx + 230, cy - 60)], 15, gene)
        elif part == "join":
            plasmid(cx, cy + 14, 134, insert=True)
            for t in (-120, -60):                          # ligase sealing both joins
                x, y = cx + 134 * math.cos(math.radians(t)), cy + 14 + 134 * math.sin(math.radians(t))
                c.solid(ellipse(x, y, 29, 25), "#c9a0e0", depth=11, shadow=3, width=2.6, edge="#5a2f7a")
                c.line([(x - 8, y - 2), (x + 8, y - 2)], 4, "#5a2f7a")
                c.line([(x - 8, y + 6), (x + 8, y + 6)], 4, "#5a2f7a")
        elif part == "enter":
            c.solid(rounded(cx - 40, cy - 88, cx + 242, cy + 108, 92), "#cfe0b0", depth=20, shadow=4, width=3.4, edge="#4a6a24")
            c.solid(rounded(cx - 26, cy - 74, cx + 228, cy + 94, 80), "#f3f8e4", depth=0, width=2.2, edge="#7a9a4a")
            c.line(smooth([(cx + 40, cy + 8), (cx + 78, cy - 38), (cx + 126, cy - 8), (cx + 176, cy - 34), (cx + 200, cy + 14), (cx + 150, cy + 50), (cx + 104, cy + 26), (cx + 66, cy + 52)], True), 7, "#7d8b99")
            plasmid(cx - 160, cy + 10, 56, insert=True, wide=10)
            c.arrow([(cx - 92, cy + 10), (cx + 8, cy + 10)], 9, INK, 26)
        else:
            c.solid(ellipse(cx, cy + 18, 216, 148), "#b9c9d2", depth=10, shadow=6, width=3, edge="#5a6a78")
            c.solid(ellipse(cx, cy + 8, 206, 138), "#f7ecc8", depth=6, width=2.6, edge="#7d8b99")
            for x, y in ((-90, -40), (40, 62), (104, -30)):
                c.solid(ellipse(cx + x, cy + 8 + y, 23, 18), "#7ccf6a", depth=8, shadow=2, width=2.4, edge="#1f6a2a")
            for x, y in ((-130, 24), (-52, 56), (-8, -72), (22, -8), (136, 36), (-56, 4), (62, -86)):
                c.solid(ellipse(cx + x, cy + 8 + y, 17, 13), "#f7ecc8", depth=0, width=2, edge="#c9b98a")
            c.line([(cx + 128, cy - 146), (cx + 108, cy - 46)], 9, "#7d8b99")
            c.line([(cx + 108, cy - 46), (cx + 104, cy - 28)], 4, "#7d8b99")
    _letters(c, corners)
    return c.save(spec.asset_id)
