"""Isolation, chance, sarcomeres, moving cells and wing strokes.

Drawn with the illustration kit from ``otk.sets._support.wingbeat_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.wingbeat_diagrams import ACTIN, LENGTHS, MYOSIN, STROKES

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q91: what keeps two kinds apart -------------------------------------------------------
def _cricket(c: Canvas, x: float, y: float, k: float, tone: str) -> None:
    at = lambda pts: [(x + k * a, y + k * b) for a, b in pts]
    for a, knee, foot in ((14, 30, 46), (-8, -2, 10)):
        c.line(at([(a, 14), (knee, 26), (foot, 44)]), 4.4 * k, _dark(tone))
    c.line(at([(-20, 12), (-52, -30), (-70, 44)]), 6.4 * k, _dark(tone))
    c.solid(at(smooth([(-74, 6), (-34, -18), (26, -18), (40, 6), (20, 20), (-50, 18)], True)), tone, depth=10 * k, shadow=2, width=2.5, edge=_dark(tone))
    c.solid(at(ellipse(48, -2, 20, 19)), mix(tone, "#ffffff", 0.14), depth=7 * k, width=2.5, edge=_dark(tone))
    c.solid(at(ellipse(55, -6, 5, 5)), INK, depth=0, width=1)
    for s in (0, 1):
        c.line(at(smooth([(58, -16), (76, -44 + 14 * s), (104, -50 + 26 * s)])), 2.6 * k, _dark(tone))


def _firefly(c: Canvas, x: float, y: float) -> None:
    c.solid(ellipse(x + 46, y + 4, 27, 23), "#fff3a0", depth=0, width=1, edge="#fff3a0")
    c.solid(ellipse(x + 40, y + 3, 19, 14), "#f6e04a", depth=5, width=2, edge="#8a7a10")
    for s in (-1, 1):
        c.solid(place(ellipse(24, 0, 34, 12), x - 4, y - 8, -38 - 26 * s), "#cfdcf0", depth=2, width=2, edge="#5a6a84")
    c.solid(ellipse(x, y, 32, 14), "#4a3a34", depth=8, shadow=2, width=2.4)
    c.solid(ellipse(x - 34, y, 13, 12), "#c8503a", depth=5, width=2.2, edge="#5a1a10")


def _snail(c: Canvas, x: float, y: float, side: int) -> None:
    at = lambda pts: [(x + side * a, y + b) for a, b in pts]
    c.solid(at(smooth([(-98, 74), (-60, 58), (30, 54), (62, 28), (86, 20), (100, 40), (86, 74)], True)), "#e6c79a", depth=11, shadow=3, width=2.8, edge="#7a5a30")
    for a in (76, 94):
        c.line(at([(a - 2, 26), (a + 8, -8)]), 5, "#7a5a30")
        c.solid(at(ellipse(a + 8, -10, 5.6, 5.6)), INK, depth=1, width=1)
    c.solid(at(ellipse(-14, 8, 66, 62)), "#c8853a", depth=20, shadow=2, width=3, edge="#5a3410")
    turn = [(-14 + (58 - 6.4 * t) * math.cos(t * 0.92 + 0.6), 8 + (54 - 6.0 * t) * math.sin(t * 0.92 + 0.6)) for t in [j / 5 for j in range(43)]]
    c.line(at(turn), 5.4, "#5a3410")


def _rice(c: Canvas, x: float, y: float, k: float, tone: str, grain: str | None) -> None:
    for a, h in ((-26, 92), (-13, 124), (0, 140), (14, 122), (28, 88)):
        stalk = smooth([(x + k * a * 0.3, y), (x + k * a * 0.7, y - k * h * 0.55), (x + k * a * 1.7, y - k * h)])
        c.line(stalk, 6.4 * k, _dark(tone))
        c.line(stalk, 3.4 * k, tone)
        if grain:
            for j in range(5):
                c.solid(ellipse(x + k * (a * 1.7 + (5 if j % 2 else -5) + a * 0.06 * j), y - k * (h - 11 * j), 6 * k, 7.4 * k), grain, depth=2, width=1.4, edge=_dark(grain))


def make_apart_by_what(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6f9f4")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "habitat":                              # one up a tree, one on the ground
            c.solid(rounded(px + 74, py + 328, px + 562, py + 370, 12), "#a5845a", depth=8, width=2.4, edge="#5a4020")
            c.solid([(px + 156, py + 330), (px + 168, py + 24), (px + 220, py + 24), (px + 234, py + 330)], "#8a5a34", depth=16, shadow=3, width=3, edge="#3f2410")
            c.line([(px + 214, py + 142), (px + 470, py + 122)], 23, "#3f2410")
            c.line([(px + 214, py + 142), (px + 468, py + 122)], 16, "#8a5a34")
            for x, y, a in ((250, 114, -60), (438, 96, -40), (482, 116, 0), (460, 152, 50), (286, 164, 60)):
                c.solid(place(smooth([(0, 0), (22, -15), (54, 0), (22, 15)], True), px + x, py + y, a), "#6fb04a", depth=6, width=2.2, edge="#2f5a1f")
            _cricket(c, px + 356, py + 82, 0.84, "#5a9a3a")
            _cricket(c, px + 408, py + 290, 0.92, "#8a6440")
        elif part == "behaviour":                          # flashes in a different rhythm
            c.solid(rounded(px + 74, py + 74, px + 562, py + 366, 20), "#22304e", depth=0, width=2.2, edge="#101a30")
            for row, beat in ((0, (1, 1, 1, 0, 0, 0, 1, 1, 1)), (1, (1, 0, 0, 0, 1, 0, 0, 0, 1))):
                y = py + 148 + 142 * row
                _firefly(c, px + 148, y)
                c.line([(px + 250, y + 32), (px + 544, y + 32)], 3, "#8f9fc0")
                for k, on in enumerate(beat):
                    if on:
                        c.solid(rounded(px + 256 + 32 * k, y - 30, px + 276 + 32 * k, y + 31, 4), "#f6e04a", depth=5, width=2, edge="#8a7a10")
        elif part == "structure":                          # shells that coil opposite ways
            _snail(c, px + 190, py + 202, 1)
            _snail(c, px + 446, py + 202, -1)
            c.solid(rounded(px + 74, py + 276, px + 562, py + 312, 12), "#8fae6a", depth=7, width=2.4, edge="#3f5a24")
        else:
            c.solid(rounded(px + 74, py + 330, px + 562, py + 362, 10), "#a5845a", depth=7, width=2.4, edge="#5a4020")
            _rice(c, px + 118, py + 332, 0.72, "#6fb04a", "#e8c04a")
            for s in (-1, 1):
                c.line([(px + 178, py + 170 - 12 * s), (px + 200, py + 170 + 12 * s)], 6, INK)
            _rice(c, px + 258, py + 332, 0.72, "#4a9a6a", "#d98a3a")
            c.arrow([(px + 306, py + 170), (px + 350, py + 170)], 7, INK, 21)
            _rice(c, px + 404, py + 332, 0.86, "#5aa85a", "#e0a83a")
            c.arrow([(px + 464, py + 170), (px + 508, py + 170)], 7, INK, 21)
            _rice(c, px + 530, py + 332, 0.42, "#c8b46a", None)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q92: chance, choice or moving --------------------------------------------------------------
KINDS = ("#d9484a", "#3f7fd0", "#f2c230", "#4a9a5a")


def _bug(c: Canvas, x: float, y: float, k: float, tone: str) -> None:
    for s in (-1, 1):
        for b in (-7, 3, 13):
            c.line([(x + s * k * 11, y + k * b), (x + s * k * 24, y + k * (b + 3))], 2.8 * k, INK)
    c.solid(ellipse(x, y - 15 * k, 9 * k, 8 * k), "#2f343c", depth=2, width=1.6)
    c.solid(ellipse(x, y + 3 * k, 16 * k, 18 * k), tone, depth=7 * k, shadow=1, width=2.2, edge=_dark(tone))
    c.line([(x, y - 14 * k), (x, y + 20 * k)], 2 * k, _dark(tone))


def make_chance_or_choice(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f4f8fa")
    for part, (px, py) in zip(spec.parts, corners):
        if part in ("founder", "flow"):
            c.solid(rounded(px + 74, py + 74, px + 562, py + 368, 24), "#bfe0f0", depth=0, width=2.2, edge="#6fa8c4")
            big = part == "founder"
            lx, rx = (px + 206, px + 482) if big else (px + 178, px + 458)
            for x, r, seed in ((lx, 122 if big else 92, 4), (rx, 66 if big else 92, 6)):
                c.solid(blob(x, py + 222, r, r * (1.02 if r > 100 else 1.12), 0.05, seed), "#ecd9a0", depth=8, shadow=3, width=2.6, edge="#a58a4a")
                c.solid(blob(x, py + 222, r - 14, (r - 14) * (1.02 if r > 100 else 1.12), 0.05, seed), "#a8d08a", depth=6, width=1.8, edge="#5a8a3a")
            if big:
                for k in range(16):
                    _bug(c, lx - 72 + 48 * (k % 4), py + 152 + 48 * (k // 4), 0.86, KINDS[(k * 3 + k // 4) % 4])
                for a, b, j in ((-22, 200, 1), (20, 210, 1), (-2, 252, 2)):
                    _bug(c, rx + a, py + b, 0.86, KINDS[j])
                c.arrow([(px + 338, py + 222), (px + 402, py + 222)], 8, INK, 25)
            else:
                for x, own, guest in ((lx, 0, 1), (rx, 1, 0)):
                    for k in range(8):
                        _bug(c, x - 44 + 44 * (k % 3), py + 170 + 52 * (k // 3), 0.88, KINDS[guest if k in (2, 6) else own])
                c.arrow([(px + 284, py + 192), (px + 354, py + 192)], 8, INK, 25)
                c.arrow([(px + 354, py + 256), (px + 284, py + 256)], 8, INK, 25)
        elif part == "bottleneck":
            glass = [(-128, -74), (12, -74), (52, -30), (92, -26), (92, 26), (52, 30), (12, 74), (-128, 74)]
            c.solid(smooth([(px + 222 + a, py + 208 + b) for a, b in glass], True), "#dcecf2", depth=8, shadow=4, width=3.2, edge="#5a7a8a")
            for k in range(20):
                x, y = px + 116 + 34 * (k % 5) + (8 if k // 5 % 2 else 0), py + 158 + 33 * (k // 5)
                c.solid(ellipse(x, y, 14.5, 14.5), KINDS[(k * 3 + k // 4) % 4], depth=6, width=2, edge=_dark(KINDS[(k * 3 + k // 4) % 4]))
            c.solid(ellipse(px + 292, py + 208, 14.5, 14.5), KINDS[0], depth=6, width=2, edge=_dark(KINDS[0]))
            c.arrow([(px + 334, py + 208), (px + 398, py + 208)], 8, INK, 25)
            c.solid(blob(px + 484, py + 212, 74, 92, 0.05, 8), "#ffffff", depth=5, shadow=3, width=2.6, edge="#8a9aa5")
            for a, b, j in ((-28, -34, 0), (24, -22, 0), (-20, 22, 3), (28, 36, 0)):
                c.solid(ellipse(px + 484 + a, py + 212 + b, 14.5, 14.5), KINDS[j], depth=6, width=2, edge=_dark(KINDS[j]))
        else:                                              # pale beetles show on dark bark
            c.solid(rounded(px + 74, py + 74, px + 380, py + 368, 18), "#5a4030", depth=14, shadow=3, width=3, edge="#2a1a10")
            for k in range(7):
                c.line(smooth([(px + 98 + 43 * k, py + 88), (px + 90 + 43 * k, py + 180), (px + 104 + 43 * k, py + 262), (px + 96 + 43 * k, py + 354)]), 3.4, "#3a2618")
            for k, (a, b) in enumerate(((112, 130), (186, 116), (268, 136), (134, 222), (222, 210), (312, 226), (158, 314), (258, 312))):
                _bug(c, px + a, py + b, 1.02, "#f3ead2" if k in (2, 5) else "#4a362a")
            tone = "#5a8ab8"
            c.solid(smooth([(px + 512, py + 236), (px + 566, py + 262), (px + 560, py + 286), (px + 498, py + 262)], True), tone, depth=6, width=2.4, edge=_dark(tone))
            c.solid(smooth([(px + 408, py + 190), (px + 440, py + 156), (px + 486, py + 176), (px + 532, py + 244), (px + 488, py + 278), (px + 432, py + 256)], True), tone, depth=16, shadow=3, width=2.8, edge=_dark(tone))
            c.solid(smooth([(px + 452, py + 208), (px + 506, py + 218), (px + 536, py + 262), (px + 474, py + 254)], True), mix(tone, "#1c2430", 0.22), depth=6, width=2.2, edge=_dark(tone))
            c.solid(ellipse(px + 430, py + 172, 34, 30), tone, depth=10, width=2.8, edge=_dark(tone))
            c.solid([(px + 402, py + 164), (px + 350, py + 184), (px + 404, py + 188)], "#f0a030", depth=5, width=2.4, edge="#7a4a08")
            c.solid(ellipse(px + 422, py + 164, 5.4, 5.4), INK, depth=0, width=1)
            for a in (462, 484):
                c.line([(px + a, py + 272), (px + a - 4, py + 322)], 4.4, "#7a4a08")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q96: sarcomeres at four lengths -----------------------------------------------------------------
def make_sarcomere_lengths(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbf9fb")
    unit = 116
    for part, (px, py) in zip(spec.parts, corners):
        cx, half = px + 318, LENGTHS[part] * unit / 2
        for row in range(3):
            y = py + 122 + 82 * row
            c.solid(rounded(cx - MYOSIN * unit / 2, y - 11, cx + MYOSIN * unit / 2, y + 11, 11), "#c8404a", depth=8, shadow=1, width=2.4, edge="#5a1018")
            for s in (-1, 1):
                for k in range(5):
                    x = cx + s * (22 + 16 * k)
                    for d in (-1, 1):
                        c.line([(x, y + 9 * d), (x + 7 * s, y + 20 * d)], 4.4, "#8a1f2a")
        for row in range(4):
            y = py + 81 + 82 * row
            for s in (-1, 1):
                shift = 7 * s if LENGTHS[part] < 2 * ACTIN else 0
                x0, x1 = cx + s * half, cx + s * (half - ACTIN * unit)
                c.line([(x0, y + shift), (x1, y + shift)], 12, "#1f4a7a")
                c.line([(x0, y + shift), (x1, y + shift)], 7.4, "#5aa0e0")
        for s in (-1, 1):
            x = cx + s * half
            zig = [(x + (5 if k % 2 else -5), py + 60 + 26 * k) for k in range(12)]
            c.line(zig, 9, INK)
    c.line([(150, 857), (206, 857)], 12, "#1f4a7a")
    c.line([(150, 857), (206, 857)], 7.4, "#5aa0e0")
    c.text(258, 857, "actin", 25)
    c.solid(rounded(420, 846, 480, 868, 11), "#c8404a", depth=8, width=2.4, edge="#5a1018")
    c.text(546, 857, "myosin", 25)
    c.line([(720 + (5 if k % 2 else -5), 840 + 8.5 * k) for k in range(5)], 7, INK)
    c.text(782, 857, "Z line", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q99: moving by what --------------------------------------------------------------------------------
def make_moving_by_what(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f1f8f8")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 210
        if part == "cilia":
            body = smooth([(cx - 196, cy + 6), (cx - 150, cy - 52), (cx - 20, cy - 72), (cx + 130, cy - 58), (cx + 200, cy), (cx + 140, cy + 58), (cx - 30, cy + 70), (cx - 150, cy + 50)], True)
            n = len(body)
            for k in range(0, n, 2):
                (x0, y0), (x1, y1), (x2, y2) = body[k - 1], body[k], body[(k + 1) % n]
                dx, dy = x2 - x0, y2 - y0
                size = math.hypot(dx, dy) or 1
                nx, ny = dy / size, -dx / size
                c.line(smooth([(x1, y1), (x1 + 14 * nx - 3, y1 + 14 * ny), (x1 + 26 * nx - 12, y1 + 26 * ny)]), 3.2, "#3a6a7a")
            c.solid(body, "#b8dcd4", depth=24, shadow=3, width=3.2, edge="#2f5a5a")
            c.solid(smooth([(cx - 60, cy + 66), (cx - 12, cy + 18), (cx + 34, cy + 22), (cx + 10, cy + 66)], True), "#8fc0b4", depth=5, width=2.2, edge="#3f6a64")
            c.solid(ellipse(cx - 30, cy - 16, 42, 24, 10), "#8f7fc0", depth=9, width=2.4, edge="#4a3f7a")
            for x in (-124, 122):
                for j in range(8):
                    t = math.radians(45 * j)
                    c.line([(cx + x + 11 * math.cos(t), cy + 11 * math.sin(t)), (cx + x + 25 * math.cos(t), cy + 25 * math.sin(t))], 3.4, "#5a8a9a")
                c.solid(ellipse(cx + x, cy, 12, 12), "#e8f6fa", depth=3, width=2.2, edge="#5a8a9a")
        elif part == "flagellum":
            whip = smooth([(cx - 142, cy - 18), (cx - 176, cy - 52), (cx - 152, cy - 92), (cx - 204, cy - 112), (cx - 186, cy - 146)])
            c.line(whip, 8, "#24501a")
            c.line(whip, 4.4, "#8fd06a")
            c.solid(smooth([(cx - 146, cy - 22), (cx - 96, cy - 58), (cx + 14, cy - 64), (cx + 120, cy - 32), (cx + 236, cy + 26), (cx + 110, cy + 46), (cx - 20, cy + 60), (cx - 116, cy + 38)], True), "#a8dc84", depth=24, shadow=3, width=3.2, edge="#2f5a1f")
            for x, y, a in ((-62, -24, 20), (-40, 30, -14), (92, -8, 24), (62, 30, 6), (140, 18, 18), (26, -38, 4)):
                c.solid(ellipse(cx + x, cy + y, 27, 11, a), "#3f9a3a", depth=6, width=2, edge="#1f5a1f")
            c.solid(ellipse(cx + 22, cy + 2, 27, 23), "#8f7fc0", depth=8, width=2.4, edge="#4a3f7a")
            c.solid(ellipse(cx - 114, cy - 22, 10, 8), "#e0402a", depth=3, width=1.8, edge="#7a1a10")
        elif part == "amoeba":
            body = smooth([(cx - 170, cy + 26), (cx - 196, cy - 26), (cx - 128, cy - 56), (cx - 62, cy - 48), (cx - 26, cy - 114), (cx + 22, cy - 116), (cx + 38, cy - 54), (cx + 122, cy - 66), (cx + 204, cy - 40), (cx + 212, cy + 2), (cx + 128, cy + 18), (cx + 108, cy + 52), (cx + 172, cy + 88), (cx + 146, cy + 122), (cx + 56, cy + 92), (cx - 44, cy + 74), (cx - 110, cy + 112), (cx - 142, cy + 86)], True)
            c.solid(body, "#d9d2ea", depth=22, shadow=3, width=3.2, edge="#5a4a84")
            for k in range(5):
                c.line([(cx + 128, cy - 42 + 11 * k), (cx + 192, cy - 32 + 8 * k)], 4, "#c03a3a")
            for k in range(3):
                c.line([(cx + 106 + 13 * k, cy - 42), (cx + 126 + 14 * k, cy + 4)], 3.2, "#c03a3a")
            c.solid(ellipse(cx - 58, cy + 12, 42, 36), "#8f7fc0", depth=10, width=2.6, edge="#4a3f7a")
            c.solid(ellipse(cx + 44, cy + 24, 24, 22), "#eef8fc", depth=4, width=2.2, edge="#7a9ab0")
            for x, y in ((-132, 4), (6, -72), (74, -20), (-4, 58), (-112, 62), (104, 84)):
                c.solid(ellipse(cx + x, cy + y, 8, 7), "#a58fd0", depth=3, width=1.6, edge="#5a4a84")
        else:
            c.solid(blob(cx, cy, 216, 132, 0.02, 3), "#f6e6da", depth=16, shadow=3, width=3.2, edge="#8a5a3a")
            for s in (-1, 1):
                pole = (cx + s * 186, cy)
                for k in range(9):
                    off = 24 * (k - 4)
                    c.line(smooth([pole, (cx + s * 92, cy + off * 0.86), (cx, cy + off)]), 2.8, "#5a9ab0")
                c.solid(ellipse(*pole, 10, 10), "#e8a83a", depth=4, width=2, edge="#7a4a08")
                for k, tone in enumerate(("#c8404a", "#3f6fc0", "#4a9a5a", "#c8404a")):
                    y = cy - 72 + 48 * k
                    arm = smooth([(cx + s * 58, y - 13), (cx + s * 92, y), (cx + s * 58, y + 13)])
                    c.line(arm, 15, _dark(tone))
                    c.line(arm, 10, tone)
                    c.solid(ellipse(cx + s * 86, y, 6.4, 6.4), "#ffffff", depth=1, width=1.8, edge=INK)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q100: muscles that beat the wings ----------------------------------------------------------------------
def _muscle(c: Canvas, x0: float, y0: float, x1: float, y1: float, wide: float, on: bool) -> None:
    tone = "#d9384a" if on else "#f3c6c6"
    dx, dy = x1 - x0, y1 - y0
    size = math.hypot(dx, dy)
    nx, ny = -dy / size, dx / size
    r = wide * (0.62 if on else 0.4)
    side = lambda s: [(x0 + dx * t + s * nx * r * w, y0 + dy * t + s * ny * r * w) for t, w in ((0, 0.45), (0.25, 0.85), (0.5, 1), (0.75, 0.85), (1, 0.45))]
    c.solid(smooth(side(1) + side(-1)[::-1], True), tone, depth=8, width=2.6, edge="#7a1a22" if on else "#a5686a")
    for q in (-0.35, 0.35):
        c.line([(x0 + dx * 0.2 + nx * r * q, y0 + dy * 0.2 + ny * r * q), (x0 + dx * 0.8 + nx * r * q, y0 + dy * 0.8 + ny * r * q)], 2.2, "#8a2a32" if on else "#c89494")


def make_bee_wing_strokes(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7f9f6")
    for part, (px, py) in zip(spec.parts, corners):
        direct, stroke = STROKES[part]
        down = stroke == "down"
        cx, cy = px + 318, py + 226
        shell, edge = ("#5ab0c8", "#1a4a5a") if direct else ("#e8b03a", "#5a3a08")
        roof = -92 if direct else -106 if down else -76
        for s in (-1, 1):                                  # wings turn on the side wall
            wing = smooth([(-22, 0), (30, -15), (96, -20), (150, -5), (146, 13), (80, 19), (20, 9)], True)
            tilt = 24 if down else -34
            turned = place(wing, 0, 0, tilt)
            c.solid([(cx + s * (96 + a), cy - 44 + b) for a, b in turned], "#e6f1f8", depth=4, shadow=2, width=2.8, edge="#4a6a80")
            for v in (-7, 4):
                vein = place([(4, v * 0.4), (72, v), (132, v * 0.8)], 0, 0, tilt)
                c.line([(cx + s * (96 + a), cy - 44 + b) for a, b in vein], 2.4, "#7a9ab0")
        wall = smooth([(cx - 96, cy - 34), (cx - 58, cy + roof + 12), (cx, cy + roof), (cx + 58, cy + roof + 12), (cx + 96, cy - 34), (cx + 98, cy + 40), (cx + 54, cy + 98), (cx, cy + 108), (cx - 54, cy + 98), (cx - 98, cy + 40)], True)
        c.solid(wall, shell, depth=14, shadow=4, width=3.2, edge=edge)
        inner = [(cx + (x - cx) * 0.85, cy + 4 + (y - cy - 4) * 0.86) for x, y in wall]
        c.solid(inner, "#fdf6e6", depth=0, width=2.4, edge=edge)
        if direct:
            for s in (-1, 1):
                _muscle(c, cx + s * 70, cy + 50, cx + s * 73, cy - 36, 27, down)
                _muscle(c, cx + s * 34, cy + 76, cx + s * 50, cy - 48, 27, not down)
        else:
            for s in (-1, 1):
                _muscle(c, cx + s * 55, cy + 72, cx + s * 55, cy + roof + 28, 40, not down)
                k = 1.0 if down else 0.76
                c.solid(ellipse(cx + s * 21, cy - 14, 19 * k, 46 * k), "#d9384a" if down else "#f3c6c6", depth=9, width=2.6, edge="#7a1a22" if down else "#a5686a")
                for a, b in ((0, -22), (-6, -4), (6, 8), (0, 24)):
                    c.solid(ellipse(cx + s * 21 + a * k, cy - 14 + b * k, 3, 3), "#8a2a32" if down else "#c89494", depth=0, width=0.6)
        for s in (-1, 1):
            y0, y1 = (cy - 128, cy - 78) if down else (cy + 58, cy + 8)
            c.arrow([(cx + s * 194, y0), (cx + s * 194, y1)], 8, "#2a6fb0", 25)
    for x, tone, edge, words, tx in ((118, "#d9384a", "#7a1a22", "contracting", 232), (352, "#f3c6c6", "#a5686a", "relaxed", 438), (556, "#e8b03a", "#5a3a08", "bee", 614), (700, "#5ab0c8", "#1a4a5a", "dragonfly", 796)):
        c.solid(rounded(x - 16, 843, x + 16, 871, 6), tone, depth=5, width=2.4, edge=edge)
        c.text(tx, 857, words, 25)
    c.text(1010, 857, "cut across", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
