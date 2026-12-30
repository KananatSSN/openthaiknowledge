"""An antibody curve, plant movements, auxin in shoots, plant stress and a neuron.

Drawn with the illustration kit from ``otk.sets._support.tendril_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.tendril_diagrams import CURVE, SHOOTS

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q21: antibody level after two meetings with a germ ------------------------------------
def make_response_curve_points(spec) -> Path:
    c = Canvas(1200, 800)
    x = lambda day: 150 + 14.6 * day
    y = lambda level: 650 - 5.4 * level
    first = lambda d: 22 * (math.exp(-((d - 14) / 5.8) ** 2) if d < 14 else 0.2 + 0.8 * math.exp(-(d - 14) / 7.5))
    second = lambda d: 0 if d < 40 else 84.8 * (math.exp(-((d - 48) / 3.6) ** 2) if d < 48 else 0.66 + 0.34 * math.exp(-(d - 48) / 9))
    level = lambda d: first(d) + second(d)
    for k in range(1, 5):
        c.line([(150, y(25 * k)), (1090, y(25 * k))], 2, "#dfe5ea")
    area = [(x(0), y(0))] + [(x(d / 4), y(level(d / 4))) for d in range(257)] + [(x(64), y(0))]
    c.solid(area, "#d6eee0", depth=0, width=1, edge="#d6eee0")
    c.line(area[1:-1], 7, "#2f8a5a")
    c.arrow([(150, y(0) + 2), (150, 72)], 5, INK, 20)
    c.arrow([(148, y(0)), (1126, y(0))], 5, INK, 20)
    for day in range(0, 65, 10):
        c.line([(x(day), y(0)), (x(day), y(0) + 12)], 4, INK)
        c.text(x(day), y(0) + 38, str(day), 27)
    for day in (0, 40):
        c.arrow([(x(day), 764), (x(day), y(0) + 58)], 7, "#c0303a", 22)
        c.text(x(day) + 92, 742, "same germ", 27, "#c0303a")
    c.text(1090, 742, "days", 28)
    c.text(280, 48, "antibody in the blood", 28)
    for k, part in enumerate(spec.parts):
        day, _ = CURVE[part]
        q = (x(day), y(level(day)))
        c.label(q, {"wait": (240, 480), "first": (420, 420), "between": (640, 470), "second": (960, 104)}[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q23: plants that move -------------------------------------------------------------------
def make_plant_moves(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f5f9f3")
    green, edge = "#6fb04a", "#2f5a1a"
    for part, (px, py) in zip(spec.parts, corners):
        if part == "tube":                                  # pollen tube heading for the ovule
            c.solid(smooth([(px + 226, py + 24), (px + 410, py + 24), (px + 392, py + 74), (px + 358, py + 110), (px + 358, py + 226), (px + 418, py + 268), (px + 424, py + 336), (px + 368, py + 372), (px + 268, py + 372), (px + 212, py + 336), (px + 218, py + 268), (px + 278, py + 226), (px + 278, py + 110), (px + 244, py + 74)], True, 6), "#cfe4a0", depth=14, shadow=4, width=3.2, edge="#4a6a24")
            c.solid(ellipse(px + 318, py + 312, 66, 45), "#fdf6da", depth=5, width=2.8, edge="#8a8a3a")
            c.solid(ellipse(px + 318, py + 324, 14, 14), "#d9484a", depth=5, width=2.2, edge="#7a1a22")
            tube = smooth([(px + 300, py + 46), (px + 304, py + 100), (px + 322, py + 160), (px + 310, py + 220), (px + 317, py + 272)])
            c.line(tube, 17, "#8a5a10")
            c.line(tube, 11, "#f6cc5a")
            c.solid(ellipse(px + 298, py + 38, 27, 23), "#f2b83a", depth=8, width=2.8, edge="#7a5008")
            for a, b in ((342, 260), (296, 288), (348, 292), (330, 238), (280, 306), (356, 314)):
                c.solid(ellipse(px + a, py + b, 5, 5), "#8a4ac0", depth=1, width=1.4, edge="#4a1f7a")
        elif part == "tendril":
            c.line([(px + 420, py + 24), (px + 420, py + 368)], 27, "#5a3a18")
            c.line([(px + 420, py + 24), (px + 420, py + 368)], 20, "#b98a5a")
            stem = smooth([(px + 150, py + 368), (px + 168, py + 260), (px + 150, py + 150), (px + 172, py + 34)])
            c.line(stem, 17, edge)
            c.line(stem, 11, green)
            coil = [(px + 160, py + 232), (px + 240, py + 226), (px + 330, py + 262), (px + 390, py + 254)]
            c.line(smooth(coil), 9, edge)
            c.line(smooth(coil), 5, "#9fd06a")
            for k in range(5):
                y = py + 250 - 40 * k
                turn = smooth([(px + 392, y + 4), (px + 420, y - 4), (px + 448, y - 16)])
                c.line(turn, 10.6, edge)
                c.line(turn, 6.4, "#9fd06a")
            for x, y, a, k in ((160, 116, 200, 1), (166, 300, 188, 1), (164, 72, -8, 0.8)):
                leaf = place(smooth([(0, 0), (20, -40), (58, -32), (96, 0), (58, 32), (20, 40)], True), px + x, py + y, a, k * 0.72)
                c.solid(leaf, green, depth=8, shadow=2, width=2.6, edge=edge)
        elif part == "root":
            c.solid(rounded(px + 74, py + 128, px + 562, py + 370, 14), "#b98f62", depth=0, width=2.4, edge="#6a4a28")
            for k in range(12):
                x = px + 436 + 118 * k / 11
                c.solid(rounded(x - 6, py + 130, x + 6, py + 368, 2), mix("#b98f62", "#4a86b8", k / 13), depth=0, width=0.6, edge=mix("#b98f62", "#4a86b8", k / 13))
            for a, b in ((456, 180), (508, 230), (470, 296), (530, 316), (534, 172), (496, 348)):
                c.solid(smooth([(px + a, py + b - 17), (px + a + 11, py + b + 5), (px + a, py + b + 14), (px + a - 11, py + b + 5)], True), "#7ac0f0", depth=4, width=2, edge="#1f5a8a")
            shoot = smooth([(px + 206, py + 138), (px + 212, py + 84), (px + 204, py + 40)])
            c.line(shoot, 15, edge)
            c.line(shoot, 9, green)
            for a in (-34, 214):
                c.solid(place(smooth([(0, 0), (30, -20), (78, 0), (30, 20)], True), px + 206, py + 62, a), green, depth=8, width=2.6, edge=edge)
            root = smooth([(px + 206, py + 136), (px + 210, py + 206), (px + 252, py + 262), (px + 330, py + 288), (px + 420, py + 290)])
            c.line(root, 21, "#8a7a5a")
            c.line(root, 14, "#fbf6e6")
            for k in range(14, len(root) - 8, 7):
                x, y = root[k]
                c.line([(x, y + 7), (x - 6, y + 27)], 2.8, "#f3ead2")
        else:                                                # mimosa leaf open, then folded
            for k, (x, shut) in enumerate(((176, False), (460, True))):
                rib = [(px + x, py + 356), (px + x, py + 78)]
                c.line(rib, 9, "#6a3a3a")
                c.line(rib, 5, "#b07a5a")
                for j in range(9):
                    y = py + 98 + 27 * j
                    for s in (-1, 1):
                        a = (-68 if shut else -14) if s > 0 else (-112 if shut else 194)
                        c.solid(place(smooth([(0, 0), (24, -9), (72 if not shut else 62, 0), (24, 9)], True), px + x + 3 * s, y + (18 if shut else 0), a), "#5aa84a", depth=5, width=2, edge="#235a1f")
            c.arrow([(px + 288, py + 200), (px + 372, py + 200)], 9, INK, 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q24: auxin in shoot tips -------------------------------------------------------------------
def make_auxin_in_four_shoots(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7f9f4")
    for part, (px, py) in zip(spec.parts, corners):
        left, right = SHOOTS[part]
        x, base = px + 268, py + 366
        path = smooth([(x, base), (x - 4, py + 262), (x + 14, py + 184), (x + 66, py + 118)]) if part == "side" else smooth([(x, base), (x, py + 260), (x, py + {"cut": 190, "top": 156}.get(part, 112))])
        n = len(path)

        def edge(k, s, wide=35):
            (x0, y0), (x1, y1) = path[max(k - 1, 0)], path[min(k + 1, n - 1)]
            size = math.hypot(x1 - x0, y1 - y0) or 1
            return path[k][0] - s * wide * (y1 - y0) / size * -1, path[k][1] - s * wide * (x1 - x0) / size
        side = lambda s: [edge(k, s) for k in range(n)]
        tip = path[-1]
        (x0, y0), (x1, y1) = path[-3], path[-1]
        size = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / size, (y1 - y0) / size
        r, far = side(-1), side(1)
        cap = [] if part == "cut" else [(tip[0] + 35 * math.cos(t) * -uy * -1 + 35 * math.sin(t) * ux, tip[1] + 35 * math.cos(t) * -ux + 35 * math.sin(t) * uy) for t in [math.pi * j / 14 for j in range(1, 14)]]
        first, last = (r, far) if (r[-1][0] - tip[0]) * -uy + (r[-1][1] - tip[1]) * ux < 0 else (far, r)
        if cap and math.hypot(cap[0][0] - first[-1][0], cap[0][1] - first[-1][1]) > math.hypot(cap[-1][0] - first[-1][0], cap[-1][1] - first[-1][1]):
            cap = cap[::-1]
        c.solid(first + cap + last[::-1], "#a8d880", depth=16, shadow=4, width=3.2, edge="#2f5a1a")
        if part == "cut":
            c.solid(ellipse(tip[0], tip[1], 35, 10), "#e6f4d0", depth=2, width=2.8, edge="#2f5a1a")
        for s, count in ((-1, left), (1, right)):
            for j in range(count):
                k = n - 3 - int((n - 12) * j / max(count, 1) * (0.92 if part == "side" else 0.98))
                a, b = path[k]
                (x0, y0), (x1, y1) = path[max(k - 1, 0)], path[min(k + 1, n - 1)]
                size = math.hypot(x1 - x0, y1 - y0)
                wide = (23 if j % 2 else 11)
                c.solid(ellipse(a - s * wide * (y1 - y0) / size, b + s * wide * (x1 - x0) / size, 6, 6), "#d9408a", depth=2, width=1.6, edge="#7a1a4a")
        if part == "capped":
            c.solid(smooth([(x - 47, py + 172), (x - 47, py + 92), (x - 26, py + 60), (x + 26, py + 60), (x + 47, py + 92), (x + 47, py + 172)], True, 5), "#3a4048", depth=13, shadow=4, width=3, edge="#14181e")
        sx, sy = (x, py + 58) if part == "top" else (px + 512, py + 74)
        for k in range(12):
            t = math.tau * k / 12
            c.line([(sx + 29 * math.cos(t), sy + 29 * math.sin(t)), (sx + 41 * math.cos(t), sy + 41 * math.sin(t))], 4, "#e8a020")
        c.solid(ellipse(sx, sy, 23, 23), "#fbd040", depth=7, width=2.6, edge="#b87a08")
        if part != "top":
            for d in (0, 34):
                c.arrow([(px + 474, py + 118 + d * 1.4), (px + 398, py + 142 + d * 1.6)], 5.4, "#e8a020", 18)
    c.solid(ellipse(430, 857, 9, 9), "#d9408a", depth=3, width=1.8, edge="#7a1a4a")
    c.text(486, 857, "auxin", 25)
    c.solid(rounded(640, 841, 676, 873, 8), "#3a4048", depth=6, width=2.4, edge="#14181e")
    c.text(760, 857, "dark cap", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q26: plants under stress -----------------------------------------------------------------------
def make_stress_answers(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7f9f7")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 208
        if part == "drought":
            c.solid(rounded(px + 74, py + 74, px + 562, py + 366, 18), "#d6e8b8", depth=0, width=2.4, edge="#8aa85a")
            for x, y, a in ((-168, -72, 10), (172, -70, -14), (-170, 76, -8), (168, 82, 12)):
                c.solid(blob(cx + x, cy + y + 12, 74, 56, 0.09, abs(int(x)) % 9 + 2), "#e6f2cc", depth=4, width=2.4, edge="#8aa85a")
            for s in (-1, 1):
                guard = smooth([(cx, cy - 104), (cx + s * 46, cy - 92), (cx + s * 66, cy + 10), (cx + s * 46, cy + 114), (cx, cy + 126), (cx + s * 7, cy + 60), (cx + s * 3, cy + 10), (cx + s * 7, cy - 40)], True)
                c.solid(guard, "#7ab84a", depth=15, shadow=2, width=3.2, edge="#2a5a1a")
                for a, b in ((34, -58), (42, -10), (42, 38), (32, 84)):
                    c.solid(ellipse(cx + s * a, cy + b, 10, 7, 30), "#3f8a2a", depth=3, width=1.6, edge="#1f4a14")
                c.arrow([(cx + s * 78, cy + 10), (cx + s * 134, cy + 10)], 7, "#2a7fc0", 22)
            c.line(smooth([(cx, cy - 84), (cx + 3, cy + 10), (cx, cy + 106)]), 4, "#14300c")
        elif part == "flood":
            c.solid(rounded(px + 74, py + 74, px + 562, py + 366, 18), "#a8d4ee", depth=0, width=2.4, edge="#5a9ac0")
            for k in range(4):
                c.line(smooth([(px + 90 + 118 * j, py + 100 + 72 * k + (7 if j % 2 else -7)) for j in range(5)]), 3, "#d6ecf8")
            c.solid(ellipse(cx, cy + 10, 146, 142), "#d9c08a", depth=10, shadow=4, width=3.4, edge="#6a4a1a")
            c.solid(ellipse(cx, cy + 10, 130, 126), "#f6ecd0", depth=4, width=2.2, edge="#a58a4a")
            for k in range(10):
                t = math.tau * k / 10
                c.solid(place(smooth([(-29, -14), (0, -23), (29, -14), (31, 17), (0, 25), (-31, 17)], True), cx + 87 * math.cos(t), cy + 10 + 84 * math.sin(t), math.degrees(t) + 90, 0.8), "#ffffff", depth=0, shadow=0, width=3, edge="#8a6a2a")
            c.solid(ellipse(cx, cy + 10, 43, 42), "#e8b87a", depth=7, width=2.8, edge="#7a4a10")
            for k in range(5):
                t = math.tau * k / 5
                c.solid(ellipse(cx + 21 * math.cos(t), cy + 10 + 21 * math.sin(t), 9, 9), "#ffffff", depth=0, width=2.8, edge="#c03a3a")
        elif part == "salt":
            c.solid(rounded(px + 74, py + 74, px + 562, py + 366, 18), "#c8a274", depth=0, width=2.4, edge="#7a5428")
            hair = smooth([(px + 86, py + 124), (px + 206, py + 122), (px + 226, py + 176), (px + 380, py + 178), (px + 486, py + 190), (px + 500, py + 216), (px + 480, py + 244), (px + 370, py + 250), (px + 228, py + 254), (px + 206, py + 318), (px + 86, py + 320)], True, 8)
            c.solid(hair, "#f3f0d4", depth=14, shadow=3, width=3.4, edge="#7a6a2a")
            c.solid(ellipse(px + 134, py + 270, 25, 22), "#8f7fc0", depth=7, width=2.4, edge="#4a3f7a")
            for k in range(20):
                x = px + (112 + 17 * k if k < 20 else 0)
                y = py + 216 + 26 * math.sin(k * 2.3) * (1.9 if k < 6 else 0.75)
                c.solid([(x + 9 * math.cos(math.radians(60 * j)), y + 9 * math.sin(math.radians(60 * j))) for j in range(6)], "#6ab04a", depth=3, width=1.8, edge="#2a5a1a")
            for a, b in ((286, 116), (356, 132), (426, 108), (512, 138), (540, 210), (516, 290), (436, 306), (352, 296), (276, 318), (470, 342), (330, 348)):
                c.solid(rounded(px + a - 8, py + b - 8, px + a + 8, py + b + 8, 2), "#ffffff", depth=3, width=2.2, edge="#5a6672")
            c.arrow([(px + 548, py + 172), (px + 492, py + 200)], 7, "#2a7fc0", 22)
            c.arrow([(px + 402, py + 292), (px + 402, py + 236)], 7, "#2a7fc0", 22)
        else:
            c.solid(rounded(px + 74, py + 74, px + 562, py + 366, 18), "#e4f1fa", depth=0, width=2.4, edge="#9fc4dc")
            for x, y, r in ((140, 118, 27), (268, 104, 21), (396, 122, 27), (508, 106, 22)):
                for j in range(3):
                    u, v = math.cos(math.radians(60 * j + 30)), math.sin(math.radians(60 * j + 30))
                    c.line([(px + x - r * u, py + y - r * v), (px + x + r * u, py + y + r * v)], 4.6, "#5a9ac8")
                    for s in (-1, 1):
                        q = (px + x + s * r * 0.62 * u, py + y + s * r * 0.62 * v)
                        for w in (-40, 40):
                            t = math.atan2(s * v, s * u) + math.radians(w)
                            c.line([q, (q[0] + 0.3 * r * math.cos(t), q[1] + 0.3 * r * math.sin(t))], 3.4, "#5a9ac8")
            for row in (-1, 1):
                for k in range(15):
                    x, y = px + 98 + 31.5 * k, py + 252 + row * 73
                    for s in (-1, 1):
                        bent = k % 3 != 1
                        tail = [(x + 5 * s, y - row * 12), (x + 5 * s, y - row * 34), (x + (13 * s if bent else 5 * s), y - row * 49), (x + (9 * s if bent else 5 * s), y - row * 66)]
                        c.line(tail, 4.2, "#c8862a")
                    c.solid(ellipse(x, y, 13, 13), "#f2c24a", depth=6, width=2.2, edge="#7a5208")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q30: a neuron, numbered ---------------------------------------------------------------------------
def make_neuron_parts(spec) -> Path:
    c = Canvas(1200, 720)
    tone, dark = "#f2c87a", "#7a5010"
    cx, cy = 290, 370
    arms = [[(cx - 60, cy - 50), (150, 270), (92, 180)], [(150, 270), (76, 268)], [(cx - 10, cy - 70), (268, 210), (300, 104)], [(268, 210), (208, 118)],
            [(cx - 70, cy + 20), (140, 410), (66, 396)], [(140, 410), (80, 480)], [(cx - 20, cy + 70), (244, 540), (180, 630)], [(244, 540), (290, 640)], [(cx + 40, cy - 60), (372, 250), (400, 160)], [(cx + 40, cy + 60), (360, 500), (392, 590)]]
    for wide, shade in ((25, dark), (17, tone)):
        for k, arm in enumerate(arms):
            c.line(smooth(arm), wide if k in (0, 2, 4, 6, 8, 9) else wide - 7, shade)
    axon = smooth([(cx + 60, cy), (500, 372), (760, 366), (960, 370)])
    c.line(axon, 23, dark)
    c.line(axon, 15, tone)
    ends = [[(950, 370), (1030, 300), (1086, 216)], [(950, 370), (1050, 360), (1120, 330)], [(950, 370), (1040, 440), (1096, 520)], [(1030, 300), (1096, 280)], [(1040, 440), (1116, 436)]]
    for wide, shade in ((15, dark), (8.4, tone)):
        for e in ends:
            c.line(smooth(e), wide, shade)
    for e in ends:
        c.solid(ellipse(*e[-1], 17, 17), "#e8924a", depth=6, width=2.8, edge="#7a3a0a")
    c.solid(smooth([(cx - 104, cy - 12), (cx - 66, cy - 76), (cx + 8, cy - 100), (cx + 72, cy - 64), (cx + 112, cy), (cx + 70, cy + 66), (cx - 4, cy + 98), (cx - 74, cy + 66)], True), tone, depth=32, shadow=5, width=3.6, edge=dark)
    for a, b in ((-62, -16), (-50, 34), (-18, 62), (30, 58), (62, 24), (62, -26), (26, -62), (-24, -66), (-72, 14), (4, 78)):
        c.solid(blob(cx + a, cy + b, 12, 7, 0.15, abs(a) % 7 + 2), "#a56a9a", depth=2, width=1.6, edge="#5a2a54")
    c.solid(ellipse(cx, cy - 4, 40, 38), "#8f7fd0", depth=12, width=3, edge="#3a2f70")
    c.solid(ellipse(cx + 4, cy - 6, 12, 12), "#4a3a8a", depth=4, width=1.8, edge="#2a1f5a")
    for k in range(4):
        x0 = 448 + 128 * k
        c.solid(rounded(x0, 338, x0 + 108, 402, 29), "#a8cce8", depth=17, shadow=3, width=3.2, edge="#2f5a7a")
        c.solid(ellipse(x0 + 54, 348, 14, 6.4), "#6a7ab8", depth=2, width=1.6, edge="#2f3a70")
    tips = {"dendrite": ((150, 268), (150, 70)), "body": ((cx + 44, cy + 40), (480, 560)), "axon": ((630, 366), (690, 210)), "ending": ((1096, 520), (980, 630))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)
