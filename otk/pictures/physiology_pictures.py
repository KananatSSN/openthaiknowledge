"""Stomach, blood and circulation plates, drawn with the illustration kit.

The specs are in ``otk.sets._support.physiology_diagrams``. Every picture is original.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from otk.sets._support.physiology_diagrams import GLUCOSE_LEVELS

from .body_pictures import (
    ARTERY, PINK, SKIN, VEIN, _flow, _vessel, heart_art,
)
from .illustration import INK, Canvas, Point, blob, ellipse, mix, place, rounded, smooth

RED_CELL = "#cf4a45"
PLASMA = "#f6e3a6"
FLOW = "#54606e"


# ---- Q21: a gastric gland ---------------------------------------------------

GASTRIC_PLACES = {
    "mucous": ((190, 240), (70, 190)),
    "parietal": ((478, 470), (70, 520)),
    "chief": ((722, 470), (1130, 420)),
    "g_cell": ((716, 650), (1130, 660)),
}


def _gastric_cell(c: Canvas, x: float, y: float, side: int, kind: str) -> None:
    """One cell beside the gland's channel; ``side`` -1 puts the channel on its right."""
    def at(px, py):
        return (x + side * px, y + py)
    if kind == "parietal":
        c.solid(smooth([at(-62, -30), at(-20, -44), at(50, -42), at(86, -18), at(88, 20),
                        at(50, 44), at(-20, 44), at(-62, 30)], True), "#ef9aa0", depth=24, shadow=2)
        c.tube(smooth([at(-62, 0), at(-30, -14), at(-4, -6), at(10, -26)]), 8, "#fff1ee", depth=5)
        c.tube(smooth([at(-34, -10), at(-14, 10), at(8, 22)]), 8, "#fff1ee", depth=5)
        c.solid(ellipse(*at(48, 6), 20, 19), "#8c3f63", depth=12)
        return
    colour, nucleus = {"mucous": ("#cfe6c4", "#5d7f55"), "chief": ("#a9b6e6", "#4b4f96"),
                       "g_cell": ("#f6c98a", "#8a5a1e")}[kind]
    c.solid(smooth([at(-60, -40), at(20, -42), at(66, -34), at(66, 34), at(20, 42), at(-60, 40)],
                   True), colour, depth=18, shadow=2)
    c.solid(ellipse(*at(22 if kind != "g_cell" else -14, 0), 18, 18), nucleus, depth=11)
    if kind == "chief":             # enzyme granules beside the channel
        for dx, dy in ((-46, -22), (-46, 0), (-46, 22), (-28, -12), (-28, 12), (-12, -28), (-12, 28)):
            c.solid(ellipse(*at(dx, dy), 7, 7), "#5a62b8", depth=5, width=1.2)
    elif kind == "g_cell":          # hormone granules on the blood side
        for dx, dy in ((28, -22), (28, 0), (28, 22), (46, -12), (46, 12)):
            c.shape(ellipse(*at(dx, dy), 5.5, 5.5), "#b5651d", depth=4)
    else:
        for dx, dy in ((-44, -18), (-40, 4), (-44, 24), (-24, -6), (-24, 16)):
            c.shape(ellipse(*at(dx, dy), 8, 7), "#f7fff2", depth=5)


