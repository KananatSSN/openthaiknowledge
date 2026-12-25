"""School-biology plates: cells, flower, plant, body systems, skeleton, food webs.

Drawn with the illustration kit. The specs are in
``otk.sets._support.life_earth_diagrams``; the skeleton has none, but its bones
must stay under the markers in ``otk.sets.biology.m4.skeleton``.

Each ``*_PLACES`` table gives (tip on the part, badge position). Badges run down
each side in the order of their tips, so leaders never cross whatever numbers
a spec puts on them.
"""

from __future__ import annotations

import math
from pathlib import Path

from .cell_pictures import animal_cell_art, plant_cell_art
from .illustration import INK, Canvas, Point, ellipse, mix, place, rounded, smooth

SKIN, SKIN_EDGE = "#fbe6d6", "#d3a184"
ARTERY, VEIN = "#d9483f", "#4a78bd"
LEAF, STEM = "#5fa648", "#6da84b"
PINK = "#ef9fb0"
BONE, BONE_EDGE = "#f4ead0", "#94815c"


def _mirror(points: list[Point], axis: float = 600) -> list[Point]:
    return [(2 * axis - x, y) for x, y in points]


def _leaf(c: Canvas, x: float, y: float, length: float, width: float, angle: float,
          colour: str = LEAF) -> None:
    """A leaf from its base at (x, y), with a midrib and side veins."""
    top = [(0, 0), (0.22, -0.36), (0.50, -0.50), (0.78, -0.32), (1, 0)]
    shape = smooth([(px * length, py * width) for px, py in top])
    shape += smooth([(px * length, -py * width) for px, py in reversed(top)])
    c.solid(place(shape, x, y, angle), colour, depth=width * 0.3, shadow=4)
    vein = mix(colour, "#ffffff", 0.45)
    c.line(place([(0, 0), (length * 0.94, 0)], x, y, angle), 3.4, vein)
    for k in range(1, 6):
        at = length * (0.08 + 0.14 * k)
        reach = width * 0.36 * math.sin(math.pi * (0.10 + 0.145 * k))
        for side in (-1, 1):
            rib = smooth([(at, 0), (at + reach * 0.5, side * reach * 0.6),
                          (at + reach * 0.9, side * reach)], steps=6)
            c.line(place(rib, x, y, angle), 1.8, vein, 0.9)


# ---- cells ------------------------------------------------------------------

def make_cell(spec) -> Path:
    """The plant or animal cell of the first cell lesson: only the main parts are drawn."""
    from otk.sets._support.life_earth_diagrams import (
        CHLOROPLAST, CYTOPLASM, MEMBRANE, NUCLEUS, VACUOLE, WALL,
    )

    c = Canvas(1200, 830)
    if spec.kind == "plant":
        plant_cell_art(c, detailed=False)
        places = {
            NUCLEUS: ((300, 215), (70, 180)),
            CYTOPLASM: ((335, 655), (70, 640)),
            WALL: ((982, 160), (1130, 90)),
            CHLOROPLAST: ((880, 330), (1130, 260)),
            MEMBRANE: ((957, 430), (1130, 430)),
            VACUOLE: ((700, 560), (1130, 700)),
        }
    else:
        animal_cell_art(c, detailed=False)
        places = {
            NUCLEUS: ((440, 330), (70, 230)),
            MEMBRANE: ((1024, 370), (1130, 260)),
            CYTOPLASM: ((720, 660), (1130, 640)),
        }
    for i, part in enumerate(spec.labelled):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- flower and whole plant -------------------------------------------------

# In FLOWER_PART_NAMES order.
FLOWER_PLACES = (
    ((392, 716), (70, 730)),    # sepal
    ((905, 300), (1130, 150)),  # petal
    ((408, 372), (70, 300)),    # anther
    ((470, 560), (70, 520)),    # filament
    ((582, 232), (70, 110)),    # stigma
    ((601, 440), (1130, 400)),  # style
    ((657, 632), (1130, 590)),  # ovary
    ((621, 668), (1130, 760)),  # ovule
)


