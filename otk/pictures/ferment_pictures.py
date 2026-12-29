"""Yeast without air, substances of a working muscle, fuel carbons, colchicine and big molecules.

Drawn with the illustration kit from ``otk.sets._support.ferment_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.ferment_diagrams import FOUND, FUEL

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

CARBON, OXYGEN, VIOLET = "#5a6270", "#e0453a", "#8f74c8"


def _ball(c: Canvas, x: float, y: float, r: float, colour: str) -> None:
    c.solid(ellipse(x, y, r, r), colour, depth=r * 0.5, width=1.9, edge=mix(colour, "#1c2430", 0.6))


# ---- Q3: yeast without oxygen -----------------------------------------------
def _box(c: Canvas, x: float, y: float, words: str, colour: str, half: float) -> None:
    c.solid(rounded(x - half, y - 32, x + half, y + 32, 18), colour, depth=10, shadow=3, width=2.6)
    if words:
        c.text(x, y, words, 27)


def make_yeast_loop(spec) -> Path:
    c = Canvas(1240, 800)
    c.solid(rounded(12, 12, 1228, 788, 30), "#fbf7ec", depth=0, width=2.2, edge="#c3ced9")
    c.solid(blob(620, 400, 560, 346, 0.025, 4), "#f7ecc8", depth=26, shadow=5, width=5, edge="#a5843a")
    glucose, pyruvate, middle, last = (240, 250), (560, 250), (880, 250), (880, 560)
    _box(c, *glucose, "glucose", "#f5cf5a", 88)
    _box(c, *pyruvate, "pyruvate", "#f0b07a", 94)
    _box(c, *middle, "acetaldehyde", "#e8a0b0", 124)
    c.arrow([(334, 250), (458, 250)], 9, INK, 27)
    c.arrow([(660, 250), (748, 250)], 9, INK, 27)
    c.arrow([(880, 288), (880, 520)], 9, INK, 27)
    _box(c, *last, "", "#b9d8a0", 84)                       # end product
    c.arrow(smooth([(700, 246), (712, 200), (720, 164)]), 7, INK, 23)
    _box(c, 720, 128, "", "#d9e0e8", 62)                    # gas
    c.arrow(smooth([(396, 254), (389, 226), (386, 200)]), 7, INK, 23)
    _box(c, 384, 164, "", "#ffd76a", 62)                    # energy
    c.arrow(smooth([(414, 262), (440, 372), (548, 420)]), 7, "#b0304a", 23)
    _box(c, 640, 424, "NADH", "#f6c6d4", 80)
    c.arrow(smooth([(724, 424), (800, 410), (866, 380)]), 7, "#b0304a", 23)
    c.arrow(smooth([(866, 440), (780, 520), (616, 566)]), 7, "#3f6fb0", 23)
    _box(c, 520, 574, "", "#cfe0f2", 80)                    # carrier set free again
    c.arrow(smooth([(436, 566), (356, 480), (372, 272)]), 7, "#3f6fb0", 23)
    places = {"nad": (520, 574), "co2": (720, 128), "ethanol": last, "atp": (384, 164)}
    for i, part in enumerate(spec.parts):
        c.badge(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q4: substances in a muscle with and without oxygen ----------------------
def make_muscle_with_air(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fdf6f3")
    for part, (px, py) in zip(spec.parts, corners):
        for s, present in zip((0, 1), FOUND[part]):
            x = px + 192 + 244 * s
            for k in range(3):                             # banded fibres
                y = py + 170 + 78 * k
                c.solid(rounded(x - 104, y - 35, x + 104, y + 35, 34), "#e58a80", depth=17, shadow=3, width=2.8, edge="#8a2f2a")
                for j in range(-3, 4):
                    c.line([(x + 27 * j, y - 30), (x + 27 * j, y + 30)], 4, "#c05a54")
                if present:
                    for dx, dy in ((-62, -8), (-4, 10), (54, -10)):
                        q = [(x + dx, y + dy - 17), (x + dx + 17, y + dy), (x + dx, y + dy + 17), (x + dx - 17, y + dy)]
                        c.solid(q, "#ffe14a", depth=6, shadow=2, width=2.6, edge="#6a4a00")
            for dx, dy in ((-46, -4), (0, 6), (46, -6)):
                for t in (-1, 1):
                    if s == 0:
                        _ball(c, x + dx + 9 * t + 22, py + 84 + dy, 12, "#6fb8e8")
            if s:
                for t in (-1, 1):
                    _ball(c, x + 9 * t, py + 84, 13, "#cfdbe6")
                c.line([(x - 32, py + 58), (x + 32, py + 110)], 9, "#c0303a")
                c.line([(x + 32, py + 58), (x - 32, py + 110)], 9, "#c0303a")
    for t in (-1, 1):
        _ball(c, 402 + 9 * t, 857, 12, "#6fb8e8")
    c.text(492, 857, "oxygen", 26)
    c.solid([(652, 840), (669, 857), (652, 874), (635, 857)], "#ffe14a", depth=6, width=2.6, edge="#6a4a00")
    c.text(784, 857, "the substance", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q6: carbon atoms of four fuels ------------------------------------------
def make_fuel_carbons(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7f8fb")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 200
        if part == "glucose":                              # ring of five carbons and an oxygen, one outside
            ring = [(cx + 84 * math.cos(math.radians(60 * k)), cy + 20 + 74 * math.sin(math.radians(60 * k))) for k in range(6)]
            outside = (ring[4][0] - 20, ring[4][1] - 62)
            outside = (ring[5][0] - 84 - 42, ring[5][1] - 58)
            c.line([*ring, ring[0]], 8, INK)
            c.line([ring[4], outside], 8, INK)
            for k in (0, 1, 2, 3):
                x, y = ring[k]
                far = (x + (x - cx) * 0.62, y + (y - cy - 20) * 0.66)
                c.line([(x, y), far], 7, INK)
                _ball(c, *far, 16, OXYGEN)
            c.line([outside, (outside[0] - 58, outside[1] - 4)], 7, INK)
            _ball(c, outside[0] - 58, outside[1] - 4, 16, OXYGEN)
            for k, q in enumerate(ring):
                _ball(c, *q, 20, OXYGEN if k == 5 else CARBON)
            _ball(c, *outside, 20, CARBON)
            continue
        count = FUEL[part]
        rows = 2 if count > 8 else 1
        per = count // rows
        r, step = 18, 50
        spots = []
        for k in range(count):
            row, j = divmod(k, per)
            if row % 2:
                j = per - 1 - j
            spots.append((cx - step * (per - 1) / 2 + step * j + 8, cy + (row - (rows - 1) / 2) * 128 + (14 if (j + row) % 2 else -14)))
        end = spots[-1]
        c.line(spots, 8, INK) if rows == 1 else None
        if rows == 2:
            a, b = spots[per - 1], spots[per]
            c.line(spots[:per] + smooth([a, (a[0] + 34, (a[1] + b[1]) / 2), b])[1:-1] + spots[per:], 8, INK)
        out = 1 if rows == 1 else -1
        for dx, dy in ((34 * out, -34), (34 * out, 34)):
            c.line([end, (end[0] + dx, end[1] + dy)], 7, INK)
            _ball(c, end[0] + dx, end[1] + dy, 15, OXYGEN)
        for q in spots:
            _ball(c, *q, r, CARBON)
    _ball(c, 440, 857, 14, CARBON)
    c.text(516, 857, "carbon", 26)
    _ball(c, 660, 857, 14, OXYGEN)
    c.text(738, 857, "oxygen", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q7: dividing cells and colchicine ----------------------------------------
def _cross(c: Canvas, x: float, y: float, angle: float, colour: str, size: float = 1.0) -> None:
    """A chromosome of two chromatids."""
    for s in (-1, 1):
        pts = place(smooth([(s * 14, -32), (s * 4, -8), (s * 4, 8), (s * 14, 32)]), x, y, angle, size)
        c.line(pts, 15 * size, mix(colour, "#1c2430", 0.55))
        c.line(pts, 10 * size, colour)
    _ball(c, x, y, 5.5 * size, "#ffe27a")


def make_colchicine_cells(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fdf4f8")
    tones = ("#7a2f6a", "#3f6fc0", "#7a2f6a", "#3f6fc0")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 200
        if part == "two_cells":
            for s in (-1, 1):
                c.solid(ellipse(cx + s * 122, cy, 116, 128), "#fbeaf1", depth=26, shadow=5, width=3, edge="#8a4a6a")
                c.solid(ellipse(cx + s * 122, cy, 72, 78), "#e9d3e6", depth=12, width=2.6, edge="#7a2f6a")
                for k, tone in enumerate(tones):
                    x, y = cx + s * 122 - 36 + 24 * k, cy + (10 if k % 2 else -10)
                    pts = smooth([(x, y - 28), (x + 5, y), (x - 2, y + 28)])
                    c.line(pts, 13, mix(tone, "#1c2430", 0.55))
                    c.line(pts, 8, tone)
            continue
        c.solid(ellipse(cx, cy, 236 if part == "parting" else 214, 164), "#fbeaf1", depth=30, shadow=5, width=3, edge="#8a4a6a")
        if part == "scattered":
            for (x, y, a), tone in zip(((-112, -54, 38), (24, -84, -64), (-26, 58, 14), (118, 30, 72)), tones):
                _cross(c, cx + x, cy + y, a, tone, 1.15)
            for x, y in ((-160, 40), (166, -46)):
                _ball(c, cx + x, cy + y, 9, "#e0a02e")
            continue
        reach = 192 if part == "parting" else 178
        for k in range(-4, 5):
            c.line(smooth([(cx - reach, cy), (cx, cy + 34 * k), (cx + reach, cy)]), 2.4, "#c9a0bd")
        for s in (-1, 1):
            _ball(c, cx + s * reach, cy, 10, "#e0a02e")
        for k, tone in enumerate(tones):
            y = cy - 102 + 68 * k
            if part == "lined_up":
                _cross(c, cx, y, 0, tone, 0.94)
            else:                                          # single chromatids pulled apart
                for s in (-1, 1):
                    yy = cy + (y - cy) * 0.72
                    pts = smooth([(cx + s * 62, yy - 17 + (y - cy) * 0.12), (cx + s * 108, yy), (cx + s * 62, yy + 17 + (y - cy) * 0.12)])
                    c.line(pts, 15, mix(tone, "#1c2430", 0.55))
                    c.line(pts, 10, tone)
                    _ball(c, cx + s * 107, yy, 5, "#ffe27a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q8: four kinds of big molecules ------------------------------------------
def make_big_molecules(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f4f8fb")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 200
        if part == "protein":                              # coil of beads held by dashed bonds
            path = [(cx - 206 + 412 * t / 160, cy - 66 * math.cos(2 * math.pi * t / 40)) for t in range(161)]
            for k in range(4):
                for dx in (20, 82):
                    x = cx - 206 + 103 * k + dx
                    if x + 60 < cx + 214:
                        for j in range(4):
                            c.line([(x + 13 * j, cy - 6), (x + 13 * j + 7, cy - 6)], 4, "#d0304a")
            c.line(path, 19, "#1f5a44")
            c.line(path, 12, "#6fc09a")
            for k in range(33):
                x, y = path[k * 5]
                tone = ("#6fc09a", "#f0b24a", "#8fb8e8", "#e88a9a")[k * 7 % 4]
                _ball(c, x, y, 15, tone)
        elif part == "fat":
            c.solid(rounded(px + 112, cy - 116, px + 164, cy + 116, 14), "#8fb8e8", depth=12, shadow=3, width=3, edge="#2f4f7a")
            for y in (-80, 0, 80):
                c.line([(px + 160, cy + y), (px + 206, cy + y)], 8, INK)
                _ball(c, px + 192, cy + y, 13, OXYGEN)
                chain = [(px + 224 + 25 * k, cy + y + (11 if k % 2 else -11)) for k in range(13)]
                c.line(chain, 13, "#8a6410")
                c.line(chain, 8, "#f2c94a")
        elif part == "dna":
            for t in range(1, 40):
                x = cx - 212 + 424 * t / 40
                y = 72 * math.sin(2 * math.pi * t / 20)
                if abs(y) > 14:
                    a, b = (("#e88a5a", "#5a9ae0"), ("#6fc07a", "#b98ae0"))[t % 2]
                    c.line([(x, cy - y), (x, cy)], 8, a)
                    c.line([(x, cy), (x, cy + y)], 8, b)
            for s, tone in ((-1, "#3f6fb0"), (1, "#c0506a")):
                strand = [(cx - 220 + 440 * t / 120, cy + s * 76 * math.sin(2 * math.pi * (t * 440 / 424 - 2.3) / 60)) for t in range(121)]
                c.line(strand, 17, mix(tone, "#1c2430", 0.5))
                c.line(strand, 11, tone)
        else:
            for row, shift in ((-76, 0), (0, 26), (76, 0)):
                xs = [cx - 196 + 56 * k + shift for k in range(7)]
                c.line([(xs[0], cy + row), (xs[-1], cy + row)], 6, INK)
                for x in xs:
                    c.solid([(x + 24 * math.cos(math.radians(60 * j)), cy + row + 24 * math.sin(math.radians(60 * j))) for j in range(6)], "#f2c230", depth=9, shadow=2, width=2.4, edge="#7a5a0a")
                    _ball(c, x + 12, cy + row - 21, 6, OXYGEN)
            c.line([(cx - 196 + 56 * 3, cy - 52), (cx - 170 + 56 * 3, cy - 24)], 6, INK)
            c.line([(cx - 170 + 56 * 4, cy + 24), (cx - 196 + 56 * 5, cy + 52)], 6, INK)
    _letters(c, corners)
    return c.save(spec.asset_id)
