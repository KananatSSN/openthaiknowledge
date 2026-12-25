"""Nerve, brain and sense-organ plates, drawn with the illustration kit.

The specs are in ``otk.sets._support.nerve_diagrams``. Every picture is original.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from otk.sets._support.nerve_diagrams import BRAIN_SHARES, RETINA, SPOT_PLACES

from .illustration import INK, Canvas, Point, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

FLOW = "#54606e"
NERVE = "#e39a1f"
CORTEX, CORTEX_EDGE = "#eab0a6", "#a8655c"
BONE = "#f4ead0"


# ---- Q41: an action potential -----------------------------------------------

SPIKE = ((0, -70), (1, -70), (1.45, -66), (1.85, -55), (2.12, -10), (2.36, 33), (2.52, 40),
         (2.74, 27), (3.08, -20), (3.38, -62), (3.70, -80), (4.10, -84), (4.70, -77), (5.40, -71),
         (6.2, -70), (7.6, -70))
SPIKE_MARKS = {"rest": ((0.55, -70), (0, -62)), "rising": ((2.12, -10), (-70, 0)),
               "falling": ((3.08, -20), (72, 0)), "undershoot": ((4.10, -84), (0, 58))}


def make_action_potential(spec) -> Path:
    c = Canvas(1200, 740)

    def at(t, volts):
        return (170 + 128 * t, 270 - 3.6 * volts)
    c.shape([(172, 40), (1150, 40), (1150, 662), (172, 662)], "#f5f8fb", depth=0)
    for volts, name in ((40, "+40"), (0, "0"), (-55, "−55"), (-70, "−70")):
        y = at(0, volts)[1]
        if volts != 40:
            for x in range(178, 1146, 26):
                c.line([(x, y), (x + 13, y)], 2, "#e0533f" if volts == -55 else "#a9b6c2")
        c.line([(160, y), (172, y)], 3, INK)
        c.text(118, y + (8 if volts == -70 else -6 if volts == -55 else 0), name, 27)
    c.text(1050, at(0, -55)[1] - 22, "threshold", 24, "#c23b2a")
    c.arrow([(172, 664), (172, 26)], 4, INK, 24)
    c.arrow([(170, 664), (1172, 664)], 4, INK, 24)
    c.text(222, 26, "mV", 28)
    c.text(1110, 700, "time", 27)
    path = smooth([at(*p) for p in SPIKE])
    c.line(path, 14, "#ffffff", 0.9)
    c.line(path, 8, "#2f6fb3")
    for i, part in enumerate(spec.parts):
        spot, (dx, dy) = SPIKE_MARKS[part]
        x, y = at(*spot)
        c.shape(ellipse(x, y, 11, 11), "#2f6fb3", depth=6)
        c.badge(x + dx, y + dy, str(i + 1), 29)
    return c.save(spec.asset_id)


# ---- Q42: a synapse ---------------------------------------------------------

def _membrane(c: Canvas, x0: float, x1: float, y: float) -> None:
    """A bilayer seen on edge: two rows of heads with their tails between."""
    c.shape(rounded(x0, y - 22, x1, y + 22, 8), "#f6e7bf", depth=8)
    x = x0 + 10
    while x <= x1 - 8:
        for side in (-1, 1):
            c.line([(x, y + side * 14), (x - 2, y + side * 2)], 2, "#cdb06a")
            c.solid(ellipse(x, y + side * 21, 8.5, 8.5), "#e2b04a", depth=6, width=1.3)
        x += 18.4


def _ion(c: Canvas, x: float, y: float, name: str, colour: str) -> None:
    c.solid(ellipse(x, y, 33, 33), colour, depth=18, shadow=3)
    c.text(x, y, name, 25, "#ffffff")


def make_synapse(spec) -> Path:
    c = Canvas(1200, 900)
    c.shape(rounded(14, 470, 1186, 886, 26), "#fdf1df", depth=0)
    bulb = smooth([(520, 14), (516, 90), (430, 150), (330, 220), (318, 310), (390, 362), (600, 374),
                   (810, 362), (882, 310), (870, 220), (770, 150), (684, 90), (680, 14)])
    c.solid(bulb, "#f7d9a0", depth=40, shadow=8, edge="#b07d2e", width=4)
    dot = "#8c4fa8"
    rng = Random(42)

    def vesicle(x, y):
        c.solid(ellipse(x, y, 35, 35), "#fbf1dc", depth=14, shadow=2, edge="#b07d2e")
        for k in range(7):
            a, r = 2.4 * k, 6 + 2.5 * k
            c.shape(ellipse(x + r * math.cos(a), y + r * math.sin(a), 5.4, 5.4), dot, depth=4)
    for x, y in ((440, 230), (532, 180), (628, 150), (716, 214), (800, 258), (580, 262), (664, 292)):
        vesicle(x, y)
    for x in (470, 760):                # opening into the cleft
        c.shape(ellipse(x, 366, 33, 27), "#ffffff", depth=0)
        c.line(smooth([(x - 36, 372), (x - 29, 346), (x, 332), (x + 29, 346), (x + 36, 372)]), 4,
               "#b07d2e")
    for k in range(34):
        c.shape(ellipse(330 + 540 * rng.random(), 392 + 62 * rng.random(), 5.4, 5.4), dot, depth=4)
    _membrane(c, 14, 1186, 520)
    # Two channels held open by the transmitter.
    colour = {"Na⁺": "#d9603b", "K⁺": "#2f7fa8", "Cl⁻": "#4f8f4a", "Ca²⁺": "#8a5fb0"}[spec.ion]
    for x in (430, 770):
        c.shape(rounded(x - 58, 484, x + 58, 556, 4), "#fdf1df", depth=0)
        for side in (-1, 1):
            c.solid(smooth([(x + side * 26, 470), (x + side * 70, 462), (x + side * 84, 510),
                            (x + side * 76, 578), (x + side * 34, 584), (x + side * 24, 530)], True),
                    "#6f9fd8", depth=20, shadow=3)
            c.shape(ellipse(x + side * 56, 462, 8, 8), dot, depth=5)
        ends = [(x, 448), (x, 640)] if spec.way == "in" else [(x, 640), (x, 440)]
        c.line(ends, 15, "#ffffff", 0.85)
        c.arrow(ends, 8, colour, 32)
        for dx, dy in ((-66, 690), (0, 712), (66, 690)):
            _ion(c, x + dx, dy, spec.ion, colour)
    c.text(1070, 440, "outside", 28, "#6a5a3a")
    c.text(1080, 600, "inside", 28, "#6a5a3a")
    c.solid(rounded(500, 790, 700, 856, 22), "#ffffff", depth=0, edge="#9aa7b4", width=3)
    c.text(600, 824, "−70 mV", 32)
    return c.save(spec.asset_id)


# ---- Q43: the embryo's brain ------------------------------------------------

TUBE_BADGES = {"forebrain": (214, 74), "midbrain": (452, 60), "hindbrain": (690, 80),
               "spinal_cord": (990, 214)}


def make_neural_tube(spec) -> Path:
    """The neural tube of an embryo from the side, its front end swollen in three."""
    c = Canvas(1200, 640)
    body = smooth([(80, 330), (90, 190), (220, 118), (450, 104), (680, 128), (900, 252), (1080, 316),
                   (1172, 380), (1130, 470), (980, 520), (760, 560), (560, 586), (400, 540),
                   (250, 540), (120, 460)], True)
    c.solid(body, "#fbe3d3", depth=60, shadow=9, edge="#d3a184", width=3)
    for k in range(8):                  # the row of muscle blocks along the back
        x = 712 + 42 * k
        y = 336 + 14.5 * k
        c.solid(place(rounded(-16, -25, 16, 27, 9), x, y + 14, 16), "#f0c3ab", depth=12,
                edge="#d3a184", width=1.6)
    c.solid(ellipse(560, 480, 78, 62), "#d9756b", depth=30, edge="#a3453d")          # heart
    parts = (
        ("spinal_cord", smooth([(690, 226), (820, 262), (960, 314), (1130, 384), (1124, 410),
                                (950, 356), (810, 312), (680, 300)], True), "#f2cf6b"),
        ("hindbrain", smooth([(540, 196), (610, 156), (700, 176), (752, 240), (740, 296), (660, 310),
                              (580, 292), (536, 250)], True), "#7fb58a"),
        ("midbrain", smooth([(376, 176), (440, 140), (520, 150), (566, 206), (556, 262), (490, 282),
                             (410, 268), (372, 222)], True), "#7fa6dc"),
        ("forebrain", smooth([(120, 300), (136, 214), (220, 164), (330, 160), (400, 206), (402, 272),
                              (330, 316), (300, 372), (220, 396), (146, 366)], True), "#ef9a9a"),
    )
    for _, shape, colour in parts:
        c.solid(shape, colour, depth=30, shadow=3, width=2.6)
    c.solid(ellipse(244, 306, 36, 36), "#4a4f66", depth=20)                          # eye
    c.shape(ellipse(244, 306, 15, 15), "#1f2433", depth=6)
    tips = {"forebrain": (226, 206), "midbrain": (466, 190), "hindbrain": (650, 210),
            "spinal_cord": (900, 316)}
    for i, part in enumerate(spec.parts):
        c.label(tips[part], TUBE_BADGES[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q44: four nervous systems ----------------------------------------------

def _nerve(c: Canvas, points: list[Point], width: float = 6) -> None:
    c.line(points, width + 3, "#8f5a0c")
    c.line(points, width, NERVE)


def _ganglion(c: Canvas, x: float, y: float, rx: float, ry: float | None = None) -> None:
    c.solid(ellipse(x, y, rx, ry or rx), NERVE, depth=rx * 0.7, edge="#8f5a0c")


def _hydra_panel(c: Canvas, x: float, y: float) -> None:
    skin = "#c9e3b4"
    for dx, tip_x, tip_y in ((-34, -178, 64), (-22, -104, 26), (-6, -30, 20), (10, 56, 22),
                             (24, 128, 34), (36, 190, 78)):
        path = smooth([(x + 288 + dx, y + 170), (x + 288 + dx * 1.8, y + 116),
                       (x + 288 + tip_x, y + tip_y)])
        c.tube(path, 21, skin, depth=12)
        _nerve(c, path[2:-2], 2.6)
    body = smooth([(x + 238, y + 160), (x + 288, y + 142), (x + 338, y + 160), (x + 342, y + 260),
                   (x + 322, y + 340), (x + 344, y + 372), (x + 232, y + 372), (x + 254, y + 340),
                   (x + 234, y + 260)], True)
    c.solid(body, skin, depth=26, shadow=4)
    nodes = [(x + 256 + 32 * (k % 3) + (8 if (k // 3) % 2 else -4), y + 178 + 34 * (k // 3))
             for k in range(15)]
    for i, a in enumerate(nodes):
        for b in nodes[i + 1:]:
            if math.dist(a, b) < 46:
                c.line([a, b], 3, "#b8730f")
    for node in nodes:
        _ganglion(c, *node, 5)


def _starfish_panel(c: Canvas, x: float, y: float) -> None:
    cx, cy = x + 288, y + 208
    star = []
    for k in range(10):
        r, a = (186 if k % 2 == 0 else 70), math.radians(-90 + 36 * k)
        if k % 2 == 0:
            star += [(cx + r * math.cos(a - 0.09), cy + r * math.sin(a - 0.09)),
                     (cx + r * math.cos(a + 0.09), cy + r * math.sin(a + 0.09))]
        else:
            star.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    c.solid(smooth(star, True), "#f2a27a", depth=30, shadow=5)
    for k in range(5):
        a = math.radians(-90 + 72 * k)
        _nerve(c, [(cx + 34 * math.cos(a), cy + 34 * math.sin(a)),
                   (cx + 160 * math.cos(a), cy + 160 * math.sin(a))], 6)
        for r in (70, 96, 122):
            for side in (-1, 1):
                c.line([(cx + r * math.cos(a), cy + r * math.sin(a)),
                        (cx + (r + 9) * math.cos(a + side * 0.15 * 100 / r),
                         cy + (r + 9) * math.sin(a + side * 0.15 * 100 / r))], 2.4, "#b8730f")
    ring = ellipse(cx, cy, 34, 34)
    _nerve(c, [*ring, ring[0]], 7)


def _planarian_panel(c: Canvas, x: float, y: float) -> None:
    def at(px, py):
        return (x + 70 + px, y + 205 + py)
    body = [at(0, 0), at(26, -44), at(60, -58), at(74, -86), at(108, -56), at(210, -66), at(330, -54),
            at(446, -4), at(446, 4), at(330, 54), at(210, 66), at(108, 56), at(74, 86), at(60, 58),
            at(26, 44)]
    c.solid(smooth(body, True), "#b9a58f", depth=26, shadow=5)
    for side in (-1, 1):
        _nerve(c, smooth([at(58, side * 16), at(130, side * 32), at(250, side * 32), at(400, side * 8)]), 6)
    for k in range(8):
        px = 120 + 34 * k
        half = 32 if px < 260 else 32 - (px - 260) * 0.17
        _nerve(c, [at(px, -half), at(px, half)], 3)
    for side in (-1, 1):
        _ganglion(c, *at(56, side * 17), 21, 17)
        c.solid(ellipse(*at(34, side * 31), 8, 10), "#ffffff", depth=4, width=1.4, edge="#4a3f35")
        c.shape(ellipse(*at(37, side * 29), 4, 5), "#2a2420", depth=0)


def _squid_panel(c: Canvas, x: float, y: float) -> None:
    def at(px, py):
        return (x + px, y + 205 + py)
    skin = "#e6b3c0"
    for k, (dy, end) in enumerate(((-34, -96), (-20, -52), (-7, -18), (7, 20), (20, 54), (34, 98))):
        reach = 508 if k in (0, 5) else 470
        c.tube(smooth([at(376, dy), at(424, dy * 1.7), at(reach, end)]), 13, skin, depth=8)
    for side in (-1, 1):
        c.solid(smooth([at(40, 0), at(74, side * 74), at(112, side * 108), at(162, side * 52),
                        at(164, side * 20)], True), mix(skin, "#a85f78", 0.2), depth=16, shadow=3)
    c.solid(smooth([at(34, 0), at(120, -48), at(240, -62), at(308, -54), at(318, 0), at(308, 54),
                    at(240, 62), at(120, 48)], True), skin, depth=34, shadow=5)
    c.solid(smooth([at(306, -34), at(346, -50), at(392, -38), at(400, 0), at(392, 38), at(346, 50),
                    at(306, 34)], True), skin, depth=24, shadow=3)
    for side in (-1, 1):
        fork = at(262, side * 26)
        _nerve(c, smooth([at(346, side * 10), at(306, side * 20), fork]), 9)
        for end in ((96, 8), (112, 28), (168, 46), (226, 52)):
            _nerve(c, smooth([fork, at((262 + end[0]) / 2, side * (24 + end[1]) / 2), at(end[0], side * end[1])]),
                   4.5)
        _ganglion(c, *fork, 13)
        c.solid(ellipse(*at(352, side * 41), 17, 15), "#ffffff", depth=8, edge="#5a2f40")
        c.shape(ellipse(*at(354, side * 42), 8, 7), "#1f1a22", depth=4)
    _ganglion(c, *at(350, 0), 30, 23)


def make_nervous_systems(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    draw = {"hydra": _hydra_panel, "starfish": _starfish_panel, "planarian": _planarian_panel,
            "squid": _squid_panel}
    for corner, part in zip(corners, spec.parts):
        draw[part](c, *corner)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q45: the human brain ---------------------------------------------------

BRAIN_PLACES = {"cerebrum": ((330, 250), (70, 150)), "hypothalamus": ((505, 508), (70, 540)),
                "medulla": ((640, 740), (330, 800)), "cerebellum": ((838, 640), (1130, 700))}


def make_brain_section(spec) -> Path:
    """The brain cut down the middle, the front to the left."""
    c = Canvas(1200, 900)
    c.solid(smooth([(196, 470), (160, 340), (230, 190), (380, 92), (590, 52), (800, 80), (960, 180),
                    (1030, 330), (1010, 470), (930, 540), (820, 536), (720, 500), (640, 440),
                    (520, 420), (420, 470), (380, 540), (280, 540)], True), CORTEX, depth=60, shadow=9,
            edge=CORTEX_EDGE, width=3.4)
    folds = (
        [(186, 380), (240, 370), (262, 330), (240, 290)], [(236, 210), (280, 240), (330, 226), (352, 180)],
        [(300, 330), (350, 320), (380, 280), (440, 290)], [(380, 100), (410, 150), (396, 200), (440, 226)],
        [(500, 66), (510, 126), (560, 150), (556, 206)], [(620, 54), (640, 110), (616, 160), (660, 200)],
        [(730, 64), (730, 130), (780, 150), (770, 210)], [(850, 106), (836, 170), (880, 200), (870, 250)],
        [(960, 190), (920, 230), (950, 280), (910, 310)], [(1024, 330), (960, 340), (940, 390), (880, 380)],
        [(1000, 450), (950, 440), (910, 470), (860, 450)], [(206, 470), (260, 450), (310, 470), (350, 440)],
        [(270, 530), (300, 500), (350, 510)], [(470, 240), (520, 262), (580, 240), (640, 262)],
        [(700, 260), (760, 280), (810, 260), (830, 310)], [(260, 410), (300, 400), (340, 380)],
        [(760, 500), (800, 470), (850, 490)],
    )
    for fold in folds:
        c.line(smooth(fold), 7, "#c07f76", 0.95)
        c.line([(px + 3, py + 4) for px, py in smooth(fold)], 3, "#f8d3cc", 0.7)
    # Cerebellum first, then the brain stem in front of it.
    c.solid(smooth([(720, 590), (770, 538), (870, 536), (950, 580), (960, 660), (900, 724), (800, 730),
                    (738, 690)], True), "#d9938a", depth=34, shadow=5, edge="#8f4a42", width=3)
    for end in ((830, 570), (890, 576), (930, 626), (928, 676), (870, 700), (806, 704)):
        c.line(smooth([(746, 640), ((746 + end[0]) / 2, (640 + end[1]) / 2 + 6), end]), 5, "#fbe6d6")
        for share in (0.6, 0.8):
            bx, by = 746 + (end[0] - 746) * share, 640 + (end[1] - 640) * share + 3
            c.line([(bx, by), (bx + 16, by - 15)], 3, "#fbe6d6")
            c.line([(bx, by), (bx + 14, by + 15)], 3, "#fbe6d6")
    c.solid(smooth([(560, 500), (640, 480), (700, 510), (712, 580), (700, 640), (716, 720), (724, 800),
                    (728, 862), (632, 862), (626, 790), (606, 700), (560, 660), (548, 600), (580, 556)],
                   True), "#f0c9a0", depth=28, shadow=5, edge="#a87a48", width=3)
    c.solid(smooth([(546, 600), (566, 560), (640, 556), (672, 600), (660, 656), (600, 676), (556, 650)],
                   True), "#e6b27c", depth=24, edge="#a87a48")                      # pons
    # Corpus callosum, thalamus, hypothalamus and pituitary.
    c.tube(smooth([(432, 420), (400, 372), (440, 326), (560, 304), (690, 322), (752, 380), (742, 420)]),
           34, "#fbf0e0", depth=16)
    c.solid(ellipse(604, 428, 84, 50, -6), "#d7a6cf", depth=26, shadow=3, edge="#85507c")
    c.solid(smooth([(470, 470), (540, 462), (566, 494), (536, 536), (492, 546), (462, 510)], True),
            "#8fb6e0", depth=18, shadow=3)
    c.tube([(498, 540), (490, 572)], 11, "#8fb6e0")
    c.solid(ellipse(486, 592, 25, 21), "#e8c25a", depth=14, shadow=2)
    for i, part in enumerate(spec.parts):
        c.label(*BRAIN_PLACES[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q46: brains of four vertebrates ----------------------------------------

REGION_COLOURS = ("#ef9a9a", "#7fa6dc", "#8cc08a", "#e6cf9a")


def _top_view(c: Canvas, x: float, y: float, animal: str) -> None:
    """A brain from above, front to the left; each region's area follows its share."""
    cerebrum, optic, cerebellum, medulla = (share * 760 for share in BRAIN_SHARES[animal])
    front = math.sqrt(cerebrum / 2 / math.pi)
    a, b = front * 1.22, front / 1.22
    o = math.sqrt(optic / 2 / math.pi)
    k = math.sqrt(cerebellum / math.pi)
    k_x, k_y = (k * 0.74, k / 0.74) if animal in ("frog", "mammal") else (k * 1.05, k / 1.05)
    m = max(math.sqrt(medulla / math.pi), 40)
    long = 2 * a + 1.5 * o + 1.5 * k_x + 1.4 * m
    left = x + 300 - long / 2
    tuck = {"mammal": 0.2, "bird": 0.1}.get(animal, 0) * a     # hindparts slide under the cerebrum
    xs = (left + a, left + 2 * a + o * 0.62 - tuck, left + 2 * a + 1.3 * o + k_x * 0.85 - tuck)
    c.tube([(xs[2], y), (xs[2] + k_x * 0.7 + 1.3 * m, y)], 0.62 * m, REGION_COLOURS[3], depth=14)
    c.solid(ellipse(xs[2] + k_x * 0.75, y, m * 0.95, m * 0.6), REGION_COLOURS[3], depth=16, shadow=3)
    for side in (-1, 1):                # smelling bulbs in front
        c.solid(ellipse(left + 2, y + side * b * 0.55, 27, 13), "#f3d9c0", depth=9)
    for side in (-1, 1):
        c.solid(ellipse(xs[1], y + side * o * 0.86, o, o), REGION_COLOURS[1], depth=o * 0.6, shadow=3)
    c.solid(ellipse(xs[2], y, k_x, k_y), REGION_COLOURS[2], depth=k_x * 0.6, shadow=3)
    if animal in ("bird", "mammal"):
        for n in range(-2, 3):
            c.line([(xs[2] + n * k_x * 0.3, y - k_y * 0.72), (xs[2] + n * k_x * 0.3, y + k_y * 0.72)],
                   2.6, "#5c8f5a", 0.8)
    for side in (-1, 1):
        half = ellipse(xs[0], y + side * b * 0.97, a, b)
        c.solid(half, REGION_COLOURS[0], depth=b * 0.55, shadow=4)
        if animal == "mammal":
            for fx, fy in ((-0.62, 0.0), (-0.28, -0.42), (-0.2, 0.36), (0.16, -0.1), (0.5, -0.4),
                           (0.52, 0.3)):
                ox, oy = xs[0] + fx * a, y + side * b * 0.97 + fy * b
                c.line(smooth([(ox - 21, oy + 9), (ox - 6, oy - 9), (ox + 9, oy + 9), (ox + 24, oy - 7)]),
                       4, "#b85f5f", 0.85)