def make_flower(spec) -> Path:
    """A flower cut lengthways: sepals, petals, stamens, and a pistil opened to its ovules."""
    from otk.sets._support.life_earth_diagrams import FLOWER_PART_NAMES

    c = Canvas(1200, 1000)
    petal = "#f08fb0"
    # Petals behind the cut, then the two cut ones.
    for side in (1, -1):
        def flip(points, side=side):
            return points if side == 1 else _mirror(points)
        c.solid(flip(smooth([(600, 690), (610, 420), (650, 210), (745, 110), (815, 190),
                             (790, 400), (690, 610)], True)),
                mix(petal, "#ffffff", 0.45), depth=50, shadow=4, edge="#d98aa5")
    c.tube([(600, 760), (600, 996)], 44, STEM, depth=26)
    for side in (1, -1):
        def flip(points, side=side):
            return points if side == 1 else _mirror(points)
        c.solid(flip(smooth([(622, 716), (700, 560), (790, 340), (900, 215), (985, 235),
                             (985, 370), (880, 560), (740, 700)], True)),
                petal, depth=54, shadow=7, edge="#b8537a")
        for end in ((930, 262), (955, 330), (905, 420)):
            vein = smooth([(680, 660), (800, 470 + (end[1] - 330) * 0.35), end])
            c.line(flip(vein), 2.4, "#d96f95", 0.65)
        sepal = [(610, 752), (690, 708), (790, 704), (868, 738), (800, 752), (700, 772)]
        c.solid(flip(smooth(sepal, True)), LEAF, depth=20, shadow=4)
    c.solid(smooth([(528, 716), (600, 700), (672, 716), (660, 768), (622, 800), (578, 800),
                    (540, 768)], True), "#86b95c", depth=26)
    for side in (1, -1):
        for foot, bend, head, tilt in (((652, 706), (738, 560), (792, 398), 18),
                                       ((636, 706), (684, 520), (702, 326), 8)):
            stalk = smooth([foot, bend, head])
            stalk = stalk if side == 1 else _mirror(stalk)
            c.tube(stalk, 10, "#dfe6a8", depth=7)
            x = head[0] if side == 1 else 1200 - head[0]
            for lobe in (-1, 1):
                c.solid(place(ellipse(lobe * 11, -22, 13, 36), x, head[1], side * tilt),
                        "#f0b92e", depth=12, shadow=2)
    # The pistil in one piece, with the ovary cut open.
    c.solid(smooth([(584, 250), (616, 250), (614, 400), (618, 520), (664, 590), (672, 670),
                    (640, 722), (560, 722), (528, 670), (536, 590), (582, 520), (586, 400)],
                   True), "#a5cb6f", depth=24, shadow=4)
    for x, y, rx in ((574, 240, 26), (626, 240, 26), (600, 226, 28)):
        c.solid(ellipse(x, y, rx, 20), "#d8c84e", depth=14)
    c.solid(ellipse(600, 648, 45, 58), "#eef6d6", depth=14, edge="#7a9c49", shade=0.2)
    c.tube([(600, 594), (600, 702)], 9, "#a5cb6f")
    for y in (622, 668):
        for lobe in (-1, 1):
            c.line([(600, y - 8), (600 + lobe * 20, y)], 4, "#8fb45c")
            c.solid(ellipse(600 + lobe * 22, y, 14, 17), "#fffdf2", depth=10, edge="#8a8f5a")
    c.crop(930)
    for i, part in enumerate(spec.labelled):
        c.label(*FLOWER_PLACES[FLOWER_PART_NAMES.index(part)], str(i + 1))
    return c.save(spec.asset_id)


# In PLANT_ORGANS order: root, stem, leaf, flower.
PLANT_PLACES = (((520, 1085), (70, 1085)), ((598, 385), (1130, 330)),
                ((430, 560), (70, 470)), ((680, 190), (1130, 150)))


