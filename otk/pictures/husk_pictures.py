"""Sleeping seeds, bracts, embryo sacs, fruits and an anther cut across.

Drawn with the illustration kit from ``otk.sets._support.husk_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _leaf(c: Canvas, x: float, y: float, a: float, long: float, wide: float, tone: str = "#5aa84a") -> None:
    c.solid(place(smooth([(0, 0), (long * 0.4, -wide), (long, 0), (long * 0.4, wide)], True), x, y, a), tone, depth=wide * 0.5, shadow=1, width=2.5, edge=_dark(tone))
    c.line(place([(4, 0), (long * 0.88, 0)], x, y, a), 2.4, mix(tone, "#ffffff", 0.5))


# ---- Q22: what wakes a seed ---------------------------------------------------------------
def make_seed_wakers(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6f8f2")
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 318
        if part == "fire":
            c.solid(rounded(px + 74, py + 326, px + 562, py + 370, 12), "#8a6440", depth=8, width=2.4, edge="#4a2f18")
            for x, k in ((130, 0.8), (226, 1.1), (330, 0.92), (430, 1.12), (516, 0.78)):
                for r, tone in ((1, "#e8602a"), (0.66, "#f6a83a"), (0.36, "#fbe26a")):
                    flame = [(0, 0), (-34, -34), (-30, -84), (-8, -112), (-2, -160), (22, -112), (18, -88), (36, -60), (30, -22)]
                    c.solid(smooth([(px + x + a * k * r, py + 332 + b * k * r) for a, b in flame], True), tone, depth=4, width=1.8, edge=mix(tone, "#7a1a08", 0.45))
            for x, y in ((180, 336), (286, 340), (384, 336), (476, 342)):
                c.solid(ellipse(px + x, py + y, 30, 25), "#7a5230", depth=11, shadow=2, width=2.8, edge="#3a2210")
                c.line([(px + x - 7, py + y - 23), (px + x + 3, py + y - 7), (px + x - 5, py + y + 5), (px + x + 7, py + y + 21)], 4, "#1f1208")
        elif part == "water":
            c.solid(smooth([(cx - 176, py + 176), (cx + 176, py + 176), (cx + 146, py + 330), (cx + 96, py + 364), (cx - 96, py + 364), (cx - 146, py + 330)], True, 6), "#e6eef4", depth=9, shadow=4, width=3.4, edge="#5a7284")
            c.solid(ellipse(cx, py + 184, 166, 27), "#9fd4ee", depth=5, width=2.6, edge="#3f7fa0")
            c.line([(cx, py + 26), (cx, py + 180)], 27, "#3f7fa0")
            c.line([(cx, py + 26), (cx, py + 180)], 20, "#b8e2f6")
            for k, (a, b) in enumerate(((-108, 188), (-62, 196), (54, 194), (104, 184), (-88, 176), (72, 176))):
                c.solid(ellipse(cx + a, py + b, 17, 10, 20 * k), "#2f2a26", depth=4, width=1.8, edge="#100c0a")
            for k in range(8):
                x = cx - 116 + 33 * k
                c.solid(ellipse(x, py + 254 + 16 * (k % 3), 8.4, 8.4), "#e0862a", depth=3, width=1.8, edge="#7a4408")
            c.text(cx, py + 334, "inhibitor", 25)
            c.arrow([(cx + 158, py + 168), (cx + 214, py + 156), (cx + 232, py + 218)], 7, "#3f7fa0", 23)
        elif part == "bird":
            c.solid(smooth([(cx + 112, py + 208), (cx + 226, py + 190), (cx + 232, py + 226), (cx + 126, py + 256)], True), "#3a5a84", depth=7, width=2.8, edge="#1a2a44")
            c.solid(smooth([(cx - 176, py + 130), (cx - 128, py + 92), (cx - 72, py + 116), (cx - 24, py + 146), (cx + 72, py + 154), (cx + 156, py + 218), (cx + 88, py + 286), (cx - 32, py + 300), (cx - 122, py + 252), (cx - 160, py + 186)], True), "#6a9ad0", depth=22, shadow=4, width=3.2, edge="#1f3a5a")
            c.solid([(cx - 170, py + 116), (cx - 226, py + 134), (cx - 170, py + 148)], "#f0a030", depth=5, width=2.6, edge="#7a4a08")
            c.solid(ellipse(cx - 136, py + 126, 6.4, 6.4), INK, depth=0, width=1)
            gut = smooth([(cx - 150, py + 152), (cx - 112, py + 204), (cx - 58, py + 224), (cx - 6, py + 206), (cx + 34, py + 232), (cx + 78, py + 214), (cx + 118, py + 240)])
            c.line(gut, 35, "#8a3a44")
            c.line(gut, 28, "#f3b4b8")
            for q, r in ((gut[12], 11), (gut[34], 10), (gut[56], 9), (gut[-8], 8)):
                c.solid(ellipse(*q, r, r * 0.85), "#7a5230", depth=3, width=2, edge="#3a2210")
            for x in (-34, 16):
                c.line([(cx + x, py + 296), (cx + x - 8, py + 362)], 6, "#c8801a")
            c.solid(ellipse(cx + 154, py + 336, 15, 12), "#a5845a", depth=4, width=2.2, edge="#3a2210")
            c.line(smooth([(cx + 154, py + 326), (cx + 166, py + 304), (cx + 158, py + 288)]), 5.4, "#4a8a2a")
        else:
            c.solid(rounded(px + 74, py + 330, px + 562, py + 370, 12), "#7a8a7a", depth=8, width=2.4, edge="#3f4a3f")
            branch = smooth([(px + 80, py + 62), (px + 230, py + 84), (px + 400, py + 74), (px + 552, py + 98)])
            c.line(branch, 21, "#3f2a18")
            c.line(branch, 14, "#8a6440")
            for x, y, a in ((130, 66, -46), (190, 76, -40), (300, 78, 210), (450, 80, -30), (500, 88, 30), (380, 74, -140)):
                _leaf(c, px + x, py + y, a, 78, 20)
            for x, long in ((214, 160), (338, 168), (462, 136)):
                c.solid(ellipse(px + x, py + 116, 21, 27), "#a5703a", depth=8, shadow=2, width=2.6, edge="#4a2f10")
                c.line([(px + x, py + 80), (px + x, py + 96)], 7, "#6a4a1a")
                c.solid(smooth([(px + x - 11, py + 138), (px + x + 11, py + 138), (px + x + 15, py + 138 + long * 0.6), (px + x, py + 142 + long), (px + x - 15, py + 138 + long * 0.6)], True), "#7ab04a", depth=8, shadow=2, width=2.8, edge="#2f5a1a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q25: bracts -------------------------------------------------------------------------------
def make_bracts_or_petals(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7faf5")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 200
        if part == "bougainvillea":
            c.line(smooth([(cx, cy + 40), (cx + 8, cy + 104), (cx - 6, cy + 172)]), 9, "#2f5a1a")
            _leaf(c, cx, cy + 126, 22, 116, 31)
            _leaf(c, cx - 2, cy + 142, 160, 108, 29)
            for a in (-90, 30, 150):
                tone = "#d9409a"
                c.solid(place(smooth([(4, 0), (46, -62), (108, -50), (164, 0), (108, 50), (46, 62)], True), cx, cy - 14, a, 0.86), tone, depth=13, shadow=3, width=2.8, edge="#7a1a54")
                for s in (-1, 0, 1):
                    c.line(place(smooth([(16, 0), (70, 21 * s), (132, 13 * s)]), cx, cy - 14, a, 0.86), 2.6, "#a52a74")
            for a in (-90, 30, 150):
                q = place([(36, 0)], cx, cy - 14, a)[0]
                c.line([(cx, cy - 14), q], 8, "#c8c070")
                for j in range(5):
                    c.solid(place(ellipse(9, 0, 9, 5), *q, 72 * j), "#fffdf0", depth=2, width=1.7, edge="#8a8040")
                c.solid(ellipse(*q, 4, 4), "#e8c030", depth=1, width=1.2)
        elif part == "anthurium":
            c.line(smooth([(cx - 6, cy + 60), (cx + 4, cy + 120), (cx - 4, cy + 176)]), 13, "#2f5a1a")
            c.line(smooth([(cx - 6, cy + 60), (cx + 4, cy + 120), (cx - 4, cy + 176)]), 8, "#7ab84a")
            heart = smooth([(cx, cy - 74), (cx + 74, cy - 134), (cx + 168, cy - 92), (cx + 156, cy + 8), (cx + 72, cy + 82), (cx - 8, cy + 122), (cx - 82, cy + 72), (cx - 156, cy - 2), (cx - 162, cy - 92), (cx - 74, cy - 134)], True)
            c.solid(heart, "#d9303a", depth=20, shadow=4, width=3.2, edge="#7a1018")
            for s in (-1, 1):
                for a, b in ((120, -76), (118, 4), (56, 64)):
                    c.line(smooth([(cx, cy - 48), (cx + s * a * 0.55, cy + b * 0.7 - 16), (cx + s * a, cy + b)]), 3, "#f07a80")
            spike = [(cx - 2, cy - 38), (cx + 24, cy - 170)]
            c.line(spike, 35, "#8a6a10")
            c.line(spike, 29, "#f2d25a")
            for k in range(13):
                for s in (-1, 0, 1):
                    x, y = cx - 2 + 2 * k + 9 * s, cy - 40 - 10.2 * k + (5 if s else 0)
                    c.solid(ellipse(x, y, 3.5, 3.5), "#c8941a", depth=0, width=0.8, edge="#8a6a10")
        elif part == "banana":
            stem = smooth([(cx - 10, py + 22), (cx + 24, py + 66), (cx + 6, py + 112)])
            c.line(stem, 27, "#2f5a1a")
            c.line(stem, 20, "#8fc45a")
            for s in (-1, 1):
                flap = smooth([(cx + s * 8, cy - 74), (cx + s * 76, cy - 112), (cx + s * 178, cy - 86), (cx + s * 158, cy - 42), (cx + s * 78, cy - 42)], True)
                c.solid(flap, "#a5304a", depth=10, shadow=3, width=2.8, edge="#4a0f1f")
                for k in range(6):
                    x = cx + s * (56 + 16 * k)
                    c.solid(rounded(x - 7, cy - 52, x + 7, cy - 2 - 3 * k, 7), "#f6e08a", depth=4, width=2, edge="#8a6a1a")
                    c.solid(ellipse(x, cy + 2 - 3 * k, 6, 5), "#e8a83a", depth=2, width=1.6, edge="#8a5a10")
            bud = smooth([(cx, cy - 82), (cx + 70, cy - 46), (cx + 86, cy + 30), (cx + 48, cy + 108), (cx, cy + 162), (cx - 48, cy + 108), (cx - 86, cy + 30), (cx - 70, cy - 46)], True)
            c.solid(bud, "#8a2440", depth=30, shadow=5, width=3.2, edge="#3a0a18")
            for k in range(3):
                c.line(smooth([(cx - 52 + 27 * k, cy - 52 + 9 * k), (cx + 2 + 22 * k, cy + 26), (cx + 10, cy + 132)]), 4, "#c05a74")
        else:
            c.line(smooth([(cx - 10, py + 20), (cx + 14, py + 58), (cx, py + 96)]), 15, "#3a2a4a")
            c.line(smooth([(cx - 10, py + 20), (cx + 14, py + 58), (cx, py + 96)]), 9, "#7a9a4a")
            for a in (-126, -90, -54, 180, 0):
                c.solid(place(smooth([(0, 0), (40, -15), (92, 0), (40, 15)], True), cx, cy - 26, a), "#6a8a4a", depth=6, width=2.4, edge="#2f4a1a")
            for j in range(5):
                c.solid(place(smooth([(8, 0), (50, -56), (118, -44), (142, 0), (118, 44), (50, 56)], True), cx, cy + 10, 72 * j + 18, 0.94), "#b08ad8", depth=13, shadow=2, width=2.8, edge="#4a2a74")
                c.line(place([(26, 0), (122, 0)], cx, cy + 10, 72 * j + 18, 0.94), 3.4, "#7a54a8")
            for j in range(5):
                c.solid(place(smooth([(2, 0), (12, -13), (52, -9), (58, 0), (52, 9), (12, 13)], True), cx, cy + 10, 72 * j + 54), "#f6cc30", depth=7, width=2.4, edge="#7a5a00")
            c.solid(ellipse(cx, cy + 10, 9, 9), "#9ac05a", depth=4, width=2, edge="#2f5a1a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q27: an embryo sac ripening -----------------------------------------------------------------
def make_sac_growth_stages(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7faf4")

    def nucleus(x, y, r=17):
        c.solid(ellipse(x, y, r, r), "#7a5ac0", depth=6, width=2.4, edge="#2f1f60")
        c.solid(ellipse(x + 3, y - 3, r * 0.34, r * 0.34), "#3f2a80", depth=0, width=1)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 204
        wall = smooth([(cx - 44, cy + 162), (cx - 118, cy + 126), (cx - 142, cy + 6), (cx - 106, cy - 112), (cx, cy - 162), (cx + 106, cy - 112), (cx + 142, cy + 6), (cx + 118, cy + 126), (cx + 44, cy + 162)])
        c.solid([*wall], "#cfe4a8", depth=12, shadow=4, width=3.2, edge="#4a6a24")
        sac = smooth([(cx, cy - 134), (cx + 66, cy - 86), (cx + 80, cy + 6), (cx + 58, cy + 104), (cx, cy + 136), (cx - 58, cy + 104), (cx - 80, cy + 6), (cx - 66, cy - 86)], True)
        c.solid(sac, "#fdf8e4", depth=6, width=3, edge="#8a8a3a")
        if part == "one":
            nucleus(cx, cy, 24)
        elif part == "two":
            nucleus(cx, cy - 66, 20)
            nucleus(cx, cy + 66, 20)
        elif part == "four":
            for s in (-1, 1):
                nucleus(cx - 24, cy + 74 * s)
                nucleus(cx + 24, cy + 74 * s)
        else:
            for x, y, rx, ry, tone in ((-28, -96, 20, 23, "#f6d8a0"), (28, -96, 20, 23, "#f6d8a0"), (0, -108, 21, 19, "#f6d8a0"), (-30, 88, 20, 32, "#b8dcf0"), (30, 88, 20, 32, "#b8dcf0"), (0, 98, 22, 34, "#f6b0a8")):
                c.solid(ellipse(cx + x, cy + y, rx, ry), tone, depth=5, width=2.6, edge=_dark(tone))
                nucleus(cx + x, cy + y, 10.5)
            nucleus(cx - 15, cy - 4, 14)
            nucleus(cx + 15, cy - 4, 14)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q28: kinds of fruit ------------------------------------------------------------------------------
def make_four_fruit_kinds(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#faf8f2")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 204
        if part == "lotus":
            c.line(smooth([(cx, cy + 92), (cx + 8, cy + 134), (cx, cy + 172)]), 21, "#3f5a1a")
            c.line(smooth([(cx, cy + 92), (cx + 8, cy + 134), (cx, cy + 172)]), 14, "#9ac05a")
            c.solid(smooth([(cx - 176, cy - 62), (cx - 132, cy + 40), (cx - 58, cy + 104), (cx + 58, cy + 104), (cx + 132, cy + 40), (cx + 176, cy - 62)], True, 6), "#9ac05a", depth=26, shadow=4, width=3.2, edge="#3f5a1a")
            c.solid(ellipse(cx, cy - 64, 178, 74), "#c8dc8a", depth=11, width=3, edge="#3f5a1a")
            spots = [(0, -64)] + [(cx * 0 + 66 * math.cos(math.radians(a)), -64 + 27 * math.sin(math.radians(a))) for a in range(0, 360, 72)] + [(130 * math.cos(math.radians(a + 18)), -64 + 52 * math.sin(math.radians(a + 18))) for a in range(0, 360, 36)]
            for a, b in spots:
                c.solid(ellipse(cx + a, cy + b, 19, 12), "#7a8a3a", depth=0, width=2, edge="#3f5a1a")
                c.solid(ellipse(cx + a, cy + b - 3, 13.5, 9), "#3f5a3a", depth=4, width=1.8, edge="#1a2a14")
        elif part == "pineapple":
            for a in (-90, -66, -114, -42, -138, -22, -158):
                _leaf(c, cx, cy - 74, a, 104 if abs(a + 90) < 40 else 86, 14, "#6aa85a")
            c.solid(ellipse(cx, cy + 42, 104, 126), "#e8a83a", depth=30, shadow=5, width=3.2, edge="#6a4208")
            for row in range(8):
                for col in range(-3, 4):
                    x, y = cx + 32 * col + (16 if row % 2 else 0), cy - 58 + 29 * row
                    if ((x - cx) / 96) ** 2 + ((y - cy - 42) / 118) ** 2 < 0.88:
                        c.solid([(x, y - 17), (x + 18, y), (x, y + 17), (x - 18, y)], "#f2c25a", depth=6, width=2.4, edge="#8a5a10")
                        c.solid(ellipse(x, y, 3.8, 3.8), "#7a4a10", depth=0, width=0.8)
        elif part == "pea":
            pod = lambda k: smooth([(cx - 216, cy + 12), (cx - 130, cy - 60 * k), (cx + 20, cy - 74 * k), (cx + 160, cy - 48 * k), (cx + 226, cy + 4), (cx + 150, cy + 60 * k), (cx, cy + 76 * k), (cx - 140, cy + 62 * k)], True)
            c.solid(pod(1), "#6fb04a", depth=17, shadow=4, width=3.2, edge="#2a5a1a")
            c.solid(pod(0.74), "#cfe8a8", depth=5, width=2.4, edge="#4a8a2a")
            c.line(smooth([(cx - 214, cy + 10), (cx - 240, cy - 14), (cx - 232, cy - 42)]), 10, "#4a8a2a")
            for k in range(6):
                x = cx - 136 + 53 * k
                c.solid(ellipse(x, cy + (1 if k % 5 else 3), 26, 27), "#8fcc4a", depth=12, shadow=1, width=2.6, edge="#2f6a1a")
        else:
            c.line(smooth([(cx + 34, cy - 126), (cx + 40, cy - 150), (cx + 62, cy - 170)]), 10, "#5a3a18")
            _leaf(c, cx + 50, cy - 156, 12, 96, 21)
            shape = smooth([(cx + 30, cy - 128), (cx + 116, cy - 94), (cx + 142, cy + 10), (cx + 70, cy + 118), (cx - 54, cy + 150), (cx - 130, cy + 80), (cx - 122, cy - 30), (cx - 50, cy - 112)], True)
            c.solid(shape, "#e8962a", depth=16, shadow=5, width=3.4, edge="#7a4208")
            c.solid([(cx + (x - cx) * 0.9, cy + (y - cy) * 0.9) for x, y in shape], "#fbcf52", depth=8, width=2, edge="#d99a20")
            c.solid(smooth([(cx + 22, cy - 72), (cx + 66, cy - 20), (cx + 26, cy + 72), (cx - 42, cy + 98), (cx - 68, cy + 26), (cx - 30, cy - 48)], True), "#d9b47a", depth=11, width=2.8, edge="#7a5424")
            c.solid(smooth([(cx + 14, cy - 42), (cx + 38, cy - 6), (cx + 10, cy + 52), (cx - 34, cy + 70), (cx - 44, cy + 20), (cx - 18, cy - 24)], True), "#f6ecd0", depth=9, width=2.4, edge="#a5803a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q29: an anther cut across ---------------------------------------------------------------------------
def make_anther_cut(spec) -> Path:
    c = Canvas(1200, 860)
    cx, cy = 600, 430
    outline = smooth([(cx - 60, cy - 196), (cx - 200, cy - 318), (cx - 372, cy - 256), (cx - 392, cy - 96), (cx - 306, cy + 4), (cx - 356, cy + 110), (cx - 330, cy + 270), (cx - 170, cy + 330), (cx - 44, cy + 244), (cx, cy + 168),
                      (cx + 44, cy + 244), (cx + 170, cy + 330), (cx + 330, cy + 270), (cx + 356, cy + 110), (cx + 306, cy + 4), (cx + 392, cy - 96), (cx + 372, cy - 256), (cx + 200, cy - 318), (cx + 60, cy - 196)], True)
    c.solid(outline, "#8fb85a", depth=12, shadow=5, width=4, edge="#3a5a1a")
    inner = [(cx + (x - cx) * 0.945, cy + (y - cy) * 0.94) for x, y in outline]
    c.solid(inner, "#e6f0c4", depth=8, width=2.6, edge="#6a8a3a")
    for k in range(0, len(outline), 5):
        c.line([outline[k], inner[k]], 2.4, "#3a5a1a")
    for k in range(70):
        t, r = k * 2.4, 20 + 24 * math.sqrt(k)
        x, y = cx + r * 1.2 * math.cos(t), cy - 20 + r * 0.92 * math.sin(t)
        if any(math.hypot(x - cx - a, y - cy - b) < 128 for a, b in ((-226, -158), (226, -158), (-196, 176), (196, 176))) or abs(y - cy - 40) > 170 or math.hypot(x - cx, y - cy + 40) < 74:
            continue
        c.solid(ellipse(x, y, 15, 14), "#f6fae0", depth=2, width=1.9, edge="#9ab06a")
    for a, b in ((-226, -158), (226, -158), (-196, 176), (196, 176)):
        x, y = cx + a, cy + b
        c.solid(ellipse(x, y, 116, 110), "#d9e6a8", depth=5, width=2.6, edge="#6a8a3a")
        c.solid(ellipse(x, y, 100, 94), "#e88a5a", depth=5, width=2.6, edge="#7a3410")
        for k in range(20):
            t = math.tau * k / 20
            c.line([(x + 74 * math.cos(t), y + 69 * math.sin(t)), (x + 99 * math.cos(t), y + 93 * math.sin(t))], 2.4, "#7a3410")
        c.solid(ellipse(x, y, 75, 70), "#fdf6e6", depth=0, width=2.6, edge="#7a3410")
        for u, v in ((0, 0), (36, 8), (-36, -8), (12, -36), (-14, 36), (-28, -40), (30, 40), (46, -26), (-46, 26)):
            c.solid(ellipse(x + u, y + v, 17.5, 16.5), "#f2d25a", depth=5, width=2.2, edge="#7a5a10")
            c.solid(ellipse(x + u, y + v, 7.4, 7.4), "#7a5ac0", depth=2, width=1.6, edge="#2f1f60")
    c.solid(ellipse(cx, cy - 40, 60, 56), "#c8dcec", depth=9, width=3, edge="#2f5a7a")
    for u, v, r in ((-24, -16, 12), (2, -26, 13), (27, -14, 12), (-12, 4, 12), (15, 6, 12)):
        c.solid(ellipse(cx + u, cy - 40 + v, r, r), "#ffffff", depth=0, width=3.4, edge="#c03a3a")
    for u, v in ((-26, 26), (-6, 32), (14, 32), (32, 22)):
        c.solid(ellipse(cx + u, cy - 40 + v, 7.4, 7.4), "#5a9ad0", depth=2, width=1.8, edge="#1f4a7a")
    tips = {"mother": ((cx + 226, cy - 158), (1120, 120)), "tapetum": ((cx - 196 - 86, cy + 184), (80, 700)), "bundle": ((cx, cy - 46), (600, 58)), "skin": ((cx + 344, cy + 190), (1120, 690))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)
