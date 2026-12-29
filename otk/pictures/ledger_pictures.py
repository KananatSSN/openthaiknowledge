"""A tour of the ovary, a year in four herds, and pea seeds of two traits.

Drawn with the illustration kit from ``otk.sets._support.ledger_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.ledger_diagrams import HERDS, PEAS

from .illustration import INK, Canvas, blob, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels


# ---- Q71: what an ovary holds --------------------------------------------------
def make_ovary_tour(spec) -> Path:
    c = Canvas(1240, 860)
    c.solid(rounded(12, 12, 1228, 848, 30), "#fdf7f4", depth=0, width=2.2, edge="#c3ced9")
    c.line([(1010, 430), (1160, 430)], 96, "#a5605a")
    c.tube([(1010, 430), (1160, 430)], 86, "#f0bcb0", depth=20)
    c.solid(smooth([(190, 420), (230, 240), (430, 132), (680, 120), (920, 190), (1050, 340), (1050, 520), (920, 680), (680, 746), (420, 730), (240, 610)], True), "#f8d8cc", depth=56, shadow=8, width=4.4, edge="#a5605a")
    c.solid(smooth([(470, 420), (560, 330), (740, 310), (900, 370), (960, 440), (880, 520), (720, 560), (560, 520)], True), "#f3bfb0", depth=10, width=1.6, edge="#e09a8a")
    for pts, wide, tone in (([(1180, 418), (1000, 410), (850, 400), (720, 380)], 12, "#d0404a"), ([(1180, 446), (1000, 452), (860, 470), (740, 500)], 12, "#4a6ac0"), ([(850, 400), (780, 440), (680, 440)], 8, "#d0404a"), ([(860, 470), (780, 470), (640, 480)], 8, "#4a6ac0")):
        c.line(smooth(pts), wide + 4, mix(tone, "#1c2430", 0.5))
        c.line(smooth(pts), wide, tone)

    def egg(x, y, r):
        c.solid(ellipse(x, y, r, r), "#fff6d8", depth=r * 0.4, width=2.4, edge="#8a6a2a")
        c.solid(ellipse(x, y, r * 0.42, r * 0.42), "#8a6ac0", depth=2, width=1.4)

    for x, y in ((880, 222), (930, 256), (820, 194), (972, 300)):
        c.solid(ellipse(x, y, 23, 23), "#e8a0a8", depth=4, width=2.2, edge="#8a3f4a")
        egg(x, y, 13)
    for x, y, r in ((704, 196, 36), (572, 212, 50)):       # growing
        for k in range(int(r / 2.4)):
            a = 2 * math.pi * k / int(r / 2.4)
            c.solid(ellipse(x + r * math.cos(a), y + r * math.sin(a), 9, 9), "#e8a0a8", depth=3, width=1.8, edge="#8a3f4a")
        c.solid(ellipse(x, y, r - 7, r - 7), "#f6ccd0", depth=0, width=1.4, edge="#c9707a")
        egg(x, y, 18)
    x, y = 346, 356                                        # ripe
    c.solid(ellipse(x, y, 112, 108), "#e8a0a8", depth=18, width=3.4, edge="#8a3f4a")
    c.solid(ellipse(x + 8, y - 4, 86, 82), "#dcedf8", depth=10, width=2.4, edge="#8a3f4a")
    for k in range(10):
        a = 2 * math.pi * k / 10
        c.solid(ellipse(x - 44 + 31 * math.cos(a), y + 28 + 31 * math.sin(a), 11, 11), "#e8a0a8", depth=4, width=1.8, edge="#8a3f4a")
    egg(x - 44, y + 28, 24)
    x, y = 470, 612                                        # yellow body
    c.solid(blob(x, y, 104, 82, 0.1, 5), "#f6c83a", depth=28, shadow=2, width=3.4, edge="#8a5f0a")
    for k in range(9):
        a = 2 * math.pi * k / 9
        c.line(smooth([(x + 40 * math.cos(a), y + 30 * math.sin(a)), (x + 66 * math.cos(a + 0.12), y + 50 * math.sin(a + 0.12)), (x + 90 * math.cos(a), y + 68 * math.sin(a))]), 5, "#c98f14")
    c.solid(blob(x, y, 31, 23, 0.15, 2), "#d9604a", depth=6, width=2.2, edge="#8a2a1a")
    c.solid(blob(808, 636, 58, 44, 0.16, 7), "#fbfaf6", depth=13, width=3, edge="#9a9488")
    for dx, dy in ((-24, -8), (4, 10), (22, -10)):
        c.line(smooth([(808 + dx - 13, 636 + dy), (808 + dx, 636 + dy + 7), (808 + dx + 13, 636 + dy)]), 3, "#c3bdb0")
    places = {"small": ((930, 256), (1090, 130)), "ripe": ((372, 322), (150, 170)), "yellow": ((420, 640), (190, 740)), "scar": ((826, 640), (1040, 760))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q73: a year in four herds -------------------------------------------------------
def _deer(c: Canvas, x: float, y: float, k: float, tone: str = "#b9804a") -> None:
    at = lambda pts: [(x + k * a, y + k * b) for a, b in pts]
    edge = mix(tone, "#1c2430", 0.62)
    for a in (-34, -20, 34, 48):
        c.line(at([(a, 20), (a + 2, 78)]), 11 * k, edge)
        c.line(at([(a, 20), (a + 2, 76)]), 6.5 * k, tone)
    c.solid(at(smooth([(-48, -20), (-6, -26), (50, -22), (66, 0), (52, 28), (-34, 30), (-56, 8)], True)), tone, depth=15 * k, shadow=2, width=2.8, edge=edge)
    c.solid(at(smooth([(-54, 8), (-78, -46), (-66, -62), (-44, -48), (-28, -14)], True)), tone, depth=8 * k, width=2.6, edge=edge)
    c.solid(at(smooth([(-112, -46), (-88, -70), (-60, -68), (-56, -48), (-84, -38)], True)), tone, depth=7 * k, width=2.6, edge=edge)
    c.solid(at(smooth([(-60, -66), (-40, -84), (-46, -60)], True)), tone, depth=3 * k, width=2, edge=edge)
    for s in (0, 12):
        c.line(at([(-66 + s, -66), (-74 + s, -96), (-62 + s * 1.6, -118)]), 5 * k, "#6a4a24")
        c.line(at([(-74 + s, -96), (-90 + s, -108)]), 4 * k, "#6a4a24")
    c.solid(at(ellipse(-82, -56, 4.4, 4.4)), INK, depth=0, width=0.8)
    for a, b in ((-14, -8), (8, -14), (28, -6), (-2, 6), (18, 8), (42, 4)):
        c.solid(at(ellipse(a, b, 4, 3.4)), "#fbf0dc", depth=0, width=0.6, edge="#fbf0dc")


def make_island_deer(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#cfe8f4")
    for part, (px, py) in zip(spec.parts, corners):
        start, born, died = HERDS[part]
        c.solid(smooth([(px + 82, py + 318), (px + 130, py + 262), (px + 230, py + 236), (px + 330, py + 252), (px + 392, py + 306), (px + 350, py + 352), (px + 220, py + 366), (px + 110, py + 354)], True), "#f0dca0", depth=10, shadow=3, width=2.8, edge="#b9964a")
        c.solid(smooth([(px + 106, py + 310), (px + 148, py + 262), (px + 232, py + 242), (px + 320, py + 260), (px + 366, py + 304), (px + 320, py + 336), (px + 210, py + 346)], True), "#8fc06a", depth=14, width=2.4, edge="#4f7a2a")
        _deer(c, px + 252, py + 220, 1.0)
        for x, y, s in ((148, 288, 0.34), (190, 306, 0.34), (318, 296, 0.34)):
            _deer(c, px + x, py + y, s, "#a5703a")
        for y, tone in ((92, "#ffffff"), (194, "#dff2d6"), (296, "#fbdcd8")):
            c.solid(rounded(px + 412, py + y - 38, px + 556, py + y + 38, 16), tone, depth=5, shadow=2, width=2.4, edge="#8a98a4")
        c.text(px + 484, py + 92, str(start), 36)
        c.text(px + 484, py + 194, f"+{born}", 36, "#2f6a1c")
        c.text(px + 484, py + 296, f"−{died}", 36, "#a5141c")
    for x, tone, words, tx in ((210, "#ffffff", "at the start", 324), (492, "#dff2d6", "born", 562), (716, "#fbdcd8", "died", 786)):
        c.solid(rounded(x - 18, 842, x + 18, 872, 7), tone, depth=3, width=2.2, edge="#8a98a4")
        c.text(tx, 857, words, 25)
    c.text(934, 857, "in 1 year", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q80: pea seeds of two traits ------------------------------------------------------------
def _pea(c: Canvas, x: float, y: float, r: float, yellow: int, smooth_coat: int) -> None:
    tone, edge = ("#f6cc3a", "#8a6208") if yellow else ("#6fb84a", "#2a5a1a")
    if smooth_coat:
        c.solid(ellipse(x, y, r, r), tone, depth=r * 0.6, shadow=2, width=2.8, edge=edge)
        c.solid(ellipse(x - r * 0.34, y - r * 0.38, r * 0.2, r * 0.13), "#ffffff", depth=0, width=0.6, edge="#ffffff")
    else:
        rim = [(x + r * (0.94 + 0.1 * math.cos(9 * t)) * math.cos(t), y + r * (0.94 + 0.1 * math.cos(9 * t)) * math.sin(t)) for t in (2 * math.pi * k / 90 for k in range(90))]
        c.solid(rim, tone, depth=r * 0.5, shadow=2, width=2.8, edge=edge)
        for a, b, d in ((-0.5, -0.3, 0.2), (0.05, -0.5, -0.4), (0.3, 0.05, 0.5), (-0.4, 0.35, -0.2)):
            c.line(smooth([(x + r * a, y + r * b), (x + r * (a + 0.2), y + r * (b + 0.12)), (x + r * (a + 0.36), y + r * (b + 0.12 + 0.3 * d))]), 3, edge)


def make_two_trait_peas(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f8f3")
    for part, (px, py) in zip(spec.parts, corners):
        parents, young = PEAS[part]
        for s, (yellow, coat) in zip((-1, 1), parents):
            _pea(c, px + 317 + s * 104, py + 108, 47, yellow, coat)
        for a in (-1, 1):
            c.line([(px + 300, py + 108 - 17 * a), (px + 334, py + 108 + 17 * a)], 8, INK)
        c.arrow([(px + 317, py + 170), (px + 317, py + 222)], 8, INK, 27)
        c.solid(smooth([(px + 78, py + 298), (px + 150, py + 250), (px + 317, py + 240), (px + 484, py + 250), (px + 556, py + 298), (px + 484, py + 346), (px + 317, py + 356), (px + 150, py + 346)], True), "#cfe6b8", depth=11, shadow=3, width=3, edge="#5a8a3a")
        for k, (yellow, coat) in enumerate(young):
            _pea(c, px + 147 + 68 * k, py + 298, 30, yellow, coat)
    _letters(c, corners)
    return c.save(spec.asset_id)