def make_plant_organs(spec) -> Path:
    """A flowering plant in a pot cut open to show the roots."""
    c = Canvas(1200, 1300)
    pot = "#cf7d4e"
    c.solid(smooth([(375, 900), (825, 900)], steps=2)
            + [(765, 1262), (750, 1276), (450, 1276), (435, 1262)], pot, depth=40, shadow=10)
    c.solid([(412, 900), (788, 900), (735, 1240), (465, 1240)], "#6f4d38", depth=26,
            edge="#8f4f2c", shade=0.3)
    for k in range(46):
        # Stones and crumbs, spread by a fixed stride rather than at random.
        x, y = 440 + (k * 137) % 320, 925 + (k * 89) % 295
        if abs(x - 600) < 176 - (y - 900) * 0.15:
            c.shape(ellipse(x, y, 5 + k % 4, 4 + k % 3), ("#8c6a50", "#573a29")[k % 2], depth=4)
    root = "#f0dfb4"
    for end_x, end_y, bend in ((600, 1215, 6), (510, 1150, -24), (690, 1160, 24),
                               (470, 1040, -30), (735, 1035, 30), (560, 1205, -10),
                               (650, 1200, 12)):
        path = smooth([(600, 905), (600 + (end_x - 600) * 0.45, 905 + (end_y - 905) * 0.42),
                       (end_x + bend * 0.2, end_y - 40), (end_x, end_y)])
        c.tube(path, 11, root, depth=8)
        for at in (0.5, 0.72, 0.88):
            x, y = path[int(at * (len(path) - 1))]
            for lobe in (-1, 1):
                c.line(smooth([(x, y), (x + lobe * 14, y + 12), (x + lobe * 24, y + 30)], steps=5),
                       3.2, root)
    c.solid(rounded(350, 868, 850, 926, 16), mix(pot, "#ffffff", 0.12), depth=22, shadow=5,
            edge="#8f4f2c")
    c.solid(ellipse(600, 872, 226, 15), "#5d3f2d", depth=8)
    c.tube(smooth([(600, 875), (606, 700), (596, 480), (600, 250)]), 26, STEM, depth=18)
    for x, y, length, width, angle in ((604, 760, 270, 118, -22), (600, 650, 290, 124, 204),
                                       (598, 520, 240, 104, -28), (598, 430, 190, 84, 212)):
        _leaf(c, x, y, length, width, angle)
    for ring, (count, reach, colour) in enumerate(((12, 138, "#f2b134"), (12, 116, "#f8c94d"))):
        for k in range(count):
            angle = 360 * (k + ring / 2) / count
            c.solid(place(ellipse(reach * 0.62, 0, reach * 0.40, 25), 600, 200, angle),
                    colour, depth=16, shadow=2, edge="#b97a16", width=1.6)
    c.solid(ellipse(600, 200, 52, 52), "#8a4b22", depth=26, shadow=3)
    for k in range(60):
        r, a = 5.8 * math.sqrt(k), k * 2.39996
        c.shape(ellipse(600 + r * math.cos(a), 200 + r * math.sin(a), 2.8, 2.8), "#d99a4e", depth=0)
    for (tip, at), number in zip(PLANT_PLACES, spec.numbers):
        c.label(tip, at, str(number))
    return c.save(spec.asset_id)


# ---- body systems -----------------------------------------------------------

def _bust(c: Canvas) -> None:
    """Head in profile and an open torso, running off the bottom of the plate."""
    face = [(560, 42), (655, 55), (718, 112), (734, 180), (736, 212), (762, 246), (784, 274),
            (752, 292), (752, 304), (766, 316), (752, 328), (762, 343), (746, 360), (750, 392),
            (716, 424), (676, 440), (668, 490), (690, 545), (800, 590), (888, 625), (926, 710),
            (912, 850), (896, 1000), (900, 1140), (908, 1396)]
    back = [(292, 1396), (300, 1140), (304, 1000), (288, 850), (274, 710), (312, 625), (400, 590),
            (500, 548), (524, 490), (508, 425), (458, 360), (432, 270), (446, 150), (492, 72)]
    c.solid(smooth(face + back, True), SKIN, depth=46, shadow=10, edge=SKIN_EDGE, width=3,
            shade=0.16)
    c.solid(smooth([(664, 206), (682, 196), (706, 204), (688, 214)], True), "#ffffff", depth=0,
            edge="#8a5f48")
    c.shape(ellipse(694, 205, 7, 7), INK, depth=0)
    c.line(smooth([(652, 168), (682, 156), (712, 164)]), 6, "#8a5f48")
    c.line(smooth([(552, 214), (532, 196), (516, 222), (528, 256), (548, 268)]), 4, SKIN_EDGE)


# In DIGESTIVE_NAMES order.
DIGESTIVE_PLACES = (
    ((712, 322), (1130, 260)),   # mouth
    ((601, 560), (70, 470)),     # gullet
    ((735, 830), (1130, 760)),   # stomach
    ((520, 1098), (70, 1130)),   # small intestine
    ((800, 1070), (1130, 1070)),  # large intestine
    ((440, 800), (70, 760)),     # liver
)


