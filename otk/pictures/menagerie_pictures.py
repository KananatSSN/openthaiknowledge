"""Four plant lines, four animal groups, where eggs lie, and what nitrogen waste costs in water.

Drawn with the illustration kit from ``otk.sets._support.menagerie_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.menagerie_diagrams import WASTES

from .illustration import INK, Canvas, ellipse, place, rounded, smooth
from .process_pictures import _letters, _panels

LEAF, LEAF_EDGE = "#6fb04a", "#2f5a1f"


def _eye(c: Canvas, x: float, y: float, r: float = 8) -> None:
    c.solid(ellipse(x, y, r, r), "#ffffff", depth=2, width=1.8, edge=INK)
    c.solid(ellipse(x, y, r * 0.52, r * 0.52), INK, depth=0, width=0.8)


def _soil(c: Canvas, px: float, y: float, colour: str = "#8a6440", edge: str = "#4a2f18") -> None:
    c.solid(rounded(px + 74, y, px + 562, y + 40, 14), colour, depth=0, width=2, edge=edge)


# ---- Q41: four lines of plants --------------------------------------------------
def make_four_plant_lines(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6faf0")
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 317
        if part == "fern":                                 # frond seen from below, dots of spore cases
            stalk = smooth([(px + 116, py + 340), (px + 214, py + 244), (px + 356, py + 146), (px + 524, py + 86)])
            for k in range(11):
                q = stalk[int((len(stalk) - 1) * (0.2 + 0.075 * k))]
                size = 1.18 - 0.078 * k
                for s in (-1, 1):
                    a = -33 + s * 72
                    c.solid(place(smooth([(0, -12), (46, -17), (92, 0), (46, 17), (0, 12)], True), *q, a, size), LEAF, depth=8, shadow=1, width=2.2, edge=LEAF_EDGE)
                    for j in range(3):
                        for t in (-1, 1):
                            d = place([(24 + 20 * j, t * 7)], *q, a, size)[0]
                            c.solid(ellipse(*d, 4.6 * size, 4.6 * size), "#a5642a", depth=1, width=1.1, edge="#5a2f0e")
            c.line(stalk, 11, LEAF_EDGE)
            c.tube(stalk, 6, "#8fc86a", depth=2)
        elif part == "horsetail":
            _soil(c, px, py + 328)
            for x, top, cone in ((176, 118, True), (300, 76, True), (430, 132, False)):
                joints = [py + 330 - (330 - top) * k / 7 for k in range(8)]
                for k in range(1, 7):                      # whorls of thin branches
                    if not cone or k < 5:
                        for s in (-1, 1):
                            for d in (0, 1, 2):
                                c.line(smooth([(px + x, joints[k]), (px + x + s * (24 + 5 * d), joints[k] - 6 - 8 * d), (px + x + s * (54 - 5 * k + 4 * d), joints[k] - 24 - 11 * d)]), 4, "#4f8f3a")
                c.line([(px + x, joints[0]), (px + x, joints[-1])], 17, LEAF_EDGE)
                c.tube([(px + x, joints[0]), (px + x, joints[-1])], 12, "#9fd07a", depth=4)
                for y in joints[1:-1]:
                    c.line([(px + x - 9, y), (px + x + 9, y)], 5, "#3a2a14")
                if cone:
                    c.solid(ellipse(px + x, joints[-1] - 14, 20, 37), "#d9a86a", depth=11, shadow=2, width=2.8, edge="#6a4014")
                    for j in range(4):
                        for i in range(3):
                            c.solid(ellipse(px + x - 11 + 11 * i, joints[-1] - 37 + 15 * j, 4.4, 4.4), "#8a5a24", depth=1, width=1)
        elif part == "cycad":
            _soil(c, px, py + 334)
            for k in range(13):                            # crown of stiff feather leaves
                a = math.radians(-176 + 14.3 * k)
                tip = (cx + 208 * math.cos(a), py + 196 + 138 * math.sin(a) + 34 * abs(math.cos(a)) ** 2)
                rib = smooth([(cx, py + 214), ((cx + tip[0]) / 2, (py + 200 + tip[1]) / 2 - 26), tip])
                for j in range(4, len(rib) - 1, 2):
                    d = math.atan2(rib[j + 1][1] - rib[j][1], rib[j + 1][0] - rib[j][0])
                    for s in (-1, 1):
                        c.line([rib[j], (rib[j][0] + 24 * math.cos(d + s * 0.95), rib[j][1] + 24 * math.sin(d + s * 0.95))], 4.2, ("#3f8a3a", "#5aa84a")[k % 2])
                c.line(rib, 4, LEAF_EDGE)
            c.solid(rounded(cx - 42, py + 214, cx + 42, py + 342, 16), "#8a6a4a", depth=20, shadow=3, width=3, edge="#3f2a14")
            for r in range(5):
                for k in range(4):
                    c.solid(ellipse(cx - 30 + 20 * k + (5 if r % 2 else -2), py + 234 + 24 * r, 9, 7), "#a5845e", depth=2, width=1.4, edge="#4a321a")
            c.solid(smooth([(cx, py + 78), (cx + 34, py + 118), (cx + 32, py + 188), (cx, py + 226), (cx - 32, py + 188), (cx - 34, py + 118)], True), "#e8b04a", depth=18, shadow=3, width=3, edge="#7a4f0e")
            for r in range(7):
                for k in range(4):
                    x = cx - 24 + 16 * k + (4 if r % 2 else -4)
                    if abs(x - cx) < 30 - 5 * max(0, abs(r - 3) - 1):
                        c.solid(ellipse(x, py + 104 + 17 * r, 7, 6), "#c9862a", depth=2, width=1.3, edge="#7a4f0e")
        else:                                              # branch with whole and cut fruit
            c.line(smooth([(px + 92, py + 70), (px + 240, py + 92), (px + 420, py + 72), (px + 552, py + 96)]), 21, "#4a2f18")
            c.tube(smooth([(px + 92, py + 70), (px + 240, py + 92), (px + 420, py + 72), (px + 552, py + 96)]), 14, "#8a6440", depth=4)
            for x, y, a in ((140, 104, 74), (300, 58, -26), (388, 108, 108), (516, 124, 62)):
                c.solid(place(smooth([(0, 0), (34, -25), (92, 0), (34, 25)], True), px + x, py + y, a), LEAF, depth=10, shadow=2, width=2.6, edge=LEAF_EDGE)
                c.line(place([(4, 0), (84, 0)], px + x, py + y, a), 2.6, LEAF_EDGE)
            for x in (244, 442):
                c.line([(px + x, py + 90), (px + x, py + 162)], 10, "#4a2f18")
            c.solid(ellipse(px + 244, py + 246, 87, 85), "#7a2f54", depth=34, shadow=5, width=3.6, edge="#3a0f24")
            for k in range(4):
                a = math.radians(-150 + 40 * k)
                c.solid(ellipse(px + 244 + 34 * math.cos(a), py + 172 + 13 * math.sin(a), 24, 13), "#8fb84a", depth=6, width=2.2, edge="#3f5a14")
            c.solid(ellipse(px + 442, py + 246, 87, 85), "#7a2f54", depth=8, shadow=5, width=3.6, edge="#3a0f24")
            c.solid(ellipse(px + 442, py + 246, 66, 64), "#d08aa0", depth=5, width=2, edge="#7a2f54")
            for k in range(6):
                a = math.radians(60 * k)
                c.solid(place(smooth([(-27, 0), (-6, -21), (26, -15), (26, 15), (-6, 21)], True), px + 442 + 34 * math.cos(a), py + 246 + 34 * math.sin(a), 60 * k), "#fffdf6", depth=9, width=2, edge="#b9a58a")
            for k in (0, 2, 4):
                a = math.radians(60 * k)
                c.solid(place(ellipse(0, 0, 13, 8), px + 442 + 38 * math.cos(a), py + 246 + 38 * math.sin(a), 60 * k), "#6a4424", depth=4, width=1.8, edge="#2f1c0a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q42: marks of four animal groups ---------------------------------------------
def make_phylum_marks(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef6fa")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 317, py + 200
        if part == "mollusc":                              # snail
            c.solid(smooth([(px + 90, py + 326), (px + 176, py + 288), (px + 330, py + 272), (px + 420, py + 250), (px + 446, py + 184), (px + 492, py + 158), (px + 540, py + 188), (px + 538, py + 252), (px + 500, py + 316), (px + 420, py + 340), (px + 220, py + 344)], True), "#d9b88a", depth=26, shadow=4, width=3.6, edge="#6a4a1e")
            for x, dx in ((482, -14), (516, 16)):
                c.line(smooth([(px + x, py + 172), (px + x + dx * 0.4, py + 128), (px + x + dx, py + 92)]), 12, "#6a4a1e")
                c.line(smooth([(px + x, py + 172), (px + x + dx * 0.4, py + 128), (px + x + dx, py + 92)]), 7, "#d9b88a")
                c.solid(ellipse(px + x + dx, py + 88, 9, 9), INK, depth=3, width=1.4)
            c.solid(smooth([(px + 176, py + 290), (px + 280, py + 304), (px + 400, py + 286), (px + 420, py + 248), (px + 300, py + 262)], True), "#f0a08a", depth=7, width=2.6, edge="#8a3f2a")
            c.solid(ellipse(px + 278, py + 180, 126, 116), "#b9683a", depth=40, shadow=5, width=4, edge="#4a220c")
            spiral = [(px + 272 + (104 - 0.112 * t) * math.cos(math.radians(t + 40)), py + 184 + (96 - 0.104 * t) * math.sin(math.radians(t + 40))) for t in range(0, 900, 10)]
            c.line(spiral, 10, "#6a3414")
            c.line(spiral, 4, "#e0a070")
        elif part == "roundworm":                          # whole, with gut and muscle showing
            spine = smooth([(px + 100, py + 250), (px + 170, py + 124), (px + 284, py + 128), (px + 346, py + 252), (px + 452, py + 284), (px + 540, py + 146)])
            n = len(spine)
            left, right = [], []
            for k in range(n):
                a, b = spine[max(0, k - 1)], spine[min(n - 1, k + 1)]
                d = math.hypot(b[0] - a[0], b[1] - a[1])
                w = 30 * math.sin(math.pi * k / (n - 1)) ** 0.55
                nx, ny = -(b[1] - a[1]) / d * w, (b[0] - a[0]) / d * w
                left.append((spine[k][0] + nx, spine[k][1] + ny))
                right.append((spine[k][0] - nx, spine[k][1] - ny))
            c.solid(left + right[::-1], "#f2d0b8", depth=22, shadow=5, width=3.6, edge="#8a5a3a")
            c.line(spine[4:-4], 13, "#a5643a")
            c.line(spine[4:-4], 7, "#e0a070")
        elif part == "cnidarian":                          # hydra-like, one opening ringed by arms
            _soil(c, px, py + 338, "#a58a6a", "#6a5034")
            for k in range(8):
                a = -164 + 21.2 * k
                x, y = cx + 34 * math.cos(math.radians(a)), py + 150 + 12 * math.sin(math.radians(a))
                arm = smooth([(x, y), (x + 74 * math.cos(math.radians(a)), y - 28 + 46 * math.sin(math.radians(a))), (x + 132 * math.cos(math.radians(a)) + 12, y + 8 + 78 * math.sin(math.radians(a))), (x + 178 * math.cos(math.radians(a)), y - 12 + 86 * math.sin(math.radians(a)))])
                c.line(arm, 16, "#7a2f5a")
                c.line(arm, 10, "#e88ab8")
                for j in range(8, len(arm), 6):
                    c.solid(ellipse(*arm[j], 6, 6), "#ffd84a", depth=2, width=1.6, edge="#7a5a0a")
            c.solid(smooth([(cx - 46, py + 160), (cx - 38, py + 250), (cx - 60, py + 342), (cx + 60, py + 342), (cx + 38, py + 250), (cx + 46, py + 160), (cx, py + 144)], True), "#e88ab8", depth=24, shadow=4, width=3.6, edge="#7a2f5a")
            c.solid(smooth([(cx - 20, py + 162), (cx - 14, py + 240), (cx - 16, py + 314), (cx + 16, py + 314), (cx + 14, py + 240), (cx + 20, py + 162)], True), "#fbe3ef", depth=4, width=2.2, edge="#a54f7e")
            c.solid(ellipse(cx, py + 160, 26, 10), "#7a2f5a", depth=0, width=2)
        else:                                              # sea urchin
            for k in range(44):
                a = math.radians(360 * k / 44)
                r = 164 if k % 2 else 142
                c.line([(cx + 82 * math.cos(a), cy + 72 * math.sin(a)), (cx + r * math.cos(a), cy + r * 0.92 * math.sin(a))], 6, "#3a1f4a")
                c.line([(cx + 82 * math.cos(a), cy + 72 * math.sin(a)), (cx + r * math.cos(a), cy + r * 0.92 * math.sin(a))], 3, "#9a6ab8")
            for k in range(10):
                a = math.radians(36 * k + 12)
                foot = smooth([(cx + 88 * math.cos(a), cy + 78 * math.sin(a)), (cx + 130 * math.cos(a + 0.07), cy + 116 * math.sin(a + 0.07)), (cx + 176 * math.cos(a - 0.03), cy + 160 * math.sin(a - 0.03))])
                c.line(foot, 7, "#8a4a1e")
                c.line(foot, 4, "#f6c08a")
                c.solid(ellipse(*foot[-1], 7.5, 7.5), "#f6c08a", depth=2, width=1.8, edge="#8a4a1e")
            c.solid(ellipse(cx, cy, 102, 90), "#8a5aa8", depth=36, shadow=4, width=3.6, edge="#3a1f4a")
            for k in range(5):
                a = math.radians(72 * k - 90)
                for j in range(1, 6):
                    for s in (-1, 1):
                        c.solid(ellipse(cx + 16 * j * math.cos(a + s * 0.17), cy + 14 * j * math.sin(a + s * 0.17), 4, 4), "#f0dcf8", depth=1, width=1, edge="#3a1f4a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q43: who lays eggs where --------------------------------------------------------
def _egg(c: Canvas, x: float, y: float, rx: float = 20, ry: float = 26, tone: str = "#fdf6ea", a: float = 0) -> None:
    c.solid(place(ellipse(0, 0, rx, ry), x, y, a), tone, depth=rx * 0.5, shadow=2, width=2.2, edge="#a5906a")


def make_who_lays_where(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7f8f1")
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 317
        if part == "platypus":
            c.solid(rounded(px + 74, py + 66, px + 562, py + 372, 20), "#9a7048", depth=0, width=2.4, edge="#4a2f18")
            c.solid(smooth([(px + 98, py + 246), (px + 130, py + 148), (px + 300, py + 112), (px + 480, py + 136), (px + 542, py + 234), (px + 500, py + 330), (px + 300, py + 350), (px + 140, py + 330)], True), "#5a3c22", depth=0, width=2, edge="#3a2412")
            c.solid(smooth([(px + 398, py + 224), (px + 470, py + 198), (px + 524, py + 222), (px + 512, py + 262), (px + 444, py + 276), (px + 396, py + 262)], True), "#7a4f2a", depth=13, width=3, edge="#2f1a0a")
            for k in range(4):
                c.line([(px + 420 + 26 * k, py + 216 - 3 * k), (px + 414 + 26 * k, py + 264)], 2.4, "#4a2c12")
            c.solid(smooth([(px + 186, py + 212), (px + 246, py + 168), (px + 348, py + 162), (px + 424, py + 216), (px + 410, py + 284), (px + 318, py + 306), (px + 216, py + 288), (px + 172, py + 250)], True), "#8f5f34", depth=32, shadow=4, width=3.4, edge="#3a200c")
            for k in range(40):                            # fur
                x, y = px + 206 + 5.0 * k, py + 194 + 74 * ((k * 0.382) % 1)
                c.line([(x, y), (x + 9, y + 5)], 2.4, "#5a3414")
            c.solid(smooth([(px + 188, py + 212), (px + 140, py + 218), (px + 106, py + 240), (px + 112, py + 262), (px + 150, py + 264), (px + 192, py + 254)], True), "#4a5058", depth=9, width=3, edge="#1c2126")
            _eye(c, px + 214, py + 214, 7)
            for x in (238, 366):
                c.solid(smooth([(px + x, py + 288), (px + x - 34, py + 318), (px + x + 4, py + 324), (px + x + 26, py + 300)], True), "#4a5058", depth=6, width=2.6, edge="#1c2126")
            _egg(c, px + 300, py + 318, 17, 21)
            _egg(c, px + 334, py + 320, 17, 21)
        elif part == "bird":
            c.line(smooth([(px + 80, py + 336), (px + 260, py + 322), (px + 556, py + 344)]), 24, "#4a2f18")
            c.tube(smooth([(px + 80, py + 336), (px + 260, py + 322), (px + 556, py + 344)]), 17, "#8a6440", depth=5)
            c.solid(smooth([(cx + 70, py + 190), (cx + 214, py + 150), (cx + 226, py + 184), (cx + 116, py + 236)], True), "#2f6fa0", depth=9, width=3, edge="#123a5a")
            c.solid(smooth([(cx - 120, py + 176), (cx - 76, py + 114), (cx + 10, py + 134), (cx + 112, py + 178), (cx + 90, py + 246), (cx - 10, py + 266), (cx - 96, py + 236)], True), "#4f9fd0", depth=28, shadow=4, width=3.4, edge="#123a5a")
            c.solid(ellipse(cx - 104, py + 130, 44, 41), "#4f9fd0", depth=17, width=3.2, edge="#123a5a")
            c.solid([(cx - 144, py + 118), (cx - 190, py + 136), (cx - 142, py + 148)], "#f0a82a", depth=6, width=2.6, edge="#7a4f0a")
            _eye(c, cx - 116, py + 122, 8)
            for r in range(3):
                for k in range(4 - r):
                    c.solid(place(smooth([(-6, -12), (30, -12), (48, 0), (30, 12), (-6, 12)], True), cx - 38 + 36 * k + 12 * r, py + 176 + 20 * r, 14), ("#3a86b8", "#2f6fa0", "#24587f")[r], depth=5, width=2, edge="#123a5a")
            for k in range(3):
                _egg(c, cx - 48 + 48 * k, py + 262, 21, 26, "#d8ecf4")
            c.solid(smooth([(cx - 146, py + 262), (cx, py + 284), (cx + 146, py + 262), (cx + 108, py + 338), (cx, py + 352), (cx - 108, py + 338)], True), "#b98a4a", depth=14, shadow=3, width=3, edge="#5a3a14")
            for k in range(18):
                x = cx - 116 + 13.6 * k
                c.line([(x - 16, py + 290 + 11 * (k % 4)), (x + 18, py + 300 + 9 * ((k + 2) % 4))], 3, "#7a5420")
        elif part == "turtle":
            c.solid(rounded(px + 74, py + 214, px + 562, py + 374, 18), "#f0d9a0", depth=0, width=2.4, edge="#b9964a")
            c.solid(smooth([(px + 392, py + 218), (px + 410, py + 312), (px + 456, py + 352), (px + 510, py + 318), (px + 528, py + 218)]) + [(px + 528, py + 215), (px + 392, py + 215)], "#c9a860", depth=0, width=2, edge="#a5823a")
            for x, y in ((434, 304), (474, 306), (454, 330), (420, 272), (456, 276), (494, 278)):
                _egg(c, px + x, py + y, 18, 18)
            for pts in (((160, 214), (118, 240), (92, 252), (150, 252), (196, 228)), ((330, 218), (388, 238), (412, 224), (382, 196), (338, 192))):
                c.solid(smooth([(px + x, py + y) for x, y in pts], True), "#7a9a5a", depth=8, width=3, edge="#2f4a1f")
            c.solid(smooth([(px + 148, py + 186), (px + 106, py + 160), (px + 82, py + 178), (px + 90, py + 204), (px + 144, py + 212)], True), "#7a9a5a", depth=10, width=3, edge="#2f4a1f")
            _eye(c, px + 106, py + 178, 6)
            c.solid(smooth([(px + 136, py + 214), (px + 162, py + 138), (px + 248, py + 98), (px + 336, py + 138), (px + 368, py + 214), (px + 250, py + 230)], True), "#8a6a3a", depth=30, shadow=4, width=3.6, edge="#3f2a0e")
            for x, y, r in ((196, 172, 24), (252, 146, 27), (308, 172, 24), (224, 204, 18), (282, 204, 18)):
                c.solid([(px + x + r * math.cos(math.radians(60 * k)), py + y + r * 0.8 * math.sin(math.radians(60 * k))) for k in range(6)], "#a5844a", depth=5, width=2.6, edge="#3f2a0e")
        else:
            c.solid(rounded(px + 74, py + 196, px + 562, py + 374, 18), "#a8d8ea", depth=0, width=2.4, edge="#4f8fae")
            for k in range(14):                            # clump of jelly eggs
                x, y = px + 364 + 34 * (k % 5) + 17 * (k // 5 % 2), py + 262 + 32 * (k // 5)
                c.solid(ellipse(x, y, 20, 20), "#e6f6fb", depth=5, width=2, edge="#5fa0bc")
                c.solid(ellipse(x, y, 7, 7), "#1c2430", depth=2, width=1)
            c.solid(ellipse(px + 214, py + 292, 126, 30), "#5fa84a", depth=8, shadow=3, width=3, edge="#2f5a1f")
            c.solid(smooth([(px + 262, py + 276), (px + 326, py + 246), (px + 336, py + 214), (px + 290, py + 222), (px + 246, py + 246)], True), "#8ab84a", depth=10, width=3, edge="#2f5a14")
            c.solid(smooth([(px + 114, py + 196), (px + 142, py + 158), (px + 206, py + 162), (px + 284, py + 218), (px + 282, py + 274), (px + 196, py + 286), (px + 142, py + 266), (px + 112, py + 226)], True), "#8ab84a", depth=26, shadow=3, width=3.4, edge="#2f5a14")
            c.solid(ellipse(px + 160, py + 158, 21, 20), "#8ab84a", depth=8, width=3, edge="#2f5a14")
            _eye(c, px + 158, py + 155, 11)
            c.line(smooth([(px + 116, py + 218), (px + 148, py + 228), (px + 182, py + 214)]), 3.6, "#2f5a14")
            c.line(smooth([(px + 172, py + 262), (px + 158, py + 288), (px + 132, py + 292)]), 15, "#2f5a14")
            c.line(smooth([(px + 172, py + 262), (px + 158, py + 288), (px + 132, py + 292)]), 9, "#8ab84a")
            for x, y in ((214, 196), (240, 226), (204, 236)):
                c.solid(ellipse(px + x, py + y, 9, 7), "#5a8a2a", depth=2, width=1.4, edge="#2f5a14")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q44: nitrogen waste and water ------------------------------------------------------
def _drop(c: Canvas, x: float, y: float, on: bool) -> None:
    pts = smooth([(x, y - 21), (x + 14, y + 5), (x, y + 18), (x - 14, y + 5)], True)
    c.solid(pts, "#5fb0e8" if on else "#eef2f6", depth=6 if on else 0, width=2, edge="#1f5a8a" if on else "#c9d2db")


def make_waste_and_water(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8f8f4")
    for part, (px, py) in zip(spec.parts, corners):
        waste, drops = WASTES[part]
        x, y = px + 212, py + 176
        if part == "fish":
            c.solid(smooth([(x + 88, y), (x + 138, y - 54), (x + 128, y), (x + 138, y + 54)], True), "#e08a3a", depth=7, shadow=2, width=3, edge="#7a3f0a")
            c.solid(smooth([(x - 14, y - 46), (x + 20, y - 82), (x + 56, y - 38)], True), "#e08a3a", depth=6, width=2.8, edge="#7a3f0a")
            c.solid(smooth([(x - 128, y + 4), (x - 70, y - 44), (x + 10, y - 54), (x + 104, y), (x + 10, y + 56), (x - 70, y + 48)], True), "#f6b05a", depth=26, shadow=4, width=3.4, edge="#7a3f0a")
            c.line(smooth([(x - 62, y - 34), (x - 46, y + 2), (x - 62, y + 36)]), 4, "#7a3f0a")
            _eye(c, x - 92, y - 10, 9)
        elif part == "frog":
            c.solid(smooth([(x + 34, y + 40), (x + 108, y + 22), (x + 98, y - 30), (x + 48, y - 14)], True), "#8ab84a", depth=10, width=3, edge="#2f5a14")
            c.solid(smooth([(x - 104, y - 24), (x - 72, y - 66), (x + 0, y - 60), (x + 84, y + 2), (x + 76, y + 62), (x - 10, y + 70), (x - 70, y + 50), (x - 106, y + 8)], True), "#8ab84a", depth=26, shadow=4, width=3.4, edge="#2f5a14")
            c.solid(ellipse(x - 56, y - 66, 22, 21), "#8ab84a", depth=8, width=3, edge="#2f5a14")
            _eye(c, x - 58, y - 69, 11)
            c.line(smooth([(x - 102, y - 2), (x - 70, y + 8), (x - 36, y - 6)]), 3.6, "#2f5a14")
            for a in ((-40, 52), (56, 62)):
                c.line(smooth([(x + a[0], y + a[1]), (x + a[0] - 18, y + a[1] + 26), (x + a[0] - 50, y + a[1] + 28)]), 15, "#2f5a14")
                c.line(smooth([(x + a[0], y + a[1]), (x + a[0] - 18, y + a[1] + 26), (x + a[0] - 50, y + a[1] + 28)]), 9, "#8ab84a")
        elif part == "desert_rat":
            c.line(smooth([(x + 66, y + 58), (x + 120, y + 82), (x + 136, y + 22), (x + 118, y - 62)]), 8, "#7a5424")
            c.solid(ellipse(x + 117, y - 74, 13, 21), "#5a3a14", depth=5, width=2.2, edge="#2f1c0a")
            c.solid(smooth([(x - 64, y - 14), (x - 14, y - 44), (x + 58, y - 20), (x + 84, y + 40), (x + 50, y + 82), (x - 34, y + 84), (x - 66, y + 36)], True), "#dcb27a", depth=26, shadow=4, width=3.4, edge="#6a4414")
            c.solid(smooth([(x - 118, y - 28), (x - 84, y - 66), (x - 38, y - 60), (x - 22, y - 22), (x - 58, y + 8), (x - 104, y - 6)], True), "#dcb27a", depth=16, width=3.2, edge="#6a4414")
            for dx in (-60, -34):
                c.solid(ellipse(x + dx, y - 70, 14, 21), "#eccca0", depth=5, width=2.8, edge="#6a4414")
            _eye(c, x - 82, y - 36, 9)
            c.solid(ellipse(x - 119, y - 24, 5, 5), "#5a2a24", depth=1, width=1.2)
            c.line(smooth([(x + 42, y + 70), (x + 56, y + 96), (x - 24, y + 98)]), 17, "#6a4414")
            c.line(smooth([(x + 42, y + 70), (x + 56, y + 96), (x - 24, y + 98)]), 11, "#eccca0")
            c.line(smooth([(x - 52, y + 20), (x - 74, y + 32), (x - 88, y + 22)]), 9, "#6a4414")
        else:
            c.solid(smooth([(x + 58, y - 10), (x + 142, y - 34), (x + 138, y - 2), (x + 74, y + 40)], True), "#b04a3a", depth=8, width=3, edge="#4a140c")
            for dx in (-10, 18):
                c.line([(x + dx, y + 60), (x + dx, y + 100), (x + dx - 14, y + 102)], 5, "#c98a1a")
            c.solid(smooth([(x - 80, y - 10), (x - 40, y - 48), (x + 30, y - 32), (x + 84, y + 2), (x + 56, y + 56), (x - 10, y + 70), (x - 66, y + 40)], True), "#d96a54", depth=26, shadow=4, width=3.4, edge="#4a140c")
            c.solid(ellipse(x - 70, y - 46, 36, 34), "#d96a54", depth=13, width=3.2, edge="#4a140c")
            c.solid([(x - 102, y - 56), (x - 138, y - 42), (x - 100, y - 32)], "#f0b43a", depth=5, width=2.4, edge="#7a5010")
            _eye(c, x - 80, y - 52, 8)
            c.solid(place(smooth([(-40, -20), (30, -22), (66, 0), (30, 20), (-40, 18)], True), x + 12, y + 10, 12), "#b04a3a", depth=8, width=2.6, edge="#4a140c")
        c.text(px + 212, py + 330, waste, 28)
        for k in range(10):
            _drop(c, px + 402 + 56 * (k % 3), py + 82 + 68 * (k // 3), k < drops)
    _drop(c, 372, 857, True)
    c.text(640, 857, "water lost with the same nitrogen", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
