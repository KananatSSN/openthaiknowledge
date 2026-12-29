"""Growing populations, energy budgets, cohorts, desert plants and rabbit burrows.

Drawn with the illustration kit from ``otk.sets._support.meadow_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

GREEN, GREEN_EDGE = "#8cc26e", "#2f6a2a"


# ---- Q72: two growing populations -------------------------------------------
def make_growth_points(spec) -> Path:
    from otk.sets._support.meadow_diagrams import LIMIT, POINTS, size
    c = Canvas(1240, 860)
    c.solid(rounded(12, 12, 1228, 848, 30), "#fbfcfd", depth=0, width=2.2, edge="#c3ced9")
    x0, x1, y0, y1 = 150, 1130, 80, 720

    def at(time, count):
        return x0 + (x1 - x0) * time / 16, y1 - (y1 - y0) * count / 125
    for k in range(1, 6):
        c.line([at(0, 25 * k), at(16, 25 * k)], 2, "#e6ebef")
    for k in range(40):
        x = x0 + 25 * k
        if x + 13 < x1:
            c.line([(x, at(0, LIMIT)[1]), (x + 13, at(0, LIMIT)[1])], 3.4, "#8a94a0")
    c.text(1012, at(0, LIMIT)[1] - 26, "carrying capacity", 27, "#5a6875")
    c.line([at(0.05 * k, size("limited", 0.05 * k)) for k in range(321)], 8, "#2f8a3a")
    c.line([at(0.05 * k, size("free", 0.05 * k)) for k in range(151) if size("free", 0.05 * k) < 123], 8, "#d9762a")
    c.line([(x0, y0 - 16), (x0, y1), (x1 + 16, y1)], 4.6, INK)
    c.text(640, 772, "time", 31)
    c.text(268, 46, "population size", 31)
    badge = {"early": (-6, -110), "late": (-110, -40), "middle": (110, 60), "full": (0, 120)}
    for i, part in enumerate(spec.parts):
        curve, time = POINTS[part]
        x, y = at(time, size(curve, time))
        c.label((x, y), (x + badge[part][0], y + badge[part][1]), str(i + 1))
    return c.save(spec.asset_id)


def _snake(c, x, y):
    pts = smooth([(-120, 8), (-86, -22), (-48, 6), (-10, 26), (30, -4), (66, -24), (102, -8)])
    c.line(place(pts, x, y), 28, "#3f5a24")
    c.line(place(pts, x, y), 21, "#9abf5a")
    for q in place(pts[4:-6:7], x, y):
        c.solid(ellipse(q[0], q[1], 6, 5), "#5a7a2f", depth=0, width=1)
    c.solid(place(smooth([(88, -22), (122, -26), (146, -8), (124, 8), (90, 6)], True), x, y), "#9abf5a", depth=8, width=2.6, edge="#3f5a24")
    c.solid(ellipse(x + 124, y - 13, 4.6, 4.6), "#1f2933", depth=0, width=1)
    c.line([(x + 146, y - 8), (x + 162, y - 8)], 3, "#c0302a")


def _bird(c, x, y, size=1.0, tone="#c98a4a", face=1):
    def p(points):
        return [(x + face * (u - x), v) for u, v in place(points, x, y, 0, size)]
    c.solid(p([(-52, -8), (-122, -30), (-116, -4), (-122, 16), (-50, 14)]), mix(tone, "#3a2410", 0.3), depth=5, width=2.2, edge="#4a2f14")
    for u in (-6, 14):
        c.line(p([(u, 34), (u + 2, 62), (u + 14, 64)]), 4 * size, "#8a5a1c")
    c.solid(p(smooth([(-64, 0), (-36, -34), (14, -40), (44, -66), (78, -60), (86, -34), (66, 4), (34, 36), (-20, 40), (-52, 24)], True)), tone, depth=16 * size, shadow=2, width=2.8, edge="#4a2f14")
    c.solid(p([(83, -50), (112, -40), (82, -32)]), "#f0a81a", depth=3, width=2, edge="#7a4a0a")
    c.solid(p(smooth([(-44, -6), (-6, -20), (28, -4), (6, 18), (-30, 18)], True)), mix(tone, "#3a2410", 0.22), depth=7 * size, width=2, edge="#4a2f14")
    c.solid(p(ellipse(64, -46, 5, 5)), "#1f2933", depth=0, width=1)


def _caterpillar(c, x, y):
    for k in range(7):
        u, v = x - 96 + 30 * k, y + (-12 if k % 2 else 2)
        for s in (-6, 7):
            c.line([(u + s, v + 18), (u + s, v + 33)], 4, "#4a6a1c")
        c.solid(ellipse(u, v, 24, 23), "#b9d85a" if k % 2 else "#a5c944", depth=9, width=2.4, edge="#4a6a1c")
    c.solid(ellipse(x + 112, y - 6, 24, 25), "#e8a53a", depth=9, width=2.6, edge="#7a4a0a")
    c.solid(ellipse(x + 120, y - 10, 4, 4), "#1f2933", depth=0, width=1)
    for d in (-6, 8):
        c.line([(x + 112 + d, y - 29), (x + 116 + 2 * d, y - 46)], 3, "#7a4a0a")


def _fish(c, x, y):
    c.solid(place([(-70, 0), (-124, -36), (-108, 0), (-124, 36)], x, y), "#5f9fc8", depth=6, width=2.6, edge="#1f4a6a")
    c.solid(place([(-20, -34), (20, -60), (46, -30)], x, y), "#5f9fc8", depth=4, width=2.4, edge="#1f4a6a")
    c.solid(place(smooth([(-78, 0), (-30, -36), (40, -38), (104, 2), (40, 38), (-30, 34)], True), x, y), "#8fc4e2", depth=16, shadow=2, width=2.8, edge="#1f4a6a")
    c.line(place(smooth([(54, -30), (44, 0), (54, 30)]), x, y), 3, "#1f4a6a")
    c.solid(ellipse(x + 74, y - 8, 6, 6), "#1f2933", depth=0, width=1)


# ---- Q73: where 200 joules go -----------------------------------------------
def make_energy_budgets(spec) -> Path:
    from otk.sets._support.meadow_diagrams import BUDGETS
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfaf5")
    animals = {"snake": _snake, "bird": _bird, "caterpillar": _caterpillar, "fish": _fish}
    tones = (("#a5794a", "faeces"), ("#d9584a", "respiration"), ("#4fa05a", "body growth"))
    for part, (px, py) in zip(spec.parts, corners):
        if part == "bird":
            _bird(c, px + 312, py + 78, 0.86)
        else:
            animals[part](c, px + 318, py + 74)
        x0, x1, wide = px + 128, px + 400, 0.82
        top = py + 172
        total = 200 * wide
        c.solid([(px + 46, top), (x0, top), (x0, top + total), (px + 46, top + total)], "#f2cf6a", depth=0, width=0.1, edge="#f2cf6a")
        c.text(px + 87, top + total / 2, "200 J", 24)
        start, end = top, py + 150
        for (tone, _), joules in zip(tones, BUDGETS[part]):
            tall = max(3.0, joules * wide)
            slot = end + (tall if tall > 34 else 34) / 2
            upper = [(x0 + (x1 - x0) * k / 20, start + (slot - tall / 2 - start) * (3 * (k / 20) ** 2 - 2 * (k / 20) ** 3)) for k in range(21)]
            lower = [(u, v + tall) for u, v in upper]
            c.solid([*upper, *lower[::-1]], mix(tone, "#ffffff", 0.35), depth=0, width=1.6, edge=tone)
            head = max(tall / 2 + 9, 15)
            c.solid([(x1, slot - head), (x1 + 30, slot), (x1, slot + head)], tone, depth=3, width=1.8)
            c.text(x1 + 92, slot, f"{joules} J", 28, mix(tone, "#101418", 0.3))
            start += joules * wide
            end = slot + max(tall, 34) / 2 + 17
    for x, (tone, name), gap in ((250, tones[0], 78), (480, tones[1], 114), (760, tones[2], 124)):
        c.solid(rounded(x - 18, 844, x + 18, 870, 7), tone, depth=5, width=2)
        c.text(x + gap, 857, name, 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q74: what is left of a cohort ------------------------------------------
def make_cohort_bars(spec) -> Path:
    from otk.sets._support.meadow_diagrams import COHORTS
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfcfd")
    for part, (px, py) in zip(spec.parts, corners):
        x0, x1, y0, y1 = px + 128, px + 552, py + 86, py + 338

        def level(count, y0=y0, y1=y1):
            return y1 - (y1 - y0) * (math.log10(count) - 0.7) / 2.3
        for count in (10, 100, 1000):
            c.line([(x0, level(count)), (x1, level(count))], 1.8, "#d3dae0")
            c.text(px + 84, level(count), str(count), 22)
        step = (x1 - x0) / 11
        for k, count in enumerate(COHORTS[part]):
            c.solid([(x0 + step * k + 5, level(count)), (x0 + step * (k + 1) - 5, level(count)), (x0 + step * (k + 1) - 5, y1), (x0 + step * k + 5, y1)], "#5f9fd0", depth=6, width=1.8, edge="#1f4a6a")
        c.line([(x0, y0 - 14), (x0, y1), (x1, y1)], 4, INK)
        c.text(x0 + step / 2, py + 361, "0", 22)
        c.text(x1 - step / 2, py + 361, "100%", 22)
    c.text(604, 857, "survivors from 1000 born, against share of the longest life", 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q75: plants and dry ground ---------------------------------------------
def make_desert_answers(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        x0, x1, y0, y1 = px + 88, px + 562, py + 16, py + 376
        ground = {"cactus": py + 300, "deep_root": py + 130, "seed": py + 210, "broad_leaf": py + 300}[part]
        wet = part == "broad_leaf"
        sky = ("#bfe0ea", "#e8f4ea") if wet else ("#9fd6f2", "#fdf0d0")
        for k in range(30):
            a, b = y0 + (ground - y0) * k / 30, y0 + (ground - y0) * (k + 1) / 30 + 0.6
            c.solid([(x0, a), (x1, a), (x1, b), (x0, b)], mix(*sky, k / 29), depth=0, width=0.1, edge=mix(*sky, k / 29))
        soil = "#7a5a3a" if wet else "#e2bd82"
        c.solid([(x0, ground), (x1, ground), (x1, y1), (x0, y1)], soil, depth=0, width=0.1, edge=soil)
        c.line([(x0, ground), (x1, ground)], 3, mix(soil, "#3a2410", 0.5))
        mid = (x0 + x1) / 2
        if part == "cactus":                               # opens its pores under the moon
            for k in range(30):
                a, b = y0 + (ground - y0) * k / 30, y0 + (ground - y0) * (k + 1) / 30 + 0.6
                tone = mix("#1f2f5a", "#5a6fa5", k / 29)
                c.solid([(x0, a), (x1, a), (x1, b), (x0, b)], tone, depth=0, width=0.1, edge=tone)
            c.solid(ellipse(x1 - 62, y0 + 56, 30, 30), "#fbf3cf", depth=5, width=1.6, edge="#d9c98a")
            for k in range(12):
                c.solid(ellipse(x0 + 20 + 440 * ((k * 0.618) % 1), y0 + 16 + 120 * ((k * 0.7549) % 1), 2.4, 2.4), "#ffffff", depth=0, width=0.5, edge="#ffffff")
            for s, high, base in ((-1, 104, 62), (1, 134, 96)):
                arm = smooth([(mid - 40, ground - base), (mid - 40 + s * 62, ground - base - 4), (mid - 40 + s * 74, ground - base - 40), (mid - 40 + s * 74, ground - base - high * 0.8)])
                c.line(arm, 41, "#24563a")
                c.line(arm, 34, "#5fa56a")
            c.solid(rounded(mid - 72, ground - 218, mid - 8, ground + 6, 31), "#5fa56a", depth=17, shadow=3, width=3.4, edge="#24563a")
            for d in (-17, 0, 17):
                c.line([(mid - 40 + d, ground - 196), (mid - 40 + d, ground - 4)], 2.2, "#24563a")
                for k in range(6):
                    c.line([(mid - 45 + d, ground - 180 + 32 * k), (mid - 35 + d, ground - 184 + 32 * k)], 2, "#f6f0d8")
            c.text(x1 - 58, ground - 92, "CO₂", 31, "#ffffff")
            c.arrow([(x1 - 98, ground - 92), (mid + 62, ground - 92)], 7, "#ffffff", 21)
        elif part == "deep_root":
            c.solid([(x0, y1 - 46), (x1, y1 - 46), (x1, y1), (x0, y1)], "#7fb8dc", depth=0, width=0.1, edge="#7fb8dc")
            for k in range(8):
                c.line(smooth([(x0 + 10 + 58 * k, y1 - 20), (x0 + 24 + 58 * k, y1 - 27), (x0 + 38 + 58 * k, y1 - 20)]), 3, "#3f7fa5")
            for pts, w in (([(mid, ground), (mid + 7, ground + 90), (mid - 5, ground + 180), (mid + 2, y1 - 16)], 13), ([(mid + 5, ground + 80), (mid + 42, ground + 130), (mid + 50, y1 - 30)], 8), ([(mid - 1, ground + 120), (mid - 38, ground + 170), (mid - 46, y1 - 26)], 8)):
                c.line(smooth(pts), w + 5, "#4a2f14")
                c.line(smooth(pts), w, "#a57a4a")
            for t, long in ((-150, 70), (-120, 86), (-90, 88), (-60, 86), (-30, 70)):
                a = math.radians(t)
                tip = (mid + long * math.cos(a), ground + long * math.sin(a))
                c.line([(mid, ground + 4), tip], 6, "#6a4a24")
                for q in (0.5, 0.75, 1.0):
                    for s in (-1, 1):
                        c.solid(place(ellipse(0, 0, 9, 5), mid + long * q * math.cos(a) + s * 8, ground + long * q * math.sin(a), t + s * 50), "#7fae5a", depth=2, width=1.4, edge=GREEN_EDGE)
        elif part == "seed":                               # short life after rain, long wait as seed
            for k, x in enumerate((x0 + 70, x0 + 176, x0 + 282)):
                c.line(smooth([(x, ground), (x + 3, ground - 36), (x, ground - 66)]), 5, GREEN_EDGE)
                for t in (-150, -30):
                    c.solid(place([(0, 0), *smooth([(0, 0), (18, -10), (38, 0)])[1:], *smooth([(38, 0), (18, 10), (0, 0)])[1:-1]], x + 2, ground - 22, t), GREEN, depth=3, width=1.8, edge=GREEN_EDGE)
                for j in range(6):
                    c.solid(place(ellipse(14, 0, 12, 8), x, ground - 78, 60 * j), ("#f0c22a", "#e87aa8", "#f0c22a")[k], depth=3, width=1.8, edge="#8a4414")
                c.solid(ellipse(x, ground - 78, 8, 8), "#8a5a1c", depth=2, width=1.4)
            for k in range(13):
                x, y = x0 + 26 + 34 * k, ground + 44 + 32 * ((k * 2) % 4)
                c.solid(place(ellipse(0, 0, 13, 8), x, y, 30 * k), "#8a5a2a", depth=5, width=2, edge="#3a2410")
            c.line([(x1 - 118, y0 + 20), (x1 - 118, ground - 2)], 2.6, "#5a6875")
            for k in range(12):
                tall = (0, 0, 0, 0, 62, 8, 0, 0, 0, 0, 0, 0)[k]
                if tall:
                    c.solid([(x1 - 112 + 8.4 * k, ground - 14 - tall), (x1 - 105 + 8.4 * k, ground - 14 - tall), (x1 - 105 + 8.4 * k, ground - 14), (x1 - 112 + 8.4 * k, ground - 14)], "#3f8fc8", depth=0, width=1.4)
            c.line([(x1 - 118, ground - 14), (x1 - 8, ground - 14)], 2.6, "#5a6875")
            c.text(x1 - 60, y0 + 46, "rain", 25, "#1f5a84")
            c.text(x1 - 60, y0 + 76, "in a year", 22, "#1f5a84")
        else:
            for k in range(14):
                x, y = x0 + 16 + 34 * k, y0 + 24 + 56 * ((k * 2) % 5)
                c.line([(x, y), (x - 6, y + 19)], 4, "#5f9fc8")
            for t, long, size in ((-168, 40, 1.0), (-128, 104, 1.15), (-90, 104, 1.1), (-52, 104, 1.15), (-12, 40, 1.0)):
                a = math.radians(t)
                x, y = mid + long * math.cos(a), ground - 26 + long * math.sin(a)
                c.line(smooth([(mid, ground), ((mid + x) / 2 + 4, (ground - 26 + y) / 2), (x, y)]), 8, GREEN_EDGE)
                leaf = [(0, 0), *smooth([(0, 0), (30, -46), (84, -40), (124, 0)])[1:], *smooth([(124, 0), (84, 40), (30, 46), (0, 0)])[1:-1]]
                c.solid(place(leaf, x, y, t, size), "#4fa04a", depth=11, shadow=2, width=2.8, edge="#1f4f1c")
                c.line(place([(2, 0), (112, 0)], x, y, t, size), 3.4, "#d9ecc4")
                for u in (30, 58, 86):
                    for s in (-1, 1):
                        c.line(place([(u, 0), (u + 17, s * 25)], x, y, t, size), 2.2, "#d9ecc4")
        c.line([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], 3, "#5a6a78")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q78: counting burrows --------------------------------------------------
def make_burrow_quadrats(spec) -> Path:
    from otk.sets._support.meadow_diagrams import BURROWS
    c = Canvas(1200, 830)
    corners = _panels(c, "#cfe3a8")
    for part, (px, py) in zip(spec.parts, corners):
        for k in range(44):                                # tufts of grass
            x, y = px + 24 + 528 * ((k * 0.618 + 0.05) % 1), py + 34 + 340 * ((k * 0.7549 + 0.3) % 1)
            if not (x > px + 116 and py + 6 < y < py + 392 and (x < px + 490 or y < py + 236)) and not (x < px + 84 and y < py + 92):
                for d in (-7, 0, 7):
                    c.line([(x, y), (x + d, y - 15)], 3, "#6f9a44")
        for q, count in enumerate(BURROWS[part]):
            x0, y0 = px + 126 + 184 * (q % 2), py + 16 + 184 * (q // 2)
            c.solid([(x0, y0), (x0 + 174, y0), (x0 + 174, y0 + 174), (x0, y0 + 174)], "#e3efc6", depth=0, width=5, edge="#ffffff")
            c.line([(x0, y0), (x0 + 174, y0), (x0 + 174, y0 + 174), (x0, y0 + 174), (x0, y0)], 3, "#8a5a1c")
            order = [(k * 4 + q * 2 + 1) % 9 for k in range(9)]
            for k in order[:count]:
                x, y = x0 + 33 + 54 * (k % 3) + 7 * math.sin(k * 2.1 + q), y0 + 36 + 52 * (k // 3) + 6 * math.cos(k * 1.7 + q)
                c.solid(blob(x, y, 21, 15, 0.12, k + 9 * q, 9), "#b98a5a", depth=5, width=2, edge="#6a4420")
                c.solid(ellipse(x, y + 1, 12, 8), "#2f2218", depth=0, width=1.2)
        c.text(px + 530, py + 104, "2 m", 26, "#4a3014")
        c.arrow([(px + 497, py + 80), (px + 497, py + 18)], 3.4, "#4a3014", 12)
        c.arrow([(px + 497, py + 126), (px + 497, py + 188)], 3.4, "#4a3014", 12)
    _letters(c, corners)
    return c.save(spec.asset_id)
