"""Where the notochord lies, four leaf traps, a salmon's round trip and Mendel's pea bench.

Drawn with the illustration kit from ``otk.sets._support.trapline_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, place, rounded, smooth
from .process_pictures import _letters, _panels

GREEN, LEAF_EDGE = "#7ab85a", "#2a5a1f"


# ---- Q71: where the rod lies -----------------------------------------------------------------------
def make_where_the_rod_lies(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f3f9fb")
    rod, rim, flesh = "#8a3fc8", "#5a4a3a", "#f4dcc4"

    def bar(pts, wide=11):
        c.line(pts, wide + 5, "#3f1460")
        c.line(pts, wide, rod)
    for part, (px, py) in zip(spec.parts, corners):
        if part == "lancelet":
            c.solid(smooth([(px + 84, py + 206), (px + 180, py + 150), (px + 330, py + 138), (px + 470, py + 164), (px + 562, py + 200), (px + 470, py + 238), (px + 330, py + 268), (px + 180, py + 258)], True), flesh, depth=14, shadow=4, width=3, edge=rim)
            for k in range(13):
                x = px + 170 + 27 * k
                c.line([(x, py + 164 + abs(k - 6)), (x + 14, py + 194), (x, py + 226 - abs(k - 6))], 2.4, "#c09a78")
            bar(smooth([(px + 100, py + 200), (px + 330, py + 192), (px + 546, py + 200)]))
            for k in range(7):
                c.line([(px + 92, py + 212), (px + 82 + 5 * k, py + 236 + (k % 2) * 6)], 2.4, rim)
        elif part == "squirt":
            c.solid(smooth([(px + 104, py + 206), (px + 132, py + 144), (px + 206, py + 134), (px + 270, py + 172), (px + 400, py + 184), (px + 556, py + 204), (px + 400, py + 226), (px + 270, py + 240), (px + 206, py + 276), (px + 132, py + 266)], True), "#dcecd4", depth=14, shadow=4, width=3, edge=rim)
            c.solid(ellipse(px + 178, py + 206, 39, 44), "#f4e8b0", depth=8, width=2.4, edge=rim)
            c.solid(ellipse(px + 202, py + 158, 8, 8), "#202830", depth=1, width=1, edge="#101418")
            bar(smooth([(px + 256, py + 206), (px + 390, py + 205), (px + 530, py + 204)]))
            for y in (186, 206, 226):
                c.line([(px + 106, py + y), (px + 82, py + 206 + (y - 206) * 1.5)], 6, rim)
        elif part == "lamprey":
            c.solid(smooth([(px + 84, py + 214), (px + 108, py + 166), (px + 200, py + 150), (px + 340, py + 152), (px + 460, py + 176), (px + 560, py + 186), (px + 556, py + 222), (px + 460, py + 238), (px + 340, py + 260), (px + 200, py + 262), (px + 112, py + 254)], True), "#c8ccb0", depth=16, shadow=4, width=3, edge=rim)
            c.solid(smooth([(px + 360, py + 152), (px + 420, py + 114), (px + 500, py + 140), (px + 530, py + 180), (px + 450, py + 172)], True), "#aeb498", depth=5, width=2.4, edge=rim)
            c.solid(ellipse(px + 146, py + 186, 10, 10), "#202830", depth=2, width=2, edge="#101418")
            for k in range(7):
                c.solid(ellipse(px + 178 + 21 * k, py + 214, 5, 7), "#4a4a3a", depth=1, width=1.4, edge="#26261c")
            bar(smooth([(px + 168, py + 188), (px + 340, py + 188), (px + 520, py + 202)]))
            for k in range(13):
                x = px + 190 + 25 * k
                y = py + 178 + max(0, k - 6) * 1.9
                c.line([(x - 6, y - 3), (x, y - 16), (x + 6, y - 3)], 4, "#f8f4e8")
        else:
            for k in range(4):
                y = py + 74 + 88 * k
                c.solid(rounded(px + 204, y - 33, px + 364, y + 33, 12), "#f0e4c4", depth=14, shadow=2, width=3, edge="#7a6438")
                c.solid(smooth([(px + 364, y - 16), (px + 424, y - 8), (px + 482, y + 22), (px + 424, y + 20), (px + 364, y + 16)], True), "#f0e4c4", depth=7, width=2.6, edge="#7a6438")
                if k < 3:
                    c.solid(rounded(px + 208, y + 33, px + 360, y + 55, 9), "#a8cce0", depth=4, width=2.2, edge="#2f5a74")
                    c.solid(ellipse(px + 284, y + 44, 25, 8), rod, depth=2, width=2.2, edge="#3f1460")
            c.text(px + 126, py + 118, "disc", 23)
            c.line([(px + 156, py + 118), (px + 206, py + 118)], 2.4, INK)
    c.line([(430, 857), (486, 857)], 16, "#3f1460")
    c.line([(431, 857), (485, 857)], 11, rod)
    c.text(576, 857, "notochord", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q77: leaf traps ---------------------------------------------------------------------------------------
def make_four_leaf_traps(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f5faf3")

    def fly(x, y, k=1.0, turn=0.0):
        for s in (-1, 1):
            c.solid(place(ellipse(-4 * k, 13 * k * s, 17 * k, 8 * k), x, y, turn), "#e4eef6", depth=1, width=1.6, edge="#5a6a78")
        c.solid(place(ellipse(0, 0, 17 * k, 8 * k), x, y, turn), "#3a4048", depth=3, width=1.6, edge="#14181c")
        c.solid(place(ellipse(0, 0, 6 * k, 6 * k), *place([(18 * k, 0)], x, y, turn)[0], turn), "#b03a2a", depth=2, width=1.4, edge="#14181c")
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 318
        if part == "pitcher":
            c.solid(smooth([(cx - 72, py + 122), (cx - 66, py + 220), (cx - 48, py + 320), (cx, py + 368), (cx + 48, py + 320), (cx + 66, py + 220), (cx + 72, py + 122)]), "#a8c04a", depth=22, shadow=4, width=3.2, edge="#3f4a10")
            c.solid(smooth([(cx - 50, py + 240), (cx - 38, py + 316), (cx, py + 348), (cx + 38, py + 316), (cx + 50, py + 240)]), "#d8b84a", depth=8, width=2.2, edge="#6a5208")
            c.solid(ellipse(cx, py + 242, 50, 9), "#ecd88a", depth=2, width=2, edge="#6a5208")
            c.solid(ellipse(cx, py + 122, 74, 21), "#c0404a", depth=7, width=3, edge="#5a1018")
            c.solid(ellipse(cx, py + 124, 53, 12), "#4a2a18", depth=2, width=2, edge="#2a1408")
            c.solid(smooth([(cx + 62, py + 116), (cx + 74, py + 70), (cx + 20, py + 40), (cx - 58, py + 40), (cx - 78, py + 58), (cx - 10, py + 82)], True), "#a8c04a", depth=9, shadow=2, width=3, edge="#3f4a10")
            for x, y in ((-34, 180), (30, 196), (-8, 210)):
                c.solid(ellipse(cx + x, py + y, 6, 10), "#b03a4a", depth=0, width=1, edge="#b03a4a")
            fly(cx + 12, py + 290, 0.9, 200)
            fly(cx - 130, py + 100, 1.0, 12)
        elif part == "snap":
            c.solid([(cx - 21, py + 372), (cx - 34, py + 316), (cx - 13, py + 262), (cx + 13, py + 262), (cx + 34, py + 316), (cx + 21, py + 372)], GREEN, depth=8, width=2.8, edge=LEAF_EDGE)
            for s in (-1, 1):
                lobe = smooth([(cx, py + 262), (cx + 62 * s, py + 240), (cx + 132 * s, py + 176), (cx + 152 * s, py + 96), (cx + 98 * s, py + 112), (cx + 36 * s, py + 178)], True)
                c.solid(lobe, "#e0606a", depth=15, shadow=3, width=3.2, edge="#4a6a1f")
                for k in range(8):
                    t = k / 7
                    x, y = cx + s * (150 - 118 * t), py + 98 + 88 * t - 22 * math.sin(math.pi * t) * 0.4
                    c.line([(x, y), (x - s * (26 - 7 * t), y - 38 + 8 * t)], 5, "#7a9a3a")
                for a, b in ((62, 208), (88, 176), (100, 208)):
                    c.line([(cx + a * s, py + b), (cx + (a - 7) * s, py + b - 21)], 3, "#5a1018")
            fly(cx + 4, py + 128, 1.15, 78)
        elif part == "sticky":
            c.line(smooth([(cx - 8, py + 372), (cx - 6, py + 320), (cx, py + 276)]), 15, LEAF_EDGE)
            c.line(smooth([(cx - 8, py + 372), (cx - 6, py + 320), (cx, py + 276)]), 9, GREEN)
            for k in range(26):
                a = math.tau * k / 26
                r = 138 + 11 * (k % 2)
                x, y = cx + r * math.cos(a), py + 196 + r * math.sin(a)
                c.line([(cx + 82 * math.cos(a), py + 196 + 82 * math.sin(a)), (x, y)], 4, "#b03a4a")
                c.solid(ellipse(x, y, 9.6, 9.6), "#f4a0b4", depth=4, width=1.8, edge="#8a1f3a")
            c.solid(ellipse(cx, py + 196, 94, 94), "#9ac05a", depth=18, shadow=3, width=3, edge="#4a5a10")
            for k in range(21):
                r, a = 80 * math.sqrt((k + 0.5) / 21), k * 2.39996
                c.solid(ellipse(cx + r * math.cos(a), py + 196 + r * math.sin(a), 7, 7), "#e8708a", depth=3, width=1.6, edge="#8a1f3a")
            fly(cx + 14, py + 190, 1.4, 24)
        else:
            c.solid([(px + 80, py + 40), (px + 560, py + 40), (px + 560, py + 374), (px + 80, py + 374)], "#d4ecf8", depth=0, width=1.8, edge="#8ab8d0")
            stem = smooth([(px + 84, py + 92), (px + 240, py + 80), (px + 400, py + 90), (px + 556, py + 78)])
            c.line(stem, 11, LEAF_EDGE)
            c.line(stem, 6, GREEN)
            for x in (130, 190, 460, 516):
                for a in (-24, -8, 8, 24):
                    c.line([(px + x, py + 86), (px + x + a, py + 134)], 3, "#4a8a3a")
            c.line([(cx + 24, py + 86), (cx + 30, py + 140)], 8, LEAF_EDGE)
            c.solid(smooth([(cx - 78, py + 232), (cx - 58, py + 160), (cx + 20, py + 132), (cx + 104, py + 164), (cx + 134, py + 240), (cx + 96, py + 316), (cx + 14, py + 340), (cx - 56, py + 306)], True), "#c4d88a", depth=20, shadow=3, width=3.4, edge="#4a5a10")
            c.solid(smooth([(cx - 56, py + 232), (cx - 40, py + 178), (cx + 20, py + 154), (cx + 90, py + 180), (cx + 112, py + 240), (cx + 80, py + 298), (cx + 14, py + 318), (cx - 38, py + 288)], True), "#eef8fc", depth=6, width=2, edge="#4a5a10")
            c.solid([(cx - 82, py + 212), (cx - 50, py + 212), (cx - 50, py + 254), (cx - 82, py + 254)], "#eef8fc", depth=0, width=0.6, edge="#eef8fc")
            c.line(smooth([(cx - 66, py + 208), (cx - 34, py + 214), (cx - 14, py + 236)]), 7, "#7a8a2a")
            for s in (-1, 1):
                c.line(smooth([(cx - 72, py + 232 + 27 * s), (cx - 110, py + 232 + 52 * s), (cx - 140, py + 232 + 46 * s)]), 3.6, "#4a5a10")
            c.arrow([(cx - 196, py + 234), (cx - 100, py + 234)], 7, "#2f86c8", 24)
            c.solid(ellipse(cx + 34, py + 246, 23, 17), "#e8a05a", depth=5, width=2.2, edge="#6a3408")
            c.solid(ellipse(cx + 18, py + 240, 4, 4), INK, depth=0, width=1, edge=INK)
            for a in (-1, 1):
                c.line(smooth([(cx + 16, py + 246 + 9 * a), (cx - 2, py + 246 + 24 * a), (cx - 12, py + 246 + 20 * a)]), 3, "#6a3408")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q78: the salmon's round trip ------------------------------------------------------------------------------
def make_salmon_round_trip(spec) -> Path:
    c = Canvas(1200, 800)
    c.solid(rounded(30, 30, 1170, 770, 20), "#cfe4b4", depth=0, width=2.4, edge="#8aa870")
    for x, y, k in ((120, 130, 1.0), (250, 90, 1.2), (390, 130, 1.0), (520, 90, 0.8)):
        c.solid([(x - 86 * k, y + 74 * k), (x, y - 52 * k), (x + 86 * k, y + 74 * k)], "#a8b0b8", depth=10, shadow=2, width=2.8, edge="#5a626a")
        c.solid([(x - 27 * k, y - 11 * k), (x, y - 52 * k), (x + 27 * k, y - 11 * k), (x + 10 * k, y - 18 * k), (x, y - 4 * k), (x - 12 * k, y - 17 * k)], "#ffffff", depth=3, width=1.8, edge="#8a949c")
    c.solid([*smooth([(760, 32), (700, 160), (744, 300), (690, 440), (736, 590), (690, 768)]), (1168, 768), (1168, 32)], "#4a94c8", depth=9, width=3, edge="#1f5a8a")
    for pts, wide in ((smooth([(190, 236), (260, 300), (360, 316), (450, 390), (580, 420), (740, 470)]), 74),):
        c.line(pts, wide + 8, "#1f5a8a")
        c.line(pts, wide, "#7abce4")
    c.solid([(738, 424), (790, 440), (790, 510), (734, 512)], "#4a94c8", depth=0, width=0.6, edge="#4a94c8")

    def fish(x, y, k, tone, edge, turn=0.0, flip=1):
        def at(pts):
            return place([(a * k * flip, b * k) for a, b in pts], x, y, turn)
        c.solid(at([(-46, 0), (-74, -19), (-66, 0), (-74, 19)]), tone, depth=2, width=2, edge=edge)
        c.solid(at([(-6, -15), (8, -29), (20, -14)]), tone, depth=1, width=1.8, edge=edge)
        c.solid(at(smooth([(-50, 0), (-22, -15), (16, -17), (50, 0), (16, 16), (-22, 14)], True)), tone, depth=7 * k, shadow=1, width=2.4, edge=edge)
        c.solid(ellipse(*at([(33, -4)])[0], 3.2 * k, 3.2 * k), INK, depth=0, width=1, edge=INK)
    # the nest
    for a, b in ((-18, 0), (-6, 8), (8, 2), (18, 10), (-12, 14), (2, 16)):
        c.solid(ellipse(196 + a, 226 + b, 7, 7), "#f08a4a", depth=2, width=1.6, edge="#8a3408")
    for x, y in ((236, 262), (262, 286), (240, 294)):
        fish(x, y, 0.36, "#c8d4a8", "#4a5a2a", 38)
    for x, y, t in ((410, 352, 36), (446, 372, 34), (420, 384, 34)):
        fish(x, y, 0.52, "#e4eaf0", "#4a5a6a", t)
    for x, y, t in ((900, 210, -8), (1010, 270, 6), (930, 320, -4)):
        fish(x, y, 1.0, "#c4d0dc", "#2a3a4a", t)
    fish(620, 428, 0.8, "#e0584a", "#5a140c", 14, -1)
    c.arrow(smooth([(812, 400), (840, 340), (846, 290)]), 7, "#ffffff", 24)
    c.arrow(smooth([(1050, 340), (1040, 460), (930, 500), (816, 484)]), 7, "#ffffff", 24)
    c.text(960, 120, "ocean", 36, "#ffffff")
    c.text(470, 246, "home stream", 28, "#174a6a")
    for x, y in ((90, 330), (130, 420), (110, 540), (220, 480), (250, 620), (360, 560), (470, 620), (560, 560), (600, 680), (390, 700), (160, 690)):
        c.solid([(x - 6, y + 32), (x + 6, y + 32), (x + 6, y + 54), (x - 6, y + 54)], "#8a5a30", depth=2, width=1.8, edge="#4a2a10")
        for j in range(3):
            c.solid([(x - 32 + 7 * j, y + 36 - 23 * j), (x, y - 8 - 21 * j), (x + 32 - 7 * j, y + 36 - 23 * j)], "#4a8a52", depth=6, shadow=1, width=2, edge="#143420")
    tips = {"hatch": ((236, 280), (196, 386)), "leave": ((446, 372), (556, 330)), "feed": ((1010, 270), (1090, 180)), "return": ((620, 428), (640, 540))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q80: Mendel's bench -------------------------------------------------------------------------------------------
def make_mendel_pea_bench(spec) -> Path:
    c = Canvas(1200, 800)
    purple, white = ("#a05ac8", "#4a1a6a"), ("#fdfdfb", "#7a7a84")

    def flower(x, y, k, kind, anthers=True, pollen="#f4c83a"):
        tone, edge = kind
        path = smooth([(x, y + 62 * k), (x + 5 * k, y + 112 * k), (x - 4 * k, y + 164 * k)])
        c.line(path, 10 * k, LEAF_EDGE)
        c.line(path, 6 * k, GREEN)
        c.solid(smooth([(x - 80 * k, y - 22 * k), (x - 52 * k, y - 68 * k), (x, y - 54 * k), (x + 52 * k, y - 68 * k), (x + 80 * k, y - 22 * k), (x + 46 * k, y + 36 * k), (x, y + 44 * k), (x - 46 * k, y + 36 * k)], True), tone, depth=12 * k, shadow=3, width=2.8, edge=edge)
        for s in (-1, 1):
            c.solid(smooth([(x, y - 2 * k), (x + 42 * k * s, y - 12 * k), (x + 50 * k * s, y + 32 * k), (x + 12 * k * s, y + 54 * k)], True), tone, depth=8 * k, width=2.4, edge=edge)
        c.solid(smooth([(x - 21 * k, y + 50 * k), (x, y + 40 * k), (x + 21 * k, y + 50 * k), (x + 9 * k, y + 74 * k), (x - 9 * k, y + 74 * k)], True), GREEN, depth=4, width=2.2, edge=LEAF_EDGE)
        c.line([(x, y + 40 * k), (x, y - 26 * k)], 5 * k, "#5a8a2a")
        c.solid(ellipse(x, y - 29 * k, 7 * k, 5.6 * k), "#b8d85a", depth=2, width=1.8, edge="#3a5a10")
        if anthers:
            for a in (-23, 23):
                c.line(smooth([(x, y + 42 * k), (x + a * 0.8 * k, y + 14 * k), (x + a * k, y - 10 * k)]), 2.8, "#5a8a2a")
                c.solid(ellipse(x + a * k, y - 14 * k, 6.4 * k, 9 * k), pollen, depth=2, width=1.8, edge="#7a5208")
    for y0, y1, name in ((36, 392, "P"), (408, 764, "F1 and F2")):
        c.solid(rounded(36, y0, 1164, y1, 20), "#f8faf4", depth=0, width=2.4, edge="#c4d0b8")
        c.text(82 if name == "P" else 128, y0 + 36, name, 29)
    flower(330, 176, 1.12, white, anthers=False)
    for a, b in ((-104, 22), (-122, 48), (-98, 60)):
        c.solid(ellipse(330 + a, 176 + b, 7, 10), "#f4c83a", depth=2, width=1.8, edge="#7a5208")
    # scissors
    for s in (-1, 1):
        c.line([(214, 176 + 15 * s), (276, 176 - 7 * s)], 7, "#5a6470")
        c.solid(ellipse(196, 176 + 24 * s, 18, 13), "#f8faf4", depth=0, width=6, edge="#c0402a")
    flower(900, 176, 1.12, purple)
    brush = smooth([(806, 118), (700, 92), (590, 96), (470, 126)])
    c.arrow(brush, 6, INK, 24)
    c.solid(place(rounded(-62, -7, 26, 7, 4), 640, 142, 14), "#b88a4a", depth=4, width=2.2, edge="#5a3a10")
    c.solid(place(smooth([(24, -12), (58, -16), (74, 0), (58, 16), (24, 12)], True), 640, 142, 14), "#f4c83a", depth=4, width=2.2, edge="#7a5208")
    c.text(640, 210, "pollen on a brush", 24)
    c.text(436, 336, "pure white", 24)
    c.text(1016, 336, "pure purple", 24)
    flower(300, 566, 1.0, purple)
    c.line(smooth([(196, 476), (240, 446), (300, 438), (360, 446), (404, 476), (412, 580), (372, 650), (316, 676), (284, 676), (228, 650), (188, 580), (196, 476)]), 5, "#7aa0b8")
    c.line([(280, 680), (320, 680)], 8, "#c0402a")
    c.text(552, 460, "bag", 24)
    c.arrow([(530, 566), (620, 566)], 7, INK, 26)
    for k in range(4):
        flower(716 + 128 * k, 560, 0.62, white if k == 3 else purple)
    c.text(908, 716, "3 purple : 1 white", 26)
    tips = {"cut": ((250, 170), (150, 262)), "dust": ((590, 97), (520, 66)), "self": ((404, 520), (490, 460)), "count": ((1100, 530), (1040, 456))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)
