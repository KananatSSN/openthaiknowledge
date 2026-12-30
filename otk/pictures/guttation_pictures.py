"""Potted plants by water and pores, pore width through a day, and sugar spots on paper.

Drawn with the illustration kit from ``otk.sets._support.guttation_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.guttation_diagrams import JUICES, PORE_DAYS, POTS

from .illustration import INK, Canvas, ellipse, place, smooth
from .process_pictures import _letters, _panels

GREEN, LEAF_EDGE = "#7ab85a", "#2a5a1f"


# ---- Q61: potted plants --------------------------------------------------------------------------
def make_four_potted_plants(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f6fafc")

    def drop(x, y, k=1.0):
        c.solid(smooth([(x, y - 14 * k), (x + 9 * k, y + 3 * k), (x, y + 12 * k), (x - 9 * k, y + 3 * k)], True), "#6ab4e8", depth=3, shadow=1, width=1.8, edge="#1f5a80")

    def pore(x, y, is_open, r=1.0):
        c.solid(ellipse(x, y, 40 * r, 40 * r), "#e4f4cc", depth=4, shadow=2, width=2.6, edge="#5a6a78")
        gap = 9 * r if is_open else 1.4 * r
        for s in (-1, 1):
            c.solid([(x + s * a, y + b) for a, b in smooth([(gap * 0.3, -27 * r), (gap + 11 * r, -23 * r), (gap + 18 * r, 0), (gap + 11 * r, 23 * r), (gap * 0.3, 27 * r), (gap, 0)], True)], "#6ab84a", depth=5, width=2, edge=LEAF_EDGE)
    for part, (px, py) in zip(spec.parts, corners):
        is_open, wet, _ = POTS[part]
        cx = px + 270
        soil = "#7a4f2c" if wet else "#dcc096"
        c.solid([(cx - 84, py + 262), (cx + 84, py + 262), (cx + 62, py + 374), (cx - 62, py + 374)], "#d9784a", depth=14, shadow=4, width=3, edge="#6a2a10")
        c.solid(ellipse(cx, py + 264, 82, 17), soil, depth=5, width=2.4, edge="#4a2a10")
        if not wet:
            for pts in ([(cx - 58, py + 262), (cx - 34, py + 268), (cx - 20, py + 258)], [(cx + 18, py + 272), (cx + 36, py + 262), (cx + 60, py + 266)]):
                c.line(pts, 2.6, "#8a6a3a")
        droop = part == "drooping"
        stem = smooth([(cx, py + 262), (cx + 2, py + 190), (cx - 2, py + 118)])
        c.line(stem, 12, LEAF_EDGE)
        c.line(stem, 7, GREEN)
        for s, y, angle, k in ((-1, 200, 22, 1.0), (1, 180, 24, 1.0), (-1, 146, 40, 0.86), (1, 130, 44, 0.86), (1, 114, 86, 0.7)):
            tilt = -58 if droop and angle < 80 else (-34 if droop else angle)
            shape = smooth([(0, 0), (40, -29), (92, -25), (128, 0), (92, 25), (40, 29)], True)
            turn = -tilt if s > 0 else 180 + tilt
            c.solid(place([(k * a, k * b) for a, b in shape], cx, py + y, turn), "#a8b86a" if droop else GREEN, depth=11, shadow=2, width=2.8, edge=LEAF_EDGE)
            a = math.radians(turn)
            c.line([(cx, py + y), (cx + 108 * k * math.cos(a), py + y + 108 * k * math.sin(a))], 2.6, LEAF_EDGE)
            if part == "weeping":
                for u, v in ((128, 0), (92, 25), (92, -25), (48, 29)):
                    x = cx + k * (u * math.cos(a) - v * math.sin(a))
                    yy = py + y + k * (u * math.sin(a) + v * math.cos(a))
                    drop(x, yy + 8, 0.95)
        if part == "steaming":
            for x, y in ((-132, 96), (-74, 62), (82, 74), (146, 120)):
                c.arrow(smooth([(cx + x, py + y + 6), (cx + x + 9, py + y - 10), (cx + x - 5, py + y - 24), (cx + x + 4, py + y - 42)]), 4.6, "#4a9ad0", 17)
        pore(px + 494, py + 104, is_open, 1.3)
        c.line([(px + 446, py + 128), (cx + 58, py + 148) if droop else (cx + 98, py + 152)], 2.2, "#5a6a78")
    c.solid(ellipse(80, 857, 26, 10), "#7a4f2c", depth=3, width=2.2, edge="#4a2a10")
    c.text(174, 857, "wet soil", 25)
    c.solid(ellipse(296, 857, 26, 10), "#dcc096", depth=3, width=2.2, edge="#4a2a10")
    c.text(390, 857, "dry soil", 25)
    c.arrow([(500, 868), (500, 844)], 4.6, "#4a9ad0", 16)
    c.text(610, 857, "water vapour", 25)
    drop(740, 857)
    c.text(850, 857, "liquid water", 25)
    c.solid(ellipse(972, 857, 19, 19), "#e4f4cc", depth=3, width=2.2, edge="#5a6a78")
    c.text(1062, 857, "leaf pore", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q62: pore width by the clock ----------------------------------------------------------------------
def make_pore_width_through_the_day(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fafafa")
    light = {"sun": ((6, 18),), "turned": ((0, 6), (18, 24)), "dark": (), "noon": ((6, 18),)}
    for part, (px, py) in zip(spec.parts, corners):
        x0, y0, wide = px + 100, py + 290, 440

        def at(hour, x0=x0, wide=wide):
            return x0 + wide * hour / 24
        for k in range(1, 5):
            c.line([(at(6 * k), py + 78), (at(6 * k), y0)], 1.6, "#dfe4ea")
        pts = []
        for t in range(0, 24 * 6 + 1):
            h = t / 6
            level = 0.0
            for a, b in PORE_DAYS[part]:
                up = 1 / (1 + math.exp(-(h - a - 0.6) * 3.2)) if a > 0 else 1.0
                down = 1 / (1 + math.exp((h - b - 0.3) * 3.2)) if b < 24 else 1.0
                level = max(level, up * down)
            pts.append((at(h), y0 - 12 - 186 * level))
        c.solid([(at(0), y0), *pts, (at(24), y0)], "#cfeac0", depth=0, width=0.6, edge="#cfeac0")
        c.line(pts, 6, "#2f8a3a")
        c.arrow([(x0, y0), (x0, py + 48)], 4, INK, 18)
        c.line([(x0, y0), (at(24) + 6, y0)], 4, INK)
        c.text(px + 190, py + 56, "pore width", 23)
        edges = [0, 24]
        for a, b in light[part]:
            edges += [a, b]
        edges = sorted(set(edges))
        for a, b in zip(edges, edges[1:]):
            lit = any(lo <= a and b <= hi for lo, hi in light[part])
            c.solid([(at(a), y0 + 9), (at(b), y0 + 9), (at(b), y0 + 33), (at(a), y0 + 33)], "#f8d84a" if lit else "#38456e", depth=0, width=2, edge=INK)
        for k in range(5):
            c.text(at(6 * k), y0 + 53, str(6 * k), 21)
        c.text(at(12), y0 + 78, "hour of the day", 21)
        if part == "noon":
            c.text(px + 420, py + 58, "hot, dry air", 20, "#8a4a08")
    c.solid([(330, 846), (380, 846), (380, 868), (330, 868)], "#f8d84a", depth=0, width=2, edge=INK)
    c.text(438, 857, "light", 25)
    c.solid([(640, 846), (690, 846), (690, 868), (640, 868)], "#38456e", depth=0, width=2, edge=INK)
    c.text(742, 857, "dark", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q63: spots of sugar on paper ---------------------------------------------------------------------------
def make_sugar_spots_on_paper(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7f7fa")
    height = {"maltose": 0.24, "sucrose": 0.42, "glucose": 0.62, "fructose": 0.82}
    tone = {"maltose": "#6a7ab8", "sucrose": "#a86a3a", "glucose": "#4a8a6a", "fructose": "#c0506a"}
    for part, (px, py) in zip(spec.parts, corners):
        left, right, top, low = px + 210, px + 440, py + 40, py + 372
        c.solid([(left, top), (right, top), (right, low), (left, low)], "#fffef8", depth=3, shadow=4, width=2.8, edge="#8a8a7a")
        base, front = low - 36, top + 30
        c.line([(left + 8, base), (right - 8, base)], 2.4, "#8a8a7a")
        c.line([(left + 8, front), (right - 8, front)], 2.4, "#5a9ad0")
        known, juice = left + 66, right - 62
        for sugar, up in height.items():
            y = base - (base - front) * up
            c.solid(ellipse(known, y, 19, 13), tone[sugar], depth=3, width=1.8, edge="#3a3a3a")
            c.text(px + 142, y, sugar, 22)
            c.line([(px + 196, y), (known - 24, y)], 1.6, "#a8a8a0")
            if sugar in JUICES[part]:
                c.solid(ellipse(juice, y, 22, 15), tone[sugar], depth=3, width=1.8, edge="#3a3a3a")
        for x in (known, juice):
            c.solid(ellipse(x, base, 5, 5), "#5a5a5a", depth=0, width=1, edge="#3a3a3a")
        c.text(known, low - 16, "known", 18)
        c.text(juice, low - 16, "juice", 18)
        c.text(px + 504, front, "solvent", 20)
        c.text(px + 504, base, "start", 20)
    _letters(c, corners)
    return c.save(spec.asset_id)
