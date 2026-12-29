"""A diving seal's heart, white blood cells, graft rejection, allergy and nerve routes.

Drawn with the illustration kit from ``otk.sets._support.guard_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

NUCLEUS, NUCLEUS_EDGE = "#7a4fa0", "#4a2a70"


# ---- Q61: a diving seal -----------------------------------------------------
def _seal(c: Canvas, x: float, y: float, turn: float, size: float = 1.0) -> None:
    def at(points):
        return place(points, x, y, turn, size)
    grey, edge = "#7f8f9f", "#3a4654"
    for s in (-1, 1):
        c.solid(at(smooth([(-104, 0), (-140, s * 10), (-166, s * 34), (-150, s * 4)], True)), grey, depth=6, width=2.4, edge=edge)
    c.solid(at(smooth([(118, -14), (96, -34), (50, -40), (-20, -38), (-80, -18), (-118, 0), (-80, 18), (-20, 38), (50, 38), (96, 24), (122, 4)], True)), grey, depth=26 * size, shadow=4, width=2.8, edge=edge)
    c.solid(at(smooth([(30, 26), (14, 62), (-20, 82), (-14, 50), (0, 26)], True)), "#6a7988", depth=8, width=2.4, edge=edge)
    c.solid(at(ellipse(88, -14, 6, 6)), "#14181d", depth=0, width=1)
    c.solid(at(ellipse(119, -5, 5, 5)), "#14181d", depth=0, width=1)
    for dy in (2, 9):
        c.line(at([(108, dy), (92, dy + 7)]), 2, edge)


def make_seal_dive(spec) -> Path:
    from otk.sets._support.guard_diagrams import DIVE
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        x0, x1, y0, y1 = px + 8, px + 568, py + 8, py + 262
        surface = part in ("before", "back_up")
        c.solid(rounded(x0, y0, x1, y1, 22), "#dff1fb" if surface else "#5fa8d3" if part == "going_down" else "#1f4f7f", depth=0, width=1.6, edge="#8fb0c4")
        cx = px + 320
        if surface:
            wave = [(x0 + (x1 - x0) * k / 40, y0 + 122 + 5 * math.sin(k * 0.9)) for k in range(41)]
            c.shape(wave + [(x1, y1 - 20), (x1 - 20, y1), (x0 + 20, y1), (x0, y1 - 20)], "#6fb5dc", depth=0)
            c.line(wave, 3, "#3f86b0")
            _seal(c, cx, py + 142, -10, 0.95)
            if part == "back_up":                          # breath and splash after the dive
                for dx, dy, r in ((146, -88, 11), (170, -104, 15), (198, -98, 11)):
                    c.solid(ellipse(cx + dx, py + 142 + dy, r, r * 0.8), "#ffffff", depth=4, width=1.6, edge="#a9c3d3")
                for dx, dy in ((-150, -10), (-166, -28), (-134, -30)):
                    c.solid(ellipse(cx + dx, py + 142 + dy, 6, 8), "#a9d6ee", depth=3, width=1.4, edge="#3f86b0")
        elif part == "going_down":
            _seal(c, cx, py + 134, 38, 0.86)
            for k in range(6):
                c.solid(ellipse(cx - 104 - 12 * (k % 2), py + 50 - 1 + 13 * k * 0.2 - 4 * k, 5, 5), "#dff1fb", depth=2, width=1.4, edge="#ffffff")
        else:
            _seal(c, cx, py + 118, 4, 0.92)
            c.solid(smooth([(x0 + 6, y1 - 6), (x0 + 60, y1 - 46), (x0 + 170, y1 - 30), (x0 + 300, y1 - 40), (x0 + 430, y1 - 26), (x1 - 40, y1 - 44), (x1 - 6, y1 - 6)]) + [(x0 + 6, y1 - 6)], "#5a6a6a", depth=14, width=2, edge="#2f3a3a")
        a, b, y = px + 26, px + 550, py + 326
        c.solid(rounded(a, y - 52, b, y + 50, 10), "#fff6f4", depth=0, width=2, edge="#d9a8a0")
        for k in range(1, 10):
            c.line([(a + (b - a) * k / 10, y - 50), (a + (b - a) * k / 10, y + 48)], 1.4, "#f0cfc8")
        beats, trace = DIVE[part], [(a + 6, y + 14)]
        for k in range(beats):
            x = a + (b - a) * (k + 0.5) / beats
            trace += [(x - 11, y + 14), (x - 6, y + 20), (x, y - 40), (x + 6, y + 32), (x + 11, y + 14)]
        c.line(trace + [(b - 6, y + 14)], 3.6, "#c0302a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q62: white blood cells -------------------------------------------------
def make_white_blood_cells(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fdf6f4")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 200
        for x, y in ((px + 96, py + 270), (px + 66, py + 176), (px + 512, py + 86), (px + 520, py + 306), (px + 456, py + 356)):
            c.solid(ellipse(x, y, 38, 36), "#e58a84", depth=16, shadow=2, width=2, edge="#b04a44")
            c.shape(ellipse(x, y, 17, 16), "#efaaa4", depth=6)
        r = 104 if part == "lymphocyte" else 146
        c.solid(ellipse(cx, cy, r, r * 0.97), "#f6e4ef" if part != "lymphocyte" else "#cfe0f3", depth=30, shadow=6, width=3, edge="#9a7a96")

        def grains(count, size, colour, edge):
            for k in range(count):
                a, q = 2.399 * k, 132 * math.sqrt((k + 0.5) / count)
                c.solid(ellipse(cx + q * math.cos(a), cy + 0.97 * q * math.sin(a), size, size), colour, depth=size * 0.6, width=1.2, edge=edge)
        if part == "neutrophil":
            grains(74, 4.4, "#c9a0c4", "#a57aa0")
            lobes = [(-70, 34), (-46, -40), (26, -58), (66, 4), (26, 62)]
            c.line(smooth([(cx + x, cy + y) for x, y in lobes]), 15, NUCLEUS_EDGE)
            c.line(smooth([(cx + x, cy + y) for x, y in lobes]), 10, NUCLEUS)
            for x, y in lobes:
                c.solid(ellipse(cx + x, cy + y, 33, 30), NUCLEUS, depth=16, width=2.4, edge=NUCLEUS_EDGE)
        elif part == "eosinophil":
            grains(58, 10.5, "#ef7a4a", "#b5481f")
            c.line([(cx - 40, cy - 8), (cx + 44, cy - 8)], 22, NUCLEUS_EDGE)
            c.line([(cx - 40, cy - 8), (cx + 44, cy - 8)], 16, NUCLEUS)
            for s in (-1, 1):
                c.solid(ellipse(cx + 2 + s * 54, cy - 8, 42, 50), NUCLEUS, depth=20, width=2.6, edge=NUCLEUS_EDGE)
        elif part == "basophil":
            c.solid(smooth([(cx - 84, cy + 10), (cx - 60, cy - 60), (cx, cy - 34), (cx + 58, cy - 66), (cx + 84, cy + 6), (cx + 34, cy + 40), (cx - 20, cy + 70)], True), "#a58ad0", depth=22, width=2.4, edge="#6a4a98")
            grains(46, 12.5, "#4a3a8f", "#241a5a")
        else:
            c.solid(ellipse(cx + 4, cy - 2, 86, 83), NUCLEUS, depth=36, width=2.8, edge=NUCLEUS_EDGE)
            for dx, dy, q in ((-34, -28, 16), (24, -36, 13), (38, 18, 17), (-20, 34, 15)):
                c.shape(ellipse(cx + dx, cy + dy, q, q * 0.8), mix(NUCLEUS, "#ffffff", 0.14), depth=0)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q63: cells that meet a graft -------------------------------------------
def _round_cell(c: Canvas, x: float, y: float, r: float, colour: str, words: str = "") -> None:
    c.solid(ellipse(x, y, r, r * 0.96), colour, depth=r * 0.4, shadow=5, width=3)
    c.solid(ellipse(x - r * 0.1, y + r * 0.12, r * 0.52, r * 0.48), NUCLEUS, depth=r * 0.2, width=2.4, edge=NUCLEUS_EDGE)
    if words:
        c.text(x, y - r * 0.6, words, 23)


def _mhc(c: Canvas, x: float, y: float, turn: float) -> None:
    c.solid(place(rounded(0, -7, 24, 7, 3), x, y, turn), "#c0392b", depth=4, width=2)
    c.solid(place(smooth([(22, -19), (44, -19), (44, -8), (34, 0), (44, 8), (44, 19), (22, 19)], True), x, y, turn), "#e0604a", depth=6, width=2.2)


def _receptor(c: Canvas, x: float, y: float, turn: float, colour: str = "#2f7fb0") -> None:
    c.solid(place(rounded(0, -7, 26, 7, 3), x, y, turn), colour, depth=4, width=2)
    c.solid(place(smooth([(24, -13), (40, -13), (52, 0), (40, 13), (24, 13)], True), x, y, turn), colour, depth=6, width=2.2)


def _antibody(c: Canvas, x: float, y: float, turn: float, size: float = 1.0, colour: str = "#2f8f6a") -> None:
    for wide, tone in ((11, INK), (7, colour)):
        c.line(place([(0, 30), (0, 0)], x, y, turn, size), wide * size, tone)
        for s in (-1, 1):
            c.line(place([(0, 0), (s * 22, -26)], x, y, turn, size), wide * size, tone)


def make_graft_attack(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c)
    donor = "#f3b58a"
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 206
        if part == "killer_t":                             # CD8 cell on the graft cell
            _round_cell(c, cx + 128, cy + 6, 106, donor)
            for turn, dy in ((180, 0), (152, 54), (208, -54)):
                a = math.radians(turn)
                _mhc(c, cx + 128 + 101 * math.cos(a), cy + 6 + 98 * math.sin(a), turn)
            _round_cell(c, cx - 134, cy + 6, 92, "#a9d0ef", "CD8")
            _receptor(c, cx - 44, cy + 6, 0)
            for x, y in ((cx - 20, cy + 96), (cx + 8, cy + 116), (cx - 48, cy + 112)):
                c.solid(ellipse(x, y, 9, 9), "#8a2f8f", depth=5, width=1.8)
            c.arrow([(cx + 22, cy + 106), (cx + 62, cy + 86)], 5, INK, 16)
        elif part == "helper_t":                           # CD4 cell on a presenting cell, sending signals
            shape = [(cx + 128 + (92 + (24 if k % 2 else 0)) * math.cos(math.pi * k / 8), cy + 6 + (88 + (22 if k % 2 else 0)) * math.sin(math.pi * k / 8)) for k in range(16)]
            c.solid(smooth(shape, True), "#f0d58a", depth=34, shadow=5, width=3)
            c.solid(ellipse(cx + 138, cy + 12, 44, 40), NUCLEUS, depth=16, width=2.4, edge=NUCLEUS_EDGE)
            _mhc(c, cx + 34, cy + 6, 180)
            _round_cell(c, cx - 134, cy + 6, 92, "#b9e0b4", "CD4")
            _receptor(c, cx - 44, cy + 6, 0, "#3f8f4a")
            for x, y in ((cx - 190, cy + 118), (cx - 158, cy + 138), (cx - 122, cy + 126), (cx - 90, cy + 144), (cx - 58, cy + 122)):
                c.solid([(x, y - 10), (x + 10, y), (x, y + 10), (x - 10, y)], "#e0a02e", depth=4, width=1.8)
        elif part == "plasma":                             # antibodies pour out
            c.solid(ellipse(cx - 126, cy, 118, 92), "#d3c0ea", depth=34, shadow=5, width=3)
            c.solid(ellipse(cx - 176, cy, 46, 44), NUCLEUS, depth=18, width=2.4, edge=NUCLEUS_EDGE)
            for k in range(4):
                c.line(smooth([(cx - 112 + 24 * k, cy - 54 + 5 * k), (cx - 100 + 24 * k, cy), (cx - 112 + 24 * k, cy + 54 - 5 * k)]), 6, "#8f74b8")
            for x, y, turn in ((cx + 40, cy - 80, 30), (cx + 66, cy + 8, 80), (cx + 30, cy + 96, 140), (cx + 130, cy - 104, 60), (cx + 156, cy - 14, 100), (cx + 122, cy + 82, 120), (cx + 216, cy - 66, 74), (cx + 214, cy + 54, 96)):
                _antibody(c, x, y, turn)
        else:                                              # macrophage takes in bits of dead cells
            c.solid(smooth([(cx - 190, cy - 50), (cx - 100, cy - 120), (cx + 30, cy - 116), (cx + 130, cy - 116), (cx + 176, cy - 72), (cx + 96, cy - 50), (cx + 66, cy + 6), (cx + 104, cy + 64), (cx + 190, cy + 82), (cx + 140, cy + 130), (cx + 10, cy + 124), (cx - 120, cy + 130), (cx - 206, cy + 50)], True), "#c9dba0", depth=44, shadow=5, width=3)
            c.solid(smooth([(cx - 130, cy - 30), (cx - 70, cy - 62), (cx - 26, cy - 30), (cx - 50, cy + 8), (cx - 30, cy + 44), (cx - 90, cy + 56), (cx - 136, cy + 20)], True), NUCLEUS, depth=20, width=2.4, edge=NUCLEUS_EDGE)
            for x, y, r in ((cx + 138, cy + 8, 32), (cx + 192, cy - 22, 19), (cx + 214, cy + 34, 23), (cx + 20, cy - 66, 18), (cx + 16, cy + 72, 21)):
                c.solid(smooth([(x + r * (1 + 0.16 * math.cos(3 * k)) * math.cos(k * math.pi / 4), y + r * (1 + 0.16 * math.sin(2 * k)) * math.sin(k * math.pi / 4)) for k in range(8)], True), donor, depth=r * 0.4, width=2.2)
    x = 250
    c.solid(ellipse(x, 857, 18, 17), donor, depth=8, width=2.4)
    c.text(x + 92, 857, "graft cell", 26)
    _mhc(c, x + 250, 857, 0)
    c.text(x + 352, 857, "MHC", 26)
    _antibody(c, x + 500, 855, 0, 0.6)
    c.text(x + 586, 857, "antibody", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q64: an allergy step by step -------------------------------------------
def make_allergy_steps(spec) -> Path:
    c = Canvas(1240, 860)
    c.solid(rounded(12, 12, 1228, 848, 30), "#fdf6f0", depth=0, width=2.2, edge="#c3ced9")
    c.line([(620, 40), (620, 820)], 2.4, "#d9c8b8")
    c.line([(40, 430), (1200, 430)], 2.4, "#d9c8b8")

    def dust(x, y, r=17):
        pts = [(x + r * (1.25 if k % 2 else 0.82) * math.cos(math.pi * k / 7), y + r * (1.25 if k % 2 else 0.82) * math.sin(math.pi * k / 7)) for k in range(14)]
        c.solid(pts, "#d9843a", depth=7, shadow=1.5, width=2)

    def mast(x, y, armed, spilling=False):
        c.solid(ellipse(x, y, 118, 98), "#f7c9d6", depth=36, shadow=5, width=3.2, edge="#8a4a64")
        c.solid(ellipse(x + 6, y + 6, 40, 34), NUCLEUS, depth=16, width=2.4, edge=NUCLEUS_EDGE)
        for k in range(18):
            a = 2 * math.pi * k / 18 + 0.2
            q = 0.7 if k % 2 else 0.86
            if spilling and k % 3:
                continue
            c.solid(ellipse(x + 118 * q * math.cos(a), y + 98 * q * math.sin(a), 11, 11), "#8f4fb0", depth=6, width=1.8)
        for turn in armed:
            a = math.radians(turn)
            _antibody(c, x + 146 * math.cos(a), y + 126 * math.sin(a), turn + 90, 0.86)
    # a plasma cell pours out IgE after the first meeting with the dust
    dust(110, 130)
    dust(166, 92)
    c.solid(ellipse(290, 236, 108, 84), "#d3c0ea", depth=32, shadow=5, width=3)
    c.solid(ellipse(248, 236, 42, 40), NUCLEUS, depth=16, width=2.4, edge=NUCLEUS_EDGE)
    for k in range(3):
        c.line(smooth([(312 + 24 * k, 190 + 6 * k), (322 + 24 * k, 236), (312 + 24 * k, 282 - 6 * k)]), 6, "#8f74b8")
    c.arrow([(156, 158), (196, 184)], 6, INK, 20)
    for x, y, turn in ((446, 160, 50), (470, 236, 90), (440, 316, 130), (544, 190, 70), (548, 290, 110)):
        _antibody(c, x, y, turn, 0.9)
    # IgE settles on a mast cell
    mast(930, 250, (-150, -118, -62, -30))
    for x, y, turn in ((760, 82, 20), (1090, 70, -30)):
        _antibody(c, x, y, turn, 0.86)
    c.arrow([(778, 116), (806, 144)], 6, INK, 20)
    c.arrow([(1078, 104), (1056, 132)], 6, INK, 20)
    # the dust returns and joins two IgE
    mast(316, 680, (-112, -68))
    dust(316, 494, 23)
    dust(150, 520)
    dust(486, 506)
    # granules burst and histamine leaves
    mast(880, 660, (-112, -68), True)
    dust(880, 474, 23)
    for k in range(26):
        a = -0.75 + 1.6 * ((k * 0.7549) % 1)
        r = 146 + 150 * ((k * 0.5698 + 0.3) % 1)
        c.solid(ellipse(880 + r * math.cos(a), 668 + 0.6 * r * math.sin(a), 8, 8), "#8f4fb0", depth=4, width=1.4)
    c.arrow([(1010, 780), (1100, 800)], 6, INK, 20)
    c.text(1110, 500, "histamine", 27, "#6a2f8a", italic=True)
    spots = {"make_ige": (62, 62), "arm_mast": (668, 62), "bridge": (62, 478), "release": (668, 478)}
    for i, part in enumerate(spec.parts):
        c.badge(*spots[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q68: nerve routes ------------------------------------------------------
def make_nerve_routes(spec) -> Path:
    from otk.sets._support.guard_diagrams import NERVE_ROUTES
    c = Canvas(1200, 885)
    corners = _panels(c)
    dyes = {"ACh": "#d9543f", "NE": "#2f8f8a", "E": "#e0a02e"}

    def neuron(x, y, colour):
        for k in range(7):
            a = 0.6 + 2 * math.pi * k / 7
            c.line(smooth([(x, y), (x + 26 * math.cos(a), y + 26 * math.sin(a)), (x + 42 * math.cos(a + 0.25), y + 42 * math.sin(a + 0.25))]), 6, mix(colour, "#1c2430", 0.45))
        c.solid(ellipse(x, y, 25, 24), colour, depth=12, shadow=2, width=2.4)
        c.solid(ellipse(x, y, 10, 10), NUCLEUS, depth=5, width=1.6)

    def fibre(x0, x1, y, colour, sheath):
        c.line([(x0, y), (x1, y)], 7, mix(colour, "#1c2430", 0.35))
        if sheath:
            n = max(1, round((x1 - x0) / 46))
            step = (x1 - x0) / n
            for k in range(n):
                c.solid(rounded(x0 + step * k + 3, y - 10, x0 + step * (k + 1) - 3, y + 10, 9), "#fbf3d8", depth=5, width=2)
        for s in (-1, 0, 1):
            c.line([(x1, y), (x1 + 15, y + 13 * s)], 6, mix(colour, "#1c2430", 0.35))

    def drops(x, y, name):
        for dx, dy in ((0, -17), (11, -4), (0, 8), (12, 18), (22, -14), (23, 8)):
            c.solid(ellipse(x + dx, y + dy, 5.6, 5.6), dyes[name], depth=3, width=1.3)
    for part, (px, py) in zip(spec.parts, corners):
        y, first = py + 190, {"somatic": "#f0a05a", "sympathetic": "#8fc26a", "adrenal": "#8fc26a", "parasympathetic": "#a58ad0"}[part]
        sent = NERVE_ROUTES[part]
        neuron(px + 74, y, first)
        ox = px + 510
        if part == "somatic":
            fibre(px + 102, px + 410, y, first, True)
            drops(px + 432, y, sent[0])
            c.solid(smooth([(ox, y - 116), (ox + 27, y - 40), (ox + 27, y + 40), (ox, y + 116), (ox - 27, y + 40), (ox - 27, y - 40)], True), "#cf5a50", depth=20, shadow=4, width=2.8)
            for k in range(5):
                yy = y - 60 + 30 * k
                c.line([(ox - 22 + abs(k - 2) * 3, yy), (ox + 22 - abs(k - 2) * 3, yy)], 3, "#8a2f28")
        elif part == "adrenal":
            fibre(px + 102, px + 250, y, first, True)
            drops(px + 270, y, sent[0])
            c.solid(smooth([(px + 318, y + 40), (px + 322, y - 30), (px + 360, y - 66), (px + 402, y - 30), (px + 408, y + 40), (px + 362, y + 56)], True), "#f0c878", depth=20, shadow=4, width=2.8)
            c.solid(ellipse(px + 362, y + 4, 24, 26), "#c98a4a", depth=10, width=2.2)
            c.arrow([(px + 412, y + 6), (px + 452, y + 6)], 6, INK, 20)
            tube = [(ox, y - 130), (ox, y + 130)]
            c.line(tube, 74, "#8a2a28")
            c.tube(tube, 66, "#e58a80", depth=20)
            for dy in (-94, -30, 34, 98):
                drops(ox - 12, y + dy, sent[1])
        else:
            near = part == "sympathetic"
            stop = px + (204 if near else 288)
            fibre(px + 102, stop, y, first, True)
            gx = stop + 68
            c.solid(ellipse(gx - 14, y, 62, 58), "#fbf3b0", depth=0, width=2, edge="#c9b04a")
            for dx, dy in ((-46, -14), (-38, 2), (-46, 16)):
                c.solid(ellipse(gx + dx + 6, y + dy, 5, 5), dyes[sent[0]], depth=3, width=1.3)
            second = "#5f9a8a" if near else "#7a5ab0"
            c.solid(ellipse(gx + 10, y, 19, 18), second, depth=9, width=2.2)
            c.solid(ellipse(gx + 10, y, 8, 8), NUCLEUS, depth=4, width=1.4)
            fibre(gx + 28, px + 428, y, second, False)
            for s in (-1, 0, 1):
                c.line([(stop, y), (stop + 15, y + 13 * s)], 6, mix(first, "#1c2430", 0.35))
            drops(px + 446, y, sent[1])
            heart = smooth([(ox + 6, y - 40), (ox + 42, y - 52), (ox + 52, y - 10), (ox + 34, y + 36), (ox + 6, y + 66), (ox - 24, y + 30), (ox - 34, y - 14), (ox - 22, y - 48)], True)
            c.solid(heart, "#cf4a44", depth=22, shadow=4, width=2.8)
            c.line(smooth([(ox + 4, y - 40), (ox + 14, y), (ox + 8, y + 56)]), 3, "#7a1f1c")
            for dx, colour in ((-12, "#3f6fc0"), (14, "#cf4a44")):
                c.line([(ox + dx, y - 44), (ox + dx - 3, y - 78)], 17, INK)
                c.line([(ox + dx, y - 44), (ox + dx - 3, y - 76)], 12, colour)
    for x, name, words, gap in ((150, "ACh", "acetylcholine", 122), (470, "NE", "norepinephrine", 136), (830, "E", "epinephrine", 110)):
        c.solid(ellipse(x, 857, 12, 12), dyes[name], depth=6, width=1.8)
        c.text(x + gap, 857, words, 26)
    _letters(c, corners)
    return c.save(spec.asset_id)
