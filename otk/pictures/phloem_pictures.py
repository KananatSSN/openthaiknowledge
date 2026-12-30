"""Roots and stems cut across, leaves of wet and dry places, growth, curves and wood cells.

Drawn with the illustration kit from ``otk.sets._support.phloem_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.phloem_diagrams import CURVES

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

XYLEM, PHLOEM = "#d9484a", "#3f7fd0"


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q53: young roots and stems cut across -------------------------------------------------
def make_root_and_stem_cuts(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8faf5")

    def tube(x, y, r):
        c.solid(ellipse(x, y, r, r), "#fff4f0", depth=0, width=3, edge=XYLEM)

    def bundle(x, y, a, k=1.0):
        c.solid(place(smooth([(-19, -27), (19, -27), (23, 4), (14, 30), (-14, 30), (-23, 4)], True), x, y, a, k), "#f3ecd0", depth=2, width=2.2, edge="#8a7a3a")
        c.solid(place(ellipse(0, -14, 14, 9), x, y, a, k), PHLOEM, depth=2, width=1.8, edge=_dark(PHLOEM))
        for u, v in ((-10, 6), (10, 6), (0, 18)):
            q = place([(u, v)], x, y, a, k)[0]
            tube(*q, 5.6 * k)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy, big = px + 318, py + 204, 160
        root = part.endswith("root")
        if root:
            for k in range(26):
                t = math.tau * k / 26
                c.line([(cx + big * math.cos(t), cy + big * math.sin(t)), (cx + (big + 16) * math.cos(t + 0.05), cy + (big + 16) * math.sin(t + 0.05))], 4, "#a5844a")
        c.solid(ellipse(cx, cy, big, big), "#d9bb80" if root else "#8fc45a", depth=8, shadow=4, width=3.2, edge="#6a4a1a" if root else "#2f5a1a")
        c.solid(ellipse(cx, cy, big - 11, big - 11), "#f8efd8" if root else "#eef6d8", depth=4, width=2, edge="#b08a4a" if root else "#6a9a3a")
        step = 21
        for i in range(-8, 9):
            for j in range(-8, 9):
                x, y = cx + step * (i + (0.5 if j % 2 else 0)), cy + step * 0.87 * j
                r = math.hypot(x - cx, y - cy)
                if r < big - 20 and not (root and r < 78):
                    c.solid(ellipse(x, y, 9.4, 9.4), "#fdf9ec" if root else "#f9fcee", depth=0, width=1.3, edge="#d9c49a" if root else "#bcd49a")
        if root:
            c.solid(ellipse(cx, cy, 78, 78), "#f0c890", depth=2, width=6, edge="#a56a2a")
            c.solid(ellipse(cx, cy, 71, 71), "#fdf3e0", depth=2, width=2, edge="#c89a5a")
        if part == "mono_root":
            for k in range(12):
                t = math.tau * k / 12
                tube(cx + 41 * math.cos(t), cy + 41 * math.sin(t), 8.4)
                tube(cx + 57 * math.cos(t), cy + 57 * math.sin(t), 4.6)
                u = t + math.pi / 12
                c.solid(ellipse(cx + 57 * math.cos(u), cy + 57 * math.sin(u), 5.4, 5.4), PHLOEM, depth=1, width=1.4, edge=_dark(PHLOEM))
            for a, b in ((0, 0), (15, 6), (-14, 8), (2, -16), (-14, -10), (14, -11), (0, 18)):
                c.solid(ellipse(cx + a, cy + b, 7, 7), "#fff9ec", depth=0, width=1.4, edge="#d9b47a")
        elif part == "di_root":
            star = []
            for k in range(8):
                r, t = (57 if k % 2 == 0 else 19), math.tau * k / 8
                star.append((cx + r * math.cos(t), cy + r * math.sin(t)))
            c.solid(smooth(star, True, 7), "#f8c8c0", depth=3, width=2.4, edge=XYLEM)
            for k in range(4):
                t = math.tau * k / 4
                for r, w in ((14, 8), (32, 7), (46, 4.8)):
                    tube(cx + r * math.cos(t), cy + r * math.sin(t), w)
                u = t + math.pi / 4
                c.solid(ellipse(cx + 45 * math.cos(u), cy + 45 * math.sin(u), 15, 13), PHLOEM, depth=3, width=2, edge=_dark(PHLOEM))
        elif part == "mono_stem":
            for r, count, k, off in ((126, 14, 0.66, 0), (90, 9, 0.76, 0.3), (50, 5, 0.86, 0.1), (0, 1, 0.9, 0)):
                for j in range(count):
                    t = math.tau * j / count + off
                    bundle(cx + r * math.cos(t), cy + r * math.sin(t), math.degrees(t) + 90, k)
        else:
            for j in range(8):
                t = math.tau * j / 8
                bundle(cx + 104 * math.cos(t), cy + 104 * math.sin(t), math.degrees(t) + 90, 1.12)
    c.solid(ellipse(330, 857, 11, 11), "#fff4f0", depth=0, width=3.6, edge=XYLEM)
    c.text(454, 857, "water pipes", 25)
    c.solid(ellipse(690, 857, 13, 10), PHLOEM, depth=2, width=2, edge=_dark(PHLOEM))
    c.text(812, 857, "food pipes", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q54: leaves of wet and dry places ---------------------------------------------------------------
def make_wet_and_dry_leaf(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6f9fb")
    green, edge = "#8fcc6a", "#2f6a1a"
    for part, (px, py) in zip(spec.parts, corners):
        left, right = px + 78, px + 558
        top, base = py + 104, py + 322
        if part == "sunk":
            c.solid([(left - 4, py + 60), (right + 4, py + 60), (right + 4, py + 368), (left - 4, py + 368)], "#c4e2f4", depth=0, width=2, edge="#8ab8d4")
            top, base = py + 140, py + 296
        if part == "floating":
            c.solid([(left - 4, base - 12), (right + 4, base - 12), (right + 4, py + 368), (left - 4, py + 368)], "#c4e2f4", depth=0, width=2, edge="#8ab8d4")
        coat = {"floating": 7, "sunk": 4, "land": 11, "desert": 27}[part]
        c.solid([(left, top - coat), (right, top - coat), (right, top + 4), (left, top + 4)], "#f2c84a", depth=0, width=2, edge="#a57a14")
        c.solid([(left, base - 4), (right, base - 4), (right, base + coat * 0.8), (left, base + coat * 0.8)], "#f2c84a", depth=0, width=2, edge="#a57a14")
        c.solid([(left, top), (right, top), (right, base), (left, base)], "#eef8e2", depth=0, width=2.4, edge=edge)
        size = 26
        gaps_top = (190, 318, 446) if part == "floating" else ()
        gaps_base = (222, 414) if part in ("land", "desert") else ()

        def skin(y, gaps, tone="#e2f2d0"):
            x = left
            while x < right - 2:
                wide = min(40, right - x)
                if not any(abs(px + g - (x + wide / 2)) < 27 for g in gaps):
                    c.solid(rounded(x, y, x + wide, y + size, 6), tone, depth=3, width=2, edge=edge)
                x += 40
        skin(top, gaps_top)
        skin(base - size, gaps_base)
        if part == "desert":
            skin(top + size, (), "#e2f2d0")
        upper, lower = top + size * (2 if part == "desert" else 1) + 4, base - size - 4

        def chloro(x, y, w, h, count):
            c.solid(rounded(x, y, x + w, y + h, min(w, h) * 0.42), green, depth=4, width=2, edge=edge)
            for k in range(count):
                c.solid(ellipse(x + w * (0.3 if k % 2 else 0.7), y + h * (k + 0.7) / (count + 0.4), 4.6, 4.6), "#3f8f2f", depth=1, width=1.2)
        rows = {"floating": 1, "sunk": 0, "land": 1, "desert": 2}[part]
        tall = 56 if part != "desert" else 45
        for row in range(rows):
            for k in range(17):
                chloro(left + 4 + 28 * k, upper + row * (tall + 3), 25, tall, 3)
        start = upper + rows * (tall + 3) + 4
        if part in ("floating", "sunk"):
            walls = [left + 6 + 78 * k for k in range(7)]
            for k, x in enumerate(walls):
                for y in range(int(start) + 9, int(lower) - 4, 19):
                    c.solid(ellipse(min(x, right - 9), y, 10, 9), green, depth=2, width=1.8, edge=edge)
            for k in range(6):
                c.solid(rounded(walls[k] + 15, start + 4, min(walls[k + 1], right - 9) - 15, lower - 4, 21), "#ffffff", depth=3, width=2.6, edge="#7ab0cc")
        else:
            holes = [(px + g, lower - 8) for g in gaps_base]
            for k in range(34 if part == "land" else 40):
                x = left + 20 + (k % 12) * 40 + (18 if (k // 12) % 2 else 0)
                y = start + 14 + (k // 12) * (26 if part == "land" else 21)
                if y > lower - 6 or x > right - 14 or any(abs(x - a) < 33 and abs(y - b) < 33 for a, b in holes):
                    continue
                c.solid(blob(x, y, 15, 11, 0.12, k), green, depth=3, width=1.8, edge=edge)
        for g in gaps_top + gaps_base:
            y = top + size / 2 if part == "floating" else base - size / 2
            if part == "desert":
                y = base - size - 20
                c.solid(smooth([(px + g - 24, base + coat), (px + g - 28, base - 24), (px + g - 20, y + 10), (px + g + 20, y + 10), (px + g + 28, base - 24), (px + g + 24, base + coat)], True, 6), "#f6f9fb", depth=0, width=2.6, edge="#a57a14")
                for s in (-1, 1):
                    c.line(smooth([(px + g + s * 24, base - 14), (px + g + s * 10, base - 8), (px + g + s * 3, base + 4)]), 2.6, "#8a6a1a")
            for s in (-1, 1):
                c.solid(ellipse(px + g + s * 11, y, 9, 13), "#4a9a3a", depth=3, width=2.2, edge="#14400c")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q55: kinds of growth ------------------------------------------------------------------------------
def make_growing_wider(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#faf9f4")
    green, edge = "#6ab04a", "#235a1f"

    def leaf(x, y, a, long, wide, tone=green, line=edge):
        c.solid(place(smooth([(0, 0), (long * 0.36, -wide), (long, 0), (long * 0.36, wide)], True), x, y, a), tone, depth=wide * 0.4, shadow=1, width=2.6, edge=line)
        c.line(place([(4, 0), (long * 0.9, 0)], x, y, a), 2.4, mix(tone, "#ffffff", 0.5))
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 206
        if part == "wider":
            for x, r, rings in ((px + 120, 36, 1), (px + 240, 58, 3), (px + 434, 98, 6)):
                bark = [(x + r * (1.13 + 0.035 * math.sin(5 * t)) * math.cos(t), cy + r * (1.13 + 0.035 * math.sin(5 * t)) * math.sin(t)) for t in [math.tau * k / 60 for k in range(60)]]
                c.solid(bark, "#7a5230", depth=9, shadow=4, width=3, edge="#3a2210")
                c.line([*ellipse(x, cy, r * 1.01, r * 1.01), ellipse(x, cy, r * 1.01, r * 1.01)[0]], 6, "#6ab04a")
                c.solid(ellipse(x, cy, r * 0.95, r * 0.95), "#e8c48a", depth=5, width=1.8, edge="#a5743a")
                for k in range(1, rings):
                    ring = ellipse(x, cy, r * 0.95 * k / rings, r * 0.95 * k / rings)
                    c.line([*ring, ring[0]], 4, "#b07a3a")
                c.solid(ellipse(x, cy, 6, 6), "#8a5a2a", depth=0, width=1)
            c.arrow([(px + 172, py + 60), (px + 326, py + 60)], 8, INK, 25)
        elif part == "bud":
            c.line([(cx - 60, py + 368), (cx - 56, py + 200), (cx - 60, py + 30)], 27, edge)
            c.line([(cx - 60, py + 368), (cx - 56, py + 200), (cx - 60, py + 30)], 19, "#8fc46a")
            c.line(smooth([(cx - 54, py + 268), (cx + 10, py + 256), (cx + 50, py + 262)]), 9, edge)
            leaf(cx + 42, py + 262, 14, 176, 46)
            c.line(smooth([(cx - 50, py + 238), (cx - 24, py + 204), (cx - 6, py + 160)]), 15, edge)
            c.line(smooth([(cx - 50, py + 238), (cx - 24, py + 204), (cx - 6, py + 160)]), 9, "#a8d880")
            for a, long in ((-112, 60), (-70, 74), (-30, 64), (-92, 76)):
                leaf(cx - 6, py + 164, a, long, 15, "#a8d880")
            leaf(cx - 66, py + 128, 196, 138, 36)
        elif part == "sprout":
            c.solid(rounded(px + 74, py + 132, px + 562, py + 370, 14), "#b98f62", depth=0, width=2.4, edge="#6a4a28")
            for k in range(20):
                c.solid(ellipse(px + 96 + (k * 97) % 440, py + 160 + (k * 53) % 190, 5, 4), "#8a6440", depth=0, width=0.8, edge="#8a6440")
            root = smooth([(cx + 30, py + 224), (cx + 40, py + 268), (cx + 24, py + 312), (cx + 32, py + 354)])
            c.line(root, 23, "#8a7a5a")
            c.line(root, 16, "#fbf6e6")
            for k in range(12, len(root) - 6, 4):
                x, y = root[k]
                for s in (-1, 1):
                    c.line([(x + 7 * s, y), (x + 25 * s, y + 6)], 2.4, "#f6eeda")
            seed = smooth([(cx - 76, py + 196), (cx - 34, py + 148), (cx + 40, py + 152), (cx + 74, py + 200), (cx + 40, py + 244), (cx + 6, py + 226), (cx - 34, py + 248)], True)
            c.solid(seed, "#c8643a", depth=20, shadow=3, width=3.2, edge="#5a2410")
            c.line(smooth([(cx + 2, py + 226), (cx + 22, py + 212), (cx + 42, py + 230)]), 5, "#fbf6e6")
        else:
            c.line(smooth([(cx + 130, py + 30), (cx + 136, py + 200), (cx + 130, py + 368)]), 27, "#4a2f18")
            c.line(smooth([(cx + 130, py + 30), (cx + 136, py + 200), (cx + 130, py + 368)]), 20, "#a5784a")
            c.line(smooth([(cx + 126, py + 170), (cx + 84, py + 178), (cx + 52, py + 200)]), 9, "#7a5a1a")
            old = place(smooth([(0, 0), (70, -74), (170, -70), (262, 0), (170, 70), (70, 74)], True), cx + 58, py + 196, 160)
            c.solid(old, "#f2c83a", depth=20, shadow=4, width=3.2, edge="#8a6410")
            c.line(place([(4, 0), (246, 0)], cx + 58, py + 196, 160), 5, "#c8921a")
            for u in (50, 100, 150, 200):
                for s in (-1, 1):
                    c.line(place(smooth([(u, 0), (u + 20, 26 * s), (u + 26, 48 * s)]), cx + 58, py + 196, 160), 3, "#c8921a")
            for u, v in ((120, 40), (180, -34), (90, -46), (210, 24)):
                q = place([(u, v)], cx + 58, py + 196, 160)[0]
                c.solid(blob(*q, 10, 8, 0.2, u), "#a5641a", depth=0, width=0.8, edge="#a5641a")
            leaf(cx + 142, py + 92, -24, 92, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q59: photosynthesis against temperature ---------------------------------------------------------------
def make_warming_curves(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfcfa")
    for part, (px, py) in zip(spec.parts, corners):
        best = CURVES[part]
        left, right, base = px + 104, px + 548, py + 316
        x = lambda t: left + t * (right - left - 14) / 55
        for t in range(0, 56, 10):
            c.line([(x(t), py + 74), (x(t), base)], 1.8, "#e2e8e4")
            c.line([(x(t), base), (x(t), base + 9)], 3, INK)
            c.text(x(t), base + 30, str(t), 24)

        def rate(t):
            low, high = best - 27, best + 13
            if t <= low or t >= high:
                return 0.0
            return math.sin(math.pi / 2 * (t - low) / (best - low)) ** 1.6 if t <= best else math.cos(math.pi / 2 * (t - best) / (high - best)) ** 1.3
        pts = [(x(t / 2), base - 224 * rate(t / 2)) for t in range(0, 111)]
        c.solid([(left, base), *pts, (pts[-1][0], base)], "#dcf0d0", depth=0, width=1, edge="#dcf0d0")
        c.line(pts, 6, "#3f8f3a")
        c.arrow([(left, base + 2), (left, py + 56)], 4, INK, 16)
        c.line([(left - 2, base), (right, base)], 4, INK)
    c.text(300, 857, "up: rate of photosynthesis", 25)
    c.text(890, 857, "across: temperature (°C)", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q60: cells of the water-carrying tissue ---------------------------------------------------------------------
def make_water_pipe_walls(spec) -> Path:
    c = Canvas(1200, 800)
    wall, pale, edge = "#c8743a", "#fdf4e6", "#5a2a08"
    top, base = 90, 710
    c.solid(rounded(236, top - 24, 1010, base + 24, 16), "#e8c8a0", depth=10, shadow=6, width=4, edge=edge)
    # fibres
    for x in (262, 306, 350):
        for y0, y1 in ((top - 10, 372), (384, base + 12)):
            shift = 0 if x != 306 else 46
            a, b = max(top - 10, y0 + shift - (46 if y0 < 100 else 0)), y1 + (shift if y1 < 600 else 0)
            c.solid(smooth([(x + 19, a), (x + 39, a + 60), (x + 39, b - 60), (x + 19, b), (x, b - 60), (x, a + 60)], True), "#8a4a1a", depth=8, width=2.8, edge="#2f1404")
            c.line([(x + 19, a + 46), (x + 19, b - 46)], 5, pale)
    # a wide vessel of three members
    c.solid([(414, top - 12), (606, top - 12), (606, base + 12), (414, base + 12)], wall, depth=12, width=3.4, edge=edge)
    c.solid([(440, top - 10), (580, top - 10), (580, base + 10), (440, base + 10)], pale, depth=5, width=2.6, edge=edge)
    for y in (296, 502):
        for s, x0 in ((1, 440), (-1, 580)):
            c.solid([(x0, y - 13), (x0 + 23 * s, y - 5), (x0 + 23 * s, y + 5), (x0, y + 13)], wall, depth=3, width=2.4, edge=edge)
    for k in range(19):
        y = top + 12 + 33 * k
        if min(abs(y - 296), abs(y - 502)) > 17:
            for x in (427, 593):
                c.solid(ellipse(x, y, 8, 6), pale, depth=0, width=1.8, edge=edge)
    # tracheids
    for x, y0, y1 in ((632, top - 6, 470), (632, 482, base + 10), (706, top - 8, 260), (706, 272, base + 8)):
        c.solid(smooth([(x + 33, y0), (x + 66, y0 + 74), (x + 66, y1 - 74), (x + 33, y1), (x, y1 - 74), (x, y0 + 74)], True), wall, depth=8, width=2.8, edge=edge)
        c.solid(smooth([(x + 33, y0 + 34), (x + 50, y0 + 84), (x + 50, y1 - 84), (x + 33, y1 - 34), (x + 16, y1 - 84), (x + 16, y0 + 84)], True), pale, depth=4, width=2, edge=edge)
        for k in range(int((y1 - y0 - 150) / 34)):
            for s in (8, 58):
                c.solid(ellipse(x + s, y0 + 88 + 34 * k, 6.4, 6.4), pale, depth=0, width=1.7, edge=edge)
                c.solid(ellipse(x + s, y0 + 88 + 34 * k, 2, 2), edge, depth=0, width=0.6)
    # living parenchyma
    for col, x in enumerate((790, 890)):
        for k in range(6):
            y = top - 8 + 106 * k + (0 if col == 0 else -46)
            y0, y1 = max(y, top - 10), min(y + 98, base + 12)
            if y1 - y0 < 34:
                continue
            c.solid(rounded(x, y0, x + 92, y1, 11), "#dcefc4", depth=6, width=2.8, edge="#3a6a1a")
            if y1 - y0 > 80:
                c.solid(ellipse(x + 30, y0 + 34, 16, 16), "#8f6ad0", depth=5, width=2, edge="#3a1f6a")
                for u, v in ((62, 28), (70, 58), (34, 70), (54, 76)):
                    c.solid(ellipse(x + u, y0 + v, 9, 7, u), "#fffdf4", depth=3, width=1.8, edge="#8a8a5a")
    tips = {"vessel": ((510, 400), (110, 250)), "tracheid": ((665, 180), (1110, 100)), "fibre": ((281, 560), (110, 610)), "store": ((930, 430), (1120, 480))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)
