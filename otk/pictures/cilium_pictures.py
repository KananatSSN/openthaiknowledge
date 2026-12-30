"""Airway cells, events in a cell, piles of protons, pollen-making cells and DNA through mitosis.

Drawn with the illustration kit from ``otk.sets._support.cilium_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.cilium_diagrams import PILES

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _mito(c, x, y, rx, ry, turn=0.0):
    """A mitochondrion cut lengthways, its inner membrane thrown into folds."""
    c.solid(place(ellipse(0, 0, rx, ry), x, y, turn), "#e8925a", depth=9, shadow=3, width=3, edge="#7a3410")
    inner = []
    folds = 5
    for k in range(folds * 8 + 1):
        t = -0.84 + 1.68 * k / (folds * 8)
        inner.append((rx * t, -ry * 0.78 * math.sqrt(1 - t * t) + ry * 0.62 * max(0.0, math.sin(math.pi * 2 * k / 8)) ** 2))
    low = [(-a, -b) for a, b in inner]
    c.solid(place(smooth([*inner, *low], True), x, y, turn), "#fbe0bc", depth=4, width=2.6, edge="#a0501c")


# ---- Q1: airway cells ----------------------------------------------------------------------------------
def make_airway_cells_cut_open(spec) -> Path:
    c = Canvas(1200, 900)
    c.solid(rounded(30, 30, 1170, 870, 24), "#eef5fa", depth=0, width=2.4, edge="#c4ccd8")
    top = 420
    for x0, x1, tone in ((60, 418, "#f4dfe4"), (424, 788, "#fbeaec"), (794, 1140, "#f4dfe4")):
        c.solid([(x0, 846), (x0, top + 16), (x0 + 16, top), (x1 - 16, top), (x1, top + 16), (x1, 846)], tone, depth=10, width=4, edge="#9a5a6a")
    for k in range(150):
        a, b = 76 + 1050 * (k * 0.7549 % 1), top + 34 + 380 * (k * 0.5698 % 1)
        c.shape(ellipse(a, b, 3, 3), "#c890a0", depth=0)
    # still fingers and waving hairs share the free surface
    for x in [84 + 36 * k for k in range(30)]:
        if abs(x - 421) < 22 or abs(x - 791) < 22 or x > 1118:
            continue
        c.tube([(x + 18, top + 4), (x + 18, top - 46)], 13, "#f0c0c8", depth=5)
        c.line([(x + 18, top + 22), (x + 18, top - 42)], 2.4, "#a04a5c")
    for k, x in enumerate((118, 214, 310, 482, 590, 700, 852, 950, 1050)):
        lean = 30 * math.sin(k * 0.9)
        path = smooth([(x, top + 6), (x + lean * 0.15, top - 110), (x + lean * 0.6, top - 220), (x + lean * 1.5, top - 318)])
        c.line(path, 41, "#8a4a5a")
        c.line(path, 35, "#fbe4e6")
        for off in (-10, 0, 10):
            c.line([(a + off, b + (14 if off else 6)) for a, b in path], 4, "#3a6ab0")
        c.solid(rounded(x - 17, top + 6, x + 17, top + 46, 6), "#3a6ab0", depth=5, width=2.4, edge="#1c3560")
    for x in (421, 791):
        c.solid(rounded(x - 13, top + 14, x + 13, top + 78, 9), "#4a9a5a", depth=6, width=2.8, edge="#1c4a26")
        for y in (30, 46, 62):
            c.line([(x - 12, top + y), (x + 12, top + y)], 3, "#1c4a26")
    for x, y, turn in ((170, 540, 12), (300, 520, -18), (520, 530, 10), (664, 548, -14), (890, 526, 16), (1036, 546, -10)):
        _mito(c, x, y, 58, 27, turn)
    for x in (238, 606, 966):
        c.solid(ellipse(x, 728, 112, 80), "#8a78c0", depth=16, shadow=3, width=3.6, edge="#3a2c6a")
        c.solid(ellipse(x + 26, 716, 26, 24), "#5a4896", depth=7, width=2, edge="#2c2058")
    tips = {"cilium": ((704, 230), (830, 74)), "seal": ((791, top + 46), (846, 640)), "power": ((520, 536), (440, 664)), "stub": ((642, top - 34), (640, 74))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q2: four events ---------------------------------------------------------------------------------------
def make_four_events_in_a_cell(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#e8f1f8")

    def membrane(px, py, dip=None):
        """Cell surface across the panel; ``dip`` bends it: +1 inward pocket, -1 bag opening outward."""
        pts = [(px + 8, py + 140), (px + 180, py + 132)]
        if dip:
            pts += [(px + 256, py + 136), (px + 268, py + 170), (px + 240, py + 216), (px + 290, py + 262), (px + 340, py + 216), (px + 312, py + 170), (px + 324, py + 136)]
        pts += [(px + 420, py + 132), (px + 568, py + 142)]
        path = smooth(pts)
        c.shape([*path, (px + 566, py + 360), (px + 552, py + 386), (px + 24, py + 386), (px + 10, py + 360)], "#fdeee2", depth=0)
        c.line(path, 13, "#7a4a24")
        c.line(path, 7, "#e0a870")
    for part, (px, py) in zip(spec.parts, corners):
        if part in ("swallow", "release"):
            membrane(px, py, True)
            inside = "#5a9a4a" if part == "swallow" else "#8c5bb0"
            spots = [(276, 214), (300, 206), (292, 232), (312, 224), (272, 190)]
            if part == "swallow":
                spots += [(250, 82), (292, 62), (330, 92), (288, 112), (292, 160)]
                c.arrow([(px + 402, py + 60), (px + 402, py + 236)], 8, INK, 26)
                c.solid(ellipse(px + 150, py + 300, 46, 46), "#e8f1f8", depth=4, width=6, edge="#a87440")
                bag = [(134, 288), (164, 290), (148, 314), (170, 314), (130, 312)]
            else:
                spots += [(290, 160), (262, 108), (306, 92), (338, 112), (286, 64), (330, 60)]
                c.arrow([(px + 402, py + 236), (px + 402, py + 60)], 8, INK, 26)
                c.solid(ellipse(px + 150, py + 300, 46, 46), "#e8f1f8", depth=4, width=6, edge="#a87440")
                bag = [(134, 288), (164, 290), (148, 314), (170, 314), (130, 312)]
            for a, b in spots + bag:
                c.solid(ellipse(px + a, py + b, 9, 9), inside, depth=4, width=1.8, edge=_dark(inside))
        elif part == "bud":
            c.shape(rounded(px + 6, py + 6, px + 570, py + 385, 20), "#fdeee2", depth=0)
            for k in range(5):
                y = py + 112 + 46 * k
                w = (112, 138, 150, 138, 112)[k]
                x = px + 214
                path = smooth([(x - w, y + 20), (x - w * 0.5, y + 2), (x, y - 4), (x + w * 0.5, y + 2), (x + w, y + 20)])
                c.line(path, 31, "#8a5a10")
                c.line(path, 25, "#f0c050")
                c.line(path, 9, "#fbe4a0")
            for x, y, r in ((398, 210, 31), (468, 276, 38)):
                c.solid(ellipse(px + x, py + y, r, r), "#e87a8a", depth=8, shadow=2, width=5, edge="#8a2a3c")
                for k in range(6):
                    a = k * 1.05
                    c.solid(place([(-8, -6), (8, 0), (-8, 6)], px + x + (r - 15) * math.cos(a) * 0.9, py + y + (r - 15) * math.sin(a) * 0.9, 50 * k), "#5a1424", depth=1, width=1, edge="#3a0a14")
            c.arrow([(px + 392, py + 134), (px + 482, py + 200)], 7, INK, 23)
        else:
            c.shape(rounded(px + 6, py + 6, px + 570, py + 385, 20), "#fdeee2", depth=0)
            c.solid(ellipse(px + 310, py + 196, 214, 164), "#ded6f0", depth=12, shadow=4, width=6, edge="#5a4896")
            xs = [px + 124 + 6 * k for k in range(63)]
            for s, tone in ((1, "#4a78c0"), (-1, "#d0603a")):
                c.line([(x, py + 176 + s * 26 * math.sin((x - px) / 26) * (0.35 if abs(x - px - 310) < 60 else 1) + (s * 24 if abs(x - px - 310) < 60 else 0)) for x in xs], 9, tone)
            c.solid(blob(px + 310, py + 176, 74, 62, 0.06, 3), mix("#7ab88a", "#ffffff", 0.1), depth=12, width=3, edge="#2a5a38")
            path = smooth([(px + 300, py + 200), (px + 284, py + 262), (px + 334, py + 290), (px + 392, py + 262), (px + 440, py + 280)])
            c.line(path, 9, "#2a8a4a")
            for k in range(8, len(path), 6):
                x, y = path[k]
                c.line([(x, y), (x + 3, y - 15)], 4, "#2a8a4a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q6: piles of protons --------------------------------------------------------------------------------------
def make_four_proton_piles(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fdeee2")
    crowd = {5: 16, 7: 4}
    for part, (px, py) in zip(spec.parts, corners):
        gap, matrix, open_ = PILES[part]
        c.solid(rounded(px + 24, py + 86, px + 552, py + 374, 130), "#f0b078", depth=8, shadow=4, width=6, edge="#7a3410")
        c.shape(rounded(px + 34, py + 96, px + 542, py + 364, 120), "#fbe2c4", depth=0)
        c.solid(rounded(px + 100, py + 160, px + 476, py + 306, 66), "#fdf8d8", depth=4, width=13, edge="#c06a30")
        # the ATP-making channel sits in the lower stretch of the inner membrane
        x, y = px + 288, py + 306
        c.solid(rounded(x - 21, y - 21, x + 21, y + 21, 9), "#4a8ad0", depth=6, width=2.6, edge="#1c3f6a")
        c.solid(rounded(x - 9, y - 52, x + 9, y - 16, 5), "#4a8ad0", depth=4, width=2.4, edge="#1c3f6a")
        c.solid(blob(x, y - 68, 40, 27, 0.05, 2), "#6aa8e8", depth=9, width=2.8, edge="#1c3f6a")
        if not open_:
            c.solid(rounded(x - 31, y + 12, x + 31, y + 33, 9), "#3a3f48", depth=6, width=2.4, edge="#14181e")
        ring = []
        for k in range(crowd[gap]):
            t = (k + 0.5) / crowd[gap]
            along = 2 * math.pi * t + 0.18
            ring.append((px + 288 + 222 * math.copysign(abs(math.cos(along)) ** 0.75, math.cos(along)), py + 232 + 102 * math.copysign(abs(math.sin(along)) ** 0.7, math.sin(along))))
        inner = [(px + 140 + 42 * (k % 8), py + 189 + 28 * (k // 8)) for k in range(16)] if matrix == 5 else [(px + 150, py + 206), (px + 212, py + 262), (px + 380, py + 210), (px + 432, py + 256)]
        inner = [(a, b) for a, b in inner if not (abs(a - x) < 54 and b > y - 105)]
        while matrix == 5 and len(inner) < 16:
            k = 16 - len(inner)
            inner.append((px + 140 + 42 * (k - 1) if k <= 3 else px + 392 + 42 * (k - 4), py + 262))
        for a, b in ring + inner:
            if abs(a - x) < 34 and b > y:
                a += 46 if a >= x else -46
            c.solid(ellipse(a, b, 12, 12), "#e8404a", depth=4, width=1.8, edge="#6a1018")
            c.line([(a - 5.5, b), (a + 5.5, b)], 2.6, "#ffffff")
            c.line([(a, b - 5.5), (a, b + 5.5)], 2.6, "#ffffff")
    c.solid(ellipse(150, 857, 13, 13), "#e8404a", depth=4, width=1.8, edge="#6a1018")
    c.line([(144, 857), (156, 857)], 2.8, "#ffffff")
    c.line([(150, 851), (150, 863)], 2.8, "#ffffff")
    c.text(196, 857, "H+", 25)
    c.solid(blob(420, 848, 27, 16, 0.05, 2), "#6aa8e8", depth=6, width=2.4, edge="#1c3f6a")
    c.solid(rounded(413, 860, 427, 877, 4), "#4a8ad0", depth=3, width=2, edge="#1c3f6a")
    c.text(560, 857, "ATP synthase", 25)
    c.solid(rounded(806, 847, 862, 867, 8), "#3a3f48", depth=5, width=2.2, edge="#14181e")
    c.text(938, 857, "blocker", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q7: cells that make pollen ---------------------------------------------------------------------------------
def make_cells_that_make_pollen(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7f5ee")
    pink, blue = "#d0506a", "#4a78c0"
    wall, body = "#d8c890", "#e4ecc4"

    def arm(x, y, tall, tone, turn, bend=0.0):
        path = place(smooth([(bend, -tall / 2), (0, -tall / 6), (0, tall / 6), (bend, tall / 2)]), x, y, turn)
        c.line(path, 17, _dark(tone))
        c.line(path, 12, tone)

    def cross(x, y, tall, tone, turn=0.0):
        """One chromosome of two chromatids joined in the middle."""
        for s in (-1, 1):
            arm(*place([(s * 8, 0)], x, y, turn)[0], tall, tone, turn, s * 11)
        c.solid(ellipse(x, y, 7, 7), "#f8e070", depth=2, width=1.6, edge="#7a6010")
    for part, (px, py) in zip(spec.parts, corners):
        x, y = px + 310, py + 198
        if part in ("pairs", "apart"):
            c.solid(ellipse(x, y, 226, 172), wall, depth=10, shadow=5, width=3.4, edge="#7a6a30")
            c.solid(ellipse(x, y, 206, 153), body, depth=9, width=2.8, edge="#6a7a3a")
            for off in (-104, -62, -20, 20, 62, 104):
                c.line(smooth([(x - 180, y), (x - 90, y + off * 0.86), (x, y + off * 1.06), (x + 90, y + off * 0.86), (x + 180, y)]), 2.2, "#9aa078")
            gap = 25 if part == "pairs" else 112
            for row, tall in ((-52, 78), (52, 54)):
                for s, tone in ((-1, pink), (1, blue)):
                    if row > 0:
                        s = -s
                    cross(x + s * gap, y + row, tall, tone)
        elif part == "second":
            c.solid(ellipse(x, y, 226, 172), wall, depth=10, shadow=5, width=3.4, edge="#7a6a30")
            for s in (-1, 1):
                half = [(x + s * (13 + 190 * math.cos(math.radians(a))), y + 151 * math.sin(math.radians(a))) for a in range(-86, 87, 4)]
                c.solid(half, body, depth=8, width=2.8, edge="#6a7a3a")
                for off in (-58, -20, 20, 58):
                    c.line(smooth([(x + s * 104, y - 128), (x + s * (104 + off * 0.9), y - 56), (x + s * (104 + off), y), (x + s * (104 + off * 0.9), y + 56), (x + s * 104, y + 128)]), 2.2, "#9aa078")
                cross(x + s * 70, y, 62, pink if s < 0 else blue, 90)
                cross(x + s * 142, y, 42, blue if s < 0 else pink, 90)
        else:
            c.solid(ellipse(x, y, 226, 172), wall, depth=10, shadow=5, width=3.4, edge="#7a6a30")
            for sx in (-1, 1):
                for sy in (-1, 1):
                    c.solid(ellipse(x + sx * 92, y + sy * 72, 82, 62), body, depth=9, width=2.8, edge="#6a7a3a")
                    c.solid(ellipse(x + sx * 92, y + sy * 72, 32, 28), "#a090d0", depth=8, width=2.6, edge="#4a3a80")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q8: DNA in one cell -------------------------------------------------------------------------------------------
def make_dna_line_through_mitosis(spec) -> Path:
    c = Canvas(1200, 800)
    c.solid(rounded(30, 30, 1170, 770, 22), "#fbfcfd", depth=0, width=2.4, edge="#c4ccd8")
    x0, x1, low, high = 170, 1110, 540, 250
    zones = (("growing", x0, 400), ("copying", 400, 610), ("ready", 610, 740), ("dividing", 740, 920), ("after", 920, x1))
    for k, (name, a, b) in enumerate(zones):
        c.shape([(a, 150), (b, 150), (b, 690), (a, 690)], ("#eef4fa", "#f7f1e2")[k % 2], depth=0)
        c.text((a + b) / 2, 120, name, 25)
    for y, word in ((690, "0"), (low, "1x"), (high, "2x")):
        c.line([(x0, y), (x1, y)], 2, "#b8c2ce")
        c.text(136, y, word, 27)
    c.line([(x0, 150), (x0, 690), (x1, 690)], 4.4, INK)
    c.text(640, 732, "time", 27)
    c.text(172, 76, "DNA in one cell", 27)
    c.line([(x0, low), (400, low), (610, high), (920, high), (920, low), (x1, low)], 9, "#c0303c")
    tips = {"young": ((280, low), (280, 624)), "copying": ((505, (low + high) / 2), (580, 480)), "parting": ((852, high), (852, 340)), "daughter": ((986, low), (986, 624))}
    # small cells above the line help to read the stages
    c.solid(ellipse(280, 440, 48, 48), "#fdeee2", depth=8, shadow=2, width=2.8, edge="#a87440")
    c.solid(ellipse(280, 440, 24, 24), "#a090d0", depth=6, width=2, edge="#4a3a80")
    c.solid(ellipse(830, 190, 74, 36), "#fdeee2", depth=8, shadow=2, width=2.8, edge="#a87440")
    for s in (-1, 1):
        for y in (-13, 0, 13):
            c.line([(830 + s * 26, 190 + y * 0.8), (830 + s * 40, 190 + y * 0.35), (830 + s * 26, 190 + y * 0.8 + 1)], 6, "#4a3a80")
        c.solid(ellipse(1022 + s * 38, 440, 36, 36), "#fdeee2", depth=7, shadow=2, width=2.8, edge="#a87440")
        c.solid(ellipse(1022 + s * 38, 440, 17, 17), "#a090d0", depth=5, width=2, edge="#4a3a80")
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)
