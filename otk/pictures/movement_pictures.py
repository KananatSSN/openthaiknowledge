"""A muscle's signal, a cilium cut across, moving animals and scents that carry messages.

Drawn with the illustration kit from ``otk.sets._support.movement_diagrams``. Every picture
is original.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from .illustration import Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

CALCIUM = "#f08a24"


# ---- Q127: from nerve to contraction ----------------------------------------

def make_muscle_signal(spec) -> Path:
    c = Canvas(1200, 900)
    # The fibre, with its membrane folding inwards as a T tubule.
    fold = smooth([(596, 236), (612, 262), (616, 330), (616, 470), (622, 520), (644, 540), (666, 520), (672, 470), (672, 330), (676, 262),
                   (692, 236)])
    c.shape([(20, 236), *fold, (1180, 236), (1180, 880), (20, 880)], "#fbe3dc", depth=0)
    # Calcium store wrapped round the tubule.
    for side in (-1, 1):
        def at(points, side=side):
            return [(644 + side * px, py) for px, py in points]
        for py in (330, 400, 470):
            c.tube(smooth(at([(120, py), (240, py + 14), (360, py - 10), (500, py + 6)])), 34, "#5fb0a6", depth=18)
        for px in (250, 390):
            c.tube(at([(px, 326), (px, 474)]), 30, "#5fb0a6", depth=16)
        c.solid(at(rounded(44, 294, 150, 512, 34)), "#5fb0a6", depth=24, shadow=3, width=2.6)
    rng = Random(3)
    for side in (-1, 1):
        for _ in range(26):
            c.solid(ellipse(644 + side * rng.uniform(62, 132), rng.uniform(316, 492), 6.5, 6.5), CALCIUM, depth=4, width=1.2)
        for _ in range(12):
            c.solid(ellipse(644 + side * rng.uniform(40, 190), rng.uniform(536, 616), 6.5, 6.5), CALCIUM, depth=4, width=1.2)
        c.arrow([(644 + side * 97, 520), (644 + side * 97, 612)], 6, "#b9601a", 24)
    membrane = [(20, 236), *fold, (1180, 236)]
    c.line(membrane, 17, "#8f4a3f")
    c.line(membrane, 10, "#e89a88")
    # The nerve ending above the membrane.
    c.solid(smooth([(262, 14), (258, 80), (206, 122), (178, 176), (214, 208), (300, 214), (386, 208), (422, 176), (394, 122), (342, 80),
                    (338, 14)], True), "#f3cf83", depth=30, shadow=5, edge="#a8782a", width=3)
    for px, py in ((244, 158), (290, 128), (342, 150), (300, 178), (366, 178)):
        c.solid(ellipse(px, py, 17, 17), "#fbf1dc", depth=8, width=1.8, edge="#a8782a")
        for a in (30, 150, 270):
            c.shape(ellipse(*place([(7, 0)], px, py, a)[0], 3.6, 3.6), "#8c4fa8", depth=2)
    for k in range(13):
        c.shape(ellipse(210 + 15 * k, 220 + 3 * (k % 2), 3.8, 3.8), "#8c4fa8", depth=2)
    # Thick and thin filaments between two end plates.
    for x in (90, 1110):
        c.line([(x, 640), (x + 9, 668), (x - 9, 696), (x + 9, 724), (x - 9, 752), (x + 9, 780), (x - 9, 808), (x, 846)], 11, "#5b4a66")
    for y in (654, 744, 834):
        for side in (-1, 1):
            x0 = 600 + side * 502
            for k in range(33):
                c.solid(ellipse(x0 - side * 12.4 * k, y + (4 if k % 2 else -4), 8.5, 8.5), "#6f9fd8", depth=6, width=1.2)
            c.line(smooth([(x0 - side * 25 * k, y + (6 if k % 2 else -6)) for k in range(17)]), 3, "#c23a6b")
    for y in (699, 789):
        c.tube([(300, y), (900, y)], 18, "#a85a4a", depth=10)
        for k in range(10):
            for side in (-1, 1):
                px = 600 + side * (70 + 25 * k)
                up = -1 if k % 2 else 1
                c.line([(px, y + 6 * up), (px + side * 9, y + 22 * up)], 5, "#a85a4a")
                c.solid(ellipse(px + side * 12, y + 27 * up, 9, 7, 30 * side * up), "#d9806a", depth=5, width=1.4)
    places = {"nerve_ending": ((352, 100), (480, 70)), "t_tubule": ((644, 380), (820, 150)), "reticulum": ((1010, 400), (1110, 310)),
              "thin_filament": ((206, 744), (180, 590))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q128: a cilium cut across ----------------------------------------------

def _tube_ring(c: Canvas, x: float, y: float, r: float, colour: str, start: float = 0, count: int = 13, of: int = 13) -> None:
    """A microtubule cut across: a ring of round proteins, left open when ``count`` < ``of``."""
    for k in range(count):
        a = math.radians(start + 360 * k / of)
        c.solid(ellipse(x + r * math.cos(a), y + r * math.sin(a), r * 0.27, r * 0.27), colour, depth=r * 0.2, width=1.3)


def make_cilium_section(spec) -> Path:
    c = Canvas(1200, 880)
    cx, cy, reach = 600, 440, 282
    c.solid(ellipse(cx, cy, 404, 404), "#8f7ab8", depth=20, shadow=8, width=3)
    c.solid(ellipse(cx, cy, 386, 386), "#fbf6e8", depth=20, width=2.4, edge="#8f7ab8", shade=0.12)
    for k in range(9):
        a = 40 * k - 90
        c.line(place([(92, 0), (reach - 44, 0)], cx, cy, a), 7, "#c3b48a")
        c.solid(ellipse(*place([(100, 0)], cx, cy, a)[0], 12, 12), "#d9c999", depth=7, width=1.6)
    for k in range(9):
        a = 40 * k - 90
        ax, ay = place([(reach - 6, 0)], cx, cy, a + 3)[0]
        bx, by = place([(reach + 10, 0)], cx, cy, a - 10)[0]
        _tube_ring(c, bx, by, 34, "#8fc0e6", a + 160, 10, 13)
        _tube_ring(c, ax, ay, 35, "#4f86c6")
        for off in (-17, 17):                       # two arms on every doublet, all pointing the same way
            path = smooth([place([(off, 40)], ax, ay, a)[0], place([(off + 2, 58)], ax, ay, a)[0], place([(off - 9, 72)], ax, ay, a)[0]])
            c.line(path, 14, "#8f2a24")
            c.tube(path, 9.5, "#e0503f", depth=6)
    for side in (-1, 1):
        _tube_ring(c, cx + 42 * side, cy, 31, "#58a06a")
    c.outline(ellipse(cx, cy, 88, 88), 4, "#c3b48a")
    # The arm marked is on the doublet at the upper right.
    a = -50
    ax, ay = place([(reach - 6, 0)], cx, cy, a + 3)[0]
    places = {"dynein_arm": (place([(17, 60)], ax, ay, a)[0], (1090, 210)),
              "outer_doublet": (place([(reach - 6, 0)], cx, cy, 153)[0], (110, 640)),
              "central_pair": ((cx - 42, cy + 29), (110, 420)), "membrane": (place([(395, 0)], cx, cy, 40)[0], (1090, 760))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q129: ways of moving ---------------------------------------------------

def _sea(c: Canvas, x: float, y: float) -> None:
    c.solid(rounded(x, y, x + 576, y + 391, 24), "#bfe1f2", depth=30, light=0.35, shade=0.12, width=2, edge="#c3ced9")


def _squid(c: Canvas, x: float, y: float) -> None:
    _sea(c, x, y)

    def at(points, closed=False):
        return smooth([(x + px, y + 196 + py) for px, py in points], closed)
    skin = "#e58f9c"
    for k in range(5):                              # the jet
        c.line(at([(398 + 14 * k, 74 + 5 * k), (450 + 14 * k, 88 + 9 * k), (500 + 9 * k, 108 + 11 * k)]), 4, "#ffffff", 0.85)
    for dy, end, tip in ((-32, -84, 486), (-20, -46, 508), (-7, -14, 520), (7, 18, 520), (20, 48, 502)):
        c.tube(at([(350, dy), (420, dy * 1.5), (tip, end)]), 13, mix(skin, "#8f3f58", 0.12), depth=8)
    for side in (-1, 1):
        c.solid(at([(48, 0), (76, side * 60), (120, side * 92), (166, side * 46), (168, side * 16)], True), mix(skin, "#8f3f58", 0.18),
                depth=14, shadow=3)
    c.solid(at([(36, 0), (118, -46), (230, -60), (296, -52), (306, 0), (296, 52), (230, 60), (118, 46)], True), skin, depth=32, shadow=5)
    c.solid(at([(312, 34), (350, 44), (398, 62), (392, 82), (340, 72), (300, 54)], True), mix(skin, "#8f3f58", 0.25), depth=10, width=2.2)
    c.solid(at([(296, -36), (336, -46), (376, -36), (388, 0), (376, 36), (336, 46), (296, 36)], True), skin, depth=24, shadow=3)
    c.solid(ellipse(x + 344, y + 184, 19, 19), "#ffffff", depth=8, width=2.2)
    c.shape(ellipse(x + 347, y + 185, 10, 10), "#1f1a22", depth=4)
    rng = Random(5)
    for _ in range(38):
        c.shape(ellipse(x + rng.uniform(110, 290), y + 196 + rng.uniform(-38, 38), 3.6, 3.6), "#b8506a", depth=0, alpha=0.7)


def _earthworm(c: Canvas, x: float, y: float) -> None:
    c.solid(rounded(x, y, x + 576, y + 391, 24), "#b98f66", depth=30, light=0.2, shade=0.2, width=2, edge="#c3ced9")
    rng = Random(7)
    for _ in range(70):
        px, py = x + rng.uniform(20, 556), y + rng.uniform(20, 372)
        c.solid(blob(px, py, rng.uniform(5, 13), rng.uniform(4, 10), 0.15, rng.randrange(99)), rng.choice(("#a67c55", "#c9a078", "#8f6844")),
                depth=5, width=1)
    spine = smooth([(x + 66, y + 262), (x + 140, y + 204), (x + 218, y + 214), (x + 296, y + 262), (x + 376, y + 242), (x + 442, y + 176),
                    (x + 508, y + 152)], steps=18)
    burrow = [*spine]
    c.line(burrow, 92, "#6f4e33")
    c.line(burrow, 84, "#8a6444")
    for k, p in enumerate(spine):                  # thick where the long muscles shorten, thin where the rings squeeze
        share = k / (len(spine) - 1)
        r = 25 + 7 * math.sin(12 * share) if 0.04 < share < 0.96 else 15
        c.shape(ellipse(*p, r + 2.6, r + 2.6), "#8a4438", depth=0)
    for k, (p, q) in enumerate(zip(spine, spine[1:])):
        share = k / (len(spine) - 1)
        r = 25 + 7 * math.sin(12 * share) if 0.04 < share < 0.96 else 15
        tone = "#e8a08c" if 0.70 < share < 0.80 else "#d9806e"
        c.shape(ellipse(*p, r, r), tone, depth=0)
        a = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))
        if k % 3 == 0 and 0.03 < share:
            c.line(place(smooth([(-2, -r + 1), (5, 0), (-2, r - 1)]), *p, a), 2.4, "#a8564a")
            if r > 27:
                c.line(place([(-2, r - 2), (-7, r + 11)], *p, a), 3, "#3a2a20")
    c.line([(px - 3, py - 9) for px, py in spine[8:-8]], 6, "#ffffff", 0.28)


def _jellyfish(c: Canvas, x: float, y: float) -> None:
    _sea(c, x, y)
    cx, cy = x + 300, y + 158
    for k in range(11):
        px = cx - 118 + 23.6 * k
        c.line(smooth([(px, cy + 30), (px + 9 * math.sin(k), cy + 92), (px - 10 * math.sin(k + 1), cy + 150), (px + 6, cy + 186 + 14 * (k % 3))]),
               4, "#a678c0", 0.85)
    for k in (-1, 0, 1):
        c.tube(smooth([(cx + 22 * k, cy + 10), (cx + 34 * k + 10, cy + 70), (cx + 26 * k - 9, cy + 120), (cx + 36 * k, cy + 158)]), 17, "#efc3e0",
               depth=9)
    bell = smooth([(cx - 142, cy + 38), (cx - 132, cy - 40), (cx - 78, cy - 102), (cx, cy - 122), (cx + 78, cy - 102), (cx + 132, cy - 40),
                   (cx + 142, cy + 38), (cx + 100, cy + 22), (cx + 50, cy + 38), (cx, cy + 24), (cx - 50, cy + 38), (cx - 100, cy + 22)], True)
    c.solid(bell, "#dcaee6", depth=34, shadow=4, width=2.6, edge="#85529c", alpha=0.94)
    for dx, dy in ((-36, -46), (36, -46), (-26, -12), (26, -12)):
        c.solid(ellipse(cx + dx, cy + dy, 24, 15, -30 if dx * (dy + 30) > 0 else 30), "#f3cfe6", depth=8, width=3.4, edge="#b0629c")


def _shark(c: Canvas, x: float, y: float) -> None:
    _sea(c, x, y)

    def at(points, closed=True):
        return smooth([(x + px, y + 200 + py) for px, py in points], closed)
    hide = "#7f93a8"
    dark = mix(hide, "#26323f", 0.2)
    c.solid([(x + px, y + 200 + py) for px, py in ((118, -6), (40, -106), (62, -20), (54, 6), (44, 74), (124, 12))], dark, depth=12, shadow=3)
    c.solid(at([(286, -50), (296, -96), (270, -124), (330, -98), (366, -50)]), dark, depth=12, shadow=2)
    c.solid(at([(180, -26), (176, -52), (164, -60), (196, -50), (212, -32)]), dark, depth=6)
    c.solid(at([(104, -4), (190, -34), (300, -62), (420, -58), (500, -30), (536, -6), (500, 24), (420, 46), (300, 48), (190, 26)]), hide,
            depth=34, shadow=5, width=2.8)
    c.shape(at([(130, 6), (230, 14), (340, 14), (460, 8), (512, 8), (476, 32), (416, 42), (300, 44), (196, 24)]), "#e6edf3", depth=12)
    c.solid(at([(372, 22), (356, 66), (312, 108), (328, 58), (330, 24)]), dark, depth=10, shadow=2)
    c.solid(at([(214, 26), (204, 48), (184, 58), (190, 28)]), dark, depth=6)
    for k in range(5):
        c.line(smooth([(x + 398 + 11 * k, y + 176), (x + 393 + 11 * k, y + 194), (x + 398 + 11 * k, y + 212)]), 3.4, "#3f4c5a")
    c.line(smooth([(x + 474, y + 222), (x + 496, y + 214), (x + 520, y + 210)]), 4, "#3f4c5a")
    c.solid(ellipse(x + 484, y + 182, 7, 7), "#14181d", depth=3, width=1.4)


def make_animal_movement(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    draw = {"squid": _squid, "earthworm": _earthworm, "jellyfish": _jellyfish, "shark": _shark}
    for corner, part in zip(corners, spec.parts):
        draw[part](c, *corner)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q130: scents that carry messages ---------------------------------------

def _legs(c: Canvas, x: float, y: float, angle: float, size: float, colour: str) -> None:
    for side in (-1, 1):
        for root, knee, foot in ((8, 16, 28), (0, 0, -2), (-8, -16, -30)):
            c.line(smooth(place([(root, 5 * side), (knee, 20 * side), (foot, 32 * side)], x, y, angle, size)), 3 * size, colour)


def _ant(c: Canvas, x: float, y: float, angle: float, size: float = 1.0) -> None:
    coat = "#6b3524"
    _legs(c, x, y, angle, size, "#4a2418")
    for side in (-1, 1):
        c.line(place([(34, 4 * side), (46, 15 * side), (60, 12 * side)], x, y, angle, size), 2.4 * size, "#4a2418")
    for px, rx, ry in ((-30, 20, 14), (0, 13, 9), (27, 13, 12)):
        c.solid(place(ellipse(px, 0, rx, ry), x, y, angle, size), coat, depth=9 * size, width=1.6)


def _bee(c: Canvas, x: float, y: float, angle: float, size: float = 1.0, long: float = 1.0) -> None:
    _legs(c, x, y, angle, size, "#3a2f22")
    for side in (-1, 1):
        c.line(place([(38, 5 * side), (50, 14 * side), (58, 11 * side)], x, y, angle, size), 2.4 * size, "#3a2f22")
    body = ellipse(-22 * long, 0, 28 * long, 17)
    c.solid(place(body, x, y, angle, size), "#f2b730", depth=12 * size, shadow=2, width=1.8)
    for k in range(3):
        px = -14 - 15 * k * long
        half = 17 * math.sqrt(max(1 - ((px + 22 * long) / (28 * long)) ** 2, 0)) - 1
        c.line(place([(px, -half), (px, half)], x, y, angle, size), 6.5 * size, "#3a2f22")
    c.solid(place(ellipse(12, 0, 16, 15), x, y, angle, size), "#a8742c", depth=9 * size, width=1.8)
    c.solid(place(ellipse(33, 0, 10, 12), x, y, angle, size), "#3a2f22", depth=6 * size, width=1.5)
    for side in (-1, 1):
        c.solid(place(smooth([(12, 7 * side), (-10, 26 * side), (-42, 27 * side), (-34, 12 * side)], True), x, y, angle, size), "#e3eef6",
                depth=5 * size, width=1.5, edge="#7f94a6", alpha=0.85)


def _moth(c: Canvas, x: float, y: float, angle: float, size: float, feathered: bool) -> None:
    wing = "#c9a27a" if feathered else "#e6d3b4"
    for side in (-1, 1):
        for shape in ([(6, 6), (-34, 22), (-52, 58), (-14, 66), (8, 34)], [(16, 6), (4, 50), (30, 92), (58, 84), (40, 36)]):
            c.solid(place(smooth([(px, side * py) for px, py in shape], True), x, y, angle, size), wing, depth=13 * size, shadow=2, width=2)
        c.solid(place(ellipse(28, 62 * side, 9, 9), x, y, angle, size), "#6b4a34", depth=4 * size, width=2, edge="#f3e6cf")
        path = smooth(place([(34, 4 * side), (52, 14 * side), (68, 30 * side)], x, y, angle, size))
        c.line(path, 2.8 * size, "#4a3325")
        if feathered:                               # the male's wide feathery feelers
            for p, q in zip(path[3::3], path[5::3]):
                turn = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))
                c.line(place([(-4, -11), (0, 0), (-4, 11)], *p, turn, size), 1.9 * size, "#4a3325")
    c.solid(place(ellipse(-16, 0, 32 if feathered else 36, 10 if feathered else 15), x, y, angle, size), "#9a7350", depth=8 * size, width=1.8)
    c.solid(place(ellipse(24, 0, 14, 12), x, y, angle, size), "#7d5a3e", depth=7 * size, width=1.8)


def _trail_panel(c: Canvas, x: float, y: float) -> None:
    c.solid(rounded(x, y, x + 576, y + 391, 24), "#ecdcbc", depth=20, light=0.2, shade=0.12, width=2, edge="#c3ced9")
    path = smooth([(x + 66, y + 312), (x + 160, y + 252), (x + 262, y + 272), (x + 362, y + 214), (x + 470, y + 108)], steps=20)
    rng = Random(1)
    for p in path:
        for _ in range(3):
            c.shape(ellipse(p[0] + rng.gauss(0, 9), p[1] + rng.gauss(0, 9), 4, 4), "#8c6bb8", depth=0, alpha=0.6)
    c.solid(blob(x + 500, y + 84, 46, 34, 0.1, 6), "#f6f1e6", depth=16, shadow=3, width=2.2)
    for k in (8, 25, 43, 62):
        p, q = path[k], path[k + 2]
        _ant(c, *p, math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])), 0.98)
    c.solid(ellipse(x + 58, y + 326, 34, 20), "#5b4330", depth=10, light=0.1, width=2.4)


def _moth_panel(c: Canvas, x: float, y: float) -> None:
    c.solid(rounded(x, y, x + 576, y + 391, 24), "#3b4a6b", depth=24, light=0.2, shade=0.2, width=2, edge="#c3ced9")
    c.solid(ellipse(x + 514, y + 58, 27, 27), "#f6efcf", depth=10, width=1.4)
    c.tube(smooth([(x + 40, y + 352), (x + 130, y + 316), (x + 236, y + 312)]), 17, "#7d5f45", depth=9)
    rng = Random(8)
    for _ in range(100):
        t = rng.random() ** 0.8
        c.shape(ellipse(x + 196 + 210 * t + rng.gauss(0, 6 + 20 * t), y + 246 - 92 * t + rng.gauss(0, 6 + 20 * t), 4, 4), "#f0a8d0", depth=0,
                alpha=0.85 - 0.4 * t)
    _moth(c, x + 146, y + 262, -110, 0.98, False)
    _moth(c, x + 440, y + 138, 156, 0.96, True)


def _queen_panel(c: Canvas, x: float, y: float) -> None:
    c.solid(rounded(x, y, x + 576, y + 391, 24), "#d99a34", depth=20, light=0.2, shade=0.2, width=2, edge="#c3ced9")
    for row in range(7):
        for k in range(10):
            px, py = x + 40 + 58 * k - 29 * (row % 2), y + 46 + 50 * row
            if 28 < px - x < 552 and 28 < py - y < 366:
                hexagon = [place([(31, 0)], px, py, 60 * j + 30)[0] for j in range(6)]
                c.solid(hexagon, "#e9b552" if (row * 3 + k) % 4 else "#c9812a", depth=8, light=0.2, shade=0.3, width=3, edge="#a86f1e")
    _bee(c, x + 316, y + 198, 8, 1.34, 1.75)
    for px, py, angle in ((404, 118, 142), (440, 232, 196), (352, 304, 254), (226, 306, 302), (290, 88, 84), (170, 98, 46)):
        _bee(c, x + px, y + py, angle, 0.92)


def _flower_panel(c: Canvas, x: float, y: float) -> None:
    c.solid(rounded(x, y, x + 576, y + 391, 24), "#d3ecf7", depth=20, light=0.3, shade=0.08, width=2, edge="#c3ced9")
    c.tube(smooth([(x + 176, y + 214), (x + 190, y + 300), (x + 184, y + 384)]), 14, "#6f9f4a", depth=8)
    for side in (-1, 1):
        c.solid(place(smooth([(0, 0), (40, -20), (92, 0), (40, 20)], True), x + 188, y + 332, -22 if side > 0 else 202), "#7fb552", depth=10)
    for k in range(9):
        c.solid(place(smooth([(16, 0), (48, -22), (94, 0), (48, 22)], True), x + 176, y + 196, 40 * k), "#f29ab8", depth=12, shadow=2, width=2)
    c.solid(ellipse(x + 176, y + 196, 32, 32), "#f2c230", depth=14, width=2)
    for k in range(18):
        r, a = 6 * math.sqrt(k), 2.4 * k
        c.shape(ellipse(x + 176 + r * math.cos(a), y + 196 + r * math.sin(a), 3, 3), "#a8691a", depth=0)
    for k in range(3):
        c.line(smooth([(x + 282 + 32 * k, y + 214 - 22 * k), (x + 298 + 32 * k, y + 186 - 22 * k), (x + 290 + 32 * k, y + 158 - 22 * k),
                       (x + 306 + 32 * k, y + 130 - 22 * k)]), 5, "#e07aa0", 0.7)
    _bee(c, x + 456, y + 118, 160, 1.3)


def make_scent_signals(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    draw = {"ant_trail": _trail_panel, "moth_scent": _moth_panel, "queen_bee": _queen_panel, "flower_scent": _flower_panel}
    for corner, part in zip(corners, spec.parts):
        draw[part](c, *corner)
    _letters(c, corners)
    return c.save(spec.asset_id)