def make_digestive(spec) -> Path:
    """The digestive tract in a torso: mouth, gullet, stomach, liver and both intestines."""
    c = Canvas(1200, 1400)
    _bust(c)
    c.solid(smooth([(756, 318), (706, 300), (650, 304), (612, 330), (616, 362), (660, 350),
                    (716, 340)], True), "#a83a45", depth=14)
    c.solid(smooth([(736, 330), (700, 316), (656, 322), (632, 348), (670, 346)], True),
            "#e9808a", depth=12)
    c.tube(smooth([(618, 340), (604, 400), (600, 540), (602, 680), (640, 760)]), 30, "#d98677",
           depth=20)
    c.solid(smooth([(622, 742), (690, 700), (762, 722), (790, 800), (766, 880), (694, 926),
                    (612, 922), (566, 902), (572, 872), (630, 872), (668, 838), (656, 786)],
                   True), "#e8917f", depth=48, shadow=5)
    for bend in (0, 16, 32):
        c.line(smooth([(726 - bend, 742 + bend * 0.5), (750 - bend, 806), (716 - bend, 868 - bend * 0.3)]),
               3, "#c26a5b", 0.55)
    # Duodenum, then the coils of the small intestine inside the frame of the large one.
    small = "#f0b48e"
    c.tube(smooth([(578, 888), (520, 896), (500, 940), (516, 1000), (540, 1030)]), 28, small, depth=20)
    coil: list[Point] = []
    for row in range(5):
        y = 1030 + 36 * row
        xs = [508 + 23 * k for k in range(9)]
        for x in xs if row % 2 == 0 else reversed(xs):
            coil.append((x, y + 4 * math.sin(x / 15)))
        coil.append(((722 if row % 2 == 0 else 478), y + 18))
    coil[-1] = (440, 1174)
    coil = smooth(coil, steps=6)
    c.line(coil, 34, "#b9714f")
    c.tube(coil, 29, small, depth=20)
    # Large intestine: a bulging tube up, across, down, and in to the rectum.
    large = "#c98a63"
    c.tube(smooth([(428, 1200), (420, 1232), (446, 1246)]), 11, large)
    colon = smooth([(425, 1192), (420, 1100), (420, 1000), (450, 962), (600, 978), (750, 958),
                    (792, 994), (800, 1090), (792, 1180), (736, 1226), (660, 1216), (612, 1238),
                    (604, 1390)], steps=20)
    c.line(colon, 57, "#8a5638")
    c.tube(colon, 50, large, depth=30)
    gone = 0.0
    for (x0, y0), (x1, y1) in zip(colon, colon[1:]):
        step = math.hypot(x1 - x0, y1 - y0)
        gone += step
        if gone >= 38 and y0 < 1225:
            gone = 0.0
            nx, ny = (y0 - y1) / step * 24, (x1 - x0) / step * 24
            mx, my = (x1 - x0) / step * 7, (y1 - y0) / step * 7
            c.line(smooth([(x0 + nx, y0 + ny), (x0 + mx, y0 + my), (x0 - nx, y0 - ny)], steps=6),
                   3.4, "#8a5638", 0.75)
    c.solid(ellipse(520, 842, 17, 32, 24), "#7fa650", depth=14)
    c.solid(smooth([(372, 800), (404, 728), (490, 696), (600, 706), (690, 742), (640, 786),
                    (560, 812), (490, 858), (410, 884), (376, 856)], True), "#9c4a35", depth=46,
            shadow=6)
    c.line(smooth([(566, 712), (556, 760), (562, 806)]), 3.4, "#6f2f20", 0.8)
    c.crop(1300)
    for (tip, at), number in zip(DIGESTIVE_PLACES, spec.numbers):
        c.label(tip, at, str(number))
    return c.save(spec.asset_id)


def _inside(points: list[Point], x: float, y: float) -> bool:
    hit = False
    for (ax, ay), (bx, by) in zip(points, points[1:] + points[:1]):
        if (ay > y) != (by > y) and x < (bx - ax) * (y - ay) / (by - ay) + ax:
            hit = not hit
    return hit


def _airways(c: Canvas, lung: list[Point], x: float, y: float, heading: float, length: float,
             width: float) -> None:
    """Forking tubes that stop at the lung's edge."""
    if width < 2.2:
        return
    a = math.radians(heading)
    end = (x + length * math.cos(a), y + length * math.sin(a))
    beyond = (x + (length + 14) * math.cos(a), y + (length + 14) * math.sin(a))
    if not _inside(lung, *beyond):
        return
    for turn in (-34, 30):
        _airways(c, lung, *end, heading + turn, length * 0.80, width * 0.68)
    c.tube([(x, y), end], width, "#f7dfd2", depth=width * 0.7)


# In BREATHING_PARTS order.
BREATHING_PLACES = (
    ((754, 262), (1130, 210)),   # nose
    ((600, 560), (70, 500)),     # windpipe
    (None, (1130, 760)),         # bronchioles: the tip is on a twig, set below
    ((372, 960), (70, 900)),     # lung
    ((720, 1104), (1130, 1160)),  # diaphragm
)
BRONCHIOLE_TIP = (776, 872)


