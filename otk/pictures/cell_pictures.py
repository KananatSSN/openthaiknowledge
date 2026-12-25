"""Cell-biology and genetics plates, drawn with the illustration kit.

The specs are in ``otk.sets._support.cell_diagrams``. Every picture is original;
none is traced or copied from an exam paper.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from .illustration import (
    INK, Canvas, blob, ellipse, mix, place, rounded, smooth,
)

NUCLEUS = "#8f7cc3"
MITO = "#e08a4f"
GOLGI = "#e6a13c"
ER = "#6f9fd0"
LYSOSOME = "#d3617f"
VACUOLE = "#a9d8ee"
CHLOROPLAST = "#5fa84a"
RIBOSOME = "#4b3f72"
MATERNAL, PATERNAL = "#d8485f", "#3f78c4"


# ---- organelles -------------------------------------------------------------

def _mitochondrion(c: Canvas, x: float, y: float, angle: float, size: float = 1.0) -> None:
    body = [(-78, 0), (-66, -30), (-25, -40), (25, -36), (66, -28), (80, 2),
            (64, 32), (22, 38), (-25, 38), (-66, 28)]
    c.solid(place(smooth(body, True), x, y, angle, size), MITO, depth=16 * size, shadow=5)
    inner = [(px * 0.86, py * 0.76) for px, py in body]
    c.solid(place(smooth(inner, True), x, y, angle, size), "#f6c79b", depth=8 * size,
            edge="#b8622c", width=2)
    for k in range(5):
        px, up = -46 + 23 * k, k % 2 == 0
        fold = [(px, -25 if up else 25), (px + 3, -6 if up else 6), (px, 12 if up else -12)]
        c.tube(place(smooth(fold), x, y, angle, size), 9 * size, "#d97b41")


def _nucleus(c: Canvas, x: float, y: float, r: float) -> tuple[float, float]:
    """Envelope with pores, chromatin and a nucleolus; returns the nucleolus centre."""
    c.solid(ellipse(x, y, r, r * 0.94), NUCLEUS, depth=26, shadow=8)
    c.solid(ellipse(x, y, r * 0.90, r * 0.84), "#b9abdf", depth=20, edge="#6b58a3")
    for k in range(14):
        a = 2 * math.pi * k / 14 + 0.2
        c.shape(ellipse(x + r * 0.95 * math.cos(a), y + r * 0.89 * math.sin(a), 6, 6),
                "#e6dff5", depth=0)
    for k in range(9):
        a = 2 * math.pi * k / 9 + 0.3
        px, py = x + 0.60 * r * math.cos(a), y + 0.55 * r * math.sin(a)
        thread = [(-0.16 * r, 0.03 * r), (-0.07 * r, -0.06 * r), (0.02 * r, 0.05 * r),
                  (0.10 * r, -0.05 * r), (0.17 * r, 0.02 * r)]
        c.line(place(smooth(thread), px, py, 57.3 * a + 90 + 25 * (k % 3)), 0.028 * r,
               "#8470bd", 0.8)
    spot = (x + r * 0.16, y + r * 0.10)
    c.solid(ellipse(*spot, r * 0.27, r * 0.25), "#5b4691", depth=14)
    return spot


def _rough_er(c: Canvas, x: float, y: float, r: float, start: float, end: float,
              sheets: int = 3) -> None:
    """Curved sheets hugging the nucleus, studded with ribosomes."""
    for sheet in range(sheets):
        radius = r + 22 * sheet
        arc = []
        a0, a1 = start + 5 * sheet, end - 5 * sheet
        for k in range(19):
            a = math.radians(a0 + (a1 - a0) * k / 18)
            wave = 3 * math.sin(k * 1.1 + sheet)
            arc.append((x + (radius + wave) * math.cos(a), y + (radius + wave) * 0.94 * math.sin(a)))
        arc = smooth(arc, steps=5)
        c.tube(arc, 13, ER, depth=9)
        for k in range(3, len(arc) - 2, 6):
            c.shape(ellipse(*arc[k], 3.4, 3.4), RIBOSOME, depth=0)


def _golgi(c: Canvas, x: float, y: float, angle: float) -> None:
    for k, half in enumerate((46, 60, 66, 58, 42)):
        bend = [(-half, 9 + 15 * k - 30), (-half * 0.5, 15 * k - 34), (0, 15 * k - 36),
                (half * 0.5, 15 * k - 34), (half, 9 + 15 * k - 30)]
        c.tube(place(smooth(bend), x, y, angle), 11, mix(GOLGI, "#fff3d6", 0.09 * k), depth=8)
    for px, py, r in ((-78, -8, 9), (80, 0, 10), (70, 30, 7), (-58, 38, 8), (10, 50, 8)):
        (px, py), = place([(px, py)], x, y, angle)
        c.solid(ellipse(px, py, r, r), GOLGI, depth=6, width=1.6)


def _centrioles(c: Canvas, x: float, y: float) -> None:
    for dx, dy, angle in ((0, 0, 18), (40, 22, 104)):
        for k in range(5):
            stick = place([(-26, -14 + 7 * k), (26, -14 + 7 * k)], x + dx, y + dy, angle)
            c.tube(stick, 7.5, "#4fa39a", depth=5)
        (px, py), = place([(26, 0)], x + dx, y + dy, angle)
        c.solid(ellipse(px, py, 7, 18, angle), "#8fd0c8", depth=4, width=1.6)


def _chloroplast(c: Canvas, x: float, y: float, angle: float, size: float = 1.0) -> None:
    c.solid(place(ellipse(0, 0, 62, 34), x, y, angle, size), CHLOROPLAST,
            depth=16 * size, shadow=4)
    c.shape(place(ellipse(0, 0, 53, 26), x, y, angle, size), "#a9d584", depth=8 * size)
    for px, count in ((-32, 3), (-10, 4), (13, 4), (34, 3)):
        for k in range(count):
            py = (k - (count - 1) / 2) * 9
            c.tube(place([(px - 6, py), (px + 6, py)], x, y, angle, size), 7.5 * size,
                   "#2f7d32", depth=5)


def _ribosomes(c: Canvas, spots) -> None:
    for x, y in spots:
        c.shape(ellipse(x + 5, y - 2, 6, 6), "#8c7cba", depth=5)
        c.shape(ellipse(x - 3, y, 8, 8), RIBOSOME, depth=6)


# ---- Q1, Q2: whole cells ----------------------------------------------------

# part -> (tip on the part, badge position). Badges run down each side in the
# same order as their tips, so leaders never cross whatever numbers they carry.
ANIMAL_PLACES = {
    "nucleolus": ((548, 408), (70, 300)),
    "nucleus": ((413, 313), (70, 160)),
    "vacuole": ((328, 520), (70, 470)),
    "ribosome": ((452, 656), (70, 640)),
    "golgi": ((868, 300), (1130, 170)),
    "lysosome": ((925, 440), (1130, 330)),
    "mitochondrion": ((830, 580), (1130, 500)),
    "centriole": ((655, 665), (1130, 670)),
}


def animal_cell_art(c: Canvas, detailed: bool = True) -> None:
    """The cell without labels; not ``detailed`` leaves out all but the main parts."""
    edge = blob(600, 415, 435, 355, 0.035, seed=3)
    c.solid(edge, "#f0b9a0", depth=34, shadow=12, edge="#a9583a", width=3)
    c.solid(place([(x - 600, y - 415) for x, y in edge], 600, 415, 0, 0.965), "#fdeee2",
            depth=30, edge="#c77f5f", width=2, light=0.6, shade=0.12)
    if detailed:
        _rough_er(c, 530, 380, 170, -62, 78)
    _nucleus(c, 530, 380, 142)
    if not detailed:
        _mitochondrion(c, 822, 520, -28, 0.8)
        _mitochondrion(c, 660, 150, 5, 0.7)
        return
    _golgi(c, 850, 318, 62)
    _mitochondrion(c, 822, 566, -28)
    _mitochondrion(c, 425, 165, -32, 0.80)
    _mitochondrion(c, 640, 136, 5, 0.78)
    for x, y, r in ((925, 440, 27), (782, 172, 22), (430, 590, 20)):
        c.solid(ellipse(x, y, r, r), LYSOSOME, depth=16, shadow=4)
        for dx, dy in ((-7, 3), (6, -6), (5, 8)):
            c.shape(ellipse(x + dx, y + dy, 3.4, 3.4), "#8f2f4c", depth=0)
    c.solid(blob(318, 512, 48, 42, 0.05, seed=8), VACUOLE, depth=22, shadow=4)
    _centrioles(c, 645, 652)
    _ribosomes(c, ((412, 634), (452, 700), (402, 694), (372, 606), (472, 657), (880, 212),
                   (906, 228), (245, 400), (262, 372), (930, 560), (950, 585), (520, 710),
                   (548, 698), (760, 690), (735, 712)))


def make_animal_cell(spec) -> Path:
    c = Canvas(1200, 830)
    animal_cell_art(c)
    for part, number in spec.labels:
        c.label(*ANIMAL_PLACES[part], str(number))
    return c.save(spec.asset_id)


PLANT_PLACES = {
    "nucleus": ((263, 205), (70, 170)),
    "mitochondrion": ((306, 432), (70, 400)),
    "ribosome": ((279, 668), (70, 640)),
    "cell_wall": ((988, 210), (1130, 120)),
    "chloroplast": ((880, 330), (1130, 280)),
    "plasmodesma": ((990, 452), (1130, 440)),
    "golgi": ((826, 646), (1130, 645)),
}


def plant_cell_art(c: Canvas, detailed: bool = True) -> None:
    """The cell without labels; not ``detailed`` leaves out all but the main parts."""
    c.solid(rounded(195, 50, 1005, 780, 46), "#9dbb55", depth=26, shadow=12,
            edge="#55702a", width=3)
    c.solid(rounded(226, 81, 974, 749, 34), "#c9dc94", depth=10, edge="#6f8c37", width=2)
    # Channels through the wall, before the membrane so their lining joins it.
    gaps = [(x, y, 0) for x in (210, 990) for y in (300, 452, 604)]
    gaps += [(x, y, 90) for y in (65, 765) for x in (420, 640, 820)]
    for x, y, angle in gaps if detailed else ():
        c.shape(place(rounded(-34, -10, 34, 10, 5), x, y, angle), "#5e7a2e", depth=0)
        c.shape(place(rounded(-36, -6.5, 36, 6.5, 4), x, y, angle), "#f4f8e2", depth=0)
    c.solid(rounded(243, 98, 957, 732, 30), "#f3f8df", depth=22, edge="#b8874a", width=4,
            shade=0.12)
    c.solid(smooth([(470, 235), (640, 200), (790, 232), (812, 400), (790, 560), (640, 600),
                    (440, 585), (400, 480), (455, 375)], True), VACUOLE, depth=46, shadow=4)
    _nucleus(c, 345, 232, 92)
    for x, y, angle in ((880, 330, 84), (560, 152, -4), (760, 146, 6), (892, 526, 96),
                        (535, 676, 3), (318, 562, 70)):
        _chloroplast(c, x, y, angle)
    if not detailed:
        return
    _mitochondrion(c, 312, 430, 62, 0.62)
    _mitochondrion(c, 662, 674, -8, 0.62)
    _golgi(c, 820, 660, 0)
    _ribosomes(c, ((320, 646), (298, 668), (345, 672), (440, 650), (425, 690), (300, 700),
                   (470, 140), (865, 210), (890, 180), (660, 135), (900, 432)))


def make_plant_cell(spec) -> Path:
    c = Canvas(1200, 830)
    plant_cell_art(c)
    for part, number in spec.labels:
        c.label(*PLANT_PLACES[part], str(number))
    return c.save(spec.asset_id)


# ---- Q4: meiosis ------------------------------------------------------------

def _chromatid(c, x, y, length, bend, colour, angle, width=13):
    half = length / 2
    c.tube(place(smooth([(bend, -half), (bend * 0.45, -half * 0.5), (0, 0),
                         (bend * 0.45, half * 0.5), (bend, half)]), x, y, angle),
           width, colour, depth=9)


def _chromosome(c, x, y, length, colour, angle=0.0, tips=None):
    """Two sister chromatids joined at the centromere; ``tips`` recolours one swapped end."""
    half = length / 2
    for side in (-1, 1):
        _chromatid(c, x, y, length, 11 * side, colour, angle)
    if tips:
        side, other = tips
        end = [(11 * side, half), (7.4 * side, half * 0.70)]
        c.tube(place(end, x, y, angle), 13, other, depth=9)
    c.shape(ellipse(x, y, 6.5, 6.5), mix(colour, "#101820", 0.45), depth=4)


def _pulled(c, x, y, length, colour, pole, swapped=None):
    """One chromatid on its way to a pole (``pole`` -1 is up): centromere first, arms behind."""
    arms = smooth([(-17, -pole * length), (-11, -pole * length * 0.45), (0, 0),
                   (11, -pole * length * 0.45), (17, -pole * length)])
    c.tube(place(arms, x, y), 12, colour, depth=8)
    if swapped:
        c.tube(place(arms[-9:], x, y), 12, swapped, depth=8)
    c.shape(ellipse(x, y, 6, 6), mix(colour, "#101820", 0.45), depth=4)


def _cell(c, x, y, rx, ry):
    ring = ellipse(x, y, rx, ry)
    c.solid(ring, "#f3c9a6", depth=22, shadow=7, edge="#a9683f", width=2.6)
    c.solid(ellipse(x, y, rx * 0.95, ry * 0.95), "#fdf1e4", depth=24, edge="#d79a6e",
            width=1.6, shade=0.14)


def _spindle(c, x, y, height, spread):
    for k in range(-3, 4):
        bow = [(x, y - height), (x + spread * k / 3, y), (x, y + height)]
        c.line(smooth(bow), 2.2, "#8b9db3", 0.75)
    for side in (-1, 1):
        c.solid(ellipse(x, y + side * height, 9, 9), "#4fa39a", depth=6, width=1.6)


def _nuclear_ring(c, x, y, r, whole=True):
    c.shape(ellipse(x, y, r, r), "#e4dbf4", depth=14, shade=0.15)
    ring = ellipse(x, y, r, r)
    if whole:
        c.outline(ring, 4, "#7a66b0")
    else:
        for k in range(0, 120, 15):
            c.line(ring[k:k + 9], 4, "#7a66b0")


def _stage(c: Canvas, stage: str, x: float, y: float) -> None:
    """One stage of meiosis in a 2n = 4 cell, centred on (x, y).

    The two homologues of a pair differ in colour, and each carries the end it
    swapped in prophase I through every later stage.
    """
    long, short, left, right = 88, 54, x - 45, x + 45
    if stage in ("prophase1", "metaphase1", "anaphase1"):
        _cell(c, x, y, 122, 156)
    if stage == "prophase1":
        _nuclear_ring(c, x, y, 100, whole=False)
        for cx, cy, size, turn in ((x - 34, y - 22, 96, 14), (x + 38, y + 36, 60, -28)):
            (dx, dy), = place([(17, 0)], 0, 0, turn)
            _chromosome(c, cx - dx, cy - dy, size, MATERNAL, turn, (1, PATERNAL))
            _chromosome(c, cx + dx, cy + dy, size, PATERNAL, turn, (-1, MATERNAL))
    elif stage in ("metaphase1", "anaphase1"):
        apart, squeeze = (22, 1.0) if stage == "metaphase1" else (80, 0.84)
        _spindle(c, x, y, 134, 82)
        for cx, size in ((left, long), (right, short)):
            _chromosome(c, cx, y - apart, size * squeeze, MATERNAL, 90, (-1, PATERNAL))
            _chromosome(c, cx, y + apart, size * squeeze, PATERNAL, 90, (1, MATERNAL))
    elif stage == "metaphase2":
        for cy, own, other, side in ((y - 82, MATERNAL, PATERNAL, -1),
                                     (y + 82, PATERNAL, MATERNAL, 1)):
            _cell(c, x, cy, 118, 75)
            _spindle(c, x, cy, 62, 78)
            _chromosome(c, left, cy, long * 0.86, own, 90, (side, other))
            _chromosome(c, right, cy, short * 0.9, own, 90, (side, other))
    elif stage == "anaphase2":
        for cy, own, other, side in ((y - 82, MATERNAL, PATERNAL, 1),
                                     (y + 82, PATERNAL, MATERNAL, -1)):
            _cell(c, x, cy, 118, 75)
            _spindle(c, x, cy, 62, 78)
            for pole in (-1, 1):
                swapped = other if pole == side else None
                _pulled(c, left + 6, cy + pole * 44, 25, own, pole, swapped)
                _pulled(c, right - 6, cy + pole * 44, 16, own, pole, swapped)
    elif stage == "telophase2":
        for cy, own, other in ((y - 78, MATERNAL, PATERNAL), (y + 78, PATERNAL, MATERNAL)):
            for cx, swapped in ((x - 63, False), (x + 63, True)):
                _cell(c, cx, cy, 59, 70)
                _nuclear_ring(c, cx, cy, 43)
                _chromatid(c, cx - 14, cy, 48, -5, own, 6, 11)
                _chromatid(c, cx + 14, cy + 2, 28, 4, own, -6, 11)
                if swapped:
                    for dx, half, bend, turn in ((-14, 24, -5, 6), (14, 14, 4, -6)):
                        end = place([(bend, half), (bend * 0.7, half * 0.7)], cx + dx,
                                    cy + (2 if dx > 0 else 0), turn)
                        c.tube(end, 11, other, depth=8)
    else:
        raise ValueError(stage)


def make_meiosis(spec) -> Path:
    c = Canvas(1200, 480)
    for k, stage in enumerate(spec.stages):
        x = 155 + 297 * k
        c.shape(rounded(x - 141, 12, x + 141, 468, 22), "#f4f7fa", depth=0)
        c.outline(rounded(x - 141, 12, x + 141, 468, 22), 2, "#cfd8e2")
        _stage(c, stage, x, 196)
        c.badge(x, 424, "ABCD"[k])
    return c.save(spec.asset_id)


# ---- Q7: mitochondrion and chloroplast --------------------------------------

def _cristae(cx: float, cy: float, a: float, b: float) -> list[tuple[float, float]]:
    """The inner membrane: an oval whose edge folds inwards from above and below in turn."""
    def edge(x: float, side: int) -> float:
        return side * b * math.sqrt(max(1 - (x / a) ** 2, 0)) ** 0.8

    path = []
    for side, folds in ((-1, (-138, -62, 14, 90)), (1, (128, 52, -24, -100))):
        heading = -side
        xs = [heading * -a + heading * a * 2 * k / 60 for k in range(61)]
        for fold in folds:
            xs = [x for x in xs if abs(x - fold) > 14]
            xs.append(fold)
        for x in sorted(xs, reverse=side > 0):
            if x not in folds:
                path.append((cx + x, cy + edge(x, side)))
                continue
            top, tip = edge(x, side), -side * b * 0.30
            for k in range(9):
                path.append((cx + x - heading * 8, cy + top + (tip - top) * k / 8))
            for k in range(1, 8):
                turn = math.pi * k / 8
                path.append((cx + x - heading * 8 * math.cos(turn),
                             cy + tip - side * 8 * math.sin(turn)))
            for k in range(9):
                path.append((cx + x + heading * 8, cy + tip + (top - tip) * k / 8))
    return path


def make_atp_organelles(spec) -> Path:
    """Both organelles cut open, with a letter on each of the four compartments."""
    c = Canvas(1200, 555)
    # Mitochondrion: outer membrane, the space between, then a folded inner membrane.
    c.solid(ellipse(320, 275, 262, 172), MITO, depth=20, shadow=10, edge="#9a4a1c", width=3)
    c.solid(ellipse(320, 275, 250, 160), "#fbe0c4", depth=12, edge="#c0703a", width=2,
            shade=0.12)
    inner = _cristae(320, 275, 224, 134)
    c.shape(inner, "#f0a266", depth=14)
    c.outline(inner, 8, "#b9572a")
    c.outline(inner, 3, "#f0a878")
    # Chloroplast: two envelope membranes, stroma, and grana of hollow thylakoids.
    c.solid(ellipse(880, 275, 270, 172), "#4c9440", depth=20, shadow=10, edge="#25591f", width=3)
    c.solid(ellipse(880, 275, 256, 159), "#7fbd62", depth=6, edge="#356f2b", width=2)
    c.solid(ellipse(880, 275, 246, 150), "#dcefc4", depth=16, edge="#5c9c49", width=2, shade=0.14)
    for x0, x1, y in ((760, 880, 259), (880, 1010, 321), (760, 880, 352)):
        c.tube([(x0, y), (x1, y)], 13, "#2f7d32", depth=8)
        c.line([(x0, y), (x1, y)], 5, "#c9efa0")
    for x, count in ((750, 5), (880, 7), (1010, 5)):
        for k in range(count):
            y = 290 + (k - (count - 1) / 2) * 31
            c.solid(rounded(x - 48, y - 13, x + 48, y + 13, 12), "#2f7d32", depth=9, width=1.6)
            c.shape(rounded(x - 40, y - 6.5, x + 40, y + 6.5, 6), "#c9efa0", depth=3)
    letters = dict(spec.labels)
    c.label((86, 300), (62, 480), letters["intermembrane"])
    c.label((514, 278), (500, 500), letters["matrix"])
    c.label((880, 383), (880, 505), letters["lumen"])
    c.label((1078, 330), (1138, 480), letters["stroma"])
    c.text(320, 52, "Mitochondrion", 28)
    c.text(880, 52, "Chloroplast", 28)
    return c.save(spec.asset_id)


HEXAGON = [(math.cos(k * math.pi / 3), math.sin(k * math.pi / 3)) for k in range(6)]


# ---- Q15: osmosis through a bag ---------------------------------------------

def make_osmosis(spec) -> Path:
    """The apparatus on the left; the bag's mass against time on the right."""
    c = Canvas(1200, 600)
    glass = "#9fb4c6"
    c.shape(rounded(92, 210, 488, 540, 30), "#cfe9f6", depth=30, shade=0.18)
    c.shape(ellipse(290, 214, 196, 20), "#e6f5fc", depth=6)
    c.outline(ellipse(290, 214, 196, 20), 2, "#8dbdd6")
    c.tube([(290, 48), (290, 150)], 5, "#8a6d4f")
    bag = smooth([(290, 152), (322, 176), (372, 250), (386, 350), (352, 436), (290, 462),
                  (228, 436), (194, 350), (208, 250), (258, 176)], True)
    c.solid(bag, "#f6d58c", depth=46, shadow=6, edge="#b98a2f", width=4, alpha=0.93)
    c.tube([(264, 168), (316, 168)], 10, "#8a6d4f")
    rng, spots = Random(12), []
    while len(spots) < 20:
        a, d = rng.uniform(0, 2 * math.pi), math.sqrt(rng.random())
        x, y = 290 + 70 * d * math.cos(a), 335 + 100 * d * math.sin(a)
        if all(math.hypot(x - u, (y - v) * 1.3) > 32 for u, v in spots):
            spots.append((x, y))
    for x, y in spots:
        for dx, colour in ((-7, "#c65f1a"), (7, "#e98b3a")):
            c.shape(place(HEXAGON, x + dx, y, 0, 8.5), colour, depth=4)
    wall = [(82, 90), (92, 118), (92, 505), (108, 536), (140, 548), (440, 548), (472, 536),
            (488, 505), (488, 118), (498, 90)]
    c.line(wall, 9, glass)
    c.line([(x - 1.5, y - 1.5) for x, y in wall], 3, "#eef5fa")
    c.tube([(116, 140), (116, 470)], 7, "#ffffff", alpha=0.6)
    # The graph.
    x0, y0, x1, y1 = 680, 500, 1140, 80
    for k in range(1, 6):
        c.line([(x0, y0 - 76 * k), (x1 - 20, y0 - 76 * k)], 1.6, "#dfe6ee")
        c.line([(x0 + 82 * k, y0), (x0 + 82 * k, y1 + 25)], 1.6, "#dfe6ee")
    ease = [1 - math.exp(-3.6 * k / 40) for k in range(41)]
    base, change = {"gain": (430, -290), "loss": (140, 290)}[spec.trend]
    curve = [(x0 + 410 * k / 40, base + change * e) for k, e in enumerate(ease)]
    c.line([(x, y + 4) for x, y in curve], 9, "#2b3442", 0.12)
    c.line(curve, 7, "#d1495b")
    for k in range(0, 41, 8):
        c.solid(ellipse(*curve[k], 10, 10), "#ffffff", depth=0, edge="#d1495b", width=4)
    c.arrow([(x0, y0), (x0, y1)], 4, INK, 20)
    c.arrow([(x0, y0), (x1 + 20, y0)], 4, INK, 20)
    c.text(x0 - 42, 290, "m", 34, italic=True)
    c.text(910, 548, "t", 34, italic=True)
    return c.save(spec.asset_id)


