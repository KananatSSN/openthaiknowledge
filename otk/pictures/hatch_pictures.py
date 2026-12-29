"""Egg cells, sperm, tadpoles, helped conception, early embryos and DNA counts.

Drawn with the illustration kit from ``otk.sets._support.hatch_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.hatch_diagrams import COUNTS, EGGS, FROGS

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

ECTO, MESO, ENDO = "#5f9fe0", "#e8605a", "#f6c84a"


def _sperm(c: Canvas, x: float, y: float, a: float, k: float = 1.0) -> None:
    tail = place(smooth([(-14, 0), (-40, 9), (-66, -8), (-92, 8), (-116, -3)]), x, y, a, k)
    c.line(tail, 6 * k, "#2f4a7a")
    c.line(tail, 2.6 * k, "#a8c4ec")
    c.solid(place(ellipse(0, 0, 18, 11), x, y, a, k), "#6f94d0", depth=5 * k, width=2.2, edge="#1f3560")
    c.line(place([(8, -8), (17, 0), (8, 8)], x, y, a, k), 3.4 * k, "#e8b04a")


# ---- Q64: stages of the egg -----------------------------------------------------------
def make_egg_stages(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fdf6f4")
    for part, (px, py) in zip(spec.parts, corners):
        bodies, inside = EGGS[part]
        cx, cy = px + 317, py + 204
        for k in range(26):                                # cells around the coat
            a = 2 * math.pi * k / 26
            if part != "zygote" or k % 4 == 0:
                c.solid(ellipse(cx + 166 * math.cos(a), cy + 160 * math.sin(a), 17, 15), "#f8d4a8", depth=6, width=2, edge="#b98a4a")
        c.solid(ellipse(cx, cy, 143, 138), "#f3d9ea", depth=0, width=3.4, edge="#a86a94")
        c.solid(ellipse(cx, cy, 116, 111), "#fdeedd", depth=26, width=3.2, edge="#b9804a")
        for k in range(bodies):
            a = math.radians(-62 + 40 * k)
            x, y = cx + 128 * math.cos(a), cy + 123 * math.sin(a)
            c.solid(ellipse(x, y, 19, 17), "#fbe3c4", depth=6, shadow=1, width=2.6, edge="#b9804a")
            c.line([(x - 6, y - 3), (x + 6, y + 3)], 5, "#8a3fb0")
        if part == "first":
            c.solid(ellipse(cx + 6, cy - 6, 58, 54), "#e8d8f4", depth=14, width=2.8, edge="#7a5a9a")
            for k in range(4):
                x, y = cx - 22 + 19 * k, cy - 12 + 13 * (k % 2)
                c.line([(x - 6, y - 16), (x + 6, y + 16)], 5, "#d0405a")
                c.line([(x + 6, y - 16), (x - 6, y + 16)], 5, "#3f7fd0")
        elif part in ("released", "entered"):              # spindle near the polar body
            hub = (cx + 50, cy - 62)
            for k in range(5):
                c.line(place(smooth([(-34, 0), (0, -17 + 8.5 * k), (34, 0)]), *hub, -62), 2, "#6a9a6a")
            for k in range(4):
                c.line(place([(-5, -15 + 10 * k), (5, -15 + 10 * k)], *hub, -62), 6, "#8a3fb0")
        if part == "entered":
            _sperm(c, cx - 78, cy + 44, -28, 0.95)
            for x, y, a in ((-226, -40, 8), (-234, 92, -16)):
                _sperm(c, cx + x + 26, cy + y, a, 0.8)
        elif part == "zygote":
            for x, tone in ((-34, "#3f7fd0"), (34, "#d0405a")):
                c.solid(ellipse(cx + x, cy + 4, 31, 31), mix(tone, "#ffffff", 0.72), depth=9, width=2.6, edge=tone)
                for k in range(3):
                    c.line([(cx + x - 13 + 13 * k, cy - 6), (cx + x - 9 + 13 * k, cy + 14)], 4.4, tone)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q65: parts of a sperm -------------------------------------------------------------------
def make_sperm_parts(spec) -> Path:
    c = Canvas(1240, 620)
    c.solid(rounded(12, 12, 1228, 608, 30), "#f3f7fb", depth=0, width=2.2, edge="#c3ced9")
    y = 310
    tail = smooth([(676, y), (790, y - 34), (900, y + 30), (1010, y - 30), (1110, y + 18), (1196, y - 4)])
    c.line(tail, 26, "#2f4a7a")
    c.line(tail, 18, "#a8c4ec")
    c.line(tail, 5, "#4a6aa0")
    c.solid(rounded(400, y - 58, 690, y + 58, 40), "#dbe7f8", depth=20, shadow=4, width=4, edge="#2f4a7a")
    c.line([(410, y), (690, y)], 14, "#4a6aa0")
    for k in range(7):                                     # mitochondria wound round the core
        for s in (-1, 1):
            c.solid(place(ellipse(0, 0, 14, 21), 440 + 37 * k, y + s * 31, s * 14), "#f0903a", depth=8, width=2.6, edge="#7a3a0a")
            c.line(place([(-6, -8), (6, -3), (-6, 3), (6, 9)], 440 + 37 * k, y + s * 31, s * 14), 2.4, "#7a3a0a")
    c.solid(smooth([(70, y), (110, y - 92), (220, y - 132), (340, y - 100), (408, y - 44), (408, y + 44), (340, y + 100), (220, y + 132), (110, y + 92)], True), "#dbe7f8", depth=30, shadow=5, width=4, edge="#2f4a7a")
    c.solid(smooth([(150, y), (178, y - 72), (260, y - 92), (344, y - 66), (384, y), (344, y + 66), (260, y + 92), (178, y + 72)], True), "#7a5ab8", depth=30, width=3.4, edge="#35205f")
    cap = smooth([(262, y - 116), (170, y - 104), (106, y - 58), (88, y), (106, y + 58), (170, y + 104), (262, y + 116)])
    inner = smooth([(262, y + 100), (182, y + 84), (142, y + 46), (130, y), (142, y - 46), (182, y - 84), (262, y - 100)])
    c.solid(cap + inner, "#f6c84a", depth=9, width=3.2, edge="#7a5a0a")
    for k in range(9):
        a = math.radians(108 + 18 * k)
        c.solid(ellipse(252 + 146 * math.cos(a), y + 92 * math.sin(a), 4.6, 4.6), "#c0402a", depth=0, width=1)
    places = {"cap": ((112, y - 34), (84, 110)), "head": ((280, y + 20), (290, 540)), "middle": ((588, y - 33), (600, 120)), "tail": ((960, y + 4), (980, 480))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q66: thyroxine in frogs --------------------------------------------------------------------
def make_thyroxine_frogs(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#eef7fa")
    green, edge = "#8ab84a", "#2f5a14"
    for part, (px, py) in zip(spec.parts, corners):
        thyroxine, urea = FROGS[part]
        x, y = px + 230, py + 186
        if part != "adult":
            k = 1.32 if part == "no_gland" else 1.0
            tone = "#a5a06a" if part == "no_gland" else "#8f9a5a" if part == "tadpole" else green
            tip = 150 if part != "legs" else 104
            c.solid([(x + k * a, y + k * b) for a, b in smooth([(20, -26), (60, -46), (tip * 0.82, -30), (tip, 0), (tip * 0.82, 28), (60, 40), (20, 24)], True)], mix(tone, "#ffffff", 0.45), depth=6, width=2.6, edge=edge)
            c.solid([(x + k * a, y + k * b) for a, b in smooth([(10, -20), (70, -13), (tip * 0.9, 0), (70, 11), (10, 18)], True)], tone, depth=7, width=2.4, edge=edge)
            if part == "legs":
                for pts in (((24, 26), (70, 48), (44, 74), (78, 88)), ((-50, 34), (-64, 64), (-92, 70))):
                    leg = smooth([(x + a, y + b) for a, b in pts])
                    c.line(leg, 17, edge)
                    c.line(leg, 11, tone)
            c.solid([(x + k * a, y + k * b) for a, b in smooth([(-112, 2), (-88, -40), (-30, -54), (28, -34), (42, 0), (26, 34), (-34, 50), (-90, 38)], True)], tone, depth=24, shadow=4, width=3.4, edge=edge)
            c.solid(ellipse(x - 70 * k, y - 18 * k, 12, 12), "#ffffff", depth=3, width=2.2, edge=INK)
            c.solid(ellipse(x - 70 * k, y - 18 * k, 7, 7), INK, depth=0, width=1)
            c.line(smooth([(x - 108 * k, y + 12 * k), (x - 92 * k, y + 20 * k), (x - 76 * k, y + 14 * k)]), 3.4, edge)
        else:
            c.solid(smooth([(x + 36, y + 42), (x + 116, y + 18), (x + 104, y - 38), (x + 50, y - 16)], True), green, depth=10, width=3, edge=edge)
            c.solid(smooth([(x - 112, y - 26), (x - 78, y - 72), (x, y - 66), (x + 90, y + 2), (x + 80, y + 66), (x - 10, y + 76), (x - 76, y + 54), (x - 114, y + 8)], True), green, depth=28, shadow=4, width=3.4, edge=edge)
            c.solid(ellipse(x - 60, y - 72, 24, 23), green, depth=8, width=3, edge=edge)
            c.solid(ellipse(x - 62, y - 75, 13, 13), "#f6d84a", depth=4, width=2.2, edge=INK)
            c.solid(ellipse(x - 62, y - 75, 8, 4), INK, depth=0, width=1)
            c.line(smooth([(x - 110, y - 2), (x - 76, y + 8), (x - 38, y - 6)]), 3.8, edge)
            for pts in (((-44, 56), (-62, 86), (-96, 90)), ((60, 66), (96, 96), (40, 100))):
                leg = smooth([(x + a, y + b) for a, b in pts])
                c.line(leg, 18, edge)
                c.line(leg, 12, green)
        for j, (value, tone) in enumerate(((thyroxine, "#e07a3a"), (urea, "#7a5ac0"))):
            for k in range(4):
                y0 = py + 296 - 50 * k
                on = k < value
                c.solid(rounded(px + 464 + 50 * j, y0 - 20, px + 500 + 50 * j, y0 + 20, 7), tone if on else "#e6ecf0", depth=6 if on else 0, width=2, edge=mix(tone, "#1c2430", 0.5) if on else "#c3ced9")
    for x, tone, words, tx in ((300, "#e07a3a", "thyroxine", 408), (640, "#7a5ac0", "urea in the waste", 824)):
        c.solid(rounded(x, 842, x + 28, 872, 6), tone, depth=5, width=2, edge=mix(tone, "#1c2430", 0.5))
        c.text(tx, 857, words, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q67: helped conception with blocked tubes -------------------------------------------------------
def _womb(c: Canvas, cx: float, cy: float) -> None:
    """Womb, tubes blocked with a red bar, and ovaries."""
    for s in (-1, 1):
        tube = smooth([(cx + s * 40, cy - 62), (cx + s * 96, cy - 96), (cx + s * 150, cy - 82), (cx + s * 176, cy - 44)])
        c.line(tube, 25, "#9a4a5a")
        c.line(tube, 17, "#f3b4bc")
        c.solid(ellipse(cx + s * 146, cy - 14, 34, 24), "#f8e0b0", depth=10, shadow=2, width=2.8, edge="#a57a34")
        c.line([(cx + s * 104, cy - 116), (cx + s * 100, cy - 72)], 11, "#c0202a")
    c.solid(smooth([(cx - 72, cy - 78), (cx, cy - 92), (cx + 72, cy - 78), (cx + 62, cy - 10), (cx + 32, cy + 62), (cx + 28, cy + 132), (cx - 28, cy + 132), (cx - 32, cy + 62), (cx - 62, cy - 10)], True), "#e88a98", depth=26, shadow=4, width=3.6, edge="#7a2a3a")
    c.solid(smooth([(cx - 38, cy - 54), (cx, cy - 60), (cx + 38, cy - 54), (cx + 13, cy + 24), (cx + 8, cy + 128), (cx - 8, cy + 128), (cx - 13, cy + 24)], True), "#fbdfe2", depth=4, width=2.4, edge="#b05a68")


def make_ways_to_conceive(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fdf8f6")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 317, py + 180
        if part in ("insemination", "transfer"):
            _womb(c, cx, cy)
            c.line([(cx, py + 366), (cx, cy + 8)], 9, "#4a5a6a")
            c.line([(cx, py + 366), (cx, cy + 8)], 5, "#dfe8ef")
            c.solid(rounded(cx - 15, py + 338, cx + 15, py + 380, 5), "#a8c8e4", depth=5, width=2.6, edge="#3f5a7a")
            if part == "insemination":
                for x, y, a in ((-13, -22, -100), (13, -30, -78), (0, -48, -90)):
                    _sperm(c, cx + x, cy + y, a, 0.42)
            else:
                for x, y in ((-10, -26), (8, -30), (-3, -13), (13, -14), (0, -36)):
                    c.solid(ellipse(cx + x, cy + y - 6, 10, 10), "#ffe6a8", depth=4, width=1.8, edge="#8a6424")
        elif part == "dish":
            c.solid(ellipse(cx, cy + 40, 216, 118), "#cfe4f2", depth=0, shadow=6, width=4, edge="#5a84a4")
            c.solid(ellipse(cx, cy + 26, 200, 102), "#fbe3e0", depth=12, width=2.8, edge="#a5b9c9")
            c.solid(ellipse(cx, cy + 24, 60, 56), "#f3d9ea", depth=0, width=2.8, edge="#a86a94")
            c.solid(ellipse(cx, cy + 24, 47, 44), "#fdeedd", depth=14, width=2.6, edge="#b9804a")
            c.solid(ellipse(cx + 6, cy + 20, 15, 14), "#d8c0ec", depth=5, width=2, edge="#7a5a9a")
            for a in range(0, 360, 40):
                r = math.radians(a)
                _sperm(c, cx + 88 * math.cos(r), cy + 24 + 66 * math.sin(r) * (0.98 if a % 80 else 1.08), a + 180, 0.52)
        else:                                              # held egg and a fine needle
            c.solid([(px + 60, cy + 6), (cx - 128, cy + 6), (cx - 104, cy - 12), (cx - 104, cy + 68), (cx - 128, cy + 50), (px + 60, cy + 50)], "#d8e8f2", depth=8, width=3, edge="#5a84a4")
            c.solid(ellipse(cx - 4, cy + 28, 108, 104), "#f3d9ea", depth=0, shadow=4, width=3.2, edge="#a86a94")
            c.solid(ellipse(cx - 4, cy + 28, 86, 83), "#fdeedd", depth=22, width=3, edge="#b9804a")
            c.solid([(cx + 14, cy + 28), (cx + 150, cy + 12), (px + 560, cy + 2), (px + 560, cy + 54), (cx + 150, cy + 44)], "#d8e8f2", depth=5, width=3, edge="#5a84a4")
            _sperm(c, cx + 98, cy + 28, 180, 0.56)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q68: early embryos --------------------------------------------------------------------------------
def _shell(c: Canvas, cx: float, cy: float, r: float, size: float, tone: str, gap: tuple[float, float] | None = None) -> None:
    n = int(2 * math.pi * r / (1.86 * size))
    for k in range(n):
        a = 360 * k / n
        if gap and gap[0] < a < gap[1]:
            continue
        x, y = cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))
        c.solid(place(rounded(-size * 0.72, -size * 0.9, size * 0.72, size * 0.9, size * 0.45), x, y, a), tone, depth=size * 0.42, width=2.4, edge=mix(tone, "#1c2430", 0.6))
        c.solid(ellipse(x, y, size * 0.24, size * 0.24), mix(tone, "#1c2430", 0.65), depth=0, width=0.8)


def make_early_embryos(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7f8fc")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 317, py + 204
        if part == "morula":
            for r, n, size in ((104, 13, 37), (54, 7, 39), (0, 1, 42)):
                for k in range(n):
                    a = 2 * math.pi * k / n + r
                    c.solid(ellipse(cx + r * math.cos(a), cy + r * math.sin(a), size, size), "#c9cfe0", depth=17, shadow=2, width=2.8, edge="#4a5474")
        elif part == "blastula":
            c.solid(ellipse(cx, cy, 128, 128), "#e4f2fa", depth=0, width=1, edge="#b9cfdc")
            _shell(c, cx, cy, 134, 23, "#c9cfe0")
        else:
            _shell(c, cx, cy, 146, 20, ECTO, (74, 106))
            _shell(c, cx, cy, 74 if part == "three_layers" else 96, 19, ENDO, (62, 118))
            for s in (-1, 1):                              # sides of the opening
                for y0, y1 in ((76, 95), (97, 117), (119, 140)) if part == "three_layers" else ((95, 116), (118, 140)):
                    c.solid(rounded(cx + s * 40 - 13, cy + y0, cx + s * 40 + 13, cy + y1, 7), ENDO, depth=7, width=2.4, edge=mix(ENDO, "#1c2430", 0.6))
            if part == "three_layers":
                _shell(c, cx, cy, 111, 14, MESO, (56, 124))
    for x, tone, words, tx in ((250, ECTO, "outer layer", 366), (508, MESO, "middle layer", 644), (806, ENDO, "inner layer", 920)):
        c.solid(rounded(x, 842, x + 30, 872, 8), tone, depth=6, width=2.4, edge=mix(tone, "#1c2430", 0.6))
        c.text(tx, 857, words, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q69: layers in a slice of an embryo ------------------------------------------------------------------
def make_germ_layers_slice(spec) -> Path:
    c = Canvas(1240, 860)
    c.solid(rounded(12, 12, 1228, 848, 30), "#f8f8fb", depth=0, width=2.2, edge="#c3ced9")
    cx, cy = 620, 440
    c.solid(ellipse(cx, cy, 344, 348), "#fdf3ea", depth=0, shadow=6, width=1, edge="#d9c9b4")
    _shell(c, cx, cy, 346, 27, ECTO)
    for s in (-1, 1):                                      # blocks beside the tube, then sheets down the sides
        c.solid(rounded(cx + s * 122 - 58, cy - 238, cx + s * 122 + 58, cy - 104, 32), MESO, depth=24, width=3.4, edge=mix(MESO, "#1c2430", 0.6))
        c.solid(ellipse(cx + s * 208, cy - 72, 34, 30), MESO, depth=13, width=3, edge=mix(MESO, "#1c2430", 0.6))
        c.solid(ellipse(cx + s * 208, cy - 72, 12, 11), "#fdf3ea", depth=0, width=2, edge=mix(MESO, "#1c2430", 0.6))
        for r0, size, drop in ((284, 15, 26), (194, 15, 54)):
            for k in range(int(r0 / 11)):
                a = math.radians(-6 + 86 * k / (int(r0 / 11) - 1))
                x, y = cx + s * r0 * math.cos(a), cy + drop + r0 * 0.98 * math.sin(a)
                c.solid(ellipse(x, y, size, size), MESO, depth=6, width=2.2, edge=mix(MESO, "#1c2430", 0.6))
    c.solid(ellipse(cx, cy - 88, 34, 32), "#d9a0c8", depth=14, width=3, edge="#6a2f5a")
    n = 18                                                 # tube that becomes brain and cord
    for k in range(n):
        a = 360 * k / n
        x, y = cx + 47 * math.cos(math.radians(a)), cy - 212 + 66 * math.sin(math.radians(a))
        c.solid(place(rounded(-21, -10, 21, 10, 7), x, y, a), "#8f7ae0", depth=6, width=2.2, edge="#35205f")
    c.solid(ellipse(cx, cy - 212, 25, 42), "#eef4fa", depth=0, width=2, edge="#35205f")
    c.solid(ellipse(cx, cy + 74, 132, 118), "#fdf6dc", depth=0, width=1, edge="#d9c9a4")
    _shell(c, cx, cy + 74, 130, 25, ENDO)
    places = {"skin": ((cx + 346 * math.cos(-0.55), cy + 346 * math.sin(-0.55)), (1110, 130)), "tube": ((cx - 45, cy - 196), (150, 130)), "middle": ((cx - 134, cy - 150), (110, 330)), "gut": ((cx + 126, cy + 60), (1120, 640))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q70: how much DNA cells hold -----------------------------------------------------------------------------
def make_dna_histograms(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8fafc")
    for part, (px, py) in zip(spec.parts, corners):
        x0, x1, base = px + 118, px + 556, py + 306
        for k in range(0, 10, 3):
            c.line([(x0, base - 25 * k), (x1, base - 25 * k)], 1.8, "#dbe2e9")
        at = {1: x0 + 92, 2: x0 + 192, 4: x0 + 372}
        shape = [(x0, base)]
        for k in range(0, 439):
            x = x0 + k
            v = sum(h * math.exp(-((x - at[n]) / (11 if n == 1 else 13 if n == 2 else 17)) ** 2) for n, h in zip((1, 2, 4), COUNTS[part]))
            shape.append((x, base - 25 * v - 1.5 * (1 + math.sin(k * 0.9)) * (k > 24)))
        c.solid([*shape, (x1, base)], "#6f94c8", depth=0, width=2.6, edge="#1f3f6a")
        c.line([(x0, py + 56), (x0, base), (x1, base)], 4.5, INK)
        for n, words in ((1, "C"), (2, "2C"), (4, "4C")):
            c.line([(at[n], base), (at[n], base + 10)], 3.4, INK)
            c.text(at[n], base + 30, words, 26)
        c.arrow([(px + 78, py + 262), (px + 78, py + 118)], 5, "#6a7684", 18)
        c.text(px + 74, py + 292, "cells", 20)
    _letters(c, corners)
    return c.save(spec.asset_id)
