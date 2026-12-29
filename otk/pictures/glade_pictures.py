"""Animals that meet, ways to make food, food lines, roles, look-alikes, bare rock and lessons.

Drawn with the illustration kit from ``otk.sets._support.glade_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.glade_diagrams import LOOKS

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.62)


class _At:
    """Draw small animals round a point, scaled by ``k`` and mirrored when ``flip`` is -1."""

    def __init__(self, c: Canvas, x: float, y: float, k: float = 1.0, flip: int = 1):
        self.c, self.x, self.y, self.k, self.flip = c, x, y, k, flip

    def pts(self, points):
        return [(self.x + self.flip * self.k * a, self.y + self.k * b) for a, b in points]

    def solid(self, points, tone: str, depth: float = 8, width: float = 2.6, curve: bool = True, shadow: float = 0, edge: str | None = None) -> None:
        self.c.solid(self.pts(smooth(points, True) if curve else points), tone, depth=depth * self.k, shadow=shadow, width=width, edge=edge or _dark(tone))

    def oval(self, a: float, b: float, rx: float, ry: float, tone: str, depth: float = 4, width: float = 2.0) -> None:
        self.c.solid(self.pts(ellipse(a, b, rx, ry)), tone, depth=depth * self.k, width=width, edge=_dark(tone))

    def line(self, points, wide: float, tone: str, rim: float = 0) -> None:
        pts = self.pts(smooth(points) if len(points) > 2 else points)
        if rim:
            self.c.line(pts, (wide + rim) * self.k, _dark(tone))
        self.c.line(pts, wide * self.k, tone)

    def eye(self, a: float, b: float, r: float = 7) -> None:
        self.oval(a, b, r, r, "#ffffff", 1, 1.4)
        self.c.solid(self.pts(ellipse(a, b, r * 0.55, r * 0.55)), INK, depth=0, width=0.8)


# Animals face left at flip 1 and are about 160 wide at scale 1.
def _bird(p: _At, tone: str, beak: str = "#e8a02a", crest: bool = False) -> None:
    p.line([(-4, 38), (-8, 66)], 4, "#8a5a1a")
    p.line([(14, 38), (12, 66)], 4, "#8a5a1a")
    p.solid([(38, -4), (96, -24), (92, 4), (46, 22)], mix(tone, "#1c2430", 0.25), 6)
    p.solid([(-62, -14), (-30, -34), (20, -24), (58, 2), (34, 36), (-14, 42), (-52, 22)], tone, 17, 3, shadow=2)
    p.oval(-50, -34, 26, 25, tone, 9, 2.8)
    p.solid([(-72, -42), (-100, -30), (-70, -24)], beak, 4, curve=False)
    if crest:
        for a in (-46, -56, -64):
            p.line([(-48, -56), (a, -78)], 5, tone, 3)
    p.solid([(-20, -8), (18, -14), (56, 8), (14, 22), (-16, 14)], mix(tone, "#1c2430", 0.18), 6)
    p.eye(-56, -40, 7)


def _fish(p: _At, tone: str) -> None:
    p.solid([(52, 0), (88, -30), (80, 0), (88, 30)], mix(tone, "#1c2430", 0.18), 5)
    p.solid([(-78, 2), (-42, -28), (12, -32), (62, 0), (12, 34), (-42, 30)], tone, 16, 3, shadow=2)
    p.line([(-40, -20), (-30, 2), (-40, 22)], 3, _dark(tone))
    p.eye(-56, -5, 6)


def _mouse(p: _At, tone: str = "#b9a08a") -> None:
    p.line([(56, 18), (92, 26), (104, -6)], 5, "#d9a0a0", 3)
    p.solid([(-78, 14), (-46, -18), (6, -34), (54, -8), (62, 26), (20, 38), (-46, 32)], tone, 16, 3, shadow=2)
    p.oval(-30, -30, 17, 17, mix(tone, "#ffffff", 0.3), 5, 2.6)
    p.eye(-54, 0, 6)
    p.oval(-78, 12, 5, 5, "#5a2a34", 1, 1)


def _snake(p: _At, tone: str, hood: bool = False) -> None:
    body = [(88, 30), (52, 4), (14, 30), (-22, 44), (-44, 16), (-34, -24), (-50, -52)]
    p.line(body, 21, tone, 6)
    for a, b in ((70, 14), (34, 14), (-4, 40), (-40, 34)):
        p.oval(a, b, 6, 5, _dark(tone), 0, 0.8)
    if hood:
        p.solid([(-38, -6), (-76, -34), (-66, -72), (-46, -80), (-22, -66), (-10, -30)], tone, 9, 2.8)
    p.solid([(-84, -58), (-62, -78), (-36, -72), (-34, -50), (-58, -44)], tone, 8, 2.8)
    p.eye(-58, -64, 5)
    p.line([(-84, -56), (-102, -52)], 3, "#c0202a")


def _frog(p: _At) -> None:
    p.solid([(26, 30), (72, 14), (62, -24), (30, -10)], "#7ab03a", 6)
    p.solid([(-70, -14), (-48, -44), (0, -40), (54, 0), (48, 40), (-8, 44), (-48, 32), (-72, 6)], "#7ab03a", 17, 3, shadow=2)
    p.oval(-38, -44, 15, 14, "#7ab03a", 5, 2.6)
    p.eye(-39, -46, 8)
    p.line([(-68, -2), (-46, 4), (-22, -4)], 3, _dark("#7ab03a"))


def _hopper(p: _At) -> None:
    for a, b in ((-24, 0), (4, 0)):
        p.line([(a, 12), (a - 12, 30), (a - 6, 46)], 4, "#5a7a1a")
    p.line([(18, 6), (50, -44), (78, 44)], 8, "#8aa83a", 4)
    p.solid([(-72, -4), (-52, -26), (10, -22), (86, 4), (80, 16), (-40, 20), (-68, 14)], "#9fc04a", 10, 2.8, shadow=2)
    p.line([(-62, -20), (-90, -46)], 3, "#5a7a1a")
    p.eye(-56, -8, 6)


def _worm(p: _At) -> None:
    body = [(-84, 14), (-52, -16), (-14, 10), (24, 20), (54, -10), (86, 4)]
    p.line(body, 21, "#d98a84", 6)
    for a, b in ((-62, -4), (-34, -3), (-4, 15), (40, 8), (64, -8)):
        p.line([(a - 3, b - 9), (a + 4, b + 9)], 2.4, "#a5524c")


def _flea(p: _At) -> None:
    p.solid([(-50, -14), (-22, -44), (28, -32), (52, 8), (24, 40), (-20, 38), (-46, 14)], "#cfe0d8", 9, 2.8, shadow=2)
    p.line([(-16, -20), (14, 0), (0, 26)], 8, "#6a9a5a")
    p.line([(-36, -26), (-70, -52), (-88, -46)], 4, "#4a6a5a")
    p.line([(-70, -52), (-74, -70)], 4, "#4a6a5a")
    p.eye(-32, -10, 9)


def _butterfly(c: Canvas, x: float, y: float, k: float, tasty: bool | None) -> None:
    p = _At(c, x, y, k)
    for s in (-1, 1):
        p.solid([(s * 4, -8), (s * 30, -40), (s * 56, -34), (s * 50, -6), (s * 6, 4)], "#f08a2a", 6, 2.4)
        p.solid([(s * 4, 2), (s * 42, 4), (s * 44, 28), (s * 22, 38), (s * 4, 14)], "#f6b04a", 5, 2.4)
        for a, b in ((44, -28), (46, -14), (34, 28)):
            p.oval(s * a, b, 4.5, 4.5, "#ffffff", 0, 1)
        p.line([(0, -22), (s * 14, -44)], 2.4, INK)
    p.solid([(-5, -24), (5, -24), (6, 24), (0, 32), (-6, 24)], "#3a2a1c", 3, 1.6)
    if tasty is not None:
        p.oval(0, 52, 11, 11, "#5fae4a" if tasty else "#c0202a", 3, 1.8)


# ---- Q72: four meetings ----------------------------------------------------------
def _peacock(c: Canvas, x: float, y: float, flip: int) -> None:
    for r, n, size in ((104, 13, 13), (76, 9, 11)):
        for k in range(n):
            a = math.radians(-172 + 164 * k / (n - 1))
            tip = (x + r * math.cos(a), y + r * math.sin(a))
            c.line([(x, y), tip], 5, "#2f7a4a")
            c.solid(ellipse(*tip, size, size), "#3fa06a", depth=4, width=1.8, edge="#1a4a2c")
            c.solid(ellipse(*tip, size * 0.62, size * 0.62), "#e0b03a", depth=0, width=1)
            c.solid(ellipse(*tip, size * 0.36, size * 0.36), "#1f3fa0", depth=0, width=1)
    p = _At(c, x, y, 1, flip)
    for a in (-8, 10):
        p.line([(a, 26), (a, 58)], 4, "#8a6a3a")
    p.solid([(-24, -8), (-30, -54), (-18, -66), (-6, -50), (8, -12), (32, 6), (22, 34), (-14, 36), (-28, 16)], "#2f5fc0", 13, 3, shadow=2)
    p.oval(-22, -66, 14, 13, "#2f5fc0", 5, 2.4)
    p.solid([(-34, -68), (-52, -60), (-32, -58)], "#d9c08a", 2, curve=False)
    p.eye(-26, -68, 4.6)


def make_who_meets_whom(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6f8ef")
    for part, (px, py) in zip(spec.parts, corners):
        c.solid(rounded(px + 74, py + 330, px + 562, py + 374, 16), "#cdb98a", depth=0, width=2, edge="#8a744a")
        if part == "peafowl":
            _peacock(c, px + 194, py + 268, -1)
            _peacock(c, px + 442, py + 268, 1)
            p = _At(c, px + 322, py + 288, 0.62)
            _bird(p, "#b09a7a", crest=True)
        elif part == "leftovers":
            for k in range(6):                             # ribs left on the ground
                x = px + 270 + 21 * k
                c.line(smooth([(x, py + 322), (x - 18, py + 288), (x + 4, py + 254)]), 11, "#8a7a5a")
                c.line(smooth([(x, py + 322), (x - 18, py + 288), (x + 4, py + 254)]), 6, "#fbf5e4")
            c.line(smooth([(px + 254, py + 324), (px + 320, py + 316), (px + 392, py + 326)]), 14, "#8a7a5a")
            c.line(smooth([(px + 254, py + 324), (px + 320, py + 316), (px + 392, py + 326)]), 8, "#fbf5e4")
            _bird(_At(c, px + 474, py + 262, 0.95), "#6a5a50", "#d9c08a")
            p = _At(c, px + 136, py + 226, 0.76)           # lion rests, already fed
            p.line([(118, 84), (158, 70), (150, 20)], 9, "#e8b85a", 5)
            p.oval(150, 12, 12, 15, "#a5622a", 4, 2.4)
            p.solid([(-10, 20), (60, 14), (124, 40), (136, 104), (96, 132), (-40, 134), (-46, 70)], "#e8b85a", 22, 3)
            p.solid([(66, 78), (110, 66), (138, 100), (126, 132), (62, 134)], "#dba848", 10, 2.6)
            for a in (-34, 12):
                p.solid([(a - 15, 62), (a + 15, 62), (a + 17, 122), (a + 8, 136), (a - 14, 136), (a - 20, 122)], "#e8b85a", 8, 2.6)
            for k in range(16):
                a = 2 * math.pi * k / 16
                p.oval(54 * math.cos(a), 54 * math.sin(a), 23, 23, "#a5622a", 5, 2.2)
            p.oval(0, 0, 50, 48, "#e8b85a", 15, 3)
            for s in (-1, 1):
                p.oval(s * 36, -38, 13, 13, "#e8b85a", 4, 2.4)
                p.line([(s * 11, -9), (s * 20, -14), (s * 29, -9)], 3.6, INK)
            p.oval(0, 20, 25, 18, "#fbe8c4", 4, 2)
            p.solid([(-10, 6), (10, 6), (0, 18)], "#5a2a24", 2, 1.6, curve=False)
            p.line([(-12, 28), (0, 22), (12, 28)], 3, INK)
        elif part == "snakes":
            _snake(_At(c, px + 200, py + 236, 1.1, -1), "#8a7a5a", hood=True)
            _snake(_At(c, px + 450, py + 236, 1.1), "#c9b04a", hood=True)
            _mouse(_At(c, px + 324, py + 300, 0.68))
        else:
            c.solid([(px + 270, py + 32), (px + 372, py + 32), (px + 384, py + 366), (px + 252, py + 366)], "#9a7048", depth=26, shadow=4, width=3.4, edge="#4a2f18")
            for k in range(5):
                c.line(smooth([(px + 288 + 18 * k, py + 50), (px + 282 + 20 * k, py + 90), (px + 286 + 19 * k, py + 126)]), 3, "#6a4824")
            c.solid(ellipse(px + 320, py + 196, 32, 48), "#2f1c0c", depth=0, width=6, edge="#c99a64")
            for x, flip in ((168, -1), (472, 1)):
                p = _At(c, px + x, py + 210, 1, flip)
                p.solid([(40, 0), (92, 52), (74, 74), (26, 34)], "#f4f0e4", 6)
                p.solid([(-34, -36), (0, -40), (46, 0), (44, 40), (6, 54), (-28, 22)], "#2f343c", 18, 3, shadow=2)
                p.oval(-38, -46, 30, 28, "#2f343c", 9, 2.8)
                p.solid([(-58, -60), (-104, -46), (-122, -12), (-98, -20), (-62, -34)], "#f0b43a", 7, 2.8)
                p.solid([(-54, -66), (-84, -76), (-102, -60), (-62, -54)], "#e0702a", 5, 2.6)
                p.eye(-44, -50, 7)
                p.line([(6, 52), (4, 116)], 5, "#6a5a44")
                p.line([(24, 48), (24, 116)], 5, "#6a5a44")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q74: makers of their own food --------------------------------------------------
def _gas_pair(c: Canvas, x: float, y: float) -> None:
    for dx in (-13, 13):
        c.solid(ellipse(x + dx, y, 16, 16), "#e0505a", depth=5, width=2.2, edge="#6a141c")


def make_self_feeders(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7f9f4")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 300, py + 220
        if part in ("leaf", "purple"):
            c.solid(ellipse(px + 158, py + 92, 30, 30), "#ffc93a", depth=11, width=2.6, edge="#b07a0a")
            for k in range(10):
                a = math.radians(36 * k)
                c.line([(px + 158 + 39 * math.cos(a), py + 92 + 39 * math.sin(a)), (px + 158 + 53 * math.cos(a), py + 92 + 53 * math.sin(a))], 5, "#e0a01a")
            c.arrow([(px + 206, py + 126), (px + 244, py + 156)], 8, "#e0a01a", 25)
        if part == "leaf":
            c.solid(smooth([(cx - 130, cy + 60), (cx - 76, cy - 44), (cx + 54, cy - 78), (cx + 142, cy - 56), (cx + 104, cy + 40), (cx - 10, cy + 100)], True), "#6fb84a", depth=26, shadow=4, width=3.4, edge="#2a5a1a")
            c.line(smooth([(cx - 176, cy + 92), (cx - 90, cy + 40), (cx + 30, cy - 14), (cx + 128, cy - 50)]), 6, "#2a5a1a")
            for a, b, d, e in ((-50, 22, -40, -36), (0, 0, 14, -58), (50, -20, 74, -62), (-34, 16, 0, 78), (20, -8, 62, 46)):
                c.line([(cx + a, cy + b), (cx + d, cy + e)], 3.4, "#2a5a1a")
            c.arrow([(cx + 142, cy + 10), (cx + 192, cy + 32)], 7, INK, 23)
            _gas_pair(c, cx + 226, cy + 54)
        elif part == "purple":
            for x, y, a in ((-54, 4, -16), (72, 48, 20), (30, -52, 6)):
                c.solid(place(rounded(-66, -27, 66, 27, 27), cx + x, cy + y, a), "#b06ac8", depth=15, shadow=3, width=3.2, edge="#4a1f5f")
                for k in range(4):                         # stored sulphur
                    c.solid(ellipse(*place([(-40 + 26 * k, 6 * (-1) ** k)], cx + x, cy + y, a)[0], 8, 8), "#f6e04a", depth=3, width=1.6, edge="#8a7a0a")
        elif part == "vent":
            c.solid([(px + 80, py + 372), (px + 196, py + 330), (px + 232, py + 196), (px + 268, py + 188), (px + 282, py + 214), (px + 316, py + 332), (px + 420, py + 372)], "#6a5f5a", depth=18, shadow=3, width=3.2, edge="#2a2422")
            for k, (x, y, r) in enumerate(((250, 160, 24), (264, 126, 31), (240, 88, 36), (274, 58, 28))):
                c.solid(blob(px + x, py + y, r, r * 0.8, 0.12, k), "#4a4a54", depth=9, width=2, edge="#2a2a34")
            for x, y, a in ((430, 176, -24), (486, 244, 16), (388, 262, 40)):
                c.solid(place(rounded(-44, -19, 44, 19, 19), px + x, py + y, a), "#f0a04a", depth=11, shadow=3, width=3, edge="#7a3f0a")
            for x, y in ((330, 134), (360, 196), (328, 236), (402, 122)):
                c.solid(ellipse(px + x, py + y, 11, 11), "#f6e04a", depth=4, width=2, edge="#8a7a0a")
                for s in (-1, 1):
                    c.solid(ellipse(px + x + s * 12, py + y + 9, 6, 6), "#ffffff", depth=1, width=1.6, edge="#5a6474")
        else:
            c.line([(px + 112, py + 330), (px + 528, py + 330)], 60, "#4a2f18")
            c.tube([(px + 112, py + 330), (px + 528, py + 330)], 52, "#8a6440", depth=15)
            for x, s in ((214, 0.8), (326, 1.15), (442, 0.9)):
                y = py + 306
                c.solid(smooth([(px + x - 17 * s, y), (px + x - 13 * s, y - 86 * s), (px + x + 13 * s, y - 86 * s), (px + x + 17 * s, y)], True), "#f3e6cc", depth=9, width=2.8, edge="#8a6a3a")
                c.solid(smooth([(px + x - 66 * s, y - 80 * s), (px + x - 48 * s, y - 130 * s), (px + x, y - 152 * s), (px + x + 48 * s, y - 130 * s), (px + x + 66 * s, y - 80 * s), (px + x, y - 70 * s)], True), "#c9704a", depth=18, shadow=3, width=3, edge="#5a2410")
    c.solid(ellipse(196, 857, 11, 11), "#f6e04a", depth=4, width=2, edge="#8a7a0a")
    for s in (-1, 1):
        c.solid(ellipse(196 + s * 12, 866, 6, 6), "#ffffff", depth=1, width=1.6, edge="#5a6474")
    c.text(268, 857, "H₂S", 25)
    c.solid(ellipse(440, 857, 9, 9), "#f6e04a", depth=3, width=1.8, edge="#8a7a0a")
    c.text(514, 857, "sulfur", 25)
    _gas_pair(c, 700, 857)
    c.text(796, 857, "oxygen", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q75: food lines ---------------------------------------------------------------------
def make_food_lines(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f8f1")
    links = {"litter": (_worm, lambda p: _bird(p, "#4a5a7a"), lambda p: _snake(p, "#c98a4a")), "field": (_hopper, _frog, lambda p: _snake(p, "#8a9a4a")),
             "pond": (_flea, lambda p: _fish(p, "#8fc0e0"), lambda p: _bird(p, "#e8eef2", "#5a6474")), "store": (_mouse, lambda p: _snake(p, "#b08a5a"), lambda p: _bird(p, "#9a6a3a", "#4a4a54"))}
    for part, (px, py) in zip(spec.parts, corners):
        spots = [(px + 176, py + 118), (px + 446, py + 118), (px + 446, py + 296), (px + 176, py + 296)]
        c.arrow([(px + 276, py + 118), (px + 336, py + 118)], 9, INK, 28)
        c.arrow([(px + 446, py + 186), (px + 446, py + 226)], 9, INK, 26)
        c.arrow([(px + 336, py + 300), (px + 282, py + 300)], 9, INK, 28)
        x, y = spots[0]
        if part == "litter":
            for k, (a, b, turn) in enumerate(((-46, 14, 20), (30, 20, -24), (-8, -18, 64), (-34, -26, -40), (44, -22, 10))):
                leaf = place(smooth([(-44, 0), (-8, -21), (44, 0), (-8, 21)], True), x + a, y + b, turn)
                c.solid(leaf, ("#a5642e", "#c98a3a", "#8a4f24")[k % 3], depth=8, shadow=1, width=2.4, edge="#4a2810")
                c.line(place([(-40, 0), (36, 0)], x + a, y + b, turn), 2.6, "#4a2810")
        elif part == "field":
            for k in range(9):
                c.solid(smooth([(x - 60 + 15 * k, y + 52), (x - 58 + 15 * k, y - 10), (x - 78 + 19 * k, y - 50 - 9 * (k % 3)), (x - 50 + 15 * k, y - 8), (x - 50 + 15 * k, y + 52)], True), ("#5fae4a", "#7fc05a")[k % 2], depth=4, width=2.2, edge="#2a5a1a")
        elif part == "pond":
            for a, b, r in ((-42, -18, 25), (10, -30, 21), (46, 4, 25), (-8, 18, 23), (-52, 32, 18), (34, 42, 18)):
                c.solid(ellipse(x + a, y + b, r, r), "#8fd06a", depth=9, width=2.6, edge="#2f6a1c")
                c.solid(ellipse(x + a + 4, y + b, r * 0.4, r * 0.4), "#3f8a34", depth=2, width=1.2)
        else:
            c.line(smooth([(x - 60, y + 48), (x - 10, y), (x + 50, y - 48)]), 6, "#a57a24")
            for k in range(5):
                for s in (-1, 1):
                    q = place([(-26 + 20 * k, s * 15)], x + 4, y - 4, -44)[0]
                    c.solid(place(ellipse(0, 0, 18, 9), *q, -44 + s * 26), "#f0c04a", depth=5, width=2.2, edge="#8a5f0e")
        for link, (a, b) in zip(links[part], spots[1:]):
            link(_At(c, a, b, 0.86))
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q76: who plays which part ---------------------------------------------------------------
def make_four_roles(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#faf6f3")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 317, py + 200
        if part == "mosquito":                             # drinks blood and carries malaria cells
            c.solid([(px + 74, py + 300), *smooth([(px + 74, py + 300), (px + 240, py + 290), (px + 420, py + 302), (px + 562, py + 292)])[1:], (px + 562, py + 374), (px + 74, py + 374)], "#f3cfb2", depth=0, width=3, edge="#a5705a")
            c.tube(smooth([(px + 90, py + 342), (px + 260, py + 334), (px + 430, py + 346), (px + 550, py + 338)]), 23, "#d9454f", depth=7)
            p = _At(c, cx + 24, cy - 6, 1.1)
            p.line([(-58, 6), (-84, 60), (-92, 124)], 5, "#3a2a24")
            for pts in ([(-20, 22), (-54, 40), (-50, 98)], [(-4, 24), (6, 60), (-6, 100)], [(10, 20), (62, 34), (66, 100)], [(12, 8), (72, -16), (112, 24)]):
                p.line(pts, 4.6, "#4a3a34")
            for a in (-22, 4):
                p.solid([(-6, -20), (50 + a, -92), (92 + a, -92), (30 + a, -14)], "#dfe8f0", 4, 2.4, edge="#5a6474")
            p.solid([(4, -8), (60, 4), (118, 36), (110, 54), (52, 40), (6, 20)], "#c0303c", 11, 3, shadow=2)
            for k in range(4):
                p.line([(28 + 23 * k, -4 + 9 * k), (22 + 23 * k, 28 + 9 * k)], 3.4, "#5a141c")
            for a, b in ((38, 12), (64, 24), (88, 36)):
                p.oval(a, b, 6, 4.4, "#7a4ac0", 1, 1.2)
            p.oval(-14, -2, 31, 25, "#6a5a50", 11, 3)
            p.oval(-54, 2, 18, 17, "#5a4a42", 6, 2.6)
            p.oval(-60, -1, 9, 9, "#a5303a", 3, 1.6)
        elif part == "tapeworm":
            wall = smooth([(px + 124, py + 322), (px + 158, py + 118), (px + 316, py + 82), (px + 474, py + 118), (px + 508, py + 322)])
            c.line(wall, 92, "#a5524c")
            c.line(wall, 82, "#f3b4ac")
            c.line(wall, 56, "#fbdcd4")
            body = wall[6:-4]
            for k in range(0, len(body) - 1, 2):
                w = 11 + 13 * k / len(body)
                (xa, ya), (xb, yb) = body[k], body[k + 1]
                c.solid(place(rounded(-9, -w, 9, w, 4), xa, ya, math.degrees(math.atan2(yb - ya, xb - xa))), "#fffbea", depth=5, width=2.2, edge="#8a7a4a")
            c.solid(ellipse(*body[0], 21, 21), "#fff3c4", depth=8, width=2.8, edge="#8a7a4a")
            for dx in (-9, 9):
                c.solid(ellipse(body[0][0] + dx, body[0][1] - 3, 6, 6), "#c99a4a", depth=1, width=1.6)
        elif part == "carp":
            c.solid(rounded(px + 74, py + 60, px + 562, py + 366, 20), "#cfe8f2", depth=0, width=2, edge="#8ab4c8")
            p = _At(c, cx - 6, cy + 14, 2.15)
            _fish(p, "#b9c4cc")
            p.solid([(-20, -31), (6, -56), (34, -26)], "#8a98a4", 4)
            for r in range(3):
                for k in range(5):
                    p.line([(-20 + 14 * k, -14 + 13 * r), (-15 + 14 * k, -9 + 13 * r), (-20 + 14 * k, -4 + 13 * r)], 1.4, "#7a8894")
            for a, b in ((-12, 14), (10, -10), (28, 8)):   # cysts of a fluke in the flesh
                p.oval(a, b, 6.5, 6.5, "#f6d0a0", 1, 1.6)
                p.line([(a - 3, b), (a, b - 2.4), (a + 3, b + 1)], 1.4, "#a5503a")
        else:                                              # small bird feeds a big chick
            c.line(smooth([(px + 80, py + 352), (px + 300, py + 340), (px + 556, py + 356)]), 22, "#4a2f18")
            c.tube(smooth([(px + 80, py + 352), (px + 300, py + 340), (px + 556, py + 356)]), 15, "#8a6440", depth=5)
            _bird(_At(c, px + 476, py + 222, 0.72), "#d9a83a")
            p = _At(c, px + 254, py + 234, 1.35, -1)
            p.solid([(-34, -20), (-4, -50), (36, -34), (52, 14), (30, 52), (-24, 52), (-42, 16)], "#5a4f58", 20, 3, shadow=2)
            for a, b in ((14, -8), (30, 14), (8, 24), (-12, 32), (24, 36)):
                p.oval(a, b, 5, 3.4, "#e8dcc4", 1, 1)
            p.oval(-22, -46, 30, 27, "#5a4f58", 10, 2.8)
            p.solid([(-44, -58), (-84, -74), (-56, -44), (-80, -24), (-42, -32)], "#f0903a", 5, 2.6, curve=False)
            p.eye(-26, -54, 7)
            c.solid(smooth([(px + 128, py + 282), (px + 262, py + 306), (px + 396, py + 282), (px + 362, py + 344), (px + 262, py + 358), (px + 162, py + 344)], True), "#b98a4a", depth=13, shadow=3, width=3, edge="#5a3a14")
            for k in range(15):
                x = px + 154 + 15.4 * k
                c.line([(x - 15, py + 306 + 10 * (k % 4)), (x + 16, py + 314 + 9 * ((k + 2) % 4))], 3, "#7a5420")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q77: how many of the look are bad -----------------------------------------------------------
def make_look_alikes(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f4f9ef")
    for part, (px, py) in zip(spec.parts, corners):
        bad, _tasty = LOOKS[part]
        order = [(5 * k) % 12 for k in range(12)]
        for k in range(12):
            _butterfly(c, px + 140 + 118 * (k % 4), py + 92 + 104 * (k // 4), 0.86, order[k] >= bad)
    for x, tone, words, tx in ((300, "#c0202a", "tastes bad", 398), (640, "#5fae4a", "tastes good", 748)):
        c.solid(ellipse(x, 857, 12, 12), tone, depth=4, width=2, edge=_dark(tone))
        c.text(tx, 857, words, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q78: years on bare rock -------------------------------------------------------------------------
def make_bare_rock_years(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eaf4fa")
    for part, (px, py) in zip(spec.parts, corners):
        soil = {"lichen": 0, "moss": 13, "shrub": 40, "forest": 74}[part]
        c.solid([(px + 74, py + 250 + soil * 0.6), *smooth([(px + 74, py + 250 + soil * 0.6), (px + 180, py + 236 + soil * 0.7), (px + 300, py + 256 + soil * 0.6), (px + 430, py + 236 + soil * 0.7), (px + 562, py + 252 + soil * 0.6)])[1:], (px + 562, py + 374), (px + 74, py + 374)], "#a5a8b0", depth=16, width=3, edge="#5a5f6a")
        for a, b, d in (((130, 300), (180, 330), (170, 366)), ((400, 310), (450, 326), (440, 368)), ((280, 330), (300, 348), (330, 346))):
            c.line([(px + x, py + min(368, y + soil * 0.3)) for x, y in (a, b, d)], 3.4, "#6a707c")
        if soil:
            top = [(px + 74, py + 250 - soil * 0.4), *smooth([(px + 74, py + 250 - soil * 0.4), (px + 180, py + 236 - soil * 0.3), (px + 300, py + 256 - soil * 0.4), (px + 430, py + 236 - soil * 0.3), (px + 562, py + 252 - soil * 0.4)])[1:]]
            low = [(px + 562, py + 254 + soil * 0.6), *smooth([(px + 562, py + 254 + soil * 0.6), (px + 430, py + 238 + soil * 0.7), (px + 300, py + 258 + soil * 0.6), (px + 180, py + 238 + soil * 0.7), (px + 74, py + 252 + soil * 0.6)])[1:]]
            c.solid(top + low, "#7a5230", depth=5, width=2.4, edge="#3f2814")
        if part == "lichen":
            for k, (x, y, r) in enumerate(((150, 258, 31), (236, 272, 24), (330, 270, 34), (426, 256, 27), (506, 270, 32), (386, 310, 20), (200, 316, 21))):
                tone = ("#d9b83a", "#9ab8a0", "#e08a3a")[k % 3]
                c.solid(blob(px + x, py + y, r, r * 0.55, 0.2, k), tone, depth=5, width=2.2, edge=_dark(tone))
                c.solid(blob(px + x, py + y, r * 0.5, r * 0.26, 0.2, k + 3), mix(tone, "#ffffff", 0.4), depth=2, width=1.2, edge=_dark(tone))
        elif part == "moss":
            for k in range(38):
                x = px + 88 + 12.4 * k
                y = py + 240 + 8 * math.sin(k * 0.5)
                c.solid(smooth([(x - 10, y + 10), (x - 7, y - 13 - 5 * (k % 3)), (x, y - 22 - 6 * (k % 3)), (x + 7, y - 13 - 5 * (k % 3)), (x + 10, y + 10)], True), ("#5fa03a", "#7fbc4a")[k % 2], depth=4, width=1.8, edge="#2a5a14")
                if k % 5 == 2:
                    c.line([(x, y - 24), (x + 3, y - 58)], 2.6, "#a5642a")
                    c.solid(ellipse(x + 4, y - 63, 5, 8), "#c9803a", depth=2, width=1.4)
        elif part == "shrub":
            for k in range(26):
                x, y = px + 88 + 18 * k, py + 236
                for d in (-13, 0, 12):
                    c.line(smooth([(x, y + 5), (x + d * 0.4, y - 24), (x + d * 1.4, y - 46 - 7 * (k % 3))]), 4, ("#7fb04a", "#5a9a3a")[k % 2])
            for x, s in ((190, 1.0), (424, 1.15)):
                c.line([(px + x, py + 234), (px + x, py + 170)], 11, "#6a4424")
                for a, b, r in ((-36, -72, 34), (34, -76, 36), (0, -108, 38), (-4, -62, 32)):
                    c.solid(blob(px + x + a * s, py + 232 + b * s, r * s, r * 0.86 * s, 0.1, int(r)), "#4f9a3a", depth=13, width=2.4, edge="#1f4f14")
        else:
            for x, h, r in ((128, 126, 42), (508, 130, 44), (224, 146, 48), (412, 143, 47), (318, 156, 50)):
                c.solid([(px + x - 9, py + 226), (px + x - 6, py + 236 - h), (px + x + 6, py + 236 - h), (px + x + 9, py + 226)], "#7a5230", depth=6, width=2.6, edge="#3a2412")
                for a, b, s in ((-0.55, 0.2, 0.72), (0.55, 0.2, 0.72), (0, -0.28, 0.86), (0, 0.32, 0.8)):
                    c.solid(blob(px + x + a * r, py + 226 - h + b * r, r * s, r * s * 0.86, 0.09, int(x + 10 * s)), ("#3f8a3a", "#5aa44a")[int(x) // 2 % 2], depth=15, width=2.4, edge="#1a4a14")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q79: how birds behave -------------------------------------------------------------------------------
def make_bird_lessons(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f5f8f4")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "sticks":                               # insects shaped like twigs, passed over
            for pts in (((90, 330), (220, 296), (380, 310), (552, 280)), ((250, 302), (206, 220), (150, 150)), ((420, 304), (470, 222), (520, 180))):
                line = smooth([(px + x, py + y) for x, y in pts])
                c.line(line, 16, "#4a2f18")
                c.line(line, 10, "#9a7048")
            for x, y, a in ((196, 176, 62), (478, 246, -58)):
                body = place([(-54, 0), (54, 0)], px + x + 26, py + y, a)
                for u, v in ((-34, 1), (-6, -1), (22, 1), (-34, -1), (-6, 1), (22, -1)):
                    c.line(place([(u, 0), (u + 12, 13 * v), (u + 6, 28 * v)], px + x + 26, py + y, a), 3, "#5a3f24")
                c.line(body, 12, "#4a2f18")
                c.line(body, 7, "#a57a50")
                c.solid(ellipse(*place([(-58, 0)], px + x + 26, py + y, a)[0], 7, 7), "#a57a50", depth=2, width=1.8, edge="#4a2f18")
            _bird(_At(c, px + 336, py + 244, 0.95, -1), "#4f8fc0")
        elif part == "ducklings":
            c.solid(rounded(px + 74, py + 306, px + 562, py + 372, 18), "#a8d8ea", depth=0, width=2, edge="#5fa0bc")
            p = _At(c, px + 200, py + 246, 1.15)
            p.solid([(-34, -6), (6, -14), (62, -30), (74, 10), (40, 52), (-18, 56), (-46, 26)], "#c98a4a", 20, 3, shadow=2)
            p.solid([(-34, 14), (-46, -34), (-62, -58), (-40, -78), (-14, -62), (-14, -20), (0, 0)], "#3f7a5a", 11, 2.8)
            p.solid([(-60, -66), (-94, -56), (-92, -46), (-58, -50)], "#f0b43a", 3, 2.4)
            p.eye(-46, -62, 6)
            p.solid([(-6, 8), (34, -4), (54, 20), (14, 38)], "#a56a30", 7, 2.4)
            for k in range(3):
                p = _At(c, px + 330 + 86 * k, py + 290, 0.6)
                p.solid([(-28, 0), (6, -14), (48, -10), (40, 34), (-14, 38), (-34, 18)], "#f6d04a", 13, 2.6, shadow=1)
                p.oval(-30, -24, 27, 25, "#f6d04a", 9, 2.6)
                p.solid([(-54, -28), (-78, -18), (-52, -12)], "#f0903a", 3, 2, curve=False)
                p.eye(-38, -30, 6)
        elif part == "bad_meal":                           # first taste, then turned away
            _bird(_At(c, px + 214, py + 226, 1.0, -1), "#4f8fc0")
            _butterfly(c, px + 340, py + 176, 0.62, None)
            for a, b in ((330, 232), (352, 250), (318, 262)):
                c.solid(ellipse(px + a, py + b, 7, 9), "#8fc04a", depth=2, width=1.6, edge="#3f6a14")
            c.arrow([(px + 268, py + 330), (px + 384, py + 330)], 9, INK, 28)
            _bird(_At(c, px + 448, py + 270, 0.84, 1), "#4f8fc0")
            _butterfly(c, px + 500, py + 108, 0.62, None)
            c.line([(px + 462, py + 72), (px + 540, py + 146)], 7, "#c0202a")
        else:
            cx, y = px + 317, py + 292
            for k, x in enumerate((-92, 0, 92)):           # nestlings reach up, eyes shut
                p = _At(c, cx + x, y - 40 - (14 if k == 1 else 0), 1)
                p.solid([(-15, 66), (-17, -10), (-30, -38), (0, -56), (30, -38), (17, -10), (15, 66)], "#e8b09a", 11, 2.8)
                p.solid([(-30, -42), (-40, -104), (0, -76), (40, -104), (30, -42), (0, -26)], "#f0b43a", 5, 2.8, curve=False)
                p.solid([(-22, -46), (-28, -86), (0, -64), (28, -86), (22, -46), (0, -34)], "#d9404a", 4, 2, curve=False)
                for s in (-1, 1):
                    p.line([(s * 11, -22), (s * 17, -18), (s * 23, -22)], 3, INK)
            c.solid(smooth([(cx - 180, y - 12), (cx, y + 14), (cx + 180, y - 12), (cx + 134, y + 64), (cx, y + 82), (cx - 134, y + 64)], True), "#b98a4a", depth=15, shadow=3, width=3, edge="#5a3a14")
            for k in range(22):
                x = cx - 148 + 14 * k
                c.line([(x - 16, y + 18 + 11 * (k % 4)), (x + 18, y + 28 + 9 * ((k + 2) % 4))], 3, "#7a5420")
    _letters(c, corners)
    return c.save(spec.asset_id)
