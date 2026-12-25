"""Kidney, acid-base and cold-response plates, drawn with the illustration kit.

The specs are in ``otk.sets._support.homeostasis_diagrams``. Every picture is original.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.homeostasis_diagrams import BLOOD_POINTS, BUFFER_SLOPE, NORMAL, carbonate

from .illustration import INK, Canvas, Point, ellipse, mix, place, rounded, smooth
from .physiology_pictures import RED_CELL

FLOW = "#54606e"
ARTERY = "#cf4a44"
VEIN = "#5b7fc4"
WALL = "#e3bd74"
FLUID = "#fbf0cf"


def _knot(c: Canvas, x: float, y: float, size: float) -> None:
    """The ball of capillaries: loops of one vessel over each other."""
    for k in range(7):
        a = 2 * math.pi * k / 7
        px, py = x + 0.42 * size * math.cos(a), y + 0.42 * size * math.sin(a)
        loop = ellipse(px, py, 0.46 * size, 0.30 * size, math.degrees(a))
        c.tube([*loop, loop[0]], 0.23 * size, mix(ARTERY, "#ffffff", 0.06 * (k % 3)), depth=0.16 * size)
    c.solid(ellipse(x, y, 0.24 * size, 0.24 * size), ARTERY, depth=0.2 * size, width=1.6)


def _way(c: Canvas, path: list[Point], width: float, head: float) -> None:
    """A green arrow, cased in white up to its head."""
    (ax, ay), (bx, by) = path[-2:]
    back = head / math.hypot(bx - ax, by - ay)
    c.line([*path[:-1], (bx - (bx - ax) * back, by - (by - ay) * back)], width + 9, "#ffffff", 0.8)
    c.arrow(path, width, "#23633a", head)


# ---- Q61: how urine is made -------------------------------------------------

def make_urine_steps(spec) -> Path:
    """One tubule pulled straight beside its blood vessel, with four numbered arrows."""
    c = Canvas(1200, 720)
    c.solid(ellipse(278, 236, 162, 150), WALL, depth=26, shadow=6, edge="#94703a", width=3)
    c.solid(rounded(380, 172, 1110, 300, 20), WALL, depth=26, shadow=6, edge="#94703a", width=3)
    for k in range(9):                      # the cells of the wall
        for y in (188, 284):
            c.shape(ellipse(470 + 74 * k, y, 9, 6), "#a9804a", depth=4)
    c.shape(ellipse(278, 236, 134, 122), FLUID, depth=0)
    c.shape(rounded(370, 204, 1111, 268, 2), FLUID, depth=0)
    vessel = smooth([(232, 270), (150, 356), (180, 490), (330, 556), (600, 560), (900, 560), (1150, 560)])
    c.line(vessel, 74, "#93393a")
    c.tube(vessel, 64, "#d9706a", depth=30)
    c.line([(50, 190), (216, 218)], 70, "#93393a")
    c.tube([(50, 190), (216, 218)], 60, ARTERY, depth=28)
    _knot(c, 270, 234, 104)
    ways = {"filtration": ([(330, 236), (486, 236)], (430, 130)),
            "reabsorption": ([(630, 246), (630, 536)], (706, 410)),
            "secretion": ([(890, 552), (890, 254)], (966, 410)),
            "excretion": ([(1050, 236), (1184, 236)], (1140, 130))}
    for i, part in enumerate(spec.parts):
        path, at = ways[part]
        _way(c, path, 12, 44)
        c.badge(*at, str(i + 1), 33)
    c.text(770, 236, "Tubule", 27, "#7a5a28")
    c.text(480, 560, "Blood", 29, "#ffffff")
    return c.save(spec.asset_id)


# ---- Q62: the nephron -------------------------------------------------------

def make_nephron(spec) -> Path:
    c = Canvas(1200, 920)
    c.shape(rounded(14, 14, 1186, 906, 34), "#f8e3d6", depth=0)
    corner = [(1152 + 34 * math.cos(a), 872 + 34 * math.sin(a)) for a in (0, 0.4, 0.8, 1.2, 1.57)]
    c.shape([*smooth([(14, 480), (300, 472), (600, 486), (900, 474), (1186, 482)]), *corner,
             *((1200 - x, y) for x, y in reversed(corner))], "#efc6b3", depth=0)
    c.line(smooth([(14, 480), (300, 472), (600, 486), (900, 474), (1186, 482)]), 3, "#cf9a83", 0.9)
    c.text(116, 58, "Cortex", 28, "#94523a")
    c.text(124, 860, "Medulla", 28, "#94523a")

    def tubule(path, width, colour):
        c.line(path, width + 6, mix(colour, "#3a2a1c", 0.5))
        c.tube(path, width, colour, depth=width * 0.6)
    c.line([(44, 294), (176, 268)], 40, "#93393a")
    c.tube([(44, 294), (176, 268)], 33, ARTERY)
    c.line(smooth([(196, 300), (150, 350), (90, 384), (44, 396)]), 34, "#93393a")
    c.tube(smooth([(196, 300), (150, 350), (90, 384), (44, 396)]), 27, "#d9706a")
    tubule(smooth([(742, 470), (742, 390), (712, 320), (716, 220), (766, 156), (820, 200), (832, 300),
                   (880, 350), (924, 290), (926, 200), (970, 166), (1010, 176)]), 36, "#7db36a")
    tubule([(1010, 96), (1010, 866)], 58, "#a88cc4")
    tubule(smooth([(610, 440), (610, 600), (610, 770), (640, 836), (676, 846), (712, 836), (742, 770), (742, 600),
                   (742, 440)]), 25, "#5da3b8")
    tubule(smooth([(350, 236), (404, 220), (430, 130), (490, 130), (486, 230), (440, 300), (500, 350), (546, 290),
                   (550, 190), (612, 180), (634, 270), (610, 370), (610, 460)]), 42, "#e0a94a")
    c.solid(ellipse(262, 244, 118, 108), "#e0a94a", depth=22, shadow=5, edge="#86602a", width=3)
    c.shape(ellipse(262, 244, 98, 88), FLUID, depth=0)
    c.tube([(148, 274), (212, 256)], 31, ARTERY)
    c.tube([(222, 280), (178, 318)], 26, "#d9706a")
    _knot(c, 258, 240, 78)
    c.arrow([(1010, 750), (1010, 850)], 7, "#ffffff", 30)
    places = {"glomerulus": ((250, 206), (262, 70)), "proximal": ((436, 216), (340, 420)),
              "loop": ((610, 700), (470, 700)), "distal": ((824, 240), (880, 78))}
    for i, part in enumerate(spec.parts):
        tip, at = places[part]
        c.label(tip, at, str(i + 1))
    return c.save(spec.asset_id)


# ---- Q63: keeping the pH of blood -------------------------------------------

def _kidney(c: Canvas, x: float, y: float, size: float) -> None:
    """A kidney cut open, its hollow to the left."""
    def at(points):
        return smooth(place(points, x, y, 0, size), True)
    c.tube(smooth([(x - 26 * size, y + 6 * size), (x - 62 * size, y + 30 * size), (x - 70 * size, y + 120 * size)]),
           17 * size, "#ecd08a")
    c.solid(at([(-38, -62), (6, -92), (58, -66), (76, 0), (58, 68), (6, 92), (-38, 62), (-20, 22), (-34, 0),
                (-20, -22)]), "#a8483f", depth=26 * size, shadow=5, edge="#6e2a24", width=3)
    c.shape(at([(-26, -46), (6, -72), (44, -50), (58, 0), (44, 52), (6, 72), (-26, 46), (-6, 20), (-16, 0),
                (-6, -20)]), "#dc9384", depth=14 * size)
    for a in (-66, -33, 0, 33, 66):
        wedge = [(12, -4), (46, -15), (52, 0), (46, 15), (12, 4)]
        c.solid(place(wedge, x - 6 * size, y + 0.2 * a * size, a, size), "#b85a4c", depth=8 * size, width=1.4)
    c.shape(at([(-30, -8), (-4, -34), (8, -8), (8, 10), (-4, 34), (-30, 10)]), "#ecd08a", depth=9 * size)


def make_buffer_map(spec) -> Path:
    """CO2, carbonic acid and hydrogencarbonate in blood, with the lungs and a kidney at the two ends."""
    c = Canvas(1200, 940)
    c.solid(rounded(14, 356, 1186, 532, 40), "#c4524c", depth=22, shadow=6, edge="#8b2f2d", width=3)
    c.shape(rounded(32, 376, 1168, 512, 26), "#fbdcd4", depth=0)
    c.solid(ellipse(440, 444, 84, 58), mix(RED_CELL, "#ffffff", 0.25), depth=26, width=2)
    y = 444
    for x, words in ((150, "CO₂"), (218, "+"), (284, "H₂O"), (610, "H₂CO₃"), (830, "H⁺"),
                     (900, "+"), (1010, "HCO₃⁻")):
        c.text(x, y, words, 38)
    for x, half in ((440, 52), (730, 44)):
        for side in (-1, 1):
            c.arrow([(x - side * half, y + side * 9), (x + side * half, y + side * 9)], 5,
                    "#ffffff" if x == 440 else FLOW, 22)
    for side in (-1, 1):
        c.solid(smooth([(150 + side * 1.55 * px, 158 + 1.45 * py) for px, py in
                        ((16, -62), (46, -70), (82, -20), (88, 52), (76, 70), (30, 54), (14, 16))], True),
                "#eb9aa8", depth=34, shadow=5, edge="#b3566e", width=3)
    c.tube([(150, 20), (150, 110)], 24, "#e6b9a6")
    for side in (-1, 1):
        c.tube(smooth([(150, 104), (150 + side * 34, 136), (150 + side * 76, 166)]), 15, "#e6b9a6")
        for px, py in ((58, 196), (96, 190), (84, 130)):
            c.tube([(150 + side * 60, 154), (150 + side * px, py)], 7, "#e6b9a6")
    _kidney(c, 930, 738, 1.45)
    ways = {"breath": ([(150, 412), (150, 282)], (232, 316)), "enzyme": (None, (440, 306)),
            "acid_out": ([(826, 474), (858, 634)], (770, 582)),
            "base_back": ([(990, 634), (1010, 476)], (1076, 582))}
    for i, part in enumerate(spec.parts):
        path, at = ways[part]
        if path:
            _way(c, path, 10, 38)
            c.badge(*at, str(i + 1), 33)
        else:
            c.label((440, 402), at, str(i + 1))
    c.text(348, 110, "Lungs", 27)
    c.text(1120, 760, "Kidney", 27)
    c.text(120, 562, "Blood", 27, "#8b2f2d")
    return c.save(spec.asset_id)


# ---- Q64: answering the cold ------------------------------------------------

def _half_brain(c: Canvas, x: float, y: float, size: float) -> None:
    def at(points, closed=True):
        return smooth(place(points, x, y, 0, size), closed)
    c.tube(at([(12, 20), (24, 60), (20, 104)], False), 20 * size, "#e3a298")
    c.solid(at([(30, 34), (70, 26), (80, 48), (52, 64), (28, 54)]), "#d98d84", depth=12 * size)
    c.solid(at([(-84, 8), (-72, -40), (-22, -64), (36, -60), (82, -26), (88, 18), (44, 36), (0, 30), (-50, 36)]),
            "#eab0a6", depth=28 * size, shadow=5, edge="#a8655c", width=3)
    for fold in ([(-64, -6), (-42, -24), (-28, -4), (-48, 14)], [(-28, -50), (-10, -30), (-20, -8), (2, 2)],
                 [(12, -54), (24, -32), (46, -34), (60, -16)], [(20, 10), (38, -4), (52, 6), (72, 0)]):
        c.line(at(fold, False), 3.4 * size, "#a8655c", 0.85)
    c.solid(at([(-26, 18), (-4, 6), (14, 18), (2, 38), (-14, 40)]), "#c97f6a", depth=8 * size, width=1.6)
    c.line(at([(-12, 38), (-16, 54)], False), 6 * size, "#c97f6a")


def make_cold_response(spec) -> Path:
    """Brain, pituitary, thyroid, adrenal gland and a nerve in brown fat."""
    c = Canvas(1200, 930)
    trunk = "#dba93a"
    # Nerves from the brain stem down the cord, to the fat and the adrenal gland.
    cord = smooth([(339, 378), (356, 440), (430, 520), (510, 640), (530, 850)])
    c.line(cord, 42, "#b98a3a")
    c.tube(cord, 34, "#f1d58e")

    def nerve(path):
        c.line(smooth(path), 15, mix(trunk, "#3a2a1c", 0.4))
        c.tube(smooth(path), 10, trunk)
    nerve([(522, 680), (640, 700), (760, 640), (884, 606)])
    _half_brain(c, 300, 170, 1.9)
    c.solid(ellipse(268, 286, 24, 20), "#8c6bb8", depth=12, shadow=3)
    # The thyroid lies across the windpipe.
    c.solid(rounded(166, 530, 266, 866, 20), "#f0dcc8", depth=26, edge="#b79a7c")
    for k in range(7):
        c.tube([(176, 566 + 44 * k), (256, 566 + 44 * k)], 15, "#dcbfa3")
    c.solid(rounded(184, 660, 248, 716, 18), "#b5483f", depth=14)
    for side in (-1, 1):
        c.solid(smooth([(216 + side * px, 676 + py) for px, py in
                        ((26, -20), (40, -92), (70, -104), (92, -44), (86, 34), (58, 62), (30, 38))], True),
                "#b5483f", depth=26, shadow=5, edge="#742722", width=3)
        for px, py in ((58, -60), (68, -20), (56, 16), (46, -30)):
            c.shape(ellipse(216 + side * px, 676 + py, 7, 6), "#d9857a", depth=4)
    c.arrow([(258, 322), (226, 540)], 7, FLOW, 28)
    # Brown fat: many small droplets and many mitochondria.
    for x, y in ((874, 150), (1022, 164), (836, 290), (972, 312), (1084, 292)):
        c.solid(ellipse(x, y, 88, 78), "#d9a066", depth=26, shadow=4, edge="#85552a", width=3)
        for k in range(11):
            a, r = 2.4 * k + x, 17.5 * math.sqrt(k + 0.6)
            px, py = x + r * math.cos(a), y + 0.88 * r * math.sin(a)
            if k % 3 == 2:
                c.solid(ellipse(px, py, 14, 7, 50 * k), "#b5473a", depth=5, width=1.4)
            else:
                c.shape(ellipse(px, py, 11, 11), "#fdf0c4", depth=7)
    nerve([(476, 580), (580, 480), (690, 330), (806, 236)])
    c.solid(ellipse(812, 230, 21, 17, -36), trunk, depth=10, shadow=2)
    c.text(980, 432, "Brown fat", 27)
    _kidney(c, 960, 726, 1.35)
    c.solid(smooth([(862, 622), (890, 566), (946, 548), (1004, 578), (1026, 628), (960, 604)], True), "#e8b64c",
            depth=16, shadow=4, edge="#8f6a1e", width=3)
    c.shape(smooth([(888, 604), (908, 580), (946, 568), (984, 588), (1000, 608), (950, 590)], True), "#a5563a", depth=6)
    c.text(1128, 780, "Kidney", 27)
    places = {"pituitary": ((268, 288), (110, 330)), "thyroid": ((140, 662), (60, 560)),
              "adrenal": ((946, 578), (1110, 540)), "nerve": ((812, 230), (700, 160))}
    for i, part in enumerate(spec.parts):
        tip, at = places[part]
        c.label(tip, at, str(i + 1))
    return c.save(spec.asset_id)


# ---- Q65: pH and hydrogencarbonate ------------------------------------------

def make_blood_acid_base(spec) -> Path:
    """Lines of equal CO2, the normal point, and four numbered blood samples."""
    c = Canvas(1200, 800)
    x0, x1, top, foot = 140, 1130, 70, 690
    low, high, most = 7.0, 7.8, 50.0

    def at(ph: float, base: float) -> Point:
        return x0 + (x1 - x0) * (ph - low) / (high - low), foot - (foot - top) * base / most
    c.shape([(at(7.35, 0)[0], top), (at(7.45, 0)[0], top), (at(7.45, 0)[0], foot), (at(7.35, 0)[0], foot)],
            "#d5ecd2", depth=0)
    for k in range(9):
        x = at(7.0 + 0.1 * k, 0)[0]
        c.line([(x, top), (x, foot)], 1.4, "#cfd8e1")
        c.text(x, foot + 32, f"{7.0 + 0.1 * k:.1f}", 26)
    for base in range(0, 51, 10):
        y = at(7, base)[1]
        c.line([(x0, y), (x1, y)], 1.4, "#cfd8e1")
        c.text(x0 - 38, y, str(base), 26)
    for co2, colour in ((20, "#4f8fc0"), (40, "#3f8f5a"), (80, "#c9762b")):
        path = [at(7 + 0.01 * k, carbonate(7 + 0.01 * k, co2)) for k in range(81)
                if carbonate(7 + 0.01 * k, co2) <= most]
        c.line(path, 6, colour)
        x, y = path[-1]
        if co2 == 20:
            c.text(x - 74, y - 34, "CO₂ 20", 26, colour)
        else:
            c.text(x + 4, top - 26, f"CO₂ {co2}" + (" mmHg" if co2 == 40 else ""), 26, colour)
    line = [at(ph, NORMAL[1] - BUFFER_SLOPE * (ph - NORMAL[0])) for ph in (7.04, 7.76)]
    for k in range(0, 40, 2):
        a, b = ([line[0][n] + (line[1][n] - line[0][n]) * s / 40 for n in (0, 1)] for s in (k, k + 1))
        c.line([tuple(a), tuple(b)], 3.4, "#7d8a99")
    c.arrow([(x0, foot), (x0, 44)], 4, INK, 24)
    c.arrow([(x0 - 2, foot), (x1 + 40, foot)], 4, INK, 24)
    c.text(x0 + 24, 24, "HCO₃⁻ (mmol/L)", 27)
    c.text((x0 + x1) / 2, foot + 76, "pH", 28)
    x, y = at(*NORMAL)
    c.solid(ellipse(x, y, 13, 13), "#3f8f5a", depth=8, shadow=3)
    c.text(x + 6, y + 64, "Normal", 26, "#23633a")
    away = {"respiratory_acidosis": (-44, 58), "respiratory_alkalosis": (52, 60),
            "metabolic_acidosis": (-58, -52), "metabolic_alkalosis": (74, 40)}
    for i, part in enumerate(spec.parts):
        x, y = at(*BLOOD_POINTS[part])
        c.label((x, y), (x + away[part][0], y + away[part][1]), str(i + 1))
        c.solid(ellipse(x, y, 12, 12), "#b3263a", depth=8)
    return c.save(spec.asset_id)