def make_vertebrate_brains(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for (x, y), animal in zip(corners, spec.parts):
        _top_view(c, x, y + 200, animal)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q47: a semicircular canal ----------------------------------------------

SPIN_POINTS = {"still": (0.8, 0.0), "starting": (2.0, 0.55), "steady": (5.4, 1.0),
               "stopped": (7.9, 0.0)}


def make_canal_spin(spec) -> Path:
    """The canal from above beside a graph of how fast the head turns."""
    c = Canvas(1200, 600)
    x, y, r = 280, 310, 150
    ring = ellipse(x, y, r, r)
    c.line([*ring, *ring[:2]], 74, "#a9764c")
    c.line([*ring, *ring[:2]], 66, "#f3d2b0")
    bulge = place(ellipse(0, 0, 66, 58), x, y + r)
    c.solid(bulge, "#f3d2b0", depth=16, edge="#a9764c", width=4)
    c.line([*ring, *ring[:2]], 44, "#bfe3ee")
    c.shape(place(ellipse(0, 0, 53, 45), x, y + r), "#bfe3ee", depth=0)
    c.solid(smooth([(x - 20, y + r + 42), (x - 11, y + r - 10), (x, y + r - 38), (x + 11, y + r - 10),
                    (x + 20, y + r + 42)], True), "#f0a9c0", depth=12, edge="#a84f70")
    for k in range(-2, 3):
        c.solid(ellipse(x + 11 * k, y + r + 49, 6, 11), "#8c6bb8", depth=5, width=1.3)
        c.line([(x + 9 * k, y + r + 40), (x + 5 * k, y + r + 2)], 2, "#6a4a96")
    start = math.radians(-150)          # the way the head turns
    c.arrow([(x + 222 * math.cos(start + 0.105 * t), y + 222 * math.sin(start + 0.105 * t))
             for t in range(21)], 12, "#d9603b", 44)
    gx, gy, w, h = 600, 480, 62, 330

    def at(t, speed):
        return (gx + w * t, gy - h * speed)
    c.shape([at(0, 1.18), at(8.9, 1.18), at(8.9, 0), at(0, 0)], "#f5f8fb", depth=0)
    c.arrow([(gx, gy + 2), (gx, 60)], 4, INK, 24)
    c.arrow([(gx - 2, gy), (1184, gy)], 4, INK, 24)
    c.text(gx + 128, 58, "head speed", 27)
    c.text(1152, gy - 26, "time", 25)
    path = [at(0, 0), at(1.5, 0), at(2.4, 1), at(6.6, 1), at(7.4, 0), at(8.8, 0)]
    c.line(path, 13, "#ffffff", 0.9)
    c.line(path, 8, "#d9603b")
    shift = {"still": (0, 42), "starting": (-50, -12), "steady": (0, 48), "stopped": (0, 42)}
    for letter, part in zip("ABCD", spec.parts):
        px, py = at(*SPIN_POINTS[part])
        c.shape(ellipse(px, py, 11, 11), "#d9603b", depth=6)
        c.badge(px + shift[part][0], py + shift[part][1], letter, 27)
    return c.save(spec.asset_id)


# ---- Q48: the cochlea -------------------------------------------------------

def spiral(share: float) -> tuple[float, float, float]:
    """The middle of the cochlea's tube and its width, ``share`` of the way from the base."""
    turn = 2 * math.pi * 2.35 * share
    r = 322 * (1 - share) ** 0.86 + 6
    a = math.radians(150) + turn
    return 660 + r * math.cos(a), 420 + r * 0.92 * math.sin(a), 116 - 62 * share


def _spiral_tube(c: Canvas, steps: int = 220) -> None:
    middle = [spiral(k / steps) for k in range(steps + 1)]
    for grow, colour in ((8, "#a86a4a"), (0, "#f3d2b0")):
        for a, b in zip(middle, middle[1:]):
            c.line([a[:2], b[:2]], a[2] * 0.93 + grow, colour)
    for a, b in zip(middle, middle[1:]):    # light along the upper left, shade below
        c.line([(a[0] - a[2] * 0.12, a[1] - a[2] * 0.16), (b[0] - b[2] * 0.12, b[1] - b[2] * 0.16)],
               a[2] * 0.42, "#fbe6d0")


def make_cochlea(spec) -> Path:
    c = Canvas(1200, 830)
    _spiral_tube(c)
    steps = 150
    for k in range(steps):              # the membrane that vibrates, wider towards the tip
        (x0, y0, _), (x1, y1, _) = spiral(k / steps), spiral((k + 1) / steps)
        c.line([(x0, y0), (x1, y1)], 6 + 9 * k / steps, "#c2516f")
    x, y, _ = spiral(0)
    c.solid(ellipse(x - 6, y - 2, 20, 60, 12), "#8fb6e0", depth=12, edge="#4a78bd", width=3)
    c.tube(smooth([(x - 190, y - 40), (x - 130, y - 40), (x - 74, y - 8)]), 14, BONE, depth=8)
    c.tube(smooth([(x - 190, y + 34), (x - 130, y + 36), (x - 74, y + 2)]), 14, BONE, depth=8)
    c.solid(ellipse(x - 196, y - 2, 34, 48), BONE, depth=18, shadow=3, edge="#94815c")
    c.solid(ellipse(x - 52, y - 4, 20, 50, 8), BONE, depth=12, shadow=3, edge="#94815c")
    c.arrow([(x - 290, y - 2), (x - 236, y - 2)], 9, FLOW, 30)
    for i, part in enumerate(spec.parts):
        px, py, _ = spiral(SPOT_PLACES[part])
        c.badge(px + (18 if part == "base" else 0), py, str(i + 1), 26)
    c.crop(730, top=50)
    return c.save(spec.asset_id)


# ---- Q49: focus in the eye --------------------------------------------------

def make_eye_focus(spec) -> Path:
    c = Canvas(1200, 640)
    x, y, r = 640, 320, 270
    scale = (2 * r - 6) / RETINA        # pixels in a millimetre of eye
    c.tube(smooth([(x + 236, y + 70), (x + 330, y + 110), (x + 430, y + 124)]), 70, "#f2d9a0", depth=26,
           shadow=4)
    c.solid(ellipse(x - 226, y, 94, 128), "#d6ebf5", depth=30, edge="#6f9db8", width=4)     # cornea
    c.solid(ellipse(x, y, r, r), "#fbfaf4", depth=20, shadow=8, edge="#a9a690", width=3)
    c.shape(ellipse(x, y, r - 13, r - 13), "#8a4a3c", depth=8)
    c.shape(ellipse(x, y, r - 23, r - 23), "#f2a65e", depth=6)
    c.shape(ellipse(x, y, r - 34, r - 34), "#eef6f8", depth=30, shade=0.15)
    c.shape(ellipse(x - 226, y, 80, 114), "#e2f2f9", depth=14)
    for side in (-1, 1):
        c.solid(smooth([(x - 196, y + side * 146), (x - 164, y + side * 120), (x - 166, y + side * 50),
                        (x - 184, y + side * 48), (x - 200, y + side * 108)], True), "#5f8f6a", depth=9)
    c.solid(ellipse(x - 132, y, 37, 84), "#cfe3f2", depth=22, shadow=2, edge="#5f8fb8", width=3)
    c.shape(ellipse(x + r - 30, y, 7, 17), "#c96f2a", depth=3)
    # Light from far away, bent once at the front of the eye.
    front = x - r
    focus = front + spec.focus * scale
    back = x + r - 34
    ray = "#e0a100"
    for dy in (-42, 0, 42):
        bend = (x - 312 + abs(dy) * 0.22, y + dy)
        c.line([(24, y + dy), bend], 5, ray)
        c.arrow([(110, y + dy), (190, y + dy)], 5, ray, 24)
        end = back if focus < back else focus
        slope = -dy / (focus - bend[0])
        c.line([bend, (min(back, end), y + dy + slope * (min(back, end) - bend[0]))], 5, ray)
        if focus > back and dy:
            for k in range(0, 10, 2):
                px = [back + (focus - back) * t / 10 for t in (k, k + 1.1)]
                c.line([(p, y + dy + slope * (p - bend[0])) for p in px], 4, ray)
    c.shape(ellipse(focus, y, 12, 12), "#d9383b", depth=6)
    c.outline(ellipse(focus, y, 22, 22), 3.4, "#d9383b")
    return c.save(spec.asset_id)


# ---- Q50: the ear -----------------------------------------------------------

EAR_PLACES = {"eardrum": ((520, 500), (420, 760)), "ossicles": ((606, 404), (430, 70)),
              "canals": ((681, 282), (600, 70)), "cochlea": ((963, 593), (1130, 660))}


def make_ear_section(spec) -> Path:
    c = Canvas(1200, 840)
    bone = "#ecdcb6"
    c.solid(smooth([(300, 330), (420, 250), (560, 150), (760, 90), (980, 110), (1140, 210), (1172, 420),
                    (1120, 620), (960, 740), (720, 772), (480, 720), (330, 640), (290, 480)], True), bone,
            depth=40, shadow=8, edge="#b79a5c", width=3)
    rng = Random(50)
    for _ in range(170):
        px, py = rng.uniform(330, 1140), rng.uniform(130, 740)
        if ((px - 740) / 390) ** 2 + ((py - 430) / 300) ** 2 < 0.9:
            c.shape(ellipse(px, py, rng.uniform(4, 9), rng.uniform(3, 7)), "#d3bd88", depth=3)
    # Outer ear and its canal.
    c.solid(smooth([(236, 196), (150, 130), (70, 170), (40, 300), (70, 440), (110, 560), (150, 680),
                    (206, 700), (240, 640), (250, 560), (300, 520), (300, 420), (270, 320)], True),
            "#f6cfb4", depth=34, shadow=8, edge="#c48a68", width=3)
    c.line(smooth([(216, 236), (150, 190), (100, 240), (90, 340), (120, 460), (150, 560)]), 12, "#dba98a")
    c.line(smooth([(236, 330), (180, 300), (156, 350), (180, 430), (210, 520)]), 10, "#dba98a")
    c.tube(smooth([(226, 440), (330, 444), (430, 470), (520, 486)]), 92, "#f6cfb4", depth=20)
    c.line(smooth([(236, 440), (330, 444), (430, 470), (522, 486)]), 62, "#a4604a")
    # Middle ear, open to the throat.
    c.tube(smooth([(610, 540), (690, 640), (800, 716), (900, 752)]), 40, "#c98a70", depth=14)
    c.solid(smooth([(536, 420), (580, 356), (680, 350), (722, 410), (716, 520), (650, 576), (570, 566),
                    (540, 510)], True), "#c98a70", depth=20, edge="#8f523c")
    c.solid(ellipse(530, 484, 14, 62, 12), "#f3e6da", depth=8, shadow=2, edge="#8f523c", width=3)
    c.tube(smooth([(534, 492), (566, 440), (590, 396)]), 15, BONE, depth=9, shadow=2)          # malleus
    c.solid(ellipse(596, 388, 25, 21, -30), BONE, depth=14, shadow=2, edge="#94815c")
    c.solid(ellipse(640, 396, 25, 19, 24), BONE, depth=13, shadow=2, edge="#94815c")           # incus
    c.tube(smooth([(650, 404), (656, 440), (668, 456)]), 11, BONE, depth=7, shadow=1)
    for bend in (438, 474):                                                                    # stapes
        c.tube(smooth([(668, 456), (694, bend), (716, 456 + (bend - 456) * 0.7)]), 7, BONE, depth=4)
    c.solid(ellipse(722, 456, 8, 23), BONE, depth=6, edge="#94815c")
    # Inner ear.
    blue = "#8fb6e0"
    c.tube(smooth([(850, 470), (980, 420), (1080, 350), (1164, 300)]), 44, "#f2cf6b", depth=18, shadow=3)
    for loop in ([(790, 420), (690, 330), (700, 210), (790, 190), (840, 280), (820, 400)],
                 [(800, 410), (850, 290), (930, 210), (990, 270), (930, 370), (830, 420)],
                 [(780, 424), (740, 360), (800, 310), (910, 330), (930, 392), (830, 430)]):
        path = smooth(loop)
        c.line(path, 33, "#4a78bd")
        c.tube(path, 27, blue, depth=14)
    c.solid(ellipse(790, 446, 62, 50), blue, depth=24, edge="#4a78bd", width=3)
    coil = []
    for k in range(91):
        a, reach = math.radians(200 + 7.6 * k), 100 * (1 - k / 90) ** 0.85 + 4
        coil.append((894 + reach * math.cos(a), 556 + reach * 0.92 * math.sin(a), 48 - 24 * k / 90))
    joined = [(800, 476, 46), (802, 510, 47), *coil]
    for grow, colour in ((7, "#4a78bd"), (0, blue)):
        for a, b in zip(joined, joined[1:]):
            c.line([a[:2], b[:2]], a[2] * 0.86 + grow, colour)
    for a, b in zip(joined, joined[1:]):
        c.line([(a[0] - 4, a[1] - 6), (b[0] - 4, b[1] - 6)], a[2] * 0.3, "#c3dbf3")
    for i, part in enumerate(spec.parts):
        c.label(*EAR_PLACES[part], str(i + 1))
    return c.save(spec.asset_id)