def make_gastric_gland(spec) -> Path:
    """A gland opening onto the stomach's surface, with its four kinds of cell."""
    c = Canvas(1200, 900)
    c.solid(rounded(150, 24, 1050, 880, 30), "#f9ddcf", depth=14, shadow=8, edge="#c98f78")
    c.shape(rounded(152, 26, 1048, 214, 28), "#fdf6dc", depth=0)
    # The channel, then the surface cells standing on either side of its mouth.
    c.solid(rounded(556, 200, 644, 806, 40), "#fdf6dc", depth=12, edge="#d9b9a0", width=2)
    c.shape(smooth([(152, 176), (300, 160), (460, 172), (600, 164), (760, 174), (900, 160),
                    (1048, 174)]) + [(1048, 226), (152, 226)], "#bfe0e6", depth=16, alpha=0.95)
    for side in (-1, 1):
        for k in range(6):
            x = 600 + side * (80 + 66 * k)
            c.solid(rounded(x - 32, 210, x + 32, 328, 12), "#cfe6c4", depth=16, shadow=2,
                    edge="#6f9465")
            for dx, dy in ((-14, 228), (4, 224), (16, 238), (-6, 244), (10, 256)):
                c.shape(ellipse(x + dx, dy, 8, 7), "#f7fff2", depth=5)
            c.solid(ellipse(x, 296, 14, 17), "#5d7f55", depth=10)
        c.line([(600 + side * 114, 336), (600 + side * 448, 336)], 5, "#d9a78f")
    # Blood vessel beside the G cell.
    c.solid(rounded(852, 380, 912, 860, 30), "#e9a29a", depth=18, shadow=3, edge="#a9443c")
    for k in range(6):
        c.solid(ellipse(882, 420 + 78 * k, 17, 12, 25), RED_CELL, depth=8, width=1.4)
    rows = (("mucous", "mucous"), ("parietal", "chief"), ("chief", "parietal"),
            ("parietal", "g_cell"), ("chief", "chief"))
    for k, pair in enumerate(rows):
        for side, kind in zip((-1, 1), pair):
            _gastric_cell(c, 600 + side * 102, 380 + 90 * k, side, kind)
    for x, angle in ((556, 38), (644, -38)):
        c.solid(place(rounded(-40, -36, 40, 36, 20), x, 820, angle), "#a9b6e6", depth=18, shadow=2)
        c.solid(ellipse(x, 830, 15, 15), "#4b4f96", depth=10)
    for i, part in enumerate(spec.parts):
        c.label(*GASTRIC_PLACES[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q23: pressure, speed and total area along the vessels ------------------

VESSELS = ("Artery", "Arteriole", "Capillary", "Venule", "Vein")
CURVES = {
    # heights at the edges and middles of the five zones, 0 to 1
    "pressure": (0.96, 0.95, 0.92, 0.58, 0.34, 0.26, 0.19, 0.14, 0.10, 0.07, 0.04),
    "velocity": (0.74, 0.74, 0.70, 0.36, 0.13, 0.07, 0.10, 0.20, 0.33, 0.44, 0.50),
    "area": (0.07, 0.07, 0.08, 0.16, 0.46, 0.84, 0.70, 0.40, 0.27, 0.22, 0.20),
}
CURVE_COLOURS = {"pressure": "#c23b3b", "velocity": "#2f6fb3", "area": "#3f8f5a"}


def make_vessel_flow_curves(spec) -> Path:
    c = Canvas(1200, 860)
    x0, x1, top, foot = 90, 1050, 40, 520
    zone = (x1 - x0) / 5
    for k in range(5):
        c.shape([(x0 + zone * k, top), (x0 + zone * (k + 1), top), (x0 + zone * (k + 1), foot),
                 (x0 + zone * k, foot)], ("#f3f7fa", "#e6eef4")[k % 2], depth=0)
    c.arrow([(x0, foot + 2), (x0, 14)], 4, INK, 24)
    c.line([(x0 - 2, foot + 2), (x1 + 6, foot + 2)], 4, INK)
    ends = {}
    for part in spec.parts:
        heights = CURVES[part]
        path = smooth([(x0 + zone * k / 2, foot - (foot - top) * h) for k, h in enumerate(heights)])
        if part == "pressure":      # the pulse, dying away through the arterioles
            path = [(x, y - max(0.0, 1 - (x - x0) / (zone * 1.9)) * 17
                     * math.sin((x - x0) / zone * 2 * math.pi * 4)) for x, y in
                    ((a[0] + (b[0] - a[0]) * t / 5, a[1] + (b[1] - a[1]) * t / 5)
                     for a, b in zip(path, path[1:]) for t in range(5))]
        c.line(path, 11, "#ffffff", 0.9)
        c.line(path, 6.5, CURVE_COLOURS[part])
        ends[part] = path[-1]
    # The badges stand in a column to the right, in the order of the curves' ends.
    for y, part in zip((250, 385, 500), sorted(ends, key=lambda p: ends[p][1])):
        c.line([ends[part], (1130, y)], 3, CURVE_COLOURS[part])
        c.badge(1130, y, "ABC"[spec.parts.index(part)])
    # The vessels underneath: one artery, many capillaries, one vein.
    y = 666
    spread = (0, 34, 74, 34, 0)
    rng = Random(23)
    for lane in range(-3, 4):
        share = lane / 3
        path = smooth([(x0 + 40, y), (x0 + zone * 0.8, y), (x0 + zone * 1.5, y + share * spread[1]),
                       (x0 + zone * 2.1, y + share * 74), (x0 + zone * 2.5, y + share * 82 + rng.uniform(-6, 6)),
                       (x0 + zone * 2.9, y + share * 74), (x0 + zone * 3.5, y + share * spread[3]),
                       (x0 + zone * 4.2, y), (x1 - 20, y)])
        n = len(path)
        for k in range(n - 1):
            t = k / (n - 1)
            width = 9 + 15 * abs(2 * t - 1) ** 2
            c.line(path[k:k + 2], width, mix(ARTERY, VEIN, min(max((t - 0.40) / 0.2, 0), 1)))
    _vessel(c, [(x0 + 14, y), (x0 + zone * 0.86, y)], ARTERY, 62)
    _vessel(c, [(x0 + zone * 4.12, y), (x1 - 8, y)], VEIN, 70)
    _flow(c, (x0 + 40, y), (x0 + 130, y))
    _flow(c, (x1 - 140, y), (x1 - 50, y))
    for k, name in enumerate(VESSELS):
        c.text(x0 + zone * (k + 0.5), 808, name, 27)
    return c.save(spec.asset_id)


# ---- Q25: carbon dioxide in the blood ---------------------------------------

CO2_BADGES = {"dissolved": (204, 520), "carbamino": (392, 640), "enzyme": (620, 440),
              "bicarbonate": (1104, 576)}


def make_co2_transport(spec) -> Path:
    """Tissue cells above a capillary; one large red cell shows what happens to CO2."""
    c = Canvas(1200, 860)
    c.shape(rounded(16, 14, 1184, 846, 30), "#e9f3f9", depth=0)
    for k in range(4):
        x = 160 + 294 * k
        c.solid(rounded(x - 138, 32, x + 138, 196, 30), "#f3cdb6", depth=26, shadow=4, edge="#b87a5a")
        c.solid(ellipse(x + 50, 104, 34, 30), "#9d86c9", depth=16)
        c.text(x - 48, 118, "CO₂", 27, "#8a3b2a")
    c.solid(rounded(16, 300, 1184, 832, 24), "#e7a79c", depth=12, shadow=3, edge="#a9564a")
    c.solid(rounded(18, 326, 1182, 806, 16), PLASMA, depth=12, edge="#c98f78", width=2, shade=0.12)
    for x in (300, 604, 900):
        c.solid(ellipse(x, 313, 46, 10), "#a9564a", depth=6)
    c.solid(ellipse(640, 575, 366, 196), RED_CELL, depth=60, shadow=8, edge="#8b2723", width=3)
    c.solid(ellipse(640, 575, 330, 164), "#e88078", depth=46, edge="#cf4a45", width=1.5)
    for tail, head in (((112, 176), (124, 452)), ((406, 176), (470, 470)), ((700, 176), (712, 462))):
        c.line([tail, (head[0], head[1] - 20)], 14, "#ffffff", 0.75)
        c.arrow([tail, head], 7, FLOW, 28)
    # Dissolved gas in the plasma.
    c.text(128, 520, "CO₂", 34, "#8a3b2a")
    for dx, dy in ((-60, 70), (-14, 96), (34, 66), (10, 130), (-50, 140), (56, 118)):
        c.shape(ellipse(128 + dx, 520 + dy, 7, 7), "#8a3b2a", depth=5)
    # Bound to haemoglobin.
    for dx, dy, colour in ((-24, -22, "#b03a52"), (24, -22, "#c65a6d"), (-24, 22, "#c65a6d"),
                           (24, 22, "#b03a52")):
        c.solid(ellipse(476 + dx, 575 + dy, 32, 30), colour, depth=18, width=1.8)
    c.text(476, 575, "Hb", 28, "#ffffff")
    c.text(482, 650, "Hb–CO₂", 27, "#5e1420")
    # Turned into bicarbonate inside the cell, which then leaves for the plasma.
    c.solid(blob(752, 512, 168, 36, 0.05, seed=5), "#f6d98b", depth=18, shadow=3, edge="#a97f22")
    c.text(752, 512, "CO₂ + H₂O → H₂CO₃", 25)
    c.arrow([(780, 556), (812, 610)], 7, FLOW, 26)
    c.text(810, 642, "H⁺ + HCO₃⁻", 27, "#33205e")
    c.line([(918, 642), (1010, 642)], 14, "#ffffff", 0.75)
    c.arrow([(918, 642), (1030, 642)], 7, FLOW, 28)
    c.text(1104, 642, "HCO₃⁻", 34, "#33205e")
    for part, at in CO2_BADGES.items():
        c.badge(*at, str(spec.parts.index(part) + 1))
    return c.save(spec.asset_id)


# ---- Q26: heart valves ------------------------------------------------------

VALVE_PLACES = {
    "tricuspid": ((428, 366), (70, 480)),
    "pulmonary": ((556, 300), (70, 90)),
    "bicuspid": ((782, 366), (1130, 480)),
    "aortic": ((652, 300), (1130, 90)),
}


def make_heart_valves(spec) -> Path:
    c = Canvas(1200, 1260)
    heart_art(c)
    # Half-moon valves where the two great arteries begin.
    for x, y, lean in ((553, 596, -6), (652, 596, 4)):
        for side in (-1, 1):
            cusp = smooth([(side * 22, -16), (side * 17, 8), (side * 2, 14)])
            c.tube(place(cusp, x, y, lean), 9, "#fbe9d8", depth=5)
            c.line(place(cusp, x, y, lean), 2, "#8a5f48", 0.7)
    c.crop(1006, top=288)
    for i, part in enumerate(spec.parts):
        c.label(*VALVE_PLACES[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q27: spun blood --------------------------------------------------------

def _glass(c: Canvas, x0: float, x1: float, top: float, foot: float) -> None:
    c.shape(rounded(x0 - 10, top, x1 + 10, foot + 12, 22), "#dbe9f2", depth=16, shadow=8)
    c.outline(rounded(x0 - 10, top, x1 + 10, foot + 12, 22), 2.6, "#7f97a8")
    c.solid(rounded(x0 - 22, top - 14, x1 + 22, top + 12, 12), "#e6f0f6", depth=10, edge="#7f97a8")


def make_spun_blood(spec) -> Path:
    c = Canvas(1200, 800)
    top, foot = 110, 710
    _glass(c, 190, 330, 60, foot)
    c.shape(rounded(190, top, 330, foot, 12), "#b8322f", depth=34)
    c.arrow(smooth([(420, 420), (500, 390), (590, 420)]), 9, FLOW, 34)
    c.text(502, 340, "spin", 30)
    x0, x1 = 740, 880
    _glass(c, x0, x1, 60, foot)
    level = foot - (foot - top) * spec.cells / 100
    # Both layers are lit as one column, so no edge shows where they meet.
    column = rounded(x0, top, x1, foot, 12)
    c.shape(column, "#f3d26b", depth=34)
    plasma = c.pixels.copy()
    c.shape(column, "#9c2420", depth=34)
    c.restore(plasma, [(x0, top), (x1, top), (x1, level), (x0, level)])
    c.shape([(x0, level - 5), (x1, level - 5), (x1, level + 3), (x0, level + 3)], "#fbf3e0", depth=0)
    for left, right in ((190, 330), (x0, x1)):
        c.shape(rounded(left + 16, top + 14, left + 30, foot - 30, 7), "#ffffff", depth=0, alpha=0.35)
    for mark in range(0, 101, 5):
        y = foot - (foot - top) * mark / 100
        c.line([(x1 + 14, y), (x1 + (46 if mark % 10 == 0 else 32), y)],
               3.4 if mark % 10 == 0 else 2.2, INK)
        if mark % 10 == 0:
            c.text(x1 + 84, y, str(mark), 27)
    c.text(x1 + 86, 62, "%", 30)
    return c.save(spec.asset_id)


# ---- Q28: clotting ----------------------------------------------------------

def _blank(c: Canvas, x: float, y: float, number: str) -> None:
    c.solid(rounded(x - 104, y - 40, x + 104, y + 40, 30), "#e3e9f0", depth=18, shadow=5,
            edge="#7d8c9b")
    c.badge(x, y, number, 28)


def make_clotting(spec) -> Path:
    """Two conversions, each driven from above; the four substances are numbered."""
    c = Canvas(1200, 880)
    # A cut vessel, with platelets sticking at the wound.
    c.solid(rounded(40, 44, 520, 210, 30), "#e7a79c", depth=16, shadow=5, edge="#a9564a")
    c.solid(rounded(42, 68, 518, 186, 18), "#f7c9c0", depth=12, edge="#c98f78", width=2)
    c.shape([(250, 40), (330, 40), (316, 74), (264, 74)], "#ffffff", depth=0)
    for x, y, tilt in ((100, 112, 20), (166, 146, -10), (226, 128, 30), (380, 138, -24), (446, 112, 14),
                       (92, 160, 0), (480, 156, 30), (330, 160, 8)):
        c.solid(ellipse(x, y, 26, 17, tilt), RED_CELL, depth=12, width=1.6)
        c.shape(ellipse(x, y, 11, 6, tilt), "#a8322d", depth=5)
    for x, y in ((262, 70), (284, 62), (306, 72), (274, 86), (298, 90), (320, 88)):
        c.solid(blob(x, y, 12, 9, 0.18, seed=x), "#8c6bb8", depth=6, width=1.4)
    c.arrow([(420, 40), (330, 60)], 5, FLOW, 22)
    c.text(506, 28, "Platelets", 25, "#5c3f86")
    c.arrow([(530, 130), (640, 130)], 8, FLOW, 30)
    c.solid(rounded(652, 90, 1010, 170, 30), "#8c6bb8", depth=20, shadow=5)
    c.text(831, 130, "Thromboplastin", 29, "#ffffff")
    c.solid(ellipse(1100, 130, 52, 40), "#5a9fb0", depth=18, shadow=4)
    c.text(1100, 130, "Ca²⁺", 27, "#ffffff")
    c.text(1029, 130, "+", 34)
    drive = "#3f8f5a"
    c.arrow([(600, 340), (690, 340)], 9, FLOW, 34)
    c.line([(382, 340), (640, 340)], 9, FLOW)
    c.arrow(smooth([(760, 176), (650, 226), (540, 322)]), 8, drive, 32)
    c.arrow([(382, 580), (690, 580)], 9, FLOW, 34)
    c.arrow(smooth([(780, 386), (680, 450), (540, 562)]), 8, drive, 32)
    spots = {"prothrombin": (270, 340), "thrombin": (802, 340), "fibrinogen": (270, 580),
             "fibrin": (802, 580)}
    # The clot: a net of threads holding red cells.
    c.arrow([(912, 610), (956, 650)], 8, FLOW, 30)
    rng = Random(28)
    centre = (1040, 740)
    for k in range(5):
        a = 2 * math.pi * k / 5 + 0.4
        c.solid(ellipse(centre[0] + 58 * math.cos(a), centre[1] + 52 * math.sin(a), 32, 22, 40 * k),
                RED_CELL, depth=14, width=1.6)
    for k in range(17):
        a = math.pi * k / 17
        off = rng.uniform(-62, 62)
        dx, dy = math.cos(a), math.sin(a)
        half = math.sqrt(118 ** 2 - off ** 2)
        mid = (centre[0] - dy * off + rng.uniform(-9, 9), centre[1] + dx * off + rng.uniform(-9, 9))
        c.tube(smooth([(mid[0] - dx * half, mid[1] - dy * half), mid,
                       (mid[0] + dx * half, mid[1] + dy * half)]), 5.5, "#e9d6a2", depth=4)
    for part, at in spots.items():
        _blank(c, *at, str(spec.parts.index(part) + 1))
    return c.save(spec.asset_id)


# ---- Q29: blood glucose -----------------------------------------------------

def make_glucose_curve(spec) -> Path:
    c = Canvas(1200, 720)
    x0, x1, foot = 150, 1140, 610

    def height(value):
        return 630 - 3 * value

    level = {value: height(value) for value in (70, 100)}
    c.shape([(x0, level[100]), (x1 - 20, level[100]), (x1 - 20, level[70]), (x0, level[70])],
            "#d5ecd2", depth=0)
    for value, y in level.items():
        c.line([(x0, y), (x1 - 20, y)], 2.4, "#6aa565", 0.9)
        c.text(x0 - 46, y, str(value), 27)
    c.arrow([(x0, foot), (x0, 54)], 4, INK, 24)
    c.arrow([(x0 - 2, foot), (x1, foot)], 4, INK, 24)
    c.text(x0 + 142, 28, "glucose (mg/dL)", 27)
    c.text(x1 - 60, foot + 44, "time", 27)
    middle = height(85)
    shift = {state: height(value) - middle for state, value in GLUCOSE_LEVELS.items()}
    first, second = (shift[s] for s in spec.states)
    path = [(x, middle + first * math.exp(-((x - 400) / 84) ** 2)
             + second * math.exp(-((x - 850) / 84) ** 2)) for x in range(x0, 1111, 6)]
    c.line(path, 13, "#ffffff", 0.9)
    c.line(path, 7.5, "#b3263a")
    for x, state, letter in zip((400, 850), spec.states, spec.letters):
        y = middle + shift[state]
        c.shape(ellipse(x, y, 11, 11), "#b3263a", depth=6)
        c.badge(x, y + (-52 if state == "high" else 54), letter, 30)
    return c.save(spec.asset_id)


# ---- Q30: the circulation ---------------------------------------------------

def _scaled(points: list[Point], x: float, y: float, size: float) -> list[Point]:
    return smooth(place(points, x, y, 0, size), True)


def _brain(c: Canvas, x: float, y: float) -> None:
    c.solid(_scaled([(-78, 8), (-66, -36), (-20, -58), (34, -54), (76, -22), (80, 18), (40, 34),
                     (-10, 32), (-50, 36)], x, y, 1), "#eab0a6", depth=26, shadow=4, edge="#a8655c")
    c.solid(_scaled([(26, 34), (66, 28), (72, 48), (44, 58), (22, 50)], x, y, 1), "#d98d84", depth=12)
    c.tube([(x + 6, y + 34), (x + 14, y + 66)], 16, "#e3a298")
    for fold in ([(-60, -8), (-38, -22), (-24, -4), (-44, 14)], [(-22, -44), (-6, -26), (-14, -6), (8, 6)],
                 [(14, -48), (24, -28), (44, -30), (56, -14)], [(4, 22), (28, 14), (40, -2), (66, 8)],
                 [(-30, 26), (-14, 14), (2, -14)]):
        c.line(smooth([(x + px, y + py) for px, py in fold]), 3.4, "#a8655c", 0.85)


def _lungs(c: Canvas, x: float, y: float) -> None:
    c.tube([(x, y - 84), (x, y - 30)], 14, "#e6b9a6")
    for side in (-1, 1):
        c.solid(smooth([(x + side * px, y + py) for px, py in
                        ((16, -62), (46, -70), (82, -20), (94, 52), (80, 70), (30, 54), (14, 16))],
                       True), PINK, depth=26, shadow=4, edge="#b3566e")
        c.tube(smooth([(x, y - 34), (x + side * 22, y - 16), (x + side * 48, y + 2)]), 9, "#e6b9a6")


def _organ_heart(c: Canvas, x: float, y: float) -> None:
    c.solid(_scaled([(-78, -40), (-40, -66), (0, -48), (40, -66), (80, -40), (76, 20), (30, 76),
                     (4, 92), (-34, 68), (-76, 16)], x, y, 1), "#b5433f", depth=30, shadow=5,
            edge="#6e2226")
    for side, colour in ((-1, "#7fa6dc"), (1, "#f08a7d")):
        c.solid(smooth([(x + side * px, y + py) for px, py in
                        ((12, -34), (40, -46), (60, -28), (52, -8), (14, -8))], True), colour, depth=12)
        c.solid(smooth([(x + side * px, y + py) for px, py in
                        ((12, 6), (54, 4), (52, 28), (22, 62), (10, 56))], True), colour, depth=12)


def _liver(c: Canvas, x: float, y: float) -> None:
    c.solid(_scaled([(-96, 6), (-78, -42), (-20, -58), (50, -48), (104, -22), (76, 2), (22, 18),
                     (-24, 46), (-76, 58), (-94, 38)], x, y, 1), "#9c4a35", depth=30, shadow=5)
    c.line(smooth([(x + 18, y - 52), (x + 10, y - 14), (x + 16, y + 18)]), 3, "#6f2f20", 0.8)


def _intestine(c: Canvas, x: float, y: float) -> None:
    coil: list[Point] = []
    for row in range(4):
        xs = [x - 70 + 20 * k for k in range(8)]
        coil += [(px, y - 48 + 32 * row) for px in (xs if row % 2 == 0 else reversed(xs))]
        if row < 3:
            coil.append((x + (88 if row % 2 == 0 else -88), y - 32 + 32 * row))
    coil = smooth(coil, steps=6)
    c.line(coil, 29, "#b9714f")
    c.tube(coil, 24, "#f0b48e", depth=16)


def _kidneys(c: Canvas, x: float, y: float) -> None:
    for side in (-1, 1):
        c.solid(smooth([(x + side * px, y + py) for px, py in
                        ((26, -44), (56, -52), (82, -24), (84, 18), (60, 50), (30, 44), (36, 18),
                         (24, 0), (36, -18))], True), "#a8483f", depth=22, shadow=4)


def _arm(c: Canvas, x: float, y: float) -> None:
    c.solid(_scaled([(-100, -6), (-60, -34), (0, -38), (60, -22), (104, -16), (112, 6), (60, 14),
                     (0, 30), (-60, 28), (-100, 16)], x, y, 1), SKIN, depth=22, shadow=4, edge="#d3a184")
    c.solid(_scaled([(-78, -2), (-40, -22), (10, -24), (50, -8), (10, 8), (-40, 14)], x, y, 1),
            "#c65a55", depth=16)
    for k in (-1, 0, 1):
        c.line(smooth([(x - 66, y - 3 + 4 * k), (x - 14, y - 7 + 9 * k), (x + 38, y - 8 + 3 * k)]),
               2.2, "#8f3431", 0.7)


CIRCULATION_ROWS = (("Brain", 100, _brain), ("Lungs", 300, _lungs), ("Heart", 500, _organ_heart),
                    ("Liver", 710, _liver), ("Intestine", 890, _intestine),
                    ("Kidneys", 1060, _kidneys), ("Arm", 1200, _arm))


def make_circulation_map(spec) -> Path:
    """Every route blood takes between the main organs; red is rich in oxygen."""
    c = Canvas(1200, 1280)
    centre, west, east = 600, 210, 990
    rows = {name: y for name, y, _ in CIRCULATION_ROWS}
    width = 24
    # Vessels stop inside the organs: apart from each other where an organ has a gap.
    inner = {"Kidneys": 54, "Intestine": 72}
    c.line([(centre - 60, rows["Kidneys"]), (centre + 60, rows["Kidneys"])], width, "#8d6f9c")
    # Veins on the left run to the heart's right side, arteries on the right leave its left side.
    for name in ("Brain", "Liver", "Kidneys", "Arm"):
        y = rows[name]
        _vessel(c, [(centre - inner.get(name, 0), y), (west + 26, y), (west + 8, y + (9 if name == "Brain" else -9)),
                    (west, y + (26 if name == "Brain" else -26)), (west, rows["Heart"] - 28)],
                VEIN, width)
    for name in ("Brain", "Liver", "Intestine", "Kidneys", "Arm"):
        y = rows[name]
        _vessel(c, [(east, rows["Heart"] - 28), (east, y + (26 if name == "Brain" else -26)),
                    (east - 8, y + (9 if name == "Brain" else -9)), (east - 26, y),
                    (centre + inner.get(name, 0), y)],
                ARTERY, width)
    _vessel(c, [(west, rows["Heart"] - 28), (centre - 40, rows["Heart"] - 28)], VEIN, width)
    _vessel(c, [(centre + 40, rows["Heart"] - 28), (east, rows["Heart"] - 28)], ARTERY, width)
    # To the lungs and back, and the vein that joins the intestine to the liver.
    _vessel(c, [(centre - 36, rows["Heart"] + 20), (centre - 36, rows["Lungs"])], VEIN, width)
    _vessel(c, [(centre + 36, rows["Lungs"]), (centre + 36, rows["Heart"] - 20)], ARTERY, width)
    _vessel(c, [(centre - 40, rows["Intestine"] - 53), (centre - 40, rows["Liver"])], VEIN, width)
    for name, y, draw in CIRCULATION_ROWS:
        draw(c, centre, y)
        c.text(832, y - (46 if name != "Heart" else -30), name, 44)   # large: a tall plate prints small
    heart = rows["Heart"] - 28
    for tail, head in (
            ((west, 300), (west, 360)), ((west, 660), (west, 600)), ((west, 940), (west, 880)),
            ((290, heart), (350, heart)), ((850, heart), (910, heart)),
            ((east, 360), (east, 300)), ((east, 600), (east, 660)), ((east, 780), (east, 840)),
            ((420, 100), (360, 100)), ((420, 710), (360, 710)), ((420, 1060), (360, 1060)),
            ((420, 1200), (360, 1200)), ((880, 100), (820, 100)), ((920, 710), (860, 710)),
            ((920, 890), (860, 890)), ((920, 1060), (860, 1060)), ((920, 1200), (860, 1200)),
            ((centre - 36, 430), (centre - 36, 376)), ((centre + 36, 372), (centre + 36, 426)),
            ((centre - 40, 832), (centre - 40, 776))):
        c.arrow([tail, head], 6, "#ffffff", 22)
    return c.save(spec.asset_id)
