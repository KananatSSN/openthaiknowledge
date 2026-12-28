"""Oxygen along a gill, blood pH, breathing patterns, a bird's airway and blood systems.

Drawn with the illustration kit from ``otk.sets._support.breath_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels

WATER, BLOOD, OXYGEN_POOR = "#2f7fc4", "#c0392b", "#5a78b0"


# ---- Q66: oxygen along a gill -----------------------------------------------

def make_gill_oxygen(spec) -> Path:
    from otk.sets._support.breath_diagrams import GILLS
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        (w0, w1, b0, b1), opposite = GILLS[part]
        x0, x1, base = px + 110, px + 520, py + 318

        def at(share, value):
            return x0 + (x1 - x0) * share, base - 1.55 * value
        for value in (0, 50, 100, 150):
            c.line([at(0, value), at(1, value)], 1.8 if value else 4, "#d5dbe2" if value else INK)
            c.text(x0 - 36, at(0, value)[1], str(value), 22, "#5b6876")
        c.text(px + 160, py + 36, "PO₂ (mmHg)", 22, "#5b6876")
        water = [at(k / 20, w0 + (w1 - w0) * k / 20) for k in range(21)]
        if opposite:
            blood = [at(1 - k / 20, b0 + (b1 - b0) * k / 20) for k in range(21)]
        else:                                              # side by side the two only meet in the middle
            water = [at(k / 20, w1 + (w0 - w1) * (math.exp(-k / 4.2) - math.exp(-20 / 4.2))) for k in range(21)]
            blood = [at(k / 20, b1 - (b1 - b0) * (math.exp(-k / 4.2) - math.exp(-20 / 4.2))) for k in range(21)]
        for path, colour in ((water, WATER), (blood, BLOOD)):
            c.line(path, 13, "#ffffff", 0.9)
            c.line(path, 6.5, colour)
            for k in (6, 14):
                ahead = path[k + 1]
                back = path[k]
                size = math.hypot(ahead[0] - back[0], ahead[1] - back[1])
                ux, uy = (ahead[0] - back[0]) / size, (ahead[1] - back[1]) / size
                tip = (back[0] + 15 * ux, back[1] + 15 * uy)
                c.shape([tip, (back[0] - 9 * ux - 11 * uy, back[1] - 9 * uy + 11 * ux), (back[0] - 9 * ux + 11 * uy, back[1] - 9 * uy - 11 * ux)], colour, depth=0)
        for (x, y), colour in ((water[0], WATER), (water[-1], WATER), (blood[0], BLOOD), (blood[-1], BLOOD)):
            c.solid(ellipse(x, y, 7, 7), colour, depth=4, width=1.6)
        c.line([(px + 200, base + 40), (px + 232, base + 40)], 7, WATER)
        c.text(px + 280, base + 40, "water", 23)
        c.line([(px + 352, base + 40), (px + 384, base + 40)], 7, BLOOD)
        c.text(px + 432, base + 40, "blood", 23)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q67: breathing and the pH of blood -------------------------------------

def make_blood_ph(spec) -> Path:
    from otk.sets._support.breath_diagrams import PH_CURVES
    c = Canvas(1200, 800)
    x0, x1, y0, y1 = 150, 1040, 660, 70

    def at(minute, ph):
        return x0 + (x1 - x0) * minute / 10, y0 + (y1 - y0) * (ph - 7.2) / 0.45
    c.shape([at(0, 7.35), at(10, 7.35), at(10, 7.45), at(0, 7.45)], "#e3f3e2", depth=0)
    c.text(at(8.7, 0)[0], at(0, 7.367)[1], "normal range", 23, "#4a7434")
    for ph in (7.2, 7.3, 7.4, 7.5, 7.6):
        c.line([at(0, ph), at(10, ph)], 1.6, "#d5dbe2")
        c.text(x0 - 44, at(0, ph)[1], f"{ph:.1f}", 25, "#5b6876")
    for minute in range(0, 11, 2):
        c.line([at(minute, 7.2), (at(minute, 7.2)[0], y0 + 9)], 3, INK)
        c.text(at(minute, 7.2)[0], y0 + 34, str(minute), 25, "#5b6876")
    c.line([at(0, 7.65), at(0, 7.2), at(10, 7.2)], 4, INK)
    c.line([at(2, 7.2), at(2, 7.65)], 3, "#8b98a6")
    c.text(at(2, 0)[0] + 136, 88, "breathing changes", 24, "#5b6876")
    c.text(210, 34, "pH of blood", 27)
    c.text((x0 + x1) / 2, 744, "Time (minutes)", 27)
    colours = {"fast_deep": "#c0392b", "fast_then_normal": "#e0902a", "quiet": "#3f8a4a", "too_shallow": "#3f6fae"}
    ends = {"fast_then_normal": -36, "quiet": 34}
    for name in ("quiet", "too_shallow", "fast_then_normal", "fast_deep"):
        points = [at(k, v) for k, v in enumerate(PH_CURVES[name])]
        if name == "fast_then_normal":
            path = points[2:3] + smooth(points[2:6], steps=8) + smooth(points[5:], steps=8)
        else:
            path = points[:3] + smooth(points[2:], steps=8)
        c.line(path, 13, "#ffffff", 0.9)
        c.line(path, 7, colours[name])
        end = path[-1]
        c.line([end, (1086, end[1] + ends.get(name, 0))], 3, colours[name])
        c.badge(1108, end[1] + ends.get(name, 0), str(spec.parts.index(name) + 1), 27)
    return c.save(spec.asset_id)


# ---- Q68: four ways to breathe the same air ---------------------------------

def make_breathing_patterns(spec) -> Path:
    from otk.sets._support.breath_diagrams import BREATHING, DEAD_SPACE
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        volume, rate = BREATHING[part]
        x0, x1, base = px + 106, px + 546, py + 326
        high = 0.232
        c.shape([(x0, base), (x1, base), (x1, base - DEAD_SPACE * high), (x0, base - DEAD_SPACE * high)], "#d9dfe6", depth=0)
        for value in (0, 250, 500, 750, 1000):
            y = base - high * value
            c.line([(x0, y), (x1, y)], 1.8 if value else 4, "#d5dbe2" if value else INK)
            c.text(x0 - 40, y, f"{value:,}", 21, "#5b6876")
        c.text(px + 126, py + 66, "mL", 22, "#5b6876")
        beats = rate / 2                                   # half a minute is drawn
        n = 600
        path = [(x0 + (x1 - x0) * k / n, base - high * volume * (1 - math.cos(2 * math.pi * beats * k / n)) / 2) for k in range(n + 1)]
        c.line(path, 5 if rate < 30 else 4, "#2f7fc4")
        c.line([(x0, base + 9), (x0, base)], 3, INK)
        c.line([(x1, base + 9), (x1, base)], 3, INK)
        c.text((x0 + x1) / 2, base + 34, "30 seconds", 22, "#5b6876")
        c.text(px + 350, py + 40, f"{volume:,} mL × {rate} breaths/min", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q69: one-way air in a bird ---------------------------------------------

def make_bird_airway(spec) -> Path:
    c = Canvas(1200, 884)
    body = "#c9d6e2"
    # Tail, wing-less body, neck and head of a bird facing left.
    c.solid(smooth([(980, 430), (1084, 402), (1160, 362), (1162, 420), (1108, 478), (1000, 520)], True), mix(body, "#5b6876", 0.35), depth=18, shadow=4, width=2.6)
    c.solid(smooth([(170, 196), (196, 120), (270, 92), (338, 128), (356, 210), (346, 300), (420, 330), (600, 268), (820, 280), (980, 360), (1050, 440), (980, 560),
                    (820, 660), (600, 690), (420, 640), (300, 520), (258, 380), (236, 272), (200, 240)], True), body, depth=70, shadow=8, width=3, edge="#4f5f70")
    c.solid([(182, 168), (70, 214), (180, 236)], "#e0a040", depth=12, shadow=2, width=2.6)
    c.line([(98, 212), (184, 206)], 3, "#8a5a14")
    c.solid(ellipse(252, 160, 15, 15), "#1c2430", depth=5, width=1.6)
    c.shape(ellipse(247, 155, 4.5, 4.5), "#ffffff", depth=0)
    for side in (0, 74):
        c.tube(smooth([(610 + side, 670), (604 + side, 760), (596 + side, 828)]), 13, "#e0a040", depth=8)
        for dx in (-34, -4, 26):
            c.tube([(596 + side, 826), (596 + side + dx, 846)], 8, "#e0a040", depth=5)
    # Windpipe, front sacs, lung with its straight tubes, rear sacs.
    sac = "#f6e3a4"
    c.solid(smooth([(330, 420), (400, 384), (470, 420), (480, 510), (410, 560), (340, 510)], True), sac, depth=36, shadow=3, width=2.6, edge="#a98a34")
    c.solid(smooth([(430, 560), (500, 540), (560, 580), (540, 640), (460, 628)], True), sac, depth=28, shadow=3, width=2.6, edge="#a98a34")
    c.solid(smooth([(780, 400), (880, 380), (960, 440), (920, 530), (820, 546), (766, 480)], True), sac, depth=38, shadow=3, width=2.6, edge="#a98a34")
    c.solid(smooth([(700, 560), (800, 560), (846, 600), (780, 642), (690, 628)], True), sac, depth=28, shadow=3, width=2.6, edge="#a98a34")
    c.solid(rounded(530, 352, 730, 500, 36), "#ee9aa8", depth=34, shadow=4, width=2.8, edge="#a8485c")
    for k in range(6):
        y = 374 + 21 * k
        c.line([(546, y), (714, y)], 12, "#fdeef0")
        c.line([(546, y), (714, y)], 2.4, "#c9707f", 0.6)
    c.line(smooth([(150, 212), (250, 226), (296, 290), (330, 356), (430, 356), (500, 330), (640, 320), (740, 352), (790, 420)]), 27, "#8a6a5a")
    c.tube(smooth([(150, 212), (250, 226), (296, 290), (330, 356), (430, 356), (500, 330), (640, 320), (740, 352), (790, 420)]), 21, "#f3d3c4", depth=13)
    fresh, used = "#2f7fc4", "#b3383f"
    c.arrow(smooth([(262, 236), (298, 296), (332, 358)]), 6, fresh, 24)
    c.arrow(smooth([(520, 326), (640, 318), (728, 346)]), 6, fresh, 24)
    c.arrow([(776, 440), (560, 440)], 10, "#7a4fa3", 38)
    c.arrow([(536, 474), (454, 486)], 7, used, 28)
    tips = {"windpipe": ((286, 272), (470, 160)), "rear_sacs": ((880, 440), (1040, 250)), "lung": ((640, 378), (680, 190)), "front_sacs": ((392, 500), (210, 640))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    c.line([(850, 748), (900, 748)], 7, fresh)
    c.text(990, 748, "fresh air", 25)
    c.line([(850, 796), (900, 796)], 7, used)
    c.text(988, 796, "used air", 25)
    return c.save(spec.asset_id)


# ---- Q70: hearts and vessels ------------------------------------------------

def _heart(c: Canvas, x, y, r) -> None:
    c.solid(ellipse(x, y, r * 1.25, r), BLOOD, depth=r * 0.7, shadow=2, width=2.2)


def _shrimp(c: Canvas, x, y) -> None:
    shell = "#f2b8a0"
    for k in range(5):
        c.tube(smooth([(x - 120 + 36 * k, y + 40), (x - 126 + 36 * k, y + 82), (x - 142 + 36 * k, y + 112)]), 7, "#e09478", depth=4)
    for k in range(4):
        c.tube(smooth([(x + 62 + 30 * k, y + 44 + 6 * k), (x + 58 + 30 * k, y + 74 + 8 * k)]), 9, "#e09478", depth=4)
    for bend in (0, 16):
        c.line(smooth([(x - 196, y - 16), (x - 236, y - 70 - bend), (x - 200, y - 112 - bend), (x - 120, y - 124 - bend)]), 3.4, "#c9704f")
    c.solid([(x + 196, y + 78), (x + 256, y + 56), (x + 250, y + 96), (x + 262, y + 128), (x + 196, y + 108)], shell, depth=10, width=2.4)
    c.solid(smooth([(x - 226, y - 6), (x - 160, y - 48), (x - 40, y - 74), (x + 80, y - 58), (x + 170, y - 4), (x + 214, y + 84), (x + 196, y + 112), (x + 130, y + 72),
                    (x + 40, y + 48), (x - 90, y + 50), (x - 180, y + 30)], True), shell, depth=40, shadow=5, width=2.8, edge="#a8553a")
    c.solid(smooth([(x - 170, y - 4), (x - 60, y - 44), (x + 70, y - 34), (x + 150, y + 14), (x + 186, y + 84), (x + 120, y + 46), (x + 30, y + 24), (x - 90, y + 28)], True),
            "#dfe6f4", depth=18, width=1.8, edge="#7d8cb0")
    for k in range(4):
        a = x + 44 + 38 * k
        c.line(smooth([(a, y - 62 + 17 * k), (a + 12, y - 6 + 14 * k), (a - 4, y + 48 + 11 * k)]), 2.6, "#a8553a", 0.7)
    _heart(c, x - 10, y - 26, 19)
    for path in ([(x - 34, y - 28), (x - 80, y - 28), (x - 116, y - 10)], [(x + 14, y - 26), (x + 60, y - 18), (x + 98, y + 6)]):
        c.tube(smooth(path), 9, BLOOD, depth=5)
        c.solid(ellipse(*path[-1], 7, 7), "#7a1f16", depth=2, width=1.4)
    for sx, sy, ex, ey in ((x - 120, y - 6, x - 146, y + 6), (x + 102, y + 10, x + 134, y + 34)):
        c.arrow([(sx, sy), (ex, ey)], 4, "#7a1f16", 17)
    for dx, dy in ((-100, 14), (-60, 14), (-20, 14), (24, 12), (66, 20), (60, 4), (-70, -4), (112, 36), (148, 56)):
        c.shape(ellipse(x + dx, y + dy, 4, 4), BLOOD, depth=0)
    c.solid(ellipse(x - 192, y - 18, 8, 8), "#1c2430", depth=3, width=1.2)


def _net(c: Canvas, x, y, w, h) -> None:
    """A bed of capillaries, red on one side and blue on the other."""
    for k in range(4):
        yy = y - h / 2 + h * k / 3
        c.line(smooth([(x - w / 2, y), (x - w / 4, yy), (x, yy), (x + w / 4, yy), (x + w / 2, y)]), 4.4, mix(BLOOD, OXYGEN_POOR, 0.5))


def _fish(c: Canvas, x, y) -> None:
    c.solid([(x + 186, y), (x + 250, y - 66), (x + 240, y), (x + 250, y + 66)], "#8fb3cc", depth=12, width=2.4)
    c.solid(smooth([(x - 60, y - 84), (x + 10, y - 128), (x + 96, y - 78)]) + [(x - 60, y - 84)], "#8fb3cc", depth=8, width=2.2)
    c.solid(smooth([(x - 236, y + 4), (x - 170, y - 66), (x - 20, y - 98), (x + 120, y - 58), (x + 204, y), (x + 120, y + 62), (x - 20, y + 98), (x - 170, y + 74)], True),
            "#bcd6e6", depth=44, shadow=5, width=2.8, edge="#4f7088")
    c.solid(ellipse(x - 190, y - 16, 10, 10), "#1c2430", depth=3, width=1.4)
    c.line(smooth([(x - 126, y - 62), (x - 104, y), (x - 126, y + 62)]), 3, "#4f7088", 0.8)
    c.tube(smooth([(x + 116, y + 6), (x + 90, y + 56), (x, y + 66), (x - 40, y + 54)]), 9, OXYGEN_POOR, depth=5)
    c.tube(smooth([(x - 82, y + 40), (x - 100, y + 20), (x - 92, y + 4)]), 9, OXYGEN_POOR, depth=5)
    c.tube(smooth([(x - 74, y - 34), (x - 40, y - 60), (x + 60, y - 48), (x + 116, y - 6)]), 9, BLOOD, depth=5)
    _net(c, x - 82, y - 14, 44, 46)
    _net(c, x + 116, y, 60, 50)
    _heart(c, x - 60, y + 50, 16)
    c.solid(ellipse(x - 36, y + 54, 13, 13), "#d9604f", depth=8, width=2)


def _worm(c: Canvas, x, y) -> None:
    back = smooth([(x - 196, y + 20), (x - 110, y - 8), (x, y + 12), (x + 110, y - 8), (x + 198, y + 22)])
    c.line(back, 120, "#a8604f")
    c.tube(back, 113, "#e8a898", depth=44, shadow=5)
    for k in range(4, len(back) - 3, 3):
        (ax, ay), (bx, by) = back[k - 1], back[k + 1]
        size = math.hypot(bx - ax, by - ay)
        nx, ny = (ay - by) / size, (bx - ax) / size
        c.line([(back[k][0] + 54 * nx, back[k][1] + 54 * ny), (back[k][0] - 54 * nx, back[k][1] - 54 * ny)], 1.8, "#b9705f", 0.5)
    for off, colour in ((-34, BLOOD), (34, OXYGEN_POOR)):
        c.tube([(px, py + off) for px, py in back[2:-2]], 9, colour, depth=5)
    for k in range(5):                                     # five pairs of hearts
        px, py = back[6 + 2 * k]
        c.tube(smooth([(px, py - 32), (px - 9, py), (px, py + 32)]), 13, "#a8261a", depth=8)
    for k in range(20, len(back) - 4, 4):
        px, py = back[k]
        for dx in (-7, 0, 7):
            c.line(smooth([(px, py - 32), (px + dx * 1.7, py), (px, py + 32)]), 2.6, mix(BLOOD, OXYGEN_POOR, 0.5))


def _flatworm(c: Canvas, x, y) -> None:
    c.solid(smooth([(x - 232, y), (x - 196, y - 46), (x - 164, y - 70), (x - 148, y - 42), (x - 40, y - 62), (x + 110, y - 48), (x + 236, y), (x + 110, y + 48), (x - 40, y + 62),
                    (x - 148, y + 42), (x - 164, y + 70), (x - 196, y + 46)], True), "#b9a07a", depth=36, shadow=5, width=2.8, edge="#6b5433")
    for side in (-1, 1):
        c.solid(ellipse(x - 184, y + side * 19, 11, 9), "#fdfbf2", depth=3, width=1.8)
        c.shape(ellipse(x - 188, y + side * 17, 5, 5), "#1c2430", depth=0)
    gut = "#6f5a3a"
    c.tube(smooth([(x - 150, y), (x - 60, y), (x + 16, y)]), 13, gut, depth=6)
    for side in (-1, 1):
        c.tube(smooth([(x + 10, y), (x + 40, y + side * 20), (x + 110, y + side * 24), (x + 190, y + side * 8)]), 10, gut, depth=5)
        for k in range(5):
            c.tube(smooth([(x - 126 + 28 * k, y), (x - 122 + 28 * k, y + side * 18), (x - 114 + 28 * k, y + side * 33)]), 7, gut, depth=3)
            c.tube(smooth([(x + 46 + 27 * k, y + side * 22), (x + 52 + 27 * k, y + side * 30), (x + 58 + 27 * k, y + side * (39 - 4 * k))]), 6, gut, depth=3)


def make_blood_systems(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    draw = {"shrimp": _shrimp, "fish": _fish, "earthworm": _worm, "planaria": _flatworm}
    for part, (px, py) in zip(spec.parts, corners):
        draw[part](c, px + (288 if part == "shrimp" else 302), py + 204)
    _letters(c, corners)
    return c.save(spec.asset_id)