def make_breathing(spec) -> Path:
    """Nose, windpipe, the branching airways in both lungs, and the muscle under them."""
    c = Canvas(1200, 1400)
    _bust(c)
    airway = "#e58f8f"
    c.solid(smooth([(764, 270), (728, 236), (676, 232), (630, 256), (606, 300), (596, 372),
                    (622, 380), (640, 318), (690, 288), (744, 286)], True), airway, depth=16)
    for y in (252, 268):
        c.line(smooth([(730, y + 4), (694, y - 2), (654, y + 10)]), 4, "#b95f66", 0.8)
    # Lungs: three lobes on the picture's left, two and the heart's notch on its right.
    left = smooth([(520, 640), (562, 720), (566, 860), (560, 1010), (500, 1040), (400, 1072),
                   (334, 1080), (330, 960), (356, 800), (420, 680)], True)
    right = smooth([(680, 640), (638, 720), (634, 830), (672, 900), (676, 990), (720, 1040),
                    (800, 1072), (866, 1080), (870, 960), (844, 800), (780, 680)], True)
    for lung in (left, right):
        c.solid(lung, PINK, depth=60, shadow=6, edge="#b3566e", width=2.8)
    for fissure in ([(352, 850), (440, 850), (563, 822)], [(345, 900), (450, 960), (520, 1034)],
                    [(637, 760), (740, 850), (862, 1000)]):
        c.line(smooth(fissure), 3, "#c2657e", 0.7)
    for lung, side in ((left, -1), (right, 1)):
        hub = (600 + side * 78, 800)
        for heading, reach in ((-62, 62), (0, 58), (58, 66)):
            _airways(c, lung, *hub, heading if side == 1 else 180 - heading, reach, 15)
        c.tube(smooth([(600, 716), (600 + side * 30, 762), hub]), 25, "#f3d3c4", depth=18)
    c.line([(600, 372), (600, 724)], 41, "#b0756a")
    c.tube([(600, 372), (600, 722)], 35, "#f3d3c4", depth=24)
    for k in range(13):
        y = 408 + 24 * k
        c.line(smooth([(584, y), (600, y + 6), (616, y)], steps=6), 7, "#c98a7c", 0.9)
    c.solid(smooth([(576, 356), (600, 344), (626, 358), (622, 396), (600, 408), (578, 396)], True),
            "#e6b9a6", depth=14)
    # A sheet of muscle: two domes under the lungs, thinning down to the ribs.
    c.solid(smooth([(302, 1216), (322, 1140), (380, 1098), (470, 1084), (600, 1106), (730, 1084),
                    (820, 1098), (878, 1140), (898, 1216), (858, 1160), (800, 1134), (730, 1124),
                    (600, 1146), (470, 1124), (400, 1134), (342, 1160)], True), "#c4604f",
            depth=26, shadow=4, edge="#8c3f33")
    for k in range(-9, 10):
        if abs(k) > 1:
            x = 600 + 27 * k
            y = 1098 + 0.0016 * (abs(x - 600) - 130) ** 2
            c.line([(x, y), (x + k * 1.2, y + 20)], 2.4, "#9c4638", 0.6)
    c.crop(1300)
    for k, (tip, at) in enumerate(BREATHING_PLACES):
        c.label(tip or BRONCHIOLE_TIP, at, str(spec.numbers[k]))
    return c.save(spec.asset_id)


def _vessel(c: Canvas, points: list[Point], colour: str, width: float = 44) -> None:
    c.line(points, width + 7, mix(colour, "#1c2430", 0.45))
    c.tube(points, width, colour, depth=width * 0.6)


def _flow(c: Canvas, tail: Point, head: Point) -> None:
    c.arrow([tail, head], 8, "#ffffff", 30)


