"""Pressure in plant tubes, stomatal pores, weather and leaves, and hormones of reproduction.

Drawn with the illustration kit from ``otk.sets._support.vapour_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

GREEN, GREEN_EDGE = "#8cc26e", "#2f6a2a"


# ---- Q61: pressure in the tubes ---------------------------------------------
def make_tube_pressures(spec) -> Path:
    from otk.sets._support.vapour_diagrams import PRESSURES
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7faf5")
    for part, (px, py) in zip(spec.parts, corners):
        tissue, value = PRESSURES[part]
        tx = px + 162
        if tissue == "xylem":
            c.solid([(tx - 48, py + 78), (tx + 48, py + 78), (tx + 48, py + 370), (tx - 48, py + 370)], "#d9a05a", depth=14, shadow=3, width=3, edge="#6a3f14")
            c.solid([(tx - 30, py + 77), (tx + 30, py + 77), (tx + 30, py + 371), (tx - 30, py + 371)], "#bfe0f2", depth=0, width=2, edge="#6a3f14")
            for k in range(6):
                for s in (-1, 1):
                    c.solid(rounded(tx + s * 39 - 7, py + 100 + 44 * k, tx + s * 39 + 7, py + 110 + 44 * k, 4), "#fdf5e6", depth=0, width=1.6, edge="#6a3f14")
            c.arrow([(tx, py + 330), (tx, py + 128)], 9 if value < 0 else 5, "#2f7fb8", 26 if value < 0 else 18)
        else:
            for y0, y1 in ((py + 78, py + 218), (py + 226, py + 370)):
                c.solid(rounded(tx - 48, y0, tx + 48, y1, 9), "#e6c4dc", depth=12, shadow=3, width=3, edge="#8a3a64")
                c.solid(rounded(tx - 34, y0 + 10, tx + 34, y1 - 10, 7), "#fbf0f7", depth=0, width=1.8, edge="#c08aa8")
            for k in range(3):
                c.solid([(tx - 25 + 19 * k, py + 204), (tx - 13 + 19 * k, py + 204), (tx - 13 + 19 * k, py + 240), (tx - 25 + 19 * k, py + 240)], "#fbf0f7", depth=0, width=1.4, edge="#8a3a64")
            count = 15 if value > 1 else 7
            for k in range(count):
                x, y = tx - 22 + 11 * (k * 2 % 5), py + 100 + 252 * (k + 0.5) / count
                if not py + 198 < y < py + 246:
                    c.solid(ellipse(x, y, 6, 6), "#e8a51a", depth=2, width=1.4)
        words = {"phloem_leaf": "leaf", "phloem_root": "root", "xylem_noon": "noon", "xylem_night": "night"}[part]
        c.text(tx + 4, py + 48, words, 30, italic=True)
        gx, gy, r = px + 404, py + 204, 124

        def at(v, q, gx=gx, gy=gy):
            a = math.radians(-90 + 60 * v)
            return gx + q * math.cos(a), gy + q * math.sin(a)
        c.line([(tx + 48, gy), (gx - r, gy)], 13, "#5a6875")
        c.solid(ellipse(gx, gy, r + 13, r + 13), "#5a6875", depth=13, shadow=5, width=3)
        c.solid(ellipse(gx, gy, r, r), "#ffffff", depth=0, width=2.4)
        c.line([at(-2 + 0.05 * k, 104) for k in range(41)], 13, "#f2b0a5")
        c.line([at(0.05 * k, 104) for k in range(41)], 13, "#a8d8a0")
        for v in range(-2, 3):
            c.line([at(v, 94), at(v, 114)], 3.4, INK)
            c.text(*at(v, 74), f"{'−' if v < 0 else '+' if v > 0 else ''}{abs(v)}", 25)
        c.line([at(value, -18), at(value, 58)], 8, "#c0202a")
        c.solid(ellipse(gx, gy, 13, 13), "#39424e", depth=6, width=2)
        c.text(gx, gy + 62, "MPa", 25, "#4a5a69")
    c.solid(rounded(330, 844, 386, 870, 6), "#d9a05a", depth=6, width=2.2, edge="#6a3f14")
    c.text(442, 857, "xylem", 27)
    c.solid(rounded(620, 844, 676, 870, 6), "#e6c4dc", depth=6, width=2.2, edge="#8a3a64")
    c.text(740, 857, "phloem", 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q62: guard cells -------------------------------------------------------
def make_pore_states(spec) -> Path:
    from otk.sets._support.vapour_diagrams import PORES
    c = Canvas(1200, 885)
    corners = _panels(c, "#eef6e6")
    for part, (px, py) in zip(spec.parts, corners):
        is_open, potassium, aba = PORES[part]
        cx, cy = px + 312, py + 200
        gap = {"open": 38, "opening": 21, "dry": 3, "night": 2}[part]
        fat = {"open": 88, "opening": 78, "dry": 58, "night": 60}[part]
        dark = part == "night"
        for s in (-1, 1):
            cell = [(cx + s * 3, cy - 136), *smooth([(cx + s * 3, cy - 136), (cx + s * (gap * 0.6 + fat * 0.8), cy - 106), (cx + s * (gap + fat), cy), (cx + s * (gap * 0.6 + fat * 0.8), cy + 106), (cx + s * 3, cy + 136)])[1:], *smooth([(cx + s * 3, cy + 136), (cx + s * gap * 0.8, cy + 64), (cx + s * gap, cy), (cx + s * gap * 0.8, cy - 64), (cx + s * 3, cy - 136)])[1:-1]]
            c.solid(cell, mix(GREEN, "#5a7a6a", 0.35) if dark else GREEN, depth=22, shadow=3, width=3.4, edge=GREEN_EDGE)
            c.line(smooth([(cx + s * 4, cy - 128), (cx + s * gap * 0.8, cy - 64), (cx + s * gap, cy), (cx + s * gap * 0.8, cy + 64), (cx + s * 4, cy + 128)]), 7, GREEN_EDGE)
            inside = {"open": 9, "opening": 5, "dry": 3, "night": 1}[part]
            outside = {"open": 1, "opening": 4, "dry": 6, "night": 7}[part]
            for k in range(inside):
                y = cy - 82 + 164 * (k + 0.5) / inside
                bulge = math.sqrt(max(0, 1 - ((y - cy) / 150) ** 2))
                x = cx + s * (gap + 14 + (fat - 32) * bulge * (0.25 + 0.5 * (k % 2)))
                c.solid(ellipse(x, y, 14, 14), "#8a4fb0", depth=5, width=1.8)
                c.text(x, y, "+", 24, "#ffffff")
            for k in range(outside):
                x, y = cx + s * (198 + 40 * (k % 2)), cy - 118 + 236 * (k + 0.5) / outside
                c.solid(ellipse(x, y, 14, 14), "#8a4fb0", depth=5, width=1.8)
                c.text(x, y, "+", 24, "#ffffff")
            if potassium in ("in", "out"):
                a, b = cx + s * 186, cx + s * (gap + fat - 22)
                c.arrow([(a, cy + 24), (b, cy + 24)] if potassium == "in" else [(b, cy + 24), (a, cy + 24)], 8, "#5a2f84", 24)
            if aba:
                for y in (-74, 84):
                    x = cx + s * (fat + 28)
                    c.solid([(x, cy + y - 15), (x + 15, cy + y + 11), (x - 15, cy + y + 11)], "#e8762a", depth=5, width=2)
        if is_open:
            c.solid(ellipse(cx, cy, gap - 5, 82), "#33404c", depth=0, width=1)
        if part == "open":
            for x, sway in ((-14, -26), (12, 24)):
                c.arrow(smooth([(cx + x * 0.5, cy + 10), (cx + x + sway * 0.5, cy - 90), (cx + x + sway, cy - 176)]), 7, "#5fb0dc", 22)
    c.solid(ellipse(290, 857, 14, 14), "#8a4fb0", depth=5, width=1.8)
    c.text(290, 857, "+", 24, "#ffffff")
    c.text(328, 857, "K⁺", 27)
    c.solid([(470, 842), (485, 868), (455, 868)], "#e8762a", depth=5, width=2)
    c.text(530, 857, "ABA", 27)
    c.arrow([(660, 857), (716, 857)], 7, "#5fb0dc", 20)
    c.text(834, 857, "water vapour", 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q63: weather and leaves ------------------------------------------------
def make_weather_leaves(spec) -> Path:
    from otk.sets._support.vapour_diagrams import WEATHER
    c = Canvas(1200, 885)
    corners = _panels(c)
    skies = {"dawn_rain": ("#cfe0ea", "#e6eef2"), "noon_sun": ("#8fd0f5", "#dff2fc"), "drought_cam": ("#f7dc9a", "#fdf3d6"), "dusk": ("#e8a07a", "#fbe0c4")}
    for part, (px, py) in zip(spec.parts, corners):
        warm, damp, pores = WEATHER[part]
        x0, x1, y0, y1 = px + 20, px + 316, py + 78, py + 372
        for k in range(30):
            y = y0 + (y1 - 58 - y0) * k / 30
            c.solid([(x0, y), (x1, y), (x1, y + 9), (x0, y + 9)], mix(*skies[part], k / 29), depth=0, width=0.1, edge=mix(*skies[part], k / 29))
        soil = {"dawn_rain": "#7a5a44", "noon_sun": "#a57a4a", "drought_cam": "#d9b37a", "dusk": "#8a6446"}[part]
        c.solid([(x0, y1 - 58), (x1, y1 - 58), (x1, y1), (x0, y1)], soil, depth=0, width=0.1, edge=soil)
        ground, cx = y1 - 52, x0 + 170
        sx, sy, r = {"dawn_rain": (x0 + 56, ground - 6, 0), "noon_sun": (x1 - 50, y0 + 50, 31), "drought_cam": (x1 - 54, y0 + 50, 31), "dusk": (x0 + 60, ground - 10, 33)}[part]
        if r:
            if part != "dusk":
                for k in range(12):
                    a = k * math.pi / 6
                    c.line([(sx + 38 * math.cos(a), sy + 38 * math.sin(a)), (sx + 49 * math.cos(a), sy + 49 * math.sin(a))], 5, "#f0a81a")
            c.solid(ellipse(sx, sy, r, r), "#f9c52a" if part != "dusk" else "#f0803a", depth=9, width=2, edge="#d08a14")
            c.solid([(x0, y1 - 58), (x1, y1 - 58), (x1, y1), (x0, y1)], soil, depth=0, width=0.1, edge=soil)
        if part == "dawn_rain":
            c.solid(smooth([(x0 + 30, y0 + 66), (x0 + 52, y0 + 30), (x0 + 96, y0 + 18), (x0 + 142, y0 + 26), (x0 + 168, y0 + 54), (x0 + 150, y0 + 74), (x0 + 60, y0 + 78)], True), "#f4f7f9", depth=14, shadow=2, width=2.2, edge="#8a9aa8")
            for k in range(11):
                x, y = x0 + 40 + 24 * k, y0 + 98 + 34 * (k * 2 % 3)
                c.line([(x, y), (x - 6, y + 18)], 4, "#5f9fc8")
            c.solid([(x0, y1 - 30), (x1, y1 - 30), (x1, y1), (x0, y1)], "#8fc0dc", depth=0, width=0.1, edge="#8fc0dc")
            for x in (-70, -14, 42, 98):
                for lean in (-26, -9, 10, 27):
                    c.line(smooth([(cx + x, y1 - 18), (cx + x + lean * 0.4, ground - 62), (cx + x + lean, ground - 108)]), 6, GREEN_EDGE)
                    c.line(smooth([(cx + x, y1 - 18), (cx + x + lean * 0.4, ground - 62), (cx + x + lean, ground - 108)]), 3.4, GREEN)
        elif part == "noon_sun":
            for x, tall in ((-92, 142), (-6, 158)):
                c.line([(cx + x, ground + 8), (cx + x, ground - tall)], 11, GREEN_EDGE)
                c.line([(cx + x, ground + 8), (cx + x, ground - tall)], 7, GREEN)
                for k in range(4):
                    s = 1 if k % 2 else -1
                    y = ground - 22 - 28 * k
                    c.solid([(cx + x, y), *smooth([(cx + x, y), (cx + x + s * 34, y - 34), (cx + x + s * 74, y - 6)])[1:], *smooth([(cx + x + s * 74, y - 6), (cx + x + s * 34, y - 20), (cx + x, y + 9)])[1:-1]], GREEN, depth=4, width=2, edge=GREEN_EDGE)
                for t in (-24, -8, 8, 24):
                    c.line([(cx + x, ground - tall), (cx + x + t, ground - tall - 27)], 4, "#d9b04a")
        elif part == "drought_cam":
            for k in range(6):
                c.line([(x0 + 24 + 48 * k, y1 - 50), (x0 + 38 + 48 * k, y1 - 30), (x0 + 28 + 48 * k, y1 - 8)], 3, "#8a6434")
            c.solid(ellipse(cx, ground - 92, 32, 43), "#e8a53a", depth=14, shadow=1, width=2.6, edge="#7a4a0a")
            for k in range(3):
                c.line([(cx - 26, ground - 110 + 20 * k), (cx + 26, ground - 96 + 20 * k)], 2, "#7a4a0a")
                c.line([(cx + 26, ground - 110 + 20 * k), (cx - 26, ground - 96 + 20 * k)], 2, "#7a4a0a")
            for t in (-24, 0, 24):
                c.solid(place([(0, 7), (4, -7), (42, 0)], cx, ground - 130, t - 90), "#6fa58a", depth=3, width=1.8, edge="#24563a")
            for t in (-172, -150, -128, -52, -30, -8):
                c.solid(place([(0, -9), *smooth([(0, -9), (56, -13), (112, 0)])[1:], *smooth([(112, 0), (56, 8), (0, 9)])[1:-1]], cx, ground + 4, t), "#6fa58a", depth=5, width=2.2, edge="#24563a")
        else:
            for x in (-40, 54):
                c.line(smooth([(cx + x, ground + 6), (cx + x + 4, ground - 60), (cx + x, ground - 118)]), 8, GREEN_EDGE)
                for y, t in ((-50, -20), (-50, 200), (-92, -30), (-92, 210), (-118, -90)):
                    c.solid(place([(4, 0), *smooth([(4, 0), (26, -17), (58, 0)])[1:], *smooth([(58, 0), (26, 17), (4, 0)])[1:-1]], cx + x, ground + y, t), GREEN, depth=5, width=2, edge=GREEN_EDGE)
        c.line([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], 3, "#5a6a78")
        # thermometer, humidity drop, pore
        tx, base, high = px + 354, py + 318, 190
        c.solid(rounded(tx - 12, base - high - 12, tx + 12, base + 6, 12), "#ffffff", depth=3, width=2.6, edge="#5a6a78")
        c.solid(ellipse(tx, base + 14, 20, 20), "#d0342a", depth=8, width=2.6, edge="#5a6a78")
        c.solid([(tx - 6, base - high * warm / 45), (tx + 6, base - high * warm / 45), (tx + 6, base + 2), (tx - 6, base + 2)], "#d0342a", depth=0, width=0.1, edge="#d0342a")
        c.text(tx + 4, py + 82, f"{warm} °C", 24)
        dx, dy = px + 430, py + 226
        drop = [(dx, dy - 96), *smooth([(dx, dy - 96), (dx + 39, dy - 10), (dx + 47, dy + 42), (dx, dy + 92), (dx - 47, dy + 42), (dx - 39, dy - 10), (dx, dy - 96)])[1:-1]]
        c.solid(drop, "#f4fafd", depth=4, width=2.6, edge="#3f7fa5")
        level = dy + 88 - 176 * damp / 100
        full = [(x, max(level, y)) for x, y in [(dx + (x - dx) * 0.86, dy + 4 + (y - dy - 4) * 0.92) for x, y in drop]]
        c.solid(full, "#6fb8e0", depth=0, width=0.1, edge="#6fb8e0")
        c.text(dx + 6, py + 82, f"{damp}%", 24)
        ox, oy = px + 526, py + 226
        for s in (-1, 1):
            half = 3 + 11 * pores
            c.solid([(ox, oy - 62), *smooth([(ox, oy - 62), (ox + s * 32, oy - 40), (ox + s * 38, oy), (ox + s * 32, oy + 40), (ox, oy + 62)])[1:], *smooth([(ox, oy + 62), (ox + s * half, oy + 24), (ox + s * half, oy - 24), (ox, oy - 62)])[1:-1]], GREEN, depth=9, width=2.4, edge=GREEN_EDGE)
        if pores:
            c.solid(ellipse(ox, oy, 2 + 9 * pores, 36), "#33404c", depth=0, width=1)
    c.text(326, 857, "air temperature", 25)
    c.text(620, 857, "humidity", 25)
    c.text(866, 857, "stomatal pore", 25)
    for x, tone in ((188, "#d0342a"), (532, "#6fb8e0"), (742, GREEN)):
        c.solid(ellipse(x, 857, 10, 12), tone, depth=4, width=2)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q65: hormones over a cycle ---------------------------------------------
def make_cycle_curves(spec) -> Path:
    c = Canvas(1240, 860)
    c.solid(rounded(12, 12, 1228, 848, 30), "#fdfbfc", depth=0, width=2.2, edge="#c3ced9")
    x0, x1 = 110, 1130

    def bump(day, middle, wide, high):
        return high * math.exp(-((day - middle) / wide) ** 2)
    curves = {
        "lh": (330, "#d0342a", lambda d: 0.10 + bump(d, 13.6, 1.15, 0.86)),
        "fsh": (330, "#2f8a5a", lambda d: 0.10 + bump(d, 3.5, 3.4, 0.16) + bump(d, 13.7, 1.25, 0.34) + bump(d, 28.5, 2.2, 0.12)),
        "estrogen": (690, "#2f6fc0", lambda d: 0.07 + bump(d, 12.2, 2.7, 0.62) + bump(d, 21.5, 3.6, 0.36)),
        "progesterone": (690, "#d9822a", lambda d: 0.04 + bump(d, 21.6, 3.9, 0.92)),
    }

    def at(day, value, floor):
        return x0 + (x1 - x0) * day / 28, floor - 268 * value
    for floor in (330, 690):
        c.solid([(x0, floor - 280), (x1, floor - 280), (x1, floor), (x0, floor)], "#ffffff", depth=0, width=2, edge="#dfe5ea")
        c.line([(x0, floor - 284), (x0, floor), (x1, floor)], 4, INK)
    for k in range(20):
        y = 52 + 32 * k
        c.line([(at(14, 0, 0)[0], y), (at(14, 0, 0)[0], y + 17)], 3, "#9aa5b0")
    for part, (floor, tone, level) in curves.items():
        c.line([at(0.2 * k, level(0.2 * k), floor) for k in range(141)], 8, tone)
    for day in (0, 7, 14, 21, 28):
        c.text(at(day, 0, 0)[0], 724, str(day), 28)
    c.text(620, 772, "day of the cycle", 29)
    c.text(at(14, 0, 0)[0], 816, "egg released on day 14", 26, "#4a5a69")
    tips = {"lh": (12.75, (430, 110)), "fsh": (3.4, (330, 190)), "estrogen": (11.2, (390, 470)), "progesterone": (24.0, (1080, 470))}
    for i, part in enumerate(spec.parts):
        floor, _, level = curves[part]
        day, place_ = tips[part]
        c.label(at(day, level(day), floor), place_, str(i + 1))
    return c.save(spec.asset_id)


# ---- Q66: four hormone profiles ---------------------------------------------
def make_hormone_profiles(spec) -> Path:
    from otk.sets._support.vapour_diagrams import PROFILES
    c = Canvas(1200, 830)
    corners = _panels(c, "#fdfbfc")
    names = (("LH", "#d0342a"), ("FSH", "#2f8a5a"), ("estrogen", "#2f6fc0"), ("progesterone", "#d9822a"), ("hCG", "#8a4fb0"))
    for part, (px, py) in zip(spec.parts, corners):
        for k, ((name, tone), level) in enumerate(zip(names, PROFILES[part])):
            y = py + 86 + 62 * k
            c.text(px + 128, y, name, 26, tone)
            for j in range(4):
                x = px + 240 + 80 * j
                on = j < level
                c.solid(rounded(x, y - 20, x + 70, y + 20, 9), tone if on else "#eef1f4", depth=7 if on else 0, width=2, edge=mix(tone, "#101418", 0.4) if on else "#cfd6dc")
    _letters(c, corners)
    return c.save(spec.asset_id)
