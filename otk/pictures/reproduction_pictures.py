"""Ovary, pregnancy-hormone, sperm-making and sex-hormone plates, drawn with the illustration kit.

The specs are in ``otk.sets._support.reproduction_diagrams``. Every picture is original.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from otk.sets._support.reproduction_diagrams import SPERM_CELLS, hormone_level

from .cell_pictures import _cell, _chromatid, _chromosome
from .illustration import INK, Canvas, Point, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

GRANULOSA = "#e48aa5"
NUCLEUS = "#7d5bb0"


# ---- Q86: inside an ovary ---------------------------------------------------

def _beads(c: Canvas, x: float, y: float, rx: float, ry: float, size: float, colour: str = GRANULOSA) -> None:
    """One ring of small round cells."""
    count = max(int(2 * math.pi * (rx + ry) / 2 / (size * 1.9)), 6)
    for k in range(count):
        a = 2 * math.pi * k / count
        px, py = x + rx * math.cos(a), y + ry * math.sin(a)
        c.solid(ellipse(px, py, size, size), colour, depth=size * 0.8, width=1.3, edge="#a8486a")
        c.shape(ellipse(px, py, size * 0.36, size * 0.36), "#8a3f78", depth=2)


def _egg(c: Canvas, x: float, y: float, r: float) -> None:
    c.solid(ellipse(x, y, r * 1.16, r * 1.16), "#fdf3f6", depth=3, width=1.6, edge="#c98aa0")
    c.solid(ellipse(x, y, r, r), "#f7d08a", depth=r * 0.6, width=2, edge="#b07a2c")
    c.solid(ellipse(x + r * 0.14, y - r * 0.08, r * 0.38, r * 0.38), "#c9a5dd", depth=r * 0.25, width=1.5, edge=NUCLEUS)


def _graafian(c: Canvas, x: float, y: float, r: float, size: float) -> Point:
    """A ripe follicle: wall, fluid and an egg on its mound. Returns the egg's centre."""
    c.solid(ellipse(x, y, r, r), "#d9708f", depth=14, shadow=4, edge="#8f3352", width=2.6)
    c.solid(ellipse(x, y, r - 9, r - 9), "#f6c3d0", depth=6, edge="#c0607f", width=1.6)
    layers = 3
    for k in range(layers):
        _beads(c, x, y, r - 9 - size * (1 + 1.75 * k), r - 9 - size * (1 + 1.75 * k), size)
    inner = r - 9 - size * (0.4 + 1.75 * layers)
    c.solid(ellipse(x, y, inner, inner), "#fbe7ee", depth=inner * 0.35, light=0.3, shade=0.18, edge="#d98aa4", width=1.6)
    ex, ey = x - inner * 0.50, y + inner * 0.36
    for ring in (inner * 0.40, inner * 0.40 - size * 1.4):
        _beads(c, ex, ey, ring, ring, size)
    _egg(c, ex, ey, inner * 0.25)
    return ex, ey