def heart_art(c: Canvas) -> None:
    """The heart joined to the lungs above and the body below, without numbers."""
    for y0, y1 in ((24, 262), (1030, 1236)):
        c.solid(rounded(300, y0, 900, y1, 34), "#eef3f8", depth=12, shadow=5, edge="#a9b8c8")
    # Vessels that pass behind the heart or enter it from the sides.
    _vessel(c, smooth([(560, 1170), (330, 1150), (222, 1122), (188, 1040), (186, 800), (192, 610),
                       (232, 552), (350, 545)]), VEIN)
    _vessel(c, smooth([(670, 142), (880, 138), (968, 156), (1000, 220), (1002, 420), (980, 520), (920, 547),
                       (820, 547)]), ARTERY)
    # Muscle, then the four hollows; the left ventricle's wall is the thickest.
    muscle = smooth([(330, 470), (430, 432), (540, 462), (600, 480), (680, 456), (790, 440),
                     (890, 480), (924, 580), (900, 740), (820, 880), (700, 968), (612, 976),
                     (470, 900), (350, 780), (290, 640), (290, 540)], True)
    c.solid(muscle, "#b5433f", depth=60,
            shadow=9, edge="#6e2226", width=3.4)
    blue, red = "#7fa6dc", "#f08a7d"
    c.solid(smooth([(340, 500), (420, 468), (505, 492), (520, 560), (492, 618), (400, 628),
                    (330, 590)], True), blue, depth=30, edge="#6e2226")
    c.solid(smooth([(352, 672), (440, 654), (540, 660), (566, 740), (560, 868), (500, 860),
                    (410, 780)], True), blue, depth=30, edge="#6e2226")
    c.solid(smooth([(700, 500), (780, 474), (862, 502), (884, 570), (846, 622), (760, 630),
                    (696, 600)], True), red, depth=30, edge="#6e2226")
    c.solid(smooth([(650, 668), (730, 660), (830, 676), (832, 750), (770, 850), (684, 906),
                    (646, 860)], True), red, depth=30, edge="#6e2226")
    # Valves between the chambers: an opening with two flaps.
    for x, colour in ((428, blue), (782, red)):
        c.shape(rounded(x - 40, 606, x + 40, 690, 8), colour, depth=0)
        for side in (-1, 1):
            c.line([(x + side * 40, 618), (x + side * 40, 672)], 2.6, "#6e2226")
            c.tube(smooth([(x + side * 41, 636), (x + side * 26, 652), (x + side * 17, 682)]), 8,
                   "#fbe9d8", depth=5)
        _flow(c, (x, 610), (x, 694))
    # The great arteries. The aorta leaves in front, arches over, and runs down behind the heart.
    before = c.pixels.copy()
    _vessel(c, smooth([(676, 722), (654, 620), (648, 480), (662, 372), (722, 336), (776, 380),
                       (786, 520), (750, 800), (704, 930), (676, 1040), (640, 1140)]), ARTERY)
    c.restore(before, muscle, [(700, 0), (1200, 0), (1200, 1260), (0, 1260), (0, 770), (700, 770)])
    _vessel(c, smooth([(530, 716), (552, 620), (562, 480), (560, 360), (552, 190)]), VEIN)
    # Lungs and the body.
    for side in (-1, 1):
        lung = [(18, -78), (52, -84), (88, -30), (104, 60), (92, 86), (34, 66), (16, 20)]
        c.solid(smooth([(600 + side * x, 148 + y) for x, y in lung], True), PINK, depth=30,
                shadow=3, edge="#b3566e")
    c.tube([(600, 52), (600, 110)], 15, "#e6b9a6")
    for side in (-1, 1):
        c.tube(smooth([(600, 106), (600 + side * 20, 126), (600 + side * 46, 140)]), 11, "#e6b9a6")
    c.solid(ellipse(600, 1078, 25, 28), SKIN, depth=16, shadow=2, edge=SKIN_EDGE)
    c.solid(smooth([(586, 1106), (614, 1106), (660, 1124), (674, 1172), (668, 1218), (532, 1218),
                    (526, 1172), (540, 1124)], True), SKIN, depth=22, shadow=2, edge=SKIN_EDGE)
    for tail, head in (((186, 880), (186, 780)), ((245, 550), (315, 546)), ((562, 440), (557, 330)),
                       ((1002, 280), (1002, 380)), ((945, 540), (885, 547)),
                       ((691, 968), (676, 1032))):
        _flow(c, tail, head)


# In CHAMBERS order: right atrium, right ventricle, left atrium, left ventricle.
HEART_BADGES = ((412, 545), (440, 750), (790, 545), (752, 765))


def make_heart(spec) -> Path:
    """The four chambers from the front, numbered."""
    c = Canvas(1200, 1260)
    heart_art(c)
    for at, number in zip(HEART_BADGES, spec.numbers):
        c.badge(*at, str(number), 32)
    return c.save(spec.asset_id)


# ---- skeleton ---------------------------------------------------------------

def _bone(c: Canvas, a: Point, b: Point, width: float, knob: float = 1.0) -> None:
    """A long bone with rounded ends (``knob`` scales them; 0 leaves a plain rod)."""
    length = math.hypot(b[0] - a[0], b[1] - a[1])
    nx, ny = (a[1] - b[1]) / length, (b[0] - a[0]) / length
    ends = []
    if knob:
        r = width * 0.62 * knob
        ends = [ellipse(x + s * nx * r * 0.7, y + s * ny * r * 0.7, r, r)
                for x, y in (a, b) for s in (-1, 1)]
    c.line([a, b], width + 4.5, BONE_EDGE)
    for end in ends:
        c.outline(end, 4.5, BONE_EDGE)
    for end in ends:
        c.shape(end, BONE, depth=width * 0.6)
    c.tube([a, b], width, BONE, depth=width * 0.7)


