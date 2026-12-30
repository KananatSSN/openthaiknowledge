"""Skeletons, disguised stems, cell walls, the start of roots and the height of leaf pores.

Drawn with the illustration kit from ``otk.sets._support.disguise_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

LEAF, LEAF_EDGE = "#6ab04a", "#245a14"


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _ground(c, px, py, top, tone):
    """Fill a panel from ``top`` down, following its rounded lower corners."""
    low = [(a, b) for a, b in rounded(px + 2, py + 2, px + 574, py + 389, 23) if b > py + 200]
    low.sort(key=lambda p: -math.atan2(p[1] - py - 200, p[0] - px - 288))
    c.shape([(px + 2, top), *low, (px + 574, top)], tone, depth=0)


def _leaf(c, x, y, far, wide, turn, tone=LEAF):
    c.solid(place(smooth([(0, 0), (far * 0.3, -wide / 2), (far * 0.7, -wide * 0.36), (far, 0), (far * 0.7, wide * 0.36), (far * 0.3, wide / 2)], True), x, y, turn), tone, depth=6, shadow=1, width=2.4, edge=LEAF_EDGE)
    c.line(place([(far * 0.04, 0), (far * 0.92, 0)], x, y, turn), 2.2, LEAF_EDGE)


# ---- Q22: skeletons --------------------------------------------------------------------------------------
def make_four_ways_to_hold_a_body(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef5f8")
    for part, (px, py) in zip(spec.parts, corners):
        x, y = px + 304, py + 204
        if part == "star":
            pts = []
            for k in range(10):
                r = 176 if k % 2 == 0 else 62
                t = math.radians(36 * k - 90)
                pts.append((x + r * math.cos(t), y + 6 + r * math.sin(t)))
            c.solid(smooth(pts, True), "#f0985a", depth=17, shadow=5, width=3.4, edge="#8a3a10")
            for k in range(5):
                t = math.radians(72 * k - 90)
                for j in range(6):
                    r = 34 + 23 * j
                    for s in (-1, 1):
                        w = 13 - 1.5 * j
                        a, b = x + r * math.cos(t) - s * w * math.sin(t), y + 6 + r * math.sin(t) + s * w * math.cos(t)
                        c.solid(place(rounded(-9, -8 + j * 0.6, 9, 8 - j * 0.6, 4), a, b, math.degrees(t)), "#fbf2dc", depth=4, width=2, edge="#8a6a40")
            c.solid(ellipse(x, y + 6, 17, 17), "#fbf2dc", depth=5, width=2.2, edge="#8a6a40")
        elif part == "beetle":
            shell, shell_edge = "#8a4a2a", "#3a1a0a"
            # the shed shell, split along the back
            ghost = smooth([(px + 74, y + 60), (px + 96, y + 6), (px + 150, y - 14), (px + 206, y + 4), (px + 226, y + 60), (px + 206, y + 112), (px + 150, y + 128), (px + 96, y + 112)], True)
            c.solid(ghost, "#f0e2c8", depth=6, shadow=3, width=3, edge="#a8885a")
            c.solid(smooth([(px + 150, y - 10), (px + 162, y + 40), (px + 150, y + 96), (px + 138, y + 40)], True), "#c8ae80", depth=2, width=2, edge="#8a6a40")
            for s in (-1, 1):
                for k in range(3):
                    c.line(smooth([(px + 150 + s * 66, y + 28 + 30 * k), (px + 150 + s * 92, y + 16 + 36 * k), (px + 150 + s * 100, y + 34 + 40 * k)]), 4, "#a8885a")
            bx = px + 410
            for s in (-1, 1):
                for a, b, d in ((-64, -58, -96), (8, 4, 8), (74, 72, 124)):
                    c.line([(bx + s * 62, y + a), (bx + s * 108, y + b - 14), (bx + s * 134, y + d + 8)], 12, shell_edge)
                    c.line([(bx + s * 62, y + a), (bx + s * 108, y + b - 14), (bx + s * 134, y + d + 8)], 7, shell)
                c.line(smooth([(bx + s * 20, y - 142), (bx + s * 44, y - 172), (bx + s * 78, y - 172)]), 5, shell_edge)
            c.solid(ellipse(bx, y - 122, 38, 30), shell, depth=9, shadow=3, width=3, edge=shell_edge)
            c.solid(smooth([(bx - 62, y - 62), (bx - 50, y - 102), (bx, y - 112), (bx + 50, y - 102), (bx + 62, y - 62), (bx, y - 52)], True), shell, depth=9, shadow=3, width=3, edge=shell_edge)
            c.solid(ellipse(bx, y + 40, 84, 106), shell, depth=20, shadow=5, width=3.4, edge=shell_edge)
            c.line([(bx, y - 60), (bx, y + 142)], 3.4, shell_edge)
            for s in (-1, 1):
                for r in (28, 54):
                    c.line(smooth([(bx + s * r * 0.8, y - 40), (bx + s * r, y + 40), (bx + s * r * 0.7, y + 114)]), 2, shell_edge)
        elif part == "worm":
            path = smooth([(px + 70, y - 70), (px + 150, y - 118), (px + 260, y - 84), (px + 330, y - 20), (px + 430, y - 8), (px + 536, y - 60)])
            c.tube(path, 48, "#d98a80", depth=14, shadow=4)
            for k in range(3, len(path) - 2, 3):
                (a, b), (d, e) = path[k], path[k + 1]
                t = math.atan2(e - b, d - a) + math.pi / 2
                c.line([(a - 22 * math.cos(t), b - 22 * math.sin(t)), (a + 22 * math.cos(t), b + 22 * math.sin(t))], 2.6, "#8a3a34")
            c.line([(px + 344, y + 8), (px + 178, y + 52)], 2.4, "#7a8694")
            c.line([(px + 366, y + 14), (px + 488, y + 52)], 2.4, "#7a8694")
            c.solid(rounded(px + 174, y + 50, px + 492, y + 164, 16), "#d98a80", depth=7, shadow=3, width=3.2, edge="#6a2a24")
            c.solid(rounded(px + 188, y + 66, px + 478, y + 148, 8), "#bfe0f4", depth=4, width=2.4, edge="#3f6a84")
            for k in range(1, 4):
                c.line([(px + 188 + 72.5 * k, y + 68), (px + 188 + 72.5 * k, y + 146)], 4, "#6a2a24")
            for k in range(4):
                gx = px + 224 + 72.5 * k
                for t in (0, 90, 180, 270):
                    a, b = math.cos(math.radians(t)), math.sin(math.radians(t))
                    c.arrow([(gx + 6 * a, y + 107 + 6 * b), (gx + 27 * a, y + 107 + 30 * b)], 4, "#2f62b0", 13)
        else:
            c.solid(smooth([(px + 60, y), (px + 130, y - 66), (px + 250, y - 96), (px + 380, y - 60), (px + 466, y - 16), (px + 540, y - 84), (px + 522, y), (px + 540, y + 84), (px + 466, y + 16), (px + 380, y + 60), (px + 250, y + 88), (px + 130, y + 60)], True), "#a8c8dc", depth=16, shadow=5, width=3.4, edge="#3a5a74")
            c.solid(smooth([(px + 196, y - 88), (px + 250, y - 146), (px + 330, y - 134), (px + 356, y - 70)]), "#a8c8dc", depth=6, width=3, edge="#3a5a74")
            for k in range(5):
                c.line([(px + 226 + 26 * k, y - 78 + 3 * k), (px + 250 + 22 * k, y - 126 + 6 * k)], 4, "#fbf6e6")
            bone, b_edge = "#fbf6e6", "#7a6a44"
            for k in range(13):
                a = px + 188 + 23 * k
                h = 58 - 3.6 * k
                for s in (-1, 1):
                    path = smooth([(a, y), (a + 13, y + s * h * 0.6), (a + 24, y + s * h)])
                    c.line(path, 7, b_edge)
                    c.line(path, 4, bone)
            for k in range(14):
                c.solid(rounded(px + 176 + 22 * k, y - 11 + k * 0.3, px + 195 + 22 * k, y + 11 - k * 0.3, 5), bone, depth=3, width=2.2, edge=b_edge)
            for t in range(-3, 4):
                c.line([(px + 482, y), (px + 526, y + 22 * t)], 4, bone)
            c.solid(smooth([(px + 72, y - 2), (px + 116, y - 44), (px + 172, y - 50), (px + 184, y), (px + 166, y + 44), (px + 116, y + 38)], True), bone, depth=9, width=2.8, edge=b_edge)
            c.solid(ellipse(px + 126, y - 16, 14, 14), "#2a3a48", depth=3, width=2, edge=b_edge)
            c.line([(px + 74, y + 8), (px + 118, y + 14)], 3, b_edge)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q25: disguised stems --------------------------------------------------------------------------------------
def make_stems_in_disguise(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f4f8f2")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "float":
            _ground(c, px, py, py + 200, "#cfe6f4")
            c.line([(px + 3, py + 200), (px + 573, py + 200)], 3, "#7ab0d0")
            path = smooth([(px + 40, py + 214), (px + 180, py + 202), (px + 340, py + 212), (px + 548, py + 200)])
            c.line(path, 58, "#b8a888")
            c.line(path, 50, "#fbf6ea")
            for k in range(3, len(path) - 1, 2):
                a, b = path[k]
                for dy in (-15, 0, 15):
                    c.solid(ellipse(a + (6 if dy else -4), b + dy, 6, 5), "#e8dcc0", depth=1, width=1.4, edge="#b8a888")
            c.line(path, 14, LEAF_EDGE)
            c.line(path, 9, "#8ac45a")
            for a in (126, 290, 452):
                y = py + (206 if a != 290 else 210)
                stalk = smooth([(px + a, y - 8), (px + a + 8, y - 70), (px + a + 30, y - 122)])
                c.line(stalk, 7, LEAF_EDGE)
                c.line(stalk, 4, "#8ac45a")
                for j in range(5):
                    u, v = px + a + 9 + 5 * j, y - 66 - 14 * j
                    for s in (-1, 1):
                        _leaf(c, u, v, 38, 13, -90 + s * 66 + 14)
                for j in range(5):
                    c.line(smooth([(px + a - 12 + 6 * j, y + 24), (px + a - 22 + 11 * j, y + 70), (px + a - 16 + 8 * j, y + 116 - 9 * (j % 2))]), 3.4, "#a8845a")
        elif part == "thorn":
            stem = smooth([(px + 56, py + 356), (px + 190, py + 290), (px + 330, py + 206), (px + 540, py + 70)])
            c.line(stem, 27, "#4a3018")
            c.line(stem, 21, "#9a7448")
            for k, (a, b) in enumerate(((168, 302), (288, 234), (404, 156))):
                turn = -34
                c.solid(place(smooth([(-4, 9), (34, 5), (74, -14), (34, -7), (-4, -9)], True), px + a, py + b - 8, turn - 76), "#7a5a34", depth=5, shadow=1, width=2.6, edge="#3a2410")
                _leaf(c, px + a + 10, py + b + 6, 96, 56, 52)
            for a, b in ((478, 94),):
                for t in (-150, -30, 90):
                    c.solid(place(smooth([(0, 0), (30, -26), (68, -20), (84, 0), (68, 20), (30, 26)], True), px + a, py + b, t), "#e0408a", depth=7, shadow=1, width=2.4, edge="#7a1448")
                    c.line(place([(8, 0), (72, 0)], px + a, py + b, t), 2, "#a8205a")
                for t in (-90, 30, 150):
                    u, v = place([(17, 0)], px + a, py + b, t)[0]
                    c.solid(ellipse(u, v, 9, 9), "#fbf4d0", depth=3, width=2, edge="#a08a3a")
        elif part == "hook":
            for a in (112, 520):
                c.line([(px + a, py + 60), (px + a, py + 388)], 16, "#6a4a24")
                c.line([(px + a, py + 60), (px + a, py + 388)], 10, "#c89a5c")
            c.line([(px + 60, py + 112), (px + 566, py + 112)], 9, "#6a4a24")
            c.line([(px + 60, py + 112), (px + 566, py + 112)], 5, "#c89a5c")
            stem = smooth([(px + 170, py + 384), (px + 200, py + 290), (px + 290, py + 236), (px + 360, py + 176), (px + 470, py + 158)])
            c.line(stem, 11, LEAF_EDGE)
            c.line(stem, 7, "#8ac45a")
            for a, b, t, r in ((196, 300, 150, 92), (268, 248, 74, 92), (346, 188, 40, 90), (420, 164, 60, 74)):
                _leaf(c, px + a, py + b, r, r * 0.68, t)
            for (a, b), turn in (((470, 158), 0), ((290, 236), 1)):
                if turn:
                    curl = [(px + a, py + b), (px + a - 20, py + 170), (px + a - 14, py + 124)]
                    base = (px + a - 14, py + 112)
                else:
                    curl = [(px + a, py + b), (px + 494, py + 154), (px + 512, py + 162)]
                    base = (px + 520, py + 176)
                ring = [(base[0] + 15 * math.cos(0.62 * j) + (1.4 * j if turn else 0), base[1] + 11 * math.sin(0.62 * j) + (0 if turn else 2.6 * j)) for j in range(22)]
                c.line(smooth([*curl, *ring[2:]]), 5, "#3a7a1c")
            for a, b in ((384, 170), (398, 148), (412, 170), (398, 180)):
                c.solid(blob(px + a - 8, py + b - 26, 14, 13, 0.12, 4), "#f07aa8", depth=5, width=2, edge="#8a2a54")
        else:
            _ground(c, px, py, py + 142, "#c8a478")
            c.line([(px + 3, py + 142), (px + 573, py + 142)], 3.4, "#7a5428")
            stem = smooth([(px + 70, py + 128), (px + 200, py + 118), (px + 320, py + 134), (px + 540, py + 116)])
            for a, b, t in ((120, 122, -100), (190, 120, -70), (410, 128, -112), (480, 122, -66)):
                _leaf(c, px + a, py + b, 86, 72, t)
            c.line(stem, 13, LEAF_EDGE)
            c.line(stem, 8, "#a8709a")
            for a, b, r, w, t in ((300, 146, 188, 86, 118), (314, 146, 200, 96, 72), (330, 146, 150, 58, 34)):
                c.line(place([(0, 0), (34, 0)], px + a, py + b, t), 10, "#7a3a24")
                c.solid(place(smooth([(16, 0), (r * 0.36, -w / 2), (r * 0.7, -w * 0.42), (r, 0), (r + 24, 3), (r, 6), (r * 0.7, w * 0.42), (r * 0.36, w / 2)], True), px + a, py + b, t), "#d0704a", depth=13, shadow=2, width=3, edge="#6a2a14")
                for j in range(3):
                    p = place([(r * (0.4 + 0.18 * j), -w * 0.2), (r * (0.45 + 0.18 * j), w * 0.06)], px + a, py + b, t)
                    c.line(p, 2.4, "#9a4a2a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q26: walls by thickness --------------------------------------------------------------------------------------
def make_four_walls_by_thickness(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fbfaf6")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "green":
            for a, b, r, s in ((210, 130, 84, 74), (384, 126, 86, 72), (130, 262, 74, 72), (298, 268, 90, 78), (466, 262, 80, 74)):
                ring = blob(px + a, py + b, r, s, 0.05, int(a))
                c.solid(ring, "#eef8dc", depth=7, shadow=1, width=6, edge="#5a8a3a")
                for k in range(9):
                    t = 0.7 * k
                    c.solid(place(ellipse(0, 0, 15, 9), px + a + (r - 24) * math.cos(t), py + b + (s - 22) * math.sin(t), math.degrees(t) + 90), "#4a9a3a", depth=4, width=1.8, edge="#1c5a14")
        elif part == "cork":
            for row in range(4):
                for k in range(5):
                    a = px + 66 + 102 * k + (0 if row % 2 else 26)
                    b = py + 76 + 72 * row
                    if a + 98 > px + 566:
                        continue
                    c.solid(rounded(a, b, a + 98, b + 68, 6), "#a87444", depth=5, width=2.4, edge="#4a2a10")
                    c.solid(rounded(a + 9, b + 9, a + 89, b + 59, 4), "#fbf4e6", depth=2, width=2, edge="#6a4218")
        elif part == "fibre":
            for k in range(6):
                y = py + 84 + 50 * k
                a, b = px + 40 + 30 * (k % 2), px + 510 + 30 * (k % 2)
                c.solid(smooth([(a, y), (a + 70, y - 20), ((a + b) / 2, y - 23), (b - 70, y - 20), (b, y), (b - 70, y + 20), ((a + b) / 2, y + 23), (a + 70, y + 20)], True), "#e0b45a", depth=9, shadow=1, width=2.8, edge="#6a4a10")
                c.solid(smooth([(a + 60, y), ((a + b) / 2, y - 9), (b - 60, y), ((a + b) / 2, y + 9)], True), "#fbf6e6", depth=2, width=2, edge="#8a6a20")
        else:
            for a, b, r in ((190, 212, 124), (424, 200, 128)):
                x, y = px + a, py + b
                c.solid(blob(x, y, r, r * 0.98, 0.04, int(a)), "#d89a5a", depth=13, shadow=3, width=3.4, edge="#5a3410")
                for q in (0.84, 0.68, 0.52):
                    c.outline(blob(x, y, r * q, r * q * 0.98, 0.04, int(a)), 2, "#a86a2c")
                for k in range(9):
                    t = 0.698 * k + 0.2
                    p, q = (x + r * 0.28 * math.cos(t), y + r * 0.28 * math.sin(t)), (x + r * 0.66 * math.cos(t), y + r * 0.66 * math.sin(t))
                    c.line([p, q], 6, "#5a3410")
                    for s in (-0.16, 0.16):
                        c.line([q, (x + r * 0.95 * math.cos(t + s), y + r * 0.95 * math.sin(t + s))], 4.4, "#5a3410")
                c.solid(ellipse(x, y, r * 0.32, r * 0.32), "#fbf6e6", depth=3, width=2.8, edge="#5a3410")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q27: where roots start --------------------------------------------------------------------------------------------
def make_where_roots_start(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7f4ec")
    root, r_edge = "#f4e6c4", "#8a6a34"
    for part, (px, py) in zip(spec.parts, corners):
        if part in ("side", "hair"):
            x, y = px + 262, py + 200
            if part == "side":
                c.solid(smooth([(x + 40, y - 34), (x + 170, y - 40), (x + 268, y - 26), (x + 300, y), (x + 268, y + 26), (x + 170, y + 40), (x + 40, y + 34)], True), root, depth=11, shadow=3, width=3, edge=r_edge)
            else:
                for k in range(24):
                    t = 15 * k + 7
                    far = 40 if abs(math.sin(math.radians(t))) > 0.6 else 66 + 12 * (k % 3)
                    path = place(smooth([(136, 0), (150 + far * 0.55, 5 if k % 2 else -5), (150 + far, 0)]), x, y, t)
                    c.line(path, 12, r_edge)
                    c.line(path, 7, "#d8ecf4")
            c.solid(ellipse(x, y, 152, 150), root, depth=13, shadow=3, width=3.4, edge=r_edge)
            for ring, n, r, tone in ((139, 34, 11, "#d8ecf4"), (116, 26, 12, "#fbf4e0"), (92, 20, 12.5, "#fbf4e0"), (69, 18, 10, "#f0a860")):
                for k in range(n):
                    t = 2 * math.pi * k / n
                    c.solid(ellipse(x + ring * math.cos(t), y + ring * 0.975 * math.sin(t), r, r), tone, depth=3, width=1.8, edge=r_edge)
            c.solid(ellipse(x, y, 58, 57), "#fbeaa0", depth=4, width=2.6, edge="#7a5a10")
            for k in range(16):
                t = 2 * math.pi * k / 16
                c.solid(ellipse(x + 50 * math.cos(t), y + 49 * math.sin(t), 8, 8), "#6ab070", depth=2, width=1.6, edge="#1c5a28")
            for t in (45, 135, 225, 315):
                for r in (14, 30):
                    c.solid(ellipse(x + r * math.cos(math.radians(t)), y + r * math.sin(math.radians(t)), 9, 9), "#d05a4a", depth=3, width=1.8, edge="#5a1410")
            if part == "side":
                # the young root bores out from the ring round the core
                c.solid(smooth([(x + 44, y - 26), (x + 110, y - 34), (x + 190, y - 34), (x + 190, y + 34), (x + 110, y + 34), (x + 44, y + 26)], True), root, depth=5, width=2.6, edge=r_edge)
                c.solid(smooth([(x + 46, y - 14), (x + 150, y - 13), (x + 246, y), (x + 150, y + 13), (x + 46, y + 14)], True), "#6ab070", depth=4, width=2.2, edge="#1c5a28")
        elif part == "prop":
            _ground(c, px, py, py + 306, "#b88a5a")
            c.line([(px + 3, py + 306), (px + 573, py + 306)], 3.4, "#6a4218")
            for s in (-1, 1):
                for a, b, far in ((14, 232, 92), (14, 236, 140), (14, 148, 206)):
                    path = smooth([(px + 300 + s * a, py + b), (px + 300 + s * far * 0.7, py + b + 34), (px + 300 + s * far, py + 356)])
                    c.line(path, 15, r_edge)
                    c.line(path, 9, root)
            c.solid(rounded(px + 276, py + 30, px + 324, py + 350, 10), "#8ac45a", depth=11, shadow=2, width=3, edge=LEAF_EDGE)
            for b in (62, 148, 236):
                c.solid(rounded(px + 268, py + b - 9, px + 332, py + b + 9, 8), "#a8d47a", depth=5, width=2.6, edge=LEAF_EDGE)
            _leaf(c, px + 330, py + 60, 200, 38, -4)
            _leaf(c, px + 270, py + 60, 170, 36, 186)
        else:
            _ground(c, px, py, py + 152, "#c8a478")
            c.line([(px + 3, py + 152), (px + 573, py + 152)], 3.4, "#7a5428")
            for k in range(11):
                off = k - 5
                path = smooth([(px + 300 + off * 5, py + 158), (px + 300 + off * 22, py + 240), (px + 300 + off * 36 + (8 if k % 2 else -8), py + 352 - 5 * abs(off))])
                c.line(path, 11, r_edge)
                c.line(path, 6.6, root)
            for t, far in ((-128, 150), (-108, 126), (-90, 134), (-70, 128), (-50, 152)):
                _leaf(c, px + 300, py + 148, far, 24, t)
            c.solid(rounded(px + 272, py + 132, px + 328, py + 168, 14), "#b8d88a", depth=7, width=2.8, edge=LEAF_EDGE)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q28: height of pores -------------------------------------------------------------------------------------------------
def make_pores_above_and_below(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f2f8fc")
    skin, s_edge = "#d8ecc0", "#4a7a2a"
    for part, (px, py) in zip(spec.parts, corners):
        x, top = px + 288, py + 176
        depth = {"level": 0, "raised": -48, "sunk": 48, "pit": 96}[part]
        hole = {"level": 34, "raised": 34, "sunk": 74, "pit": 114}[part]

        def cell(a, b, d, e):
            """One skin cell between two corners."""
            c.solid(rounded(min(a, d), b, max(a, d), e, 8), skin, depth=5, width=2.6, edge=s_edge)
        _ground(c, px, py, top + 40, "#eaf4dc")
        for row in range(3):
            for k in range(9):
                a, b = px + 44 + 62 * k + 28 * (row % 2), top + 78 + 56 * row
                if a > px + 546 or b > py + 362 or (depth > 0 and abs(a - x) < hole + 62 and b < top + depth + 80):
                    continue
                c.solid(blob(a, b, 27, 24, 0.07, k + row), "#8ac46a", depth=6, width=2.2, edge="#2f6a1c")
        for s in (-1, 1):
            n = round((272 - hole) / 56)
            wide = (272 - hole) / n
            for k in range(n):
                cell(x + s * (hole + wide * k), top, x + s * (hole + wide * (k + 1)), top + 48)
            c.line([(x + s * hole, top - 3), (x + s * 272, top - 3)], 7, "#c8a850")
            if part == "raised":
                c.solid([(x + s * 34, top + 47), (x + s * 76, top + 2), (x + s * 42, top - 36), (x + s * 26, top - 8)], skin, depth=4, width=2.6, edge=s_edge)
            elif depth > 0:
                for k in range(1, depth // 48):
                    cell(x + s * hole, top + 48 * k, x + s * (hole + 40), top + 48 * (k + 1))
                cell(x + s * (hole + (40 if part == "pit" else 26)), top + depth, x + s * (hole - 2), top + depth + 46)
                for k in range(2 if part == "pit" else 1):
                    cell(x + s * (hole - 2 - 39 * k), top + depth, x + s * (hole - 2 - 39 * (k + 1)), top + depth + 46)
            if part == "pit":
                for b, far in ((22, 60), (52, 74), (80, 52)):
                    c.line(smooth([(x + s * hole, top + b), (x + s * (hole - far * 0.5), top + b - 7), (x + s * (hole - far), top + b + 3)]), 4.4, "#8a7a54")
        for k in range(-7, 7):
            if k % 2:
                c.line([(x + 20 * k + 2, top + 22), (x + 20 * k + 20, top + 22)], 3.6, "#c0202c")
        for s in (-1, 1):
            c.solid(ellipse(x + s * 19, top + 22 + depth, 15, 20), "#5aa03a", depth=6, width=2.8, edge="#1c4a10")
        c.shape(ellipse(x, top + 22 + depth, 4.6, 14), "#1c2a14", depth=0)
    for k in range(3):
        c.line([(168 + 26 * k, 857), (184 + 26 * k, 857)], 4, "#c0202c")
    c.text(362, 857, "level of the skin", 25)
    for s in (-1, 1):
        c.solid(ellipse(560 + s * 12, 857, 10, 15), "#5aa03a", depth=4, width=2.4, edge="#1c4a10")
    c.text(680, 857, "guard cells", 25)
    c.solid(ellipse(850, 857, 18, 16), "#8ac46a", depth=4, width=2.2, edge="#2f6a1c")
    c.text(950, 857, "leaf cells", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