# ---- Q17: two arrangements of linked genes ----------------------------------

def make_linkage(spec) -> Path:
    """Two homologous pairs, labelled 1 and 2; each shows where T, t, R and r sit."""
    c = Canvas(1200, 560)
    for k, phase in enumerate(spec.phases):
        x = 305 + 590 * k
        c.shape(rounded(x - 280, 14, x + 280, 546, 26), "#f4f7fa", depth=0)
        c.outline(rounded(x - 280, 14, x + 280, 546, 26), 2, "#cfd8e2")
        right = "tr" if phase == "coupling" else "tR"
        left = "TR" if phase == "coupling" else "Tr"
        for side, genes, colour in ((-1, left, MATERNAL), (1, right, PATERNAL)):
            cx = x + 62 * side
            for a, b in ((44, 186), (214, 446)):
                c.solid(rounded(cx - 25, a, cx + 25, b, 25), colour, depth=26, shadow=7)
            c.solid(ellipse(cx, 200, 17, 20), mix(colour, "#101820", 0.35), depth=12)
            for gene, y in zip(genes, (264, 388)):
                c.solid(rounded(cx - 27, y - 13, cx + 27, y + 13, 5), "#ffe08a", depth=8,
                        edge="#8a6410")
                c.line([(cx + 32 * side, y), (cx + 88 * side, y)], 2.6, "#3c4a59")
                c.text(cx + 118 * side, y, gene, 40, italic=True)
        c.badge(x, 500, str(k + 1))
    return c.save(spec.asset_id)