def make_skeleton(_spec=None) -> Path:
    """A front view. The plate is square: markers are fractions of the whole bitmap."""
    c = Canvas(1200, 1200)
    # Spine from the neck to the sacrum, with the discs between the vertebrae.
    c.line([(600, 196), (600, 588)], 23, BONE_EDGE)
    c.tube([(600, 196), (600, 588)], 18, "#d9cda8", depth=12)
    for k in range(17):
        y, half = 196 + 24.5 * k, 13 + 0.7 * k
        c.solid(rounded(600 - half, y - 9, 600 + half, y + 9, 6), BONE, depth=8, edge=BONE_EDGE)
        c.shape(ellipse(600, y, 4, 5), "#d8c79b", depth=4)
    for side in (-1, 1):
        def at(x, y, side=side):
            return (600 + side * x, y)
        # Shoulder blade behind the ribs.
        c.solid([*smooth([at(120, 290), at(234, 266), at(222, 326), at(166, 424), at(124, 370)],
                         True)], mix(BONE, BONE_EDGE, 0.18), depth=14, edge=BONE_EDGE)
        # Ribs: seven to the breastbone, three short ones below.
        for k in range(10):
            y = 276 + 21 * k
            reach = (84, 114, 136, 150, 158, 162, 161, 154, 142, 122)[k]
            if k < 7:
                path = [at(14, y), at(reach * 0.72, y + 2), at(reach, y + 28),
                        at(reach * 0.70, y + 50 - k), at(20, y + 34 - 5 * k * 0.6)]
            else:
                path = [at(16, y), at(reach * 0.72, y + 4), at(reach, y + 28), at(reach * 0.76, y + 46)]
            path = smooth(path)
            c.line(path, 13.5, BONE_EDGE)
            c.tube(path, 9.5, BONE, depth=7)
        _bone(c, at(22, 264), at(226, 250), 15, 0.8)
        _bone(c, at(236, 272), at(306, 462), 24)
        _bone(c, at(332, 494), at(352, 660), 13, 0.7)
        _bone(c, at(312, 494), at(333, 662), 15, 0.8)
        for k in range(4):
            c.solid(ellipse(*at(330 + 13 * k, 684 + (k % 2) * 4), 9, 9), BONE, depth=6,
                    edge=BONE_EDGE, width=1.6)
        for k in range(5):
            spread = -34 + 15 * k
            tip = (0.74, 0.96, 1.0, 0.94, 0.80)[k]
            root = at(324 + 12 * k, 698)
            for s0, s1 in ((0, 0.42), (0.48, 0.72), (0.78, 1.0)):
                _bone(c, (root[0] + side * spread * s0 * tip, root[1] + 92 * s0 * tip),
                      (root[0] + side * spread * s1 * tip, root[1] + 92 * s1 * tip), 7, 0.6)
        # Hip bone, then the leg.
        c.solid(smooth([at(20, 620), at(66, 586), at(122, 578), at(140, 622), at(112, 672),
                        at(82, 704), at(46, 722), at(12, 708), at(34, 680), at(44, 650)], True),
                BONE, depth=22, shadow=2, edge=BONE_EDGE)
        c.solid(ellipse(*at(56, 688), 15, 13), "#cdbb8f", depth=5, edge=BONE_EDGE, width=1.6)
        _bone(c, at(88, 668), at(64, 846), 26)
        _bone(c, at(106, 898), at(104, 1078), 11, 0.7)
        _bone(c, at(76, 892), at(86, 1082), 23)
        c.solid(ellipse(*at(72, 864), 20, 21), BONE, depth=14, shadow=2, edge=BONE_EDGE)
        c.solid(ellipse(*at(94, 1106), 23, 15), BONE, depth=12, edge=BONE_EDGE)
        for k in range(5):
            root, toe = at(96 + 7 * k, 1112 + 3 * k), at(112 + 17 * k, 1152 - 4 * k)
            mid = ((root[0] + 2 * toe[0]) / 3, (root[1] + 2 * toe[1]) / 3)
            _bone(c, root, mid, 9, 0.6)
            _bone(c, mid, toe, 7, 0.6)
    c.solid(smooth([(576, 604), (624, 604), (630, 640), (612, 690), (600, 704), (588, 690),
                    (570, 640)], True), BONE, depth=18, edge=BONE_EDGE)
    c.solid(smooth([(584, 256), (616, 256), (612, 300), (614, 380), (600, 412), (586, 380),
                    (588, 300)], True), BONE, depth=14, shadow=2, edge=BONE_EDGE)
    # Skull: cranium, cheeks and jaw, then the hollows and the teeth.
    c.solid(smooth([(556, 128), (560, 160), (578, 184), (600, 190), (622, 184), (640, 160),
                    (644, 128)], True), BONE, depth=16, edge=BONE_EDGE)
    c.solid(smooth([(600, 16), (650, 28), (674, 70), (664, 112), (642, 136), (620, 146),
                    (580, 146), (558, 136), (536, 112), (526, 70), (550, 28)], True), BONE,
            depth=34, shadow=3, edge=BONE_EDGE)
    for side in (-1, 1):
        c.solid(ellipse(600 + side * 28, 96, 17, 16), "#5a4c3a", depth=8, edge=BONE_EDGE)
    c.shape([(600, 108), (610, 128), (590, 128)], "#5a4c3a", depth=0)
    c.solid(rounded(576, 141, 624, 163, 6), "#fffaf0", depth=6, edge=BONE_EDGE, width=1.6)
    c.line([(576, 152), (624, 152)], 2, "#5a4c3a")
    for k in range(1, 6):
        c.line([(576 + 8 * k, 142), (576 + 8 * k, 162)], 1.4, BONE_EDGE)
    return c.save("skeleton")