def make_ovary(spec) -> Path:
    c = Canvas(1200, 820)
    body = smooth([(120, 330), (210, 190), (380, 96), (600, 62), (810, 92), (960, 190), (1012, 330), (980, 480),
                   (880, 610), (700, 700), (480, 706), (290, 640), (170, 520), (110, 430)], True)
    c.solid(body, "#e2a05c", depth=30, shadow=9, edge="#8f5a28", width=3.4)
    c.solid(place([(px - 560, py - 385) for px, py in body], 560, 385, 0, 0.955), "#fbe6cc", depth=34, light=0.25, shade=0.16,
            edge="#d39a62", width=1.8)
    rng = Random(4)
    for _ in range(260):                    # loose tissue between the follicles
        a, d = rng.uniform(0, 6.283), math.sqrt(rng.random()) * 0.88
        px, py = 560 + 430 * d * math.cos(a), 385 + 296 * d * math.sin(a)
        turn = rng.uniform(0, 180)
        c.line(place([(-9, 0), (0, 3), (9, 0)], px, py, turn), 2, "#e3bb90", 0.75)
    for colour, dy, seed in (("#c0392f", -20, 0), ("#3f6fb5", 22, 1)):
        c.tube(smooth([(24, 372 + dy), (140, 384 + dy), (250, 372 + dy), (350, 392 + dy)]), 17, colour, depth=10)
        for k, (ex, ey) in enumerate(((430, 340 + 2.2 * dy), (446, 392 + 1.6 * dy))):
            c.tube(smooth([(340, 390 + dy), (390, (ey + 390 + dy) / 2), (ex, ey)]), 8, colour, depth=5)
    for px, py in ((236, 268), (286, 224), (262, 312), (322, 266)):
        c.solid(ellipse(px, py, 19, 19), "#eda6ba", depth=8, width=1.6, edge="#a8486a")
        _egg(c, px, py, 11)
    _beads(c, 400, 200, 33, 33, 9)
    _egg(c, 400, 200, 24)
    for ring in (62, 46):
        _beads(c, 550, 190, ring, ring, 9.5)
    c.outline(ellipse(550, 190, 73, 73), 3, "#a8486a")
    _egg(c, 550, 190, 31)
    _graafian(c, 780, 252, 122, 8.5)
    torn = smooth([(930, 520), (888, 470), (820, 470), (766, 520), (770, 590), (826, 634), (888, 612), (940, 566),
                   (900, 556), (862, 566), (834, 546), (860, 520)], True)
    c.solid(torn, "#d9708f", depth=16, shadow=3, edge="#8f3352", width=2.4)
    c.shape(smooth([(866, 524), (950, 500), (1052, 520), (1070, 566), (960, 574), (870, 562)], True), "#fbdde6", depth=10,
            alpha=0.85)
    for px, py in ((906, 502), (884, 489), (860, 486), (836, 490), (814, 501), (798, 518), (789, 540), (788, 564),
                   (798, 586), (816, 603), (840, 611), (864, 607), (886, 595)):
        c.solid(ellipse(px, py, 10, 10), GRANULOSA, depth=8, width=1.3, edge="#a8486a")
        c.shape(ellipse(px, py, 3.6, 3.6), "#8a3f78", depth=2)
    _beads(c, 1072, 548, 40, 40, 9)
    _egg(c, 1072, 548, 30)
    folds = [(600 + (86 + 9 * math.cos(9 * a)) * math.cos(a), 560 + (76 + 8 * math.cos(9 * a)) * math.sin(a))
             for a in (2 * math.pi * k / 180 for k in range(180))]
    c.solid(folds, "#f2bd3a", depth=26, shadow=4, edge="#a9761a", width=2.6)
    for k in range(9):
        a = 2 * math.pi * (k + 0.5) / 9
        c.line([(600 + 32 * math.cos(a), 560 + 28 * math.sin(a)), (600 + 76 * math.cos(a), 560 + 67 * math.sin(a))], 2.6,
               "#b9831f", 0.9)
    c.solid(blob(600, 560, 27, 22, 0.1, 3), "#c0483a", depth=10, width=1.8)
    scar = blob(362, 560, 47, 36, 0.13, 9)
    c.solid(scar, "#f7f4ee", depth=14, shadow=2, edge="#a79c8c", width=2.4)
    for k in range(4):
        c.line(smooth([(330, 546 + 9 * k), (360, 552 + 7 * k), (394, 544 + 10 * k)]), 2, "#cfc5b4")
    places = {"follicle": ((590, 160), (650, 34)), "oocyte": ((1080, 556), (1150, 690)), "luteum": ((630, 600), (690, 772)),
              "albicans": ((354, 572), (250, 740))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q87: hormones through a pregnancy --------------------------------------

def make_pregnancy_hormones(spec) -> Path:
    c = Canvas(1200, 800)
    x0, x1, top, foot = 100, 1140, 70, 690

    def at(week: float, level: float) -> Point:
        return x0 + (x1 - x0) * week / 40, foot - (foot - top) * level / 1.08
    c.shape([at(18, 0), at(22, 0), at(22, 1.08), at(18, 1.08)], "#fbeccb", depth=0)
    c.text(at(20, 0)[0], top - 18, "month 5", 25, "#8a5a14")
    for week in range(0, 41, 5):
        x = at(week, 0)[0]
        c.line([(x, top), (x, foot)], 1.4, "#cfd8e1")
        c.text(x, foot + 32, str(week), 26)
    for k in range(1, 5):
        c.line([at(0, k / 4), at(40, k / 4)], 1.4, "#cfd8e1")
    colours = {"hcg": "#2f7fa8", "luteal": "#d69a1c", "placental": "#b3263a", "fsh": "#5c3f86"}
    for name, colour in colours.items():
        path = [at(k / 5, hormone_level(name, k / 5)) for k in range(201)]
        c.line(path, 11, "#ffffff", 0.9)
        c.line(path, 6.5, colour)
    c.arrow([(x0, foot), (x0, 36)], 4, INK, 24)
    c.line([(x0, foot), (x1, foot)], 4, INK)
    c.text(x0 + 130, 24, "relative level", 27)
    c.text((x0 + x1) / 2, foot + 78, "weeks since the last period", 27)
    marks = {"hcg": (10.6, (62, -14)), "luteal": (4.6, (-26, -62)), "placental": (30, (0, -58)), "fsh": (1, (0, -62))}
    for i, part in enumerate(spec.parts):
        week, (dx, dy) = marks[part]
        x, y = at(week, hormone_level(part, week))
        c.label((x, y), (x + dx, y + dy), str(i + 1))
    return c.save(spec.asset_id)


# ---- Q88: from stem cell to sperm -------------------------------------------

def _round_cell(c: Canvas, x: float, y: float, r: float, fill: str, core: float, threads: bool = False) -> None:
    c.solid(blob(x, y, r, r * 0.95, 0.035, int(x + y)), fill, depth=r * 0.5, shadow=3, width=2)
    c.solid(ellipse(x, y, r * core, r * core), "#cdb9e8", depth=r * 0.3, width=1.8, edge=NUCLEUS)
    if threads:                             # paired chromosomes, condensing
        for k in range(5):
            a = 2 * math.pi * k / 5 + x
            px, py = x + r * core * 0.52 * math.cos(a), y + r * core * 0.52 * math.sin(a)
            for off, colour in ((-3, "#8c2f5e"), (3, "#3f5fae")):
                c.tube(place(smooth([(-9, off - 2), (0, off + 2), (9, off - 2)], steps=5), px, py, 70 * k), 4, colour,
                       depth=2)
    else:
        c.solid(ellipse(x + r * core * 0.2, y - r * core * 0.15, r * core * 0.26, r * core * 0.26), "#6b479e", depth=3,
                width=1)


def _sperm(c: Canvas, x: float, y: float, angle: float, size: float = 1.0) -> None:
    """Head at (x, y), tail trailing along ``angle``."""
    tail = [(14 + 7 * k, 6 * math.sin(k * 0.62)) for k in range(20)]
    c.line(place(tail, x, y, angle, size), 3.2 * size, "#7a6a9a")
    c.tube(place([(10, 0), (32, 2)], x, y, angle, size), 8 * size, "#d9764a", depth=4)
    c.solid(place(ellipse(-4, 0, 17, 10), x, y, angle, size), "#6b479e", depth=7, width=1.6)


def make_sperm_line(spec) -> Path:
    """A piece of a sperm tube's wall, from its outer edge below to the hollow above."""
    c = Canvas(1200, 920)
    blank = c.pixels.copy()
    c.shape(rounded(30, 40, 1040, 880, 0.1), "#fdf3ea", depth=0)
    c.shape([(30, 40), (1040, 40), (1040, 236), (30, 236)], "#f4f9fc", depth=0)
    for k in range(4):                      # nurse cells stand between the columns
        x = 84 + 252 * k
        body = smooth([(x - 66, 800), (x - 46, 690), (x - 26, 560), (x - 34, 430), (x - 20, 300), (x, 226), (x + 20, 300),
                       (x + 34, 430), (x + 26, 560), (x + 46, 690), (x + 66, 800)], True)
        c.solid(body, "#cfe3d6", depth=22, width=2, edge="#7aa38a")
        c.solid(ellipse(x, 640, 19, 30), "#9fc4ae", depth=10, width=1.8, edge="#4f7f64")
    c.tube([(-40, 822), (1300, 822)], 26, "#d9a55e", depth=12)
    c.shape([(30, 836), (1040, 836), (1040, 880), (30, 880)], "#f3d3c4", depth=0)
    for k in range(9):
        c.solid(ellipse(80 + 118 * k, 859, 42, 9), "#d98f86", depth=6, width=1.6, edge="#9d5148")
    for k in range(5):
        x = -42 + 252 * k
        for dx in (-36, 36):
            _round_cell(c, x + dx, 760, 40, "#f4b183", 0.58)
        _round_cell(c, x, 616, 63, "#f0c36b", 0.62, threads=True)
        for dx in (-41, 41):
            _round_cell(c, x + dx, 478, 40, "#a9cbe8", 0.56)
        for dx, y in ((-60, 384), (-21, 356), (21, 356), (60, 384)):
            _round_cell(c, x + dx, y, 21, "#c3e0b0", 0.6)
    for k, (x, y) in enumerate(((124, 218), (294, 214), (374, 212), (548, 214), (628, 210), (800, 214), (880, 212),
                                (60, 212), (980, 214), (220, 136), (708, 132))):
        _sperm(c, x, y, -96 + 14 * (k % 3), 0.86)
    for x0, y0, x1, y1 in ((0, 0, 31, 920), (1040, 0, 1200, 920), (0, 0, 1200, 41), (0, 880, 1200, 920)):
        c.restore(blank, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    c.outline([(31, 41), (1040, 41), (1040, 880), (31, 880)], 3, "#8b98a6")
    places = {"spermatogonium": ((1010, 772), (1140, 772)), "primary": ((986, 632), (1140, 632)),
              "secondary": ((1012, 488), (1140, 488)), "spermatid": ((1026, 384), (1140, 384))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q89: where the sex hormones are made -----------------------------------

def _tubule(c: Canvas, x: float, y: float, r: float) -> None:
    c.solid(ellipse(x, y, r, r), "#d9a55e", depth=12, shadow=4, edge="#8a6230", width=2.6)
    c.shape(ellipse(x, y, r - 9, r - 9), "#fbe9d6", depth=6)
    for ring, size, fill in ((r - 24, 14, "#f4b183"), (r - 55, 17, "#f0c36b"), (r - 85, 11, "#c3e0b0")):
        count = int(2 * math.pi * ring / (size * 2.25))
        for k in range(count):
            a = 2 * math.pi * k / count
            px, py = x + ring * math.cos(a), y + ring * math.sin(a)
            c.solid(ellipse(px, py, size, size), fill, depth=size * 0.6, width=1.5)
            c.shape(ellipse(px, py, size * 0.5, size * 0.5), "#7d5bb0", depth=3)
    c.solid(ellipse(x, y, r - 101, r - 101), "#f4f9fc", depth=10, light=0.2, shade=0.12, edge="#cbbfae", width=1.4)
    for k in range(7):
        a = 2 * math.pi * k / 7
        _sperm(c, x + (r - 112) * math.cos(a), y + (r - 112) * math.sin(a), math.degrees(a) + 180, 0.3)


def make_gonad_hormones(spec) -> Path:
    c = Canvas(1200, 800)
    blank = c.pixels.copy()
    frames = ((90, 70, 560, 780), (640, 70, 1110, 780))
    for x0, y0, x1, y1 in frames:
        c.shape(rounded(x0, y0, x1, y1, 0.1), "#fae3d8" if x0 < 100 else "#fbe6cc", depth=0)
    rng = Random(3)
    for _ in range(150):
        px, py = rng.uniform(640, 1110), rng.uniform(70, 780)
        c.line(place([(-10, 0), (0, 3), (10, 0)], px, py, rng.uniform(0, 180)), 2, "#e3bb90", 0.8)
    for x, y in ((170, 210), (478, 178), (150, 640), (478, 632)):
        _tubule(c, x, y, 152)
    c.tube([(326, 20), (322, 130), (330, 230), (322, 400), (318, 600), (324, 850)], 22, "#c0392f", depth=12)
    for x, y in ((322, 338), (290, 392), (352, 392), (318, 446), (282, 334), (366, 336), (262, 440), (372, 448), (322, 500)):
        c.solid(blob(x, y, 29, 26, 0.09, x + y), "#e9824e", depth=13, shadow=2, width=2, edge="#97431c")
        c.solid(ellipse(x, y, 11, 11), "#7d3a5c", depth=5, width=1.3)
        for k in range(5):
            a = 1.26 * k
            c.shape(ellipse(x + 19 * math.cos(a), y + 17 * math.sin(a), 3.6, 3.6), "#fbe3a0", depth=2)
    _graafian(c, 868, 424, 204, 11)
    for x0, y0, x1, y1 in ((0, 0, 91, 800), (560, 0, 641, 800), (1110, 0, 1200, 800), (0, 0, 1200, 71), (0, 780, 1200, 800)):
        c.restore(blank, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    for x0, y0, x1, y1 in frames:
        c.outline([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 3, "#8b98a6")
    c.text(325, 36, "Testis", 32)
    c.text(875, 36, "Ovary", 32)
    places = {"leydig": ((290, 400), (42, 420)), "spermatocyte": ((102, 724), (42, 746)),
              "granulosa": ((1032, 340), (1158, 270)), "oocyte": ((806, 470), (598, 560))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q90: which cells still have a Y ----------------------------------------

SHAPES = {"autosome": (104, "#3f6fb5"), "X": (84, "#c0392f"), "Y": (46, "#3f8f4f")}


def make_sperm_chromosomes(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for (x, y), part in zip(corners, spec.parts):
        cx, cy = x + 300, y + 200
        r = {"primary": 176, "secondary_x": 142}.get(part, 112)
        _cell(c, cx, cy, r, r * 0.96)
        cell = SPERM_CELLS[part]
        spots = {4: ((-88, -26), (-40, -26), (40, 16), (96, 16)), 2: ((-42, 0), (40, 0))}[len(cell)]
        for k, ((name, strands), (dx, dy)) in enumerate(zip(cell, spots)):
            length, colour = SHAPES[name]
            if name == "autosome" and (k == 1 or part == "spermatid_y"):
                colour = mix(colour, "#ffffff", 0.45)
            (_chromosome if strands == 2 else lambda *a: _chromatid(*a[:4], 8, a[4], 0))(c, cx + dx, cy + dy, length, colour)
            if name != "autosome":
                c.text(cx + dx, cy + dy + length / 2 + 24, name, 29, mix(colour, "#101820", 0.3))
    _letters(c, corners)
    return c.save(spec.asset_id)
