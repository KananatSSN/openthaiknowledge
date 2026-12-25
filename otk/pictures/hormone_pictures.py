"""Signal routes, the pituitary's targets, glands, cortisol, gland removal and growth.

Drawn with the illustration kit from ``otk.sets._support.hormone_diagrams``. Every picture
is original.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from otk.sets._support.hormone_diagrams import CORTISOL_CASES, HEIGHTS, REMOVALS

from .body_pictures import _bust
from .homeostasis_pictures import _half_brain, _kidney
from .illustration import INK, Canvas, Point, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels
from .reproduction_pictures import _beads, _egg

NEURON, SIGNAL, GLAND, TARGET = "#e9b94e", "#8c4fa8", "#e58f6a", "#7fb0d8"
CORTEX = "#e8b64c"


# ---- Q121: how a signal reaches its target ----------------------------------

def _dots(c: Canvas, spots, size: float = 6.5) -> None:
    for x, y in spots:
        c.solid(ellipse(x, y, size, size), SIGNAL, depth=4, width=1.3)


def _neuron(c: Canvas, x: float, y: float, axon: list[Point]) -> None:
    """A nerve cell body at (x, y) with its axon ending in a knob."""
    edge = mix(NEURON, "#3a2a1c", 0.45)
    for turn in (105, 150, 190, 235, 280):
        tip = place([(66, 0)], x, y, turn)[0]
        c.line(smooth([(x, y), place([(40, 5)], x, y, turn)[0], tip]), 11, edge)
        c.line(smooth([(x, y), place([(40, 5)], x, y, turn)[0], tip]), 7, NEURON)
    path = smooth([(x, y), *axon])
    c.line(path, 17, edge)
    c.tube(path, 12, NEURON)
    c.solid(ellipse(*axon[-1], 30, 27), NEURON, depth=14, shadow=2, edge=edge, width=2.2)
    c.solid(ellipse(x, y, 36, 33), NEURON, depth=20, shadow=2, edge=edge, width=2.2)
    c.solid(ellipse(x, y, 14, 14), "#8f7cc3", depth=8, width=1.6)


def _tissue_cell(c: Canvas, x: float, y: float, colour: str, r: float = 42, receptors: float | None = None) -> None:
    c.solid(blob(x, y, r, r * 0.92, 0.04, int(x + y)), colour, depth=20, shadow=2, width=2.2)
    c.solid(ellipse(x, y, r * 0.36, r * 0.36), "#8f7cc3", depth=8, width=1.6)
    if receptors is not None:                       # receptors on the side the signal comes from
        for off in (-34, 0, 34):
            c.line(place([(r - 4, 0), (r + 9, 0)], x, y, receptors + off), 6, "#2f5f94")
            c.line(place([(r + 17, -7), (r + 9, 0), (r + 17, 7)], x, y, receptors + off), 5, "#2f5f94")


def _bloodstream(c: Canvas, x: float, y: float) -> None:
    c.line([(x + 58, y), (x + 518, y)], 82, "#93393a")
    c.tube([(x + 58, y), (x + 518, y)], 72, "#e58a82", depth=30)
    for k, dy in enumerate((14, -16, 16, -12, 14, -15)):
        c.solid(ellipse(x + 84 + 84 * k, y + dy, 17, 11, 12 * (k % 3) - 10), "#c23a38", depth=9, width=1.5)


def make_signal_routes(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for (x, y), part in zip(corners, spec.parts):
        rng = Random(9)
        if part == "synapse":
            _neuron(c, x + 150, y + 196, [(x + 230, y + 200), (x + 310, y + 192), (x + 372, y + 196)])
            _tissue_cell(c, x + 480, y + 196, TARGET, 56, 180)
            _dots(c, [(x + 380 + rng.uniform(-13, 13), y + 196 + rng.uniform(-13, 13)) for _ in range(6)], 5)
            _dots(c, [(x + 407 + rng.uniform(-2, 8), y + 196 + 7.5 * k) for k in range(-4, 5)], 4.6)
            continue
        if part == "local_signal":
            for px, py in ((160, 230), (232, 296), (152, 316)):
                _tissue_cell(c, x + px, y + py, GLAND)
            for px, py, turn in ((392, 116, 145), (446, 214, 180), (396, 310, 205)):
                _tissue_cell(c, x + px, y + py, TARGET, 42, turn)
            _dots(c, [(x + rng.uniform(232, 350), y + rng.uniform(140, 268)) for _ in range(24)])
            continue
        vessel = y + 236
        _bloodstream(c, x, vessel)
        if part == "neurohormone":
            _neuron(c, x + 150, y + 96, [(x + 214, y + 104), (x + 262, y + 128), (x + 272, y + 172)])
        else:
            for px, py in ((168, 122), (246, 92), (252, 158)):
                _tissue_cell(c, x + px, y + py, GLAND)
        _tissue_cell(c, x + 470, y + 340, TARGET, 36, 270)
        _dots(c, [(x + 266 + rng.uniform(-24, 24), vessel - 24 + rng.uniform(-12, 10)) for _ in range(7)])
        _dots(c, [(x + 300 + 24 * k, vessel + 14 * math.sin(1.7 * k)) for k in range(7)])
        _dots(c, [(x + 466 + dx, vessel + dy) for dx, dy in ((-14, 22), (4, 34), (16, 20), (-4, 48))])
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q122: what the pituitary's hormones act on -----------------------------

def _thyroid(c: Canvas, x: float, y: float, size: float) -> None:
    c.solid(rounded(x - 30 * size, y - 96 * size, x + 30 * size, y + 92 * size, 12 * size), "#f0dcc8", depth=16 * size, edge="#b79a7c")
    for k in range(6):
        c.tube([(x - 25 * size, y + (-78 + 31 * k) * size), (x + 25 * size, y + (-78 + 31 * k) * size)], 9 * size, "#dcbfa3")
    c.solid(rounded(x - 26 * size, y + 4 * size, x + 26 * size, y + 38 * size, 12 * size), "#b5483f", depth=10 * size)
    for side in (-1, 1):
        c.solid(smooth([(x + side * px * size, y + py * size) for px, py in
                        ((18, 0), (26, -46), (50, -70), (70, -34), (66, 26), (44, 52), (22, 34))], True), "#b5483f", depth=20 * size,
                shadow=3, edge="#742722", width=2.4)


def _adrenal(c: Canvas, x: float, y: float, size: float, flip: int = 1) -> None:
    """The gland alone: a yellow cortex round a dark medulla; (x, y) is its base."""
    def at(points):
        return smooth([(x + flip * px * size, y + py * size) for px, py in points], True)
    c.solid(at([(-74, 6), (-52, -40), (-4, -66), (46, -42), (70, 8), (6, -14)]), CORTEX, depth=14 * size, shadow=3, edge="#8f6a1e", width=2.6)
    c.shape(at([(-48, -10), (-34, -32), (-4, -46), (30, -30), (46, -8), (4, -26)]), "#a5563a", depth=5 * size)


def make_pituitary_targets(spec) -> Path:
    c = Canvas(1200, 830)
    line = "#8b98a6"
    for path in ([(548, 270), (420, 330), (270, 360), (200, 420)], [(578, 284), (550, 350), (490, 410), (462, 470)],
                 [(622, 284), (650, 350), (712, 410), (738, 470)], [(652, 270), (780, 330), (930, 360), (1000, 420)]):
        c.arrow(smooth(path), 7, line, 28)
    _half_brain(c, 606, 116, 1.45)
    c.solid(ellipse(586, 226, 34, 27), "#8c6bb8", depth=16, shadow=4, width=2.6)
    _thyroid(c, 190, 570, 1.25)
    _kidney(c, 452, 690, 1.0)
    _adrenal(c, 458, 594, 1.0)
    # An ovary with a growing follicle in it.
    c.tube(smooth([(640, 640), (606, 660), (590, 706)]), 16, "#e3a298")
    c.solid(blob(742, 620, 108, 82, 0.05, 4), "#e2a05c", depth=26, shadow=5, edge="#8f5a28", width=3)
    c.solid(blob(742, 620, 98, 73, 0.05, 4), "#fbe6cc", depth=22, width=1.6, edge="#d39a62")
    c.solid(ellipse(778, 614, 46, 46), "#f6c3d0", depth=8, edge="#c0607f", width=2)
    for ring in (38, 27):
        _beads(c, 778, 614, ring, ring, 5.6)
    _egg(c, 778, 614, 15)
    for px, py in ((682, 594), (694, 648), (726, 580)):
        c.solid(ellipse(px, py, 15, 15), "#eda6ba", depth=7, width=1.6, edge="#a8486a")
        _egg(c, px, py, 8)
    # Skin with pigment cells at the foot of its outer layer.
    c.solid(rounded(900, 480, 1140, 750, 12), "#f0c3a8", depth=16, shadow=6, edge="#a8765a", width=2.6)
    for row in range(4):
        for k in range(7):
            px, py = 918 + 34 * k - 9 * (row % 2), 502 + 27 * row
            c.solid(rounded(max(px - 15, 903), py - 11, min(px + 17, 1137), py + 11, 8), mix("#d99a78", "#8a5236", 0.09 * row), depth=6, width=1.2)
    for px in (956, 1022, 1086):
        for turn in (-150, -110, -70, -30):
            c.line(smooth([(px, 620), place([(28, 4)], px, 620, turn)[0], place([(48, -2)], px, 620, turn)[0]]), 6, "#4a2f22")
        c.solid(ellipse(px, 622, 20, 14), "#5b3a2a", depth=8, width=1.8)
    for k in range(5):
        c.line(smooth([(914, 662 + 19 * k), (980, 656 + 19 * k), (1050, 666 + 19 * k), (1126, 658 + 19 * k)]), 2.4, "#d69c80")
    places = {"thyroid": ((248, 566), (330, 640)), "adrenal_cortex": ((400, 582), (356, 520)), "ovary": ((820, 640), (850, 730)),
              "skin": ((1022, 622), (1100, 430))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q123: glands in the body -----------------------------------------------

def make_body_glands(spec) -> Path:
    c = Canvas(1200, 1400)
    _bust(c)
    c.tube([(604, 470), (604, 720)], 44, "#f0dcc8", depth=16)
    for k in range(10):
        c.tube([(588, 480 + 25 * k), (620, 480 + 25 * k)], 9, "#dcbfa3")
    _thyroid(c, 604, 556, 0.86)
    for px, py in ((566, 530), (642, 530), (566, 588), (642, 588)):
        c.solid(ellipse(px, py, 9, 9), "#f2d04a", depth=6, width=2, edge="#7a5a10")
    for side in (-1, 1):
        c.solid(smooth([(600 + side * px, 1010 + py) for px, py in
                        ((82, -78), (146, -88), (196, -30), (192, 50), (140, 100), (88, 76), (104, 28), (84, 0), (102, -34))], True), "#a8483f",
                depth=32, shadow=5, width=3)
        _adrenal(c, 600 + side * 136, 926, 0.98, side)
    pancreas = smooth([(520, 868), (560, 836), (604, 850), (680, 826), (760, 800), (822, 790), (832, 812), (770, 836), (694, 866),
                       (610, 894), (572, 930), (530, 916)], True)
    c.solid(pancreas, "#f0c27a", depth=22, shadow=5, edge="#a0712c", width=2.8)
    rng = Random(2)
    for k in range(44):
        t = rng.random()
        px, py = 550 + 250 * t, 882 - 74 * t + rng.uniform(-19, 19) * (1 - 0.45 * t)
        c.solid(ellipse(px, py, 7, 6), "#e3ab5c", depth=4, width=1)
    for px, py in ((580, 872), (640, 868), (706, 846), (764, 820)):
        c.solid(ellipse(px, py, 9, 8), "#7d5bb0", depth=5, width=1.4)
    c.crop(1180)
    c.shape([(0, 1166), (1200, 1166), (1200, 1180), (0, 1180)], "#ffffff", depth=0)    # a clean cut above the edge
    places = {"thyroid": ((654, 554), (1080, 500)), "parathyroid": ((566, 588), (120, 588)), "adrenal": ((452, 872), (120, 850)),
              "pancreas": ((764, 820), (1080, 760))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q124: ACTH and cortisol ------------------------------------------------

def make_cortisol_levels(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for (x, y), part in zip(corners, spec.parts):
        foot, unit = y + 334, 66
        c.arrow([(x + 254, y + 82), (x + 350, y + 82)], 6, "#8b98a6", 24)
        c.line([(x + 188, y + 34), (x + 192, y + 62)], 12, "#c97f6a")
        c.solid(ellipse(x + 192, y + 84, 34, 27), "#8c6bb8", depth=15, shadow=3, width=2.4)
        _adrenal(c, x + 420, y + 112, 0.92)
        normal = foot - unit
        c.shape([(x + 96, normal - 13), (x + 516, normal - 13), (x + 516, normal + 13), (x + 96, normal + 13)], "#cfe6cf", depth=0)
        c.text(x + 306, normal, "normal", 20, "#3f7a3f")
        for px, level, colour, name in zip((x + 192, x + 420), CORTISOL_CASES[part], ("#8c6bb8", CORTEX), ("ACTH", "cortisol")):
            c.solid(rounded(px - 38, foot - unit * level, px + 38, foot, min(6, unit * level / 2)), colour, depth=14, width=2)
            c.text(px, foot + 24, name, 23)
        c.line([(x + 96, foot), (x + 516, foot)], 3, INK)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q125: the blood after a gland is taken out -----------------------------

def make_gland_removal(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for (x, y), part in zip(corners, spec.parts):
        name, unit, usual, (low, high), days, values = REMOVALS[part]
        x0, x1, top, foot = x + 126, x + 524, y + 78, y + 312

        def level(value, low=low, high=high, top=top, foot=foot):
            return foot - (foot - top) * (value - low) / (high - low)
        c.shape([(x0, level(usual[1])), (x1, level(usual[1])), (x1, level(usual[0])), (x0, level(usual[0]))], "#cfe6cf", depth=0)
        for k in range(5):
            value = low + (high - low) * k / 4
            c.line([(x0, level(value)), (x1, level(value))], 1.6, "#d5dde5")
            c.text(x0 - 32, level(value), f"{value:g}", 20)
        for k in range(6):
            px = x0 + (x1 - x0) * k / 5
            c.line([(px, foot), (px, foot + 7)], 2.4, INK)
            c.text(px, foot + 24, f"{days * k / 5:g}", 20)
        c.line([(x0, top - 6), (x0, foot), (x1, foot)], 3, INK)
        path = [(x0 + (x1 - x0) * k / 5, level(value)) for k, value in enumerate(values)]
        c.line(smooth(path), 8, "#ffffff", 0.9)
        c.line(smooth(path), 5, "#c8352c")
        for point in path:
            c.solid(ellipse(*point, 6, 6), "#ffffff", depth=0, width=2.8, edge="#c8352c")
        c.text((x0 + x1) / 2, foot + 54, "days after removal", 21)
        c.text(x0 + 118, y + 42, f"{name} ({unit})", 24)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q126: height and growth hormone ----------------------------------------

def make_height_curves(spec) -> Path:
    c = Canvas(1200, 830)
    x0, x1, top, foot = 130, 960, 70, 716
    tones = {"normal": "#3f9a5c", "lacks_sth": "#c8352c", "excess_sth": "#3f78c4", "early_puberty": "#d98a24"}
    for k in range(6):
        y = foot - (foot - top) * k / 5
        c.line([(x0, y), (x1, y)], 1.8, "#d5dde5")
        c.text(x0 - 40, y, str(50 * k), 26)
    for k in range(11):
        px = x0 + (x1 - x0) * k / 10
        c.line([(px, foot), (px, foot + 9)], 2.6, INK)
        c.text(px, foot + 32, str(2 * k), 26)
    c.line([(x0, top - 14), (x0, foot), (x1, foot)], 3.6, INK)
    for name, heights in HEIGHTS.items():
        path = [(x0 + (x1 - x0) * k / 10, foot - (foot - top) * height / 250) for k, height in enumerate(heights)]
        c.line(smooth(path), 11, "#ffffff", 0.9)
        c.line(smooth(path), 6.5, tones[name])
        shift = {"normal": -20, "early_puberty": 14, "lacks_sth": 24}.get(name, 0)
        c.label((x1, path[-1][1]), (1080, path[-1][1] + shift), str(spec.parts.index(name) + 1))
    c.text(x0 + 96, 34, "height (cm)", 27)
    c.text((x0 + x1) / 2, 796, "age (years)", 27)
    return c.save(spec.asset_id)