# ---- food webs --------------------------------------------------------------

def _node(c: Canvas, x: float, y: float, letter: str, radius: float, colour: str) -> None:
    c.solid(ellipse(x, y, radius, radius), colour, depth=radius * 0.5, shadow=7, width=3)
    c.solid(ellipse(x, y, radius * 0.70, radius * 0.70), "#ffffff", depth=0,
            edge=mix(colour, "#1c2430", 0.35))
    c.text(x, y, letter, radius * 0.86)


def link_path(a: Point, b: Point, radius: float, others: list[Point] = ()) -> list[Point]:
    """From disc ``a`` to disc ``b``, bowed when a straight line would run behind another disc."""
    length = math.hypot(b[0] - a[0], b[1] - a[1])
    ux, uy = (b[0] - a[0]) / length, (b[1] - a[1]) / length
    bow = 0.0
    for x, y in others:
        along = (x - a[0]) * ux + (y - a[1]) * uy
        aside = (y - a[1]) * ux - (x - a[0]) * uy
        if 0 < along < length and abs(aside) < radius + 14:
            bow = -math.copysign(2 * (radius + 50 - abs(aside)), aside)
    mid = ((a[0] + b[0]) / 2 - uy * bow, (a[1] + b[1]) / 2 + ux * bow)
    path = []
    for k in range(201):
        t = k / 200
        path.append(tuple((1 - t) ** 2 * a[i] + 2 * t * (1 - t) * mid[i] + t * t * b[i]
                          for i in (0, 1)))
    return [p for p in path if math.dist(p, a) > radius + 9 and math.dist(p, b) > radius + 11]


def _link(c: Canvas, a: Point, b: Point, radius: float, others: list[Point] = ()) -> None:
    path = link_path(a, b, radius, others)
    tip, head = path[-1], 30
    c.arrow([p for p in path if math.dist(p, tip) > head] + [tip], 6, "#54606e", head)


def web_places(spec) -> dict[str, Point]:
    return {o.letter: (o.x * 1200, (1.02 - o.y) / 1.02 * 1100) for o in spec.organisms}


def make_food_web(spec) -> Path:
    """Lettered organisms; arrows run from what is eaten to what eats it. Producers are green."""
    c = Canvas(1200, 1100)
    where = web_places(spec)
    for eater in spec.organisms:
        for food in eater.eats:
            others = [at for letter, at in where.items() if letter not in (food, eater.letter)]
            _link(c, where[food], where[eater.letter], 62, others)
    for o in spec.organisms:
        _node(c, *where[o.letter], o.letter, 62, "#7fbf5a" if not o.eats else "#f0b45e")
    return c.save(spec.asset_id)


def make_food_chain(spec) -> Path:
    """Four organisms at the corners of a square, joined by arrows in ``order``.

    All four look alike: the arrows are the only clue to who is eaten.
    """
    from otk.sets._support.life_earth_diagrams import CHAIN_PLACES

    c = Canvas(1200, 1000)
    where = {k: (150 + 900 * x, (1 - y) * 1000) for k, (x, y) in CHAIN_PLACES.items()}
    for food, eater in zip(spec.order, spec.order[1:]):
        _link(c, where[food], where[eater], 92)
    for letter, at in where.items():
        _node(c, *at, letter, 92, "#8fb6dc")
    return c.save(spec.asset_id)
