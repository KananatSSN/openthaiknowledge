"""Digestion inside a cell, the way of a sugar coat, carriers, an electron chain and enzyme jobs.

Drawn with the illustration kit from ``otk.sets._support.lysosome_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.lysosome_diagrams import STAGES

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _membrane(c, path, tone="#f0c86a", edge="#8a6410"):
    """Two rows of heads with tails between, along ``path`` (evenly spaced points)."""
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        size = math.hypot(x1 - x0, y1 - y0) or 1
        u, v = -(y1 - y0) / size, (x1 - x0) / size
        for s in (-1, 1):
            c.line([(x0 + 24 * s * u, y0 + 24 * s * v), (x0 + 3 * s * u, y0 + 3 * s * v)], 2.4, edge)
            c.solid(ellipse(x0 + 28 * s * u, y0 + 28 * s * v, 8, 8), tone, depth=2, width=1.6, edge=edge)


def _golgi(c, x, y, k=1.0, turn=0.0):
    """A stack of curved sacs with small bubbles at the rims."""
    tone, edge = "#f0a84a", "#7a4408"
    for j in range(5):
        long = (92, 104, 100, 88, 70)[j]
        arc = place(smooth([(-long, 13), (-long * 0.5, -5), (0, -11), (long * 0.5, -5), (long, 13)]), x, y, turn, k)
        off = place([(0, (j - 2) * 25)], 0, 0, turn, k)[0]
        arc = [(a + off[0], b + off[1]) for a, b in arc]
        c.line(arc, 19 * k, edge)
        c.line(arc, 12 * k, mix(tone, "#ffffff", 0.09 * j))
    for a, b in ((-122, -30), (124, -14), (-114, 34), (112, 46)):
        q = place([(a, b)], x, y, turn, k)[0]
        c.solid(ellipse(*q, 11 * k, 11 * k), tone, depth=4, shadow=1, width=2.2, edge=edge)


def _mitochondrion(c, x, y, k=1.0, turn=0.0):
    c.solid(place(ellipse(0, 0, 88, 43), x, y, turn, k), "#e0705a", depth=13 * k, shadow=3, width=3.2, edge="#6a1f14")
    c.solid(place(ellipse(0, 0, 75, 32), x, y, turn, k), "#fbd4c0", depth=3, width=2.2, edge="#6a1f14")
    for j in range(6):
        c.line(place([(-55 + 22 * j, -27 if j % 2 else 27), (-55 + 22 * j, 12 if j % 2 else -12)], x, y, turn, k), 8 * k, "#c0503a")


# ---- Q1: digestion inside an animal cell -----------------------------------------------------
def make_inside_digestion_route(spec) -> Path:
    c = Canvas(1200, 800)
    c.solid(smooth([(170, 330), (230, 160), (400, 82), (640, 62), (860, 90), (1010, 220), (1030, 430), (950, 640), (740, 734), (480, 738), (270, 660), (176, 500)], True), "#f3f0e2", depth=26, shadow=8, width=4.6, edge="#7a7048")
    # the gulp at the edge of the cell
    c.solid(ellipse(250, 226, 54, 54), "#ffffff", depth=0, width=4, edge="#7a7048")
    c.solid([(150, 160), (214, 180), (206, 254), (140, 270)], "#ffffff", depth=0, width=0.1, edge="#ffffff")
    for x, y, a in ((112, 200, 20), (244, 222, -16), (108, 260, -30)):
        c.solid(place(rounded(-23, -11, 23, 11, 11), x, y, a), "#6aa84a", depth=6, shadow=1, width=2.4, edge="#234a14")
    c.arrow([(306, 252), (352, 280)], 6, INK, 22)
    c.solid(ellipse(430, 326, 71, 66), "#cfe4f4", depth=12, shadow=3, width=3.6, edge="#2f5a8a")
    for x, y, a in ((412, 314, 24), (450, 344, -30)):
        c.solid(place(rounded(-23, -11, 23, 11, 11), x, y, a), "#6aa84a", depth=6, shadow=1, width=2.4, edge="#234a14")
    c.arrow([(496, 372), (546, 408)], 6, INK, 22)
    c.solid(ellipse(640, 476, 99, 92), "#e4a0b8", depth=17, shadow=4, width=4, edge="#7a1f44")
    for k, (a, b) in enumerate(((-46, -30), (-12, -52), (26, -34), (54, -6), (-58, 14), (-20, 2), (14, 18), (-34, 46), (6, 58), (44, 40))):
        if k % 2:
            c.solid(blob(640 + a, 476 + b, 15, 10, 0.3, k), "#9ac078", depth=3, width=1.8, edge="#3a5a1f")
        else:
            c.solid(place([(0, 0), (15, -10), (15, 10)], 640 + a, 476 + b, 40 * k), "#f6d23a", depth=2, width=1.8, edge="#7a5a08")
            c.solid(ellipse(640 + a, 476 + b, 8, 8), "#f6d23a", depth=2, width=1.8, edge="#7a5a08")
    _golgi(c, 830, 246, 1.0, 34)
    for x, y in ((760, 344), (724, 388)):
        c.solid(ellipse(x, y, 17, 17), "#e4a0b8", depth=5, shadow=1, width=2.4, edge="#7a1f44")
        c.solid(ellipse(x, y, 5, 5), "#f6d23a", depth=1, width=1.4, edge="#7a5a08")
    _mitochondrion(c, 400, 590, 1.0, -18)
    _mitochondrion(c, 862, 556, 0.8, 30)
    tips = {"golgi": ((872, 226), (1110, 130)), "endosome": ((440, 288), (500, 150)), "lysosome": ((664, 540), (1090, 690)), "mitochondrion": ((364, 602), (110, 660))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q2: where a sugar coat is made --------------------------------------------------------------
def make_sugar_coat_route(spec) -> Path:
    c = Canvas(1200, 800)
    c.solid(rounded(60, 60, 1140, 700, 40), "#f6f3e8", depth=16, shadow=5, width=1.6, edge="#d8d0b4")
    c.solid([(62, 612), (1138, 612), (1138, 660), (1127, 686), (1100, 698), (100, 698), (73, 686), (62, 660)], "#e4f0f8", depth=0, width=0.6, edge="#e4f0f8")
    _membrane(c, [(74 + 20.6 * k, 600) for k in range(53)])
    c.solid(ellipse(196, 300, 122, 150), "#c8b0e4", depth=22, shadow=4, width=4, edge="#4a2a7a")
    for shift, tone in ((0, "#5a3a9a"), (math.pi, "#8f6ad0")):
        c.line([(120 + 150 * k / 48, 290 + 27 * math.sin(k * 0.42 + shift)) for k in range(49)], 7, tone)
    for y in (180, 266, 352):
        path = smooth([(350, y + 26), (400, y - 14), (480, y), (560, y - 16), (612, y + 18)])
        c.line(path, 47, "#2f5a8a")
        c.line(path, 38, "#b8d6ee")
        for j in range(2, len(path) - 1, 3):
            (x0, y0), (x1, y1) = path[j - 1], path[j + 1]
            size = math.hypot(x1 - x0, y1 - y0) or 1
            u, v = -(y1 - y0) / size, (x1 - x0) / size
            for s in (-1, 1):
                c.solid(ellipse(path[j][0] + 27 * s * u, path[j][1] + 27 * s * v, 6.4, 6.4), "#8a2f3a", depth=2, width=1.4, edge="#4a0f18")

    def protein(x, y, sugars, turn=0.0):
        c.line(place(smooth([(-26, 6), (-12, -9), (4, 8), (18, -7), (30, 5)]), x, y, turn), 8, "#234a8a")
        for j, tone in enumerate(("#3f9a4a", "#3f9a4a", "#e0a02a", "#d9484a")[:sugars]):
            q = place([(0, -16 - 15 * j)], x, y, turn)[0]
            c.solid([(q[0] + 9 * math.cos(math.radians(60 * i + 30)), q[1] + 9 * math.sin(math.radians(60 * i + 30))) for i in range(6)], tone, depth=2, width=1.8, edge=_dark(tone))
    protein(484, 278, 2)
    protein(470, 366, 0)
    for x, y in ((660, 210), (694, 250)):
        c.solid(ellipse(x, y, 25, 25), "#b8d6ee", depth=6, shadow=2, width=2.8, edge="#2f5a8a")
    c.arrow([(724, 262), (766, 272)], 6, INK, 22)
    _golgi(c, 876, 290, 1.16, 78)
    c.arrow([(986, 350), (1010, 408)], 6, INK, 22)
    c.solid(ellipse(1016, 466, 45, 43), "#f8d8a0", depth=9, shadow=3, width=3.2, edge="#7a4408")
    protein(1014, 484, 4)
    c.arrow([(984, 510), (940, 556)], 6, INK, 22)
    for x in (520, 700, 880):
        c.solid(rounded(x - 14, 562, x + 14, 638, 12), "#4a7ac0", depth=7, shadow=1, width=2.8, edge="#1a3460")
        for j, tone in enumerate(("#3f9a4a", "#3f9a4a", "#e0a02a", "#d9484a")):
            q = (x + (0 if j < 2 else 8 * (1 if j % 2 else -1)), 648 + 11 * j)
            c.solid([(q[0] + 8 * math.cos(math.radians(60 * i + 30)), q[1] + 8 * math.sin(math.radians(60 * i + 30))) for i in range(6)], tone, depth=2, width=1.6, edge=_dark(tone))
    c.text(210, 662, "outside the cell", 25)
    c.solid([(536 + 9 * math.cos(math.radians(60 * i + 30)), 750 + 9 * math.sin(math.radians(60 * i + 30))) for i in range(6)], "#3f9a4a", depth=2, width=1.8, edge="#164a1f")
    c.text(590, 750, "sugar", 25)
    tips = {"nucleus": ((170, 380), (110, 510)), "rough": ((560, 176), (560, 110)), "golgi": ((900, 220), (1080, 130)), "skin": ((1086, 600), (1080, 740))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q3: carriers loaded at each stage --------------------------------------------------------------------
def make_carriers_by_stage(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8faf6")
    kinds = (("#3f7fd0", "NADH"), ("#d9843a", "FADH"), ("#e8c22a", "ATP"))

    def token(x, y, kind, k=1.0):
        tone = kinds[kind][0]
        if kind == 2:
            c.solid([(x + k * (25 if j % 2 else 15) * math.cos(math.pi * j / 9), y + k * (25 if j % 2 else 15) * math.sin(math.pi * j / 9)) for j in range(18)], tone, depth=5, shadow=1, width=2.2, edge=_dark(tone))
        else:
            c.solid(rounded(x - 25 * k, y - 17 * k, x + 25 * k, y + 17 * k, 9), tone, depth=7, shadow=2, width=2.6, edge=_dark(tone))
            c.solid(ellipse(x - 9 * k, y, 5 * k, 5 * k), "#ffffff", depth=1, width=1.4, edge=_dark(tone))
            c.solid(ellipse(x + 9 * k, y, 5 * k, 5 * k), "#ffffff", depth=1, width=1.4, edge=_dark(tone))
    for part, (px, py) in zip(spec.parts, corners):
        c.solid(rounded(px + 92, py + 32, px + 548, py + 366, 18), "#ffffff", depth=5, shadow=2, width=2.6, edge="#8a9a94")
        for row, count in enumerate(STAGES[part]):
            y = py + 88 + 110 * row
            if row:
                c.line([(px + 112, y - 55), (px + 528, y - 55)], 2, "#d8e0dc")
            token(px + 144, y, row, 0.9)
            c.text(px + 206, y, "×", 29)
            c.text(px + 246, y, str(count), 34)
            for j in range(count):
                token(px + 312 + 38 * j * (1 if count > 3 else 1.6), y + (0 if count < 4 else (-18 if j % 2 else 18)), row, 0.78 if count < 4 else 0.66)
    for x, kind, name, at in ((280, 0, "NADH", 364), (520, 1, "FADH₂", 610), (780, 2, "ATP made here", 926)):
        token(x, 857, kind, 0.86)
        c.text(at, 857, name, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q4: an electron chain in the inner membrane --------------------------------------------------------------
def make_electron_chain_members(spec) -> Path:
    c = Canvas(1200, 780)
    c.solid(rounded(50, 50, 1150, 730, 26), "#fdf3de", depth=6, shadow=4, width=2, edge="#d8c494")
    c.solid([(52, 74), (74, 52), (1126, 52), (1148, 74), (1148, 372), (52, 372)], "#fbd8b8", depth=0, width=0.6, edge="#fbd8b8")
    _membrane(c, [(66 + 20.4 * k, 372) for k in range(53)])
    c.text(270, 96, "between the membranes", 26)
    c.text(136, 694, "matrix", 26)
    violet, edge = "#a89ad8", "#352a6a"
    c.solid(smooth([(150, 300), (206, 290), (232, 330), (228, 420), (262, 480), (246, 540), (176, 540), (142, 470), (138, 370)], True), violet, depth=20, shadow=4, width=3.8, edge=edge)
    c.solid(ellipse(318, 372, 27, 25), "#f0b84a", depth=8, shadow=2, width=3, edge="#7a4a08")
    c.text(318, 372, "Q", 25)
    c.solid(smooth([(400, 296), (450, 284), (486, 308), (490, 440), (454, 466), (406, 452), (394, 380)], True), violet, depth=18, shadow=4, width=3.8, edge=edge)
    c.solid(ellipse(560, 292, 41, 36), "#d9584a", depth=13, shadow=4, width=3.6, edge="#5a1512")
    c.solid(ellipse(560, 292, 14, 14), "#fbe0b0", depth=3, width=2.2, edge="#5a1512")
    c.text(560, 292, "Fe", 17)
    c.solid(smooth([(640, 316), (690, 286), (736, 310), (744, 440), (708, 474), (656, 460), (636, 390)], True), violet, depth=18, shadow=4, width=3.8, edge=edge)
    for path in ([(190, 480), (212, 400), (292, 374)], [(344, 370), (420, 376), (446, 330), (520, 296)], [(600, 296), (676, 340), (690, 420), (722, 506)]):
        c.arrow(smooth(path), 6.4, "#ffffff", 24)
        c.arrow(smooth(path), 4, "#1f6a3a", 19)
    for x in (176, 430, 706):
        c.arrow([(x - 14, 300), (x - 14, 210)], 7, "#c0302a", 24)
        c.solid(ellipse(x - 14, 184, 18, 18), "#ffffff", depth=5, shadow=1, width=2.8, edge="#c0302a")
        c.text(x - 14, 184, "H⁺", 19, "#c0302a")
    # NADH gives its electrons below the first pump
    c.solid(rounded(118, 590, 230, 634, 10), "#3f7fd0", depth=7, shadow=2, width=2.8, edge="#163060")
    c.text(174, 612, "NADH", 25, "#ffffff")
    c.arrow([(182, 584), (186, 550)], 5, INK, 19)
    # oxygen turns to water
    for x in (686, 720):
        c.solid(ellipse(x, 560, 23, 23), "#d9343a", depth=9, shadow=2, width=2.8, edge="#5a0f14")
    c.arrow([(752, 560), (800, 560)], 5, INK, 19)
    c.solid(ellipse(836, 556, 21, 21), "#d9343a", depth=8, width=2.6, edge="#5a0f14")
    for x in (816, 856):
        c.solid(ellipse(x, 578, 12, 12), "#f6f8fa", depth=4, width=2.2, edge="#5a6672")
    # the turning wheel that makes ATP
    c.solid(rounded(934, 318, 1036, 426, 16), "#6ab4a0", depth=16, shadow=4, width=3.8, edge="#164a40")
    c.solid(rounded(972, 420, 998, 500, 6), "#3f8a78", depth=6, width=3, edge="#164a40")
    for s in (-1, 0, 1):
        c.solid(ellipse(985 + 40 * s, 528, 33, 45), mix("#6ab4a0", "#ffffff", 0.18 if s else 0), depth=13, shadow=3, width=3.4, edge="#164a40")
    c.solid(ellipse(985, 184, 18, 18), "#ffffff", depth=5, shadow=1, width=2.8, edge="#c0302a")
    c.text(985, 184, "H⁺", 19, "#c0302a")
    c.arrow([(985, 210), (985, 400)], 7, "#c0302a", 24)
    c.solid([(1050 + (43 if j % 2 else 29) * math.cos(math.pi * j / 10), 650 + (35 if j % 2 else 24) * math.sin(math.pi * j / 10)) for j in range(20)], "#f8dc3a", depth=6, shadow=2, width=2.6, edge="#7a5a08")
    c.text(1050, 650, "ATP", 21)
    c.arrow([(996, 582), (1020, 622)], 5, INK, 19)
    tips = {"first": ((158, 440), (330, 560)), "runner": ((560, 262), (560, 130)), "oxygen": ((706, 566), (560, 660)), "synthase": ((1022, 360), (1096, 240))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q5: four jobs of enzymes ---------------------------------------------------------------------------------------
def make_four_enzyme_jobs(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7f7fb")
    violet, green = "#9a8ad4", "#5ab04a"

    def tag(x, y, name, tone, wide=43):
        c.solid(rounded(x - wide, y - 21, x + wide, y + 21, 18), tone, depth=6, shadow=2, width=2.6, edge=_dark(tone))
        c.text(x, y, name, 23)

    def phosphate(x, y):
        c.solid(ellipse(x, y, 17, 17), "#f8dc3a", depth=4, shadow=1, width=2.4, edge="#7a5a08")
        c.text(x, y, "P", 20)
    for part, (px, py) in zip(spec.parts, corners):
        body = [(84, 206), (96, 112), (166, 66), (252, 72), (302, 128), (300, 196), (262, 214), (244, 172), (202, 150), (156, 168), (146, 214), (112, 234)]
        c.solid(smooth([(px + a, py + b) for a, b in body], True), violet, depth=24, shadow=5, width=3.6, edge="#332a6a")
        c.arrow([(px + 316, py + 246), (px + 372, py + 246)], 8, INK, 26)
        food = (px + 194, py + 206)
        after = (px + 460, py + 196)
        if part == "split":
            for x, y in ((food[0] - 25, food[1]), (food[0] + 25, food[1])):
                c.solid(ellipse(x, y, 27, 27), green, depth=10, shadow=2, width=3, edge="#1a4a14")
            c.solid(ellipse(px + 196, py + 308, 17, 17), "#d9343a", depth=6, width=2.4, edge="#5a0f14")
            for s in (-1, 1):
                c.solid(ellipse(px + 196 + 17 * s, py + 324, 10, 10), "#f6f8fa", depth=3, width=2, edge="#5a6672")
            c.arrow([(px + 196, py + 284), (px + 196, py + 240)], 5, INK, 19)
            for s in (-1, 1):
                c.solid(ellipse(after[0] + 41 * s, after[1] + 22, 27, 27), green, depth=10, shadow=2, width=3, edge="#1a4a14")
            continue
        c.solid(ellipse(*food, 31, 31), green, depth=12, shadow=2, width=3, edge="#1a4a14")
        c.solid(rounded(after[0] - 29, after[1] - 29, after[0] + 29, after[1] + 29, 6), mix(green, "#ffffff", 0.25), depth=10, shadow=2, width=3, edge="#1a4a14")
        if part == "hand":
            phosphate(food[0] + 43, food[1] + 17)
            tag(px + 214, py + 316, "ADP", "#f4d0a0")
            c.arrow(smooth([(px + 248, py + 238), (px + 268, py + 262), (px + 244, py + 288)]), 5, "#c0302a", 19)
            tag(px + 460, py + 306, "ATP", "#f8b04a")
        elif part == "spend":
            tag(px + 214, py + 316, "ATP", "#f8b04a")
            c.arrow(smooth([(px + 248, py + 290), (px + 266, py + 262), (px + 238, py + 232)]), 5, "#c0302a", 19)
            phosphate(after[0] + 45, after[1] + 14)
            tag(px + 460, py + 306, "ADP", "#f4d0a0")
        else:
            for d in (-11, 11):
                c.solid(ellipse(food[0] + d, food[1] + 7, 7, 7), "#1f5ac0", depth=2, width=1.6, edge="#0f2a5a")
            tag(px + 214, py + 316, "NAD⁺", "#cfe0f4", 48)
            c.arrow(smooth([(px + 222, py + 230), (px + 250, py + 258), (px + 232, py + 288)]), 5, "#1f5ac0", 19)
            tag(px + 460, py + 306, "NADH", "#6aa0e4", 52)
    for x, kind, name, at in ((90, 0, "food of the enzyme", 262), (450, 1, "phosphate", 556), (690, 2, "electron", 772), (890, 3, "water", 968)):
        if kind == 0:
            c.solid(ellipse(x, 857, 17, 17), green, depth=6, width=2.4, edge="#1a4a14")
        elif kind == 1:
            phosphate(x, 857)
        elif kind == 2:
            c.solid(ellipse(x, 857, 8, 8), "#1f5ac0", depth=2, width=1.6, edge="#0f2a5a")
        else:
            c.solid(ellipse(x, 853, 13, 13), "#d9343a", depth=5, width=2.2, edge="#5a0f14")
            for s in (-1, 1):
                c.solid(ellipse(x + 13 * s, 865, 8, 8), "#f6f8fa", depth=2, width=1.8, edge="#5a6672")
        c.text(at, 857, name, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
