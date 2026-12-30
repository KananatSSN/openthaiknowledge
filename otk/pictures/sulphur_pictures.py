"""Field counts, nest maps, travelling elements, sulphur stores and sources of warming gases.

Drawn with the illustration kit from ``otk.sets._support.sulphur_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .carpel_pictures import LEAF_EDGE, leaf
from .illustration import Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _ball(c, x, y, r, tone):
    c.solid(ellipse(x, y, r, r), tone, depth=r * 0.6, shadow=1, width=2.4, edge=_dark(tone))


def _ground(c, px, py, line, tone):
    """The lower part of a panel, with its two rounded corners."""
    low = sorted(((a, b) for a, b in rounded(px + 2, py + 2, px + 574, py + 389, 23) if b > line), key=lambda p: -math.atan2(p[1] - line, p[0] - px - 288))
    c.shape([(px + 2, line), *low, (px + 574, line)], tone, depth=0)


def _tree(c, x, y, k=1.0):
    c.solid([(x - 7 * k, y), (x - 5 * k, y - 46 * k), (x + 5 * k, y - 46 * k), (x + 7 * k, y)], "#a8743c", depth=3, width=2.2, edge="#4a2a0c")
    c.solid(blob(x, y - 70 * k, 38 * k, 36 * k, 0.09, x), "#5aa84a", depth=10 * k, shadow=2, width=2.6, edge="#1c4a14")


def _bird(c, x, y, tone, k=1.0):
    c.solid(place([(24, -4), (46, -13), (44, 5)], x, y, 0, k), _dark(tone), depth=2, width=1.8, edge=_dark(tone))
    c.solid(place(smooth([(-26, -14), (-16, -22), (-4, -14), (18, -10), (30, 0), (12, 14), (-10, 12), (-22, 0)], True), x, y, 0, k), tone, depth=5, shadow=1, width=2.4, edge=_dark(tone))
    c.solid(place([(-25, -15), (-38, -9), (-24, -7)], x, y, 0, k), "#f0b030", depth=1, width=1.6, edge="#7a4a08")
    c.solid(ellipse(x - 16 * k, y - 14 * k, 2.6 * k, 2.6 * k), "#14181e", depth=0, width=1, edge="#14181e")


# ---- Q71: ways to count life ------------------------------------------------------------------------------
def make_four_ways_to_count_life(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fbfaf4")
    blue = "#5a9ad8"
    for part, (px, py) in zip(spec.parts, corners):
        if part == "kinds":
            for k, (tone, n) in enumerate((("#5a9ad8", 5), ("#e0704a", 3), ("#e8b830", 4), ("#8a6ab8", 1))):
                y = py + 88 + 74 * k
                for j in range(n):
                    _bird(c, px + 128 + 72 * j, y, tone, 0.86)
                c.text(px + 520, y - 4, f"\u00d7{n}", 30)
                if k:
                    c.line([(px + 66, y - 39), (px + 546, y - 39)], 1.8, "#d8d4c4")
        elif part == "ages":
            for k, (w, word) in enumerate(((44, "old"), (108, "grown"), (176, "young"))):
                y = py + 92 + 82 * k
                c.solid(rounded(px + 330 - w, y - 34, px + 330 + w, y + 34, 5), ("#a8cbea", "#7ab0e0", "#5a9ad8")[k], depth=7, shadow=2, width=2.8, edge="#1c3f6a")
                c.text(px + 92, y, word, 25)
            c.line([(px + 330, py + 50), (px + 330, py + 298)], 2.6, "#1c3f6a")
            _bird(c, px + 330, py + 342, blue, 0.86)
        elif part == "births":
            x = px + 288
            c.solid(rounded(x - 100, py + 142, x + 100, py + 262, 18), "#e4f0fa", depth=4, shadow=3, width=3.2, edge="#3a5a7a")
            for a, b in ((-56, 178), (4, 178), (58, 180), (-30, 226), (34, 228)):
                _bird(c, x + a, py + b, blue, 0.6)
            c.arrow([(px + 74, py + 202), (px + 172, py + 202)], 13, "#3a9a4a", 36)
            c.arrow([(px + 404, py + 202), (px + 502, py + 202)], 13, "#c04a3a", 36)
            c.text(px + 108, py + 154, "born", 26, "#2a7a3a")
            c.text(px + 466, py + 154, "die", 26, "#a03a2a")
            c.text(px + 108, py + 250, "12 a year", 24)
            c.text(px + 466, py + 250, "9 a year", 24)
        else:
            c.solid(rounded(px + 84, py + 44, px + 536, py + 350, 10), "#dcecc8", depth=4, shadow=2, width=3, edge="#6a8a4a")
            for k in range(1, 6):
                c.line([(px + 84 + 75.3 * k, py + 46), (px + 84 + 75.3 * k, py + 348)], 1.6, "#a8c08a")
            for k in range(1, 4):
                c.line([(px + 86, py + 44 + 76.5 * k), (px + 534, py + 44 + 76.5 * k)], 1.6, "#a8c08a")
            for a, b in ((140, 92), (250, 134), (206, 232), (352, 88), (330, 210), (452, 150), (480, 268), (380, 306), (150, 306)):
                _bird(c, px + a, py + b, blue, 0.68)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q72: nests from above -----------------------------------------------------------------------------------
def make_nests_seen_from_above(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#e2efd0")

    def nest(x, y):
        c.solid(ellipse(x, y, 20, 19), "#a8763c", depth=6, shadow=2, width=2.6, edge="#4a2c0c")
        c.solid(ellipse(x, y, 12, 11), "#6a4420", depth=3, width=1.6, edge="#3a2008")
        for a, b in ((-4, -2), (4, -2), (0, 4)):
            c.solid(ellipse(x + a, y + b, 4, 5), "#e8f4fa", depth=1, width=1.2, edge="#5a7a90")
    for part, (px, py) in zip(spec.parts, corners):
        for k in range(26):
            a, b = px + 20 + 536 * (k * 0.7549 % 1), py + 20 + 350 * (k * 0.5698 % 1)
            for t in (-22, 0, 22):
                c.line([(a, b), (a + 13 * math.sin(math.radians(t)), b - 13 * math.cos(math.radians(t)))], 2, "#a8c884")
        if part == "even":
            for row in range(3):
                for col in range(4 if row != 1 else 3):
                    a, b = px + 126 + 122 * col + (61 if row == 1 else 0), py + 86 + 110 * row
                    c.outline(ellipse(a, b, 54, 49), 2.6, "#c0702a")
                    nest(a, b)
        elif part == "bunch":
            for a, b in ((180, 120), (430, 260)):
                c.solid(blob(px + a, py + b, 96, 74, 0.1, a), "#b8dc8a", depth=6, width=2.6, edge="#6a9a3a")
                for u, v in ((-62, 34), (-20, 48), (30, 40), (64, 2)):
                    c.solid(blob(px + a + u, py + b + v, 15, 13, 0.1, u), "#d8384a", depth=4, width=1.8, edge="#6a0f1c")
                for u, v in ((-48, -14), (-6, -32), (34, -22), (-12, 12), (30, 14)):
                    nest(px + a + u, py + b + v)
        elif part == "chance":
            for a, b in ((92, 128), (150, 302), (204, 90), (228, 128), (306, 214), (352, 320), (398, 74), (402, 246), (470, 158), (516, 322), (520, 226)):
                nest(px + a, py + b)
        else:
            path = smooth([(px + 8, py + 292), (px + 110, py + 232), (px + 220, py + 236), (px + 330, py + 170), (px + 440, py + 176), (px + 568, py + 90)])
            path = [(px + 3, path[0][1]), *path[1:-1], (px + 573, path[-1][1])]
            for half, tone in ((35, "#4a90b8"), (31, "#a4d8f0")):
                c.shape([(a, b - half) for a, b in path] + [(a, b + half) for a, b in reversed(path)], tone, depth=0)
            for off in (-10, 12):
                c.line([(a, b + off) for a, b in path[6:-6]], 3, "#e4f6fd")
            n = len(path)
            for j in range(10):
                k = round((0.12 + 0.084 * j) * (n - 1))
                (a, b), (d, e) = path[k], path[min(k + 1, n - 1)]
                far = math.hypot(d - a, e - b) or 1
                s = 56 if j % 2 else -56
                nest(a - (e - b) / far * s, b + (d - a) / far * s)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q73: how far elements go ----------------------------------------------------------------------------------
def make_how_far_four_elements_go(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#e4f3fb")
    for part, (px, py) in zip(spec.parts, corners):
        if part in ("carbon", "nitrogen"):
            x, y, r = px + 300, py + 204, 104
            c.solid(ellipse(x, y, r, r), "#6ab0e0", depth=26, shadow=5, width=3.2, edge="#1c4a74")
            for shape in ([(-86, -30), (-56, -72), (-14, -84), (-6, -52), (-30, -30), (-34, 2), (-62, 4)], [(-34, 14), (-8, 20), (2, 48), (-18, 86), (-32, 62)], [(24, -62), (66, -58), (90, -22), (70, 4), (46, -8), (52, 34), (30, 44), (14, 4)]):
                c.solid(smooth([(x + a, y + b) for a, b in shape], True), "#8ac46a", depth=6, width=2.2, edge="#2f6a24")
            for a0, a1 in ((200, 300), (-40, 60), (80, 180)):
                ring = [(x + 142 * math.cos(math.radians(t)), y + 142 * math.sin(math.radians(t))) for t in range(a0, a1 + 1, 5)]
                c.arrow(ring, 9, "#e8902a" if part == "carbon" else "#5a5ac0", 29)
            for t in (-50, 72, 188):
                a, b = x + (196 if t != 72 else 158) * math.cos(math.radians(t)), y + (150 if t != 72 else 164) * math.sin(math.radians(t))
                if part == "carbon":
                    _ball(c, a - 19, b, 12, "#e0483a")
                    _ball(c, a + 19, b, 12, "#e0483a")
                    _ball(c, a, b, 14, "#4a5260")
                else:
                    _ball(c, a - 11, b, 14, "#4a6ae0")
                    _ball(c, a + 11, b, 14, "#4a6ae0")
        elif part == "phosphorus":
            c.solid(rounded(px + 1, py + 1, px + 575, py + 390, 23), "#e4f3fb", depth=0, width=2, edge="#c3ced9")
            _ground(c, px, py, py + 290, "#5aa4cc")
            c.solid([(px + 3, py + 118), *smooth([(px + 60, py + 96), (px + 130, py + 116), (px + 216, py + 196), (px + 300, py + 262), (px + 380, py + 330)]), (px + 350, py + 386), (px + 26, py + 386), (px + 4, py + 366)], "#a88a68", depth=8, width=2.8, edge="#4a3418")
            _ground(c, px, py, py + 362, "#8a6a4a")
            river = smooth([(px + 66, py + 104), (px + 136, py + 126), (px + 214, py + 200), (px + 300, py + 268), (px + 346, py + 302)])
            c.line(river, 17, "#4a90b8")
            c.line(river, 12, "#a4d8f0")
            c.arrow(smooth([(px + 150, py + 92), (px + 236, py + 154), (px + 330, py + 226)]), 9, "#c0702a", 28)
            c.arrow([(px + 452, py + 304), (px + 452, py + 354)], 8, "#ffffff", 24)
            for a, b in ((206, 96), (300, 160), (412, 330), (500, 326)):
                for t in (45, 135, 225, 315):
                    _ball(c, px + a + 15 * math.cos(math.radians(t)), py + b + 15 * math.sin(math.radians(t)), 9, "#e0483a")
                _ball(c, px + a, py + b, 12, "#f0902a")
            c.text(px + 66, py + 176, "rock", 24, "#ffffff")
            c.text(px + 500, py + 268, "sea", 24, "#1c4a6a")
        else:
            _ground(c, px, py, py + 312, "#9ac47a")
            c.line([(px + 3, py + 312), (px + 573, py + 312)], 5, "#3a5a24")
            for a, h in ((80, 128), (126, 108)):
                c.solid([(px + a - 14, py + 312), (px + a - 10, py + 312 - h), (px + a + 10, py + 312 - h), (px + a + 14, py + 312)], "#c8a090", depth=6, width=2.6, edge="#5a3428")
                for k in range(3):
                    c.solid(blob(px + a + 16 + 24 * k, py + 296 - h - 24 * k, 17 + 5 * k, 14 + 4 * k, 0.08, k + a), "#b8bcc4", depth=6, width=2, edge="#7a808c")
            c.arrow(smooth([(px + 218, py + 116), (px + 286, py + 84), (px + 356, py + 84)]), 9, "#c0a010", 28)
            for a, b, r in ((410, 100, 40), (454, 84, 47), (500, 104, 39), (456, 116, 46)):
                c.solid(ellipse(px + a, py + b, r, r * 0.76), "#8a94a4", depth=9, width=0.8, edge="#8a94a4")
            for a, b in ((400, 162), (436, 182), (470, 162), (506, 182), (420, 222), (456, 236), (492, 222)):
                c.line([(px + a, py + b), (px + a - 7, py + b + 23)], 5, "#c0a010")
            _tree(c, px + 420, py + 314, 0.58)
            _tree(c, px + 500, py + 314, 0.5)
            for a, b in ((262, 128), (330, 134)):
                _ball(c, px + a - 14, py + b + 9, 10, "#e0483a")
                _ball(c, px + a + 14, py + b + 9, 10, "#e0483a")
                _ball(c, px + a, py + b, 13, "#f0d030")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q74: stores of sulphur ----------------------------------------------------------------------------------------
def make_where_sulphur_is_kept(spec) -> Path:
    c = Canvas(1200, 900)
    c.solid(rounded(30, 30, 1170, 870, 24), "#cfe8f8", depth=0, width=2.4, edge="#a8c4d4")
    for a, b, r in ((760, 150, 42), (812, 128, 54), (870, 146, 46), (818, 164, 56), (300, 120, 32), (340, 106, 40), (384, 122, 33)):
        c.solid(ellipse(a, b, r, r * 0.7), "#ffffff", depth=8, width=0.8, edge="#ffffff")
    # sea and floor
    right = [(1144 + 23 * math.cos(math.radians(t)), 844 + 23 * math.sin(math.radians(t))) for t in range(0, 91, 10)]
    left = [(56 + 23 * math.cos(math.radians(t)), 844 + 23 * math.sin(math.radians(t))) for t in range(90, 181, 10)]
    c.shape([(500, 440), (1167, 440), *right, (500, 867)], "#4a9acc", depth=0)
    c.shape([(500, 440), (1166, 440), (1166, 500), (500, 500)], "#6ab4e0", depth=0)
    floor = smooth([(470, 700), (640, 712), (820, 690), (1000, 712), (1166, 698)])
    c.shape([*floor[:-1], (1167, 698), *right, (470, 867)], "#7a5a3c", depth=0)
    for k, tone in enumerate(("#8a6a48", "#6a4c30")):
        c.line([(a, b + 46 + 50 * k) for a, b in floor if a < 1156], 16, tone)
    for k in range(26):
        a, b = 660 + 480 * (k * 0.7549 % 1), 742 + 100 * (k * 0.5698 % 1)
        c.solid([(a - 9, b), (a, b - 9), (a + 9, b), (a, b + 9)], "#f0d030", depth=3, width=1.8, edge="#6a5208")
    # land
    c.solid([(33, 470), *smooth([(120, 440), (260, 424), (400, 436), (510, 500), (600, 620), (690, 712)]), (690, 867), *left], "#b89468", depth=10, width=3.4, edge="#5a4020")
    c.line(smooth([(43, 468), (120, 440), (260, 424), (400, 436), (500, 492)]), 17, "#7ab04a")
    # volcano
    c.solid(smooth([(60, 454), (140, 330), (176, 262), (232, 262), (270, 332), (350, 432)]), "#8a7264", depth=14, shadow=2, width=3.2, edge="#3a2c24")
    c.solid(ellipse(204, 262, 29, 9), "#e0603a", depth=3, width=2.4, edge="#5a1c08")
    for k in range(4):
        c.solid(blob(212 + 26 * k, 232 - 32 * k, 24 + 7 * k, 20 + 5 * k, 0.09, k), "#c0c0c8", depth=7, width=2.2, edge="#80848c")
    _tree(c, 392, 446, 1.25)
    _tree(c, 460, 470, 0.95)
    # sea life
    for a, b, k in ((760, 560, 1.0), (900, 610, 0.8), (1030, 540, 0.9)):
        c.solid(place([(26, 0), (52, -19), (46, 0), (52, 19)], a, b, 0, k), "#e8902a", depth=3, width=2.2, edge="#6a3408")
        c.solid(place(smooth([(-36, 0), (-10, -18), (20, -11), (34, 0), (20, 11), (-10, 18)], True), a, b, 0, k), "#f8b040", depth=6, shadow=1, width=2.4, edge="#6a3408")
        c.solid(ellipse(a - 20 * k, b - 4 * k, 3.4, 3.4), "#14181e", depth=0, width=1, edge="#14181e")
    for a, b in ((560, 540), (650, 610), (830, 510), (960, 660), (1100, 620), (1110, 480), (700, 490), (820, 654)):
        for t in (45, 135, 225, 315):
            _ball(c, a + 12 * math.cos(math.radians(t)), b + 12 * math.sin(math.radians(t)), 7, "#e0483a")
        _ball(c, a, b, 9, "#f0d030")
    for a, b in ((560, 250), (690, 300), (1000, 270)):
        _ball(c, a - 13, b + 8, 9, "#e0483a")
        _ball(c, a + 13, b + 8, 9, "#e0483a")
        _ball(c, a, b, 12, "#f0d030")
    tips = {"mud": ((900, 800), (1120, 780)), "sea": ((700, 660), (610, 420)), "life": ((390, 350), (520, 330)), "sky": ((1000, 210), (1096, 120))}
    c.solid(rounded(64, 800, 250, 848, 12), "#fdf8ec", depth=0, width=2, edge="#5a4020")
    _ball(c, 92, 824, 12, "#f0d030")
    c.text(176, 824, "sulphur", 25)
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q75: sources of warming gases -----------------------------------------------------------------------------------
def make_four_sources_of_warming_gas(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#e4f3fb")
    for part, (px, py) in zip(spec.parts, corners):
        line = py + 288
        if part == "paddy":
            _ground(c, px, py, line, "#7a5a3c")
            c.shape([(px + 3, line - 30), (px + 573, line - 30), (px + 573, line + 14), (px + 3, line + 14)], "#8ac4e0", depth=0)
            c.line([(px + 3, line - 30), (px + 573, line - 30)], 3, "#3a7a9a")
            for a in (104, 174, 244, 314, 384):
                for t in (-124, -106, -90, -74, -56):
                    r = math.radians(t)
                    c.line(smooth([(px + a, line + 14), (px + a + 44 * math.cos(r), line + 14 + 70 * math.sin(r)), (px + a + 92 * math.cos(r), line + 14 + 106 * math.sin(r))]), 6, LEAF_EDGE)
                    c.line(smooth([(px + a, line + 14), (px + a + 44 * math.cos(r), line + 14 + 70 * math.sin(r)), (px + a + 92 * math.cos(r), line + 14 + 106 * math.sin(r))]), 3, "#7ac04a")
            for a, b in ((70, 44), (70, 10), (139, 60), (139, 26), (209, 44), (209, 4), (279, 56), (279, 20), (349, 40), (349, 6)):
                c.solid(ellipse(px + a, line + b, 8, 8), "#f4fafd", depth=2, width=2, edge="#4a7a94")
            c.arrow([(px + 470, line - 44), (px + 470, py + 170)], 9, "#c0702a", 28)
            gas = (px + 470, py + 106)
            for t in (30, 150, 210, 330):
                _ball(c, gas[0] + 27 * math.cos(math.radians(t)), gas[1] + 27 * math.sin(math.radians(t)), 12, "#f4f6f8")
            _ball(c, *gas, 19, "#4a5260")
        elif part == "stack":
            _ground(c, px, py, line, "#9a9a8a")
            c.line([(px + 3, line), (px + 573, line)], 5, "#4a4a40")
            c.solid(rounded(px + 66, line - 92, px + 250, line, 6), "#c8b0a0", depth=7, shadow=3, width=3, edge="#5a3c30")
            for k in range(4):
                c.solid(rounded(px + 86 + 40 * k, line - 68, px + 110 + 40 * k, line - 36, 4), "#f8dc80", depth=2, width=2, edge="#5a3c30")
            for a in (284, 334):
                c.solid([(px + a - 19, line), (px + a - 13, line - 178), (px + a + 13, line - 178), (px + a + 19, line)], "#d8c4b8", depth=8, shadow=2, width=3, edge="#5a3c30")
                c.line([(px + a - 14, line - 152), (px + a + 14, line - 152)], 13, "#c0402c")
                for k in range(3):
                    c.solid(blob(px + a + 16 + 25 * k, line - 196 - 17 * k, 17 + 5 * k, 13 + 4 * k, 0.09, a + k), "#a8acb4", depth=6, width=2, edge="#6a7078")
            c.solid([(px + 400, line), (px + 448, line - 62), (px + 482, line - 66), (px + 536, line)], "#3a3a40", depth=8, width=2.8, edge="#14141a")
            c.text(px + 470, line + 32, "coal", 24)
            gas = (px + 486, py + 116)
            _ball(c, gas[0] - 27, gas[1], 16, "#e0483a")
            _ball(c, gas[0] + 27, gas[1], 16, "#e0483a")
            _ball(c, *gas, 19, "#4a5260")
        elif part == "fridge":
            c.solid(rounded(px + 150, py + 44, px + 310, py + 352, 14), "#dce4ea", depth=11, shadow=5, width=3.4, edge="#4a5a68")
            c.line([(px + 152, py + 144), (px + 308, py + 144)], 4, "#4a5a68")
            for b in (100, 176):
                c.solid(rounded(px + 166, py + b, px + 176, py + b + 34, 4), "#8a98a4", depth=2, width=2, edge="#4a5a68")
            pipe = [(px + 312, py + 200)]
            for k in range(6):
                pipe += [(px + (352 if k % 2 == 0 else 322), py + 200 + 22 * k), (px + (352 if k % 2 == 0 else 322), py + 222 + 22 * k)]
            c.line(pipe, 11, "#3a4650")
            c.line(pipe, 6, "#8a98a4")
            for t in (-50, -26, 0):
                c.arrow([(px + 366, py + 252), (px + 366 + 62 * math.cos(math.radians(t)), py + 252 + 62 * math.sin(math.radians(t)))], 6, "#c0702a", 20)
            gas = (px + 486, py + 140)
            for t, tone in ((-90, "#6ac46a"), (0, "#6ac46a"), (90, "#e8d850"), (180, "#e8d850")):
                _ball(c, gas[0] + 31 * math.cos(math.radians(t)), gas[1] + 31 * math.sin(math.radians(t)), 16, tone)
            _ball(c, *gas, 18, "#4a5260")
        else:
            _ground(c, px, py, line, "#8a6440")
            c.line([(px + 3, line), (px + 573, line)], 5, "#3a2410")
            for a in (70, 160, 250, 340):
                c.line([(px + a, line), (px + a, line - 128)], 9, LEAF_EDGE)
                c.line([(px + a, line), (px + a, line - 128)], 5, "#7ac04a")
                for b, t in ((-30, -34), (-52, 214), (-76, -40), (-98, 220)):
                    leaf(c, px + a, line + b, 56, 14, t)
                c.solid(ellipse(px + a + 9, line - 72, 9, 20), "#f0d050", depth=4, width=2.2, edge="#7a5a08")
            for k in range(26):
                a, b = px + 30 + 370 * (k * 0.7549 % 1), line + 10 + 26 * (k * 0.5698 % 1)
                c.solid(ellipse(a, b, 5, 5), "#ffffff", depth=2, width=1.6, edge="#5a7a90")
            c.solid(smooth([(px + 444, line + 4), (px + 434, line - 92), (px + 456, line - 112), (px + 522, line - 112), (px + 544, line - 92), (px + 534, line + 4)], True), "#f4ecd8", depth=9, shadow=3, width=3, edge="#7a6a48")
            c.text(px + 489, line - 48, "N", 44, "#2a5aa0")
            gas = (px + 470, py + 92)
            _ball(c, gas[0] - 28, gas[1], 17, "#4a6ae0")
            _ball(c, gas[0] + 28, gas[1], 16, "#e0483a")
            _ball(c, *gas, 17, "#4a6ae0")
    _letters(c, corners)
    return c.save(spec.asset_id)
