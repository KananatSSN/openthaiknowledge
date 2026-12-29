"""Kinds of immunity, broken nights, directions of growth, cytokinin in leaves and ripening fruit.

Drawn with the illustration kit from ``otk.sets._support.ripen_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.ripen_diagrams import LEAVES, NIGHTS, PEAKS

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

RED, GREEN, BROWN = "#d0304a", "#5fa84a", "#8a5a34"


def _germ(c: Canvas, x: float, y: float, colour: str, turn: float = 0) -> None:
    pts = place(rounded(-27, -11, 27, 11, 11), x, y, turn)
    for k in range(-2, 3):
        for s in (-1, 1):
            a, b = place([(10 * k, s * 9), (11 * k, s * 19)], x, y, turn)
            c.line([a, b], 2.6, mix(colour, "#1c2430", 0.5))
    c.solid(pts, colour, depth=8, width=2.2, edge=mix(colour, "#1c2430", 0.6))


# ---- Q21: kinds of defence ----------------------------------------------------
def make_guard_kinds(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f5f8fc")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 317, py + 200
        if part == "many_kinds":                           # lymphocytes, each with its own receptor
            shapes = {"tri": [(-11, 11), (11, 11), (0, -11)], "square": [(-10, -10), (10, -10), (10, 10), (-10, 10)],
                      "round": ellipse(0, 0, 11, 11), "kite": [(0, -14), (11, 0), (0, 14), (-11, 0)]}
            tones = ("#e0803a", "#3f8fd0", "#5fa84a", "#a05ac0", "#d0304a", "#c9a010")
            for k in range(6):
                x, y = px + 156 + 160 * (k % 3), py + 118 + 172 * (k // 3)
                name = ("tri", "square", "round", "kite", "square", "tri")[k]
                for j in range(8):
                    a = math.radians(45 * j + 22)
                    tip = (x + 62 * math.cos(a), y + 62 * math.sin(a))
                    c.line([(x + 40 * math.cos(a), y + 40 * math.sin(a)), tip], 5, INK)
                    c.solid(place(shapes[name], *tip, 45 * j + 112 + (180 if k == 5 else 0), 0.86), tones[k], depth=4, width=1.8, edge=mix(tones[k], "#1c2430", 0.6))
                c.solid(ellipse(x, y, 44, 44), "#dbe6f2", depth=17, shadow=3, width=2.8, edge="#4a6a8a")
                c.solid(ellipse(x, y, 29, 29), "#8f9fd0", depth=11, width=2, edge="#3f4f8a")
        elif part == "memory":
            x0, base = px + 112, py + 318
            c.line([(x0, py + 70), (x0, base), (px + 552, base)], 4, INK)
            wave = [(x0, base - 4)]
            for t in range(1, 101):
                first = 62 * math.exp(-((t - 30) / 9) ** 2)
                second = 226 / (1 + math.exp(-(t - 63) / 1.7)) * (1 - 0.0042 * max(0, t - 68) ** 1.2)
                wave.append((x0 + 4.3 * t, base - 4 - first - second))
            c.line(wave, 8, RED)
            for t in (14, 55):
                c.arrow([(x0 + 4.3 * t, base + 52), (x0 + 4.3 * t, base + 10)], 7, INK, 22)
                _germ(c, x0 + 4.3 * t + 48, base + 38, "#7fb84a", 0)
        elif part == "engulf":
            c.solid(blob(cx + 30, cy, 150, 126, 0.07, 9), "#f2d6a8", depth=38, shadow=5, width=3.2, edge="#9a6a2a")
            c.solid(smooth([(cx + 62, cy - 58), (cx + 118, cy - 36), (cx + 116, cy + 26), (cx + 78, cy + 30), (cx + 84, cy - 12), (cx + 52, cy - 22)], True), "#a884c8", depth=14, width=2.8, edge="#4a2f7a")
            for x, y, tone, a in ((-46, -40, "#7fb84a", 24), (-28, 54, "#e08a4a", -30), (52, 74, "#5a9ad0", 10)):
                c.solid(ellipse(cx + x, cy + y, 42, 34), "#fbf0dc", depth=6, width=2.4, edge="#b9874a")
                _germ(c, cx + x, cy + y, tone, a)
            for s in (-1, 1):
                c.line(smooth([(cx - 100, cy + s * 46), (cx - 158, cy + s * 58), (cx - 196, cy + s * 34)]), 33, "#9a6a2a")
                c.line(smooth([(cx - 100, cy + s * 46), (cx - 158, cy + s * 58), (cx - 196, cy + s * 34)]), 27, "#f2d6a8")
            _germ(c, cx - 170, cy, "#7fb84a", 80)
        else:                                              # layered skin with germs outside
            c.solid([(px + 74, py + 330), (px + 562, py + 330), (px + 562, py + 258), (px + 74, py + 258)], "#f6c4b4", depth=0, width=0.1, edge="#f6c4b4")
            for row in range(4):
                h = 17 + 6 * row
                y = py + 156 + (0, 27, 58, 96)[row]
                count = (7, 6, 7, 6)[row]
                for k in range(count):                     # rows of 7 and 6 lie like bricks
                    w = 244 / count - 2
                    x = px + 74 + 488 * (k + 0.5) / count
                    c.solid(rounded(x - w, y - h / 2 - 3, x + w, y + h / 2 + 3, 9), ("#e8b88a", "#eebf98", "#f2a890", "#ee9a84")[row], depth=6, width=2.2, edge="#8a4a34")
                    if row > 1:
                        c.solid(ellipse(x, y, 11, 8), "#8a4a7a", depth=3, width=1.4)
            for x, y, tone, a in ((132, 92, "#7fb84a", 20), (236, 66, "#e08a4a", -26), (330, 104, "#5a9ad0", 8), (428, 64, "#7fb84a", -14), (512, 104, "#e08a4a", 34)):
                _germ(c, px + x, py + y, tone, a)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q22: a day of light and dark ----------------------------------------------
def make_night_breaks(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6f9fc")
    for part, (px, py) in zip(spec.parts, corners):
        x0, x1, y = px + 92, px + 548, py + 218
        per = (x1 - x0) / 24
        at = 0.0
        for hours, light in NIGHTS[part]:
            a, b = x0 + per * at, x0 + per * (at + hours)
            c.solid([(a, y - 46), (b, y - 46), (b, y + 46), (a, y + 46)], "#ffe27a" if light else "#2c3a5e", depth=0, width=2.6, edge=INK)
            mid = (a + b) / 2
            if light and hours > 2:
                for k in range(8):
                    q = math.radians(45 * k)
                    c.line([(mid + 26 * math.cos(q), y - 98 + 26 * math.sin(q)), (mid + 38 * math.cos(q), y - 98 + 38 * math.sin(q))], 5, "#e0901a")
                c.solid(ellipse(mid, y - 98, 21, 21), "#ffc83a", depth=8, width=2.4, edge="#a5640a")
            elif not light and hours > 3:
                c.solid(smooth([(mid - 4, y - 124), (mid + 21, y - 104), (mid + 13, y - 76), (mid - 18, y - 74), (mid + 1, y - 90), (mid + 5, y - 108)], True), "#c9d4ea", depth=6, width=2.4, edge="#4a5a7e")
            at += hours
        c.line([(x0, y + 74), (x1, y + 74)], 3.4, INK)
        for hour in range(0, 25, 4):
            x = x0 + per * hour
            c.line([(x, y + 66), (x, y + 82)], 3.4, INK)
            c.text(x, y + 104, str(hour), 23)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q23: which way parts turn --------------------------------------------------
def _grain(c: Canvas, x: float, y: float) -> None:
    c.solid(ellipse(x, y, 8, 6.5), "#6a4fa0", depth=3, width=1.6, edge="#2f1f5a")


def make_growing_toward(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f4f8ee")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "to_light":
            c.solid(rounded(px + 74, py + 312, px + 562, py + 374, 16), BROWN, depth=0, width=2, edge="#4a2a10")
            stem = smooth([(px + 250, py + 318), (px + 250, py + 232), (px + 278, py + 156), (px + 352, py + 110)])
            c.line(stem, 38, "#2f5a1f")
            c.tube(stem, 30, "#8fc86a", depth=11)
            for q, a in (((px + 372, py + 82), -62), ((px + 392, py + 116), -8)):
                c.solid(place(smooth([(-34, 0), (0, -15), (42, 0), (0, 15)], True), *q, a), GREEN, depth=9, shadow=2, width=2.4, edge="#2f5a1f")
            for k in range(9):                             # auxin gathers on the shaded side
                q = stem[int((len(stem) - 1) * (0.18 + 0.082 * k))]
                n = stem[min(len(stem) - 1, int((len(stem) - 1) * (0.18 + 0.082 * k)) + 1)]
                d = math.hypot(n[0] - q[0], n[1] - q[1]) or 1
                c.solid(ellipse(q[0] + 9 * (n[1] - q[1]) / d, q[1] - 9 * (n[0] - q[0]) / d, 6, 6), RED, depth=2, width=1.4, edge="#5a0f1c")
            c.solid([(px + 484, py + 66), (px + 528, py + 34), (px + 550, py + 74), (px + 508, py + 106)], "#8f9cab", depth=9, shadow=2, width=2.6, edge="#3f4a58")
            c.solid(ellipse(px + 494, py + 88, 21, 21), "#ffe27a", depth=8, width=2.4, edge="#a5820a")
            for k in range(3):
                c.arrow([(px + 470 - 6 * k, py + 82 + 24 * k), (px + 428 - 6 * k, py + 90 + 30 * k)], 5, "#e0901a", 17)
        elif part in ("down", "to_water"):
            wet = part == "to_water"
            c.solid(rounded(px + 74, py + 70, px + 562, py + 374, 18), "#c99a68", depth=0, width=2, edge="#7a4f24")
            if wet:
                c.solid(smooth([(px + 430, py + 74), (px + 412, py + 150), (px + 436, py + 220), (px + 408, py + 300), (px + 424, py + 370)]) + [(px + 546, py + 372), (px + 560, py + 356), (px + 560, py + 86), (px + 546, py + 72)], "#7a5a48", depth=0, width=1, edge="#7a5a48")
                for x, y in ((468, 118), (520, 160), (470, 214), (524, 258), (476, 312), (526, 338)):
                    c.solid(smooth([(px + x, py + y - 19), (px + x + 12, py + y + 5), (px + x, py + y + 16), (px + x - 12, py + y + 5)], True), "#6fb8e8", depth=5, width=1.8, edge="#1f5a8a")
            for x, y, r in ((114, 330, 9), (170, 262, 7), (128, 176, 8), (330, 338, 8), (372, 110, 7), (232, 344, 6), (104, 250, 6), (300, 100, 6)):
                c.solid(ellipse(px + x, py + y, r, r * 0.8), "#a57848", depth=2, width=1.2, edge="#7a4f24")
            root = smooth([(px + 118, py + 118), (px + 210, py + 122), (px + 282, py + 152), (px + 352, py + 182 if wet else py + 226)] if wet else [(px + 118, py + 118), (px + 240, py + 122), (px + 306, py + 174), (px + 316, py + 286)])
            c.line(root, 57, "#8a7a4a")
            c.tube(root, 49, "#f6efd6", depth=16)
            end, before = root[-1], root[-6]
            angle = math.degrees(math.atan2(end[1] - before[1], end[0] - before[0]))
            c.solid(place(smooth([(-26, -29), (12, -25), (38, 0), (12, 25), (-26, 29)]), *end, angle), "#e8d29a", depth=12, width=3, edge="#8a7a4a")
            for a, b in ((-12, -13), (4, -9), (18, -3), (-12, 2), (4, 6), (-10, 15), (14, 10)) if not wet else ((2, 2),):
                _grain(c, *place([(a, b)], *end, angle)[0])
            if not wet:                                    # grains settle on the lower face
                c.arrow([(px + 452, py + 172), (px + 452, py + 276)], 9, INK, 27)
        else:                                              # a snap trap seen from the front
            for s in (-1, 1):
                lobe = [(px + 318, py + 306), *smooth([(px + 318, py + 306), (px + 318 + s * 104, py + 290), (px + 318 + s * 172, py + 190), (px + 318 + s * 138, py + 92), (px + 318 + s * 46, py + 122), (px + 318, py + 306)])[1:-1]]
                for k in range(11):
                    a = math.radians(-96 + 16 * k)
                    x, y = 318 + s * (112 + 66 * math.cos(a)), 188 + 106 * math.sin(a)
                    c.line([(px + x, py + y), (px + x + s * 30 * math.cos(a), py + y + 32 * math.sin(a))], 6, "#3f7a2a")
                c.solid(lobe, "#8fc05a", depth=20, shadow=4, width=3.2, edge="#2f5a1f")
                c.solid(place(ellipse(0, 0, 62, 78), px + 318 + s * 92, py + 200, s * 24), "#e07a80", depth=17, width=1.8, edge="#a53a4a")
                for dx, dy in ((74, 162), (120, 198), (74, 228)):
                    c.line([(px + 318 + s * dx, py + dy + 14), (px + 318 + s * (dx - 8), py + dy - 18)], 4.6, INK)
                    c.solid(ellipse(px + 318 + s * dx, py + dy + 14, 5, 4), INK, depth=0, width=1)
            c.line([(px + 318, py + 304), (px + 318, py + 368)], 20, "#2f5a1f")
            c.tube([(px + 318, py + 304), (px + 318, py + 368)], 14, "#8fc05a", depth=5)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q25: heat, a cytokinin gene and old leaves ---------------------------------
def _leaf_shape(x: float, y: float, half: float, tall: float):
    return smooth([(x, y - tall), (x + half * 0.72, y - tall * 0.5), (x + half, y + tall * 0.08), (x + half * 0.6, y + tall * 0.66), (x, y + tall), (x - half * 0.6, y + tall * 0.66), (x - half, y + tall * 0.08), (x - half * 0.72, y - tall * 0.5)], True)


def make_cytokinin_leaves(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8faf3")
    for part, (px, py) in zip(spec.parts, corners):
        heated, level, old = LEAVES[part]
        x = px + 162
        c.line([(x, py + 298), (x, py + 344)], 9, "#3f7a2a")
        c.solid(_leaf_shape(x, py + 182, 80, 126), "#7fbf5a", depth=20, shadow=4, width=3, edge="#2f5a1f")
        c.line([(x, py + 74), (x, py + 300)], 4, "#3f7a2a")
        c.solid([(x - 44, py + 160), (x - 4, py + 160), (x - 4, py + 204), (x - 44, py + 204)], "#ff8a4a" if heated else "#7fbf5a", depth=0, width=3.4, edge="#a52a10" if heated else "#ffffff")
        if heated:
            for k in range(3):
                c.line(smooth([(x - 38 + 14 * k, py + 148), (x - 32 + 14 * k, py + 136), (x - 42 + 14 * k, py + 126), (x - 36 + 14 * k, py + 112)]), 4.2, "#d0401a")
        base = py + 318
        c.line([(px + 286, py + 66), (px + 286, base), (px + 384, base)], 4, INK)
        for k in range(1, 5):
            c.line([(px + 279, base - 58 * k), (px + 293, base - 58 * k)], 3, INK)
        c.solid([(px + 310, base), (px + 310, base - 2.6 * level), (px + 366, base - 2.6 * level), (px + 366, base)], "#3f8fd0", depth=8, width=2.4)
        x = px + 484
        c.line([(x, py + 298), (x, py + 344)], 9, "#8a6a2a" if old else "#3f7a2a")
        c.solid(_leaf_shape(x, py + 182, 66, 126), "#e8c84a" if old else "#7fbf5a", depth=20, shadow=4, width=3, edge="#8a6a1a" if old else "#2f5a1f")
        c.line([(x, py + 74), (x, py + 300)], 4, "#a5822a" if old else "#3f7a2a")
        if old:
            for dx, dy, r in ((-30, -20, 11), (26, 36, 13), (-20, 58, 8), (22, -46, 8)):
                c.solid(blob(x + dx, py + 182 + dy, r, r * 0.8, 0.15, int(r)), "#b9803a", depth=2, width=1.2, edge="#8a5a1a")
    c.solid(rounded(216, 843, 244, 871, 4), "#ff8a4a", depth=0, width=3, edge="#a52a10")
    c.text(334, 857, "heated", 25)
    c.solid(rounded(440, 843, 468, 871, 4), "#3f8fd0", depth=5, width=2.4)
    c.text(570, 857, "cytokinin", 25)
    c.text(838, 857, "right: 12 weeks later", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q27: ripening fruit --------------------------------------------------------
def make_ripening_curves(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbf9f3")
    for part, (px, py) in zip(spec.parts, corners):
        x0, base, per = px + 100, py + 306, 23.2
        peak = PEAKS[part]
        for k in range(1, 5):
            c.line([(x0, base - 56 * k), (px + 552, base - 56 * k)], 1.8, "#e6e1d4")
        if part == "gassed":                               # gas given on day 1
            c.arrow([(x0 + per, py + 84), (x0 + per, base - 92)], 7, "#e07a1a", 22)
        air, gas = [], []
        for t in range(0, 96):
            day = t / 5
            rise = 0 if peak is None else 168 * math.exp(-((day - peak) / (1.9 if day < peak else 3.0)) ** 2)
            air.append((x0 + per * day, base - 62 + 1.5 * day - rise))
            puff = 0 if peak is None else 118 * math.exp(-((day - peak - 0.7) / (1.6 if day < peak + 0.7 else 2.6)) ** 2)
            gas.append((x0 + per * day, base - 13 - puff))
        c.line(air, 8, "#3f6fc0")
        for a in range(0, 95, 4):
            c.line(gas[a:a + 3], 7, "#e07a1a")
        c.line([(x0, py + 60), (x0, base), (px + 556, base)], 4, INK)
        for day in range(0, 20, 5):
            c.line([(x0 + per * day, base), (x0 + per * day, base + 9)], 3.4, INK)
            c.text(x0 + per * day, base + 29, str(day), 22)
        c.text(px + 326, base + 62, "days after picking", 22)
    c.line([(330, 857), (392, 857)], 8, "#3f6fc0")
    c.text(490, 857, "respiration", 25)
    for k in range(3):
        c.line([(646 + 23 * k, 857), (660 + 23 * k, 857)], 7, "#e07a1a")
    c.text(790, 857, "ethylene", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
