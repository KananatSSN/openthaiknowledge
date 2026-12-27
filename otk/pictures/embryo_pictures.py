"""Early-embryo, chick-egg, germ-layer and placenta plates, drawn with the illustration kit.

The specs are in ``otk.sets._support.embryo_diagrams``. Every picture is original.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from .illustration import Canvas, Point, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

ECTODERM, MESODERM, ENDODERM = "#6fa3d8", "#dc6f62", "#efc64e"
PLAIN = "#f2c39c"
CAVITY = "#eef6fb"
YOLK = "#f6cd5a"


def _nut(c: Canvas, x: float, y: float, r: float) -> None:
    """A nucleus."""
    c.solid(ellipse(x, y, r, r), "#8c6bb8", depth=r * 0.7, width=1.3)


def _shell(c: Canvas, x: float, y: float, r: float, thick: float, count: int, colour: str, start: float = 0,
           stop: float = 360) -> None:
    """One layer of cells round part of a circle."""
    step = (stop - start) / count
    for k in range(count):
        a = math.radians(start + step * (k + 0.5))
        half = math.pi * r * step / 360 * 1.03
        px, py = x + r * math.cos(a), y + r * math.sin(a)
        box = rounded(-thick / 2, -half, thick / 2, half, min(thick, 2 * half) * 0.36)
        c.solid(place(box, px, py, math.degrees(a)), colour, depth=thick * 0.45, width=1.8)
        _nut(c, px, py, min(thick, half * 2) * 0.2)


# ---- Q91: blastulas of four animals -----------------------------------------

def _urchin(c: Canvas, x: float, y: float) -> None:
    for k in range(60):
        a = 2 * math.pi * k / 60
        c.line([(x + 150 * math.cos(a), y + 150 * math.sin(a)), (x + 170 * math.cos(a + 0.05), y + 170 * math.sin(a + 0.05))],
               2, "#8b98a6")
    c.solid(ellipse(x, y, 130, 130), CAVITY, depth=30, light=0.2, shade=0.14)
    _shell(c, x, y, 132, 40, 28, PLAIN)


def _frog(c: Canvas, x: float, y: float) -> None:
    c.solid(ellipse(x, y, 164, 164), "#dcb24a", depth=30, shadow=6, edge="#5e4320", width=3)
    rng = Random(2)
    for row in range(5):                    # large yolky cells below
        for k in range(-4, 5):
            px, py = x + 58 * k + (29 if row % 2 else 0), y - 8 + 36 * row
            if math.hypot(px - x, py - y) < 137:
                c.solid(blob(px, py, 31, 24, 0.05, rng.randrange(999)), YOLK, depth=14, width=1.9, edge="#94702a")
    c.solid(smooth([(x - 104, y - 18), (x - 84, y - 84), (x, y - 118), (x + 84, y - 84), (x + 104, y - 18), (x, y - 2)], True),
            CAVITY, depth=22, light=0.2, shade=0.2, width=2.2, edge="#7a6236")
    _shell(c, x, y, 129, 24, 21, "#a87a54", 187, 353)
    _shell(c, x, y, 152, 24, 24, "#7a5236", 184, 356)


def _bird(c: Canvas, x: float, y: float) -> None:
    c.solid(ellipse(x, y + 22, 158, 158), YOLK, depth=60, shadow=6, edge="#b98a2f", width=3)
    for r in (128, 96, 64):
        c.outline(ellipse(x, y + 34, r, r * 0.96), 2, "#e2b340", 0.8)
    cap = [(x + 158 * math.cos(math.radians(a)), y + 22 + 158 * math.sin(math.radians(a))) for a in range(-126, -53, 3)]
    c.shape([*cap, *((x + 136 * math.cos(math.radians(a)), y + 22 + 136 * math.sin(math.radians(a)))
                     for a in range(-54, -127, -3))], CAVITY, depth=0)
    _shell(c, x, y + 22, 139, 11, 13, PLAIN, -120, -60)
    _shell(c, x, y + 22, 166, 22, 17, PLAIN, -128, -52)


def _mouse(c: Canvas, x: float, y: float) -> None:
    c.solid(ellipse(x, y, 172, 172), "#dbe7f2", depth=14, shadow=5, edge="#9fb1c4", width=2.4)
    c.solid(ellipse(x, y, 142, 142), CAVITY, depth=34, light=0.2, shade=0.16)
    _shell(c, x, y, 143, 23, 18, "#9cc3e2")
    spots = [(-98, -46), (-102, -8), (-98, 32), (-68, -74), (-66, -32), (-68, 8), (-66, 48), (-34, -52), (-32, -12), (-36, 28),
             (-74, 78)]
    for k, (dx, dy) in enumerate(spots):
        c.solid(blob(x + dx, y + dy, 23, 22, 0.05, k), PLAIN, depth=11, width=1.9)
        _nut(c, x + dx, y + dy, 8)


def make_blastula_kinds(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    draw = {"urchin": _urchin, "frog": _frog, "bird": _bird, "mouse": _mouse}
    for (x, y), part in zip(corners, spec.parts):
        draw[part](c, x + 306, y + 196)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q92: membranes in a hen's egg ------------------------------------------

def _veins(c: Canvas, x: float, y: float, rx: float, ry: float, hub: Point, count: int, seed: int) -> None:
    rng = Random(seed)
    for k in range(count):
        a = 2 * math.pi * (k + rng.uniform(-0.2, 0.2)) / count
        end = (x + rx * 0.86 * math.cos(a), y + ry * 0.86 * math.sin(a))
        mid = ((hub[0] + end[0]) / 2 + rng.uniform(-14, 14), (hub[1] + end[1]) / 2 + rng.uniform(-14, 14))
        colour = "#b8322b" if k % 2 else "#4a66a8"
        c.line(smooth([hub, mid, end]), 4, colour)
        for side in (-1, 1):
            tip = (end[0] + side * 24 * math.sin(a) - 22 * math.cos(a), end[1] - side * 24 * math.cos(a) - 22 * math.sin(a))
            c.line([mid, ((mid[0] + tip[0]) / 2 + side * 5, (mid[1] + tip[1]) / 2), tip], 2.2, colour)


def _chick(c: Canvas, x: float, y: float) -> None:
    """A curled embryo of about a week."""
    skin = "#f0a58f"
    c.solid(smooth([(x - 30, y - 62), (x + 40, y - 70), (x + 104, y - 28), (x + 120, y + 34), (x + 84, y + 78), (x + 20, y + 74),
                    (x - 14, y + 40), (x - 40, y - 4)], True), skin, depth=34, shadow=4, width=2.4, edge="#a85843")
    c.solid(smooth([(x + 112, y + 26), (x + 146, y + 54), (x + 108, y + 72)], True), skin, depth=10, width=2, edge="#a85843")
    for px, py, turn in ((x + 40, y - 12, 62), (x + 66, y + 60, 100)):
        c.solid(place(ellipse(16, 0, 36, 14), px, py, turn), mix(skin, "#ffffff", 0.15), depth=12, width=2, edge="#a85843")
    c.solid(ellipse(x - 62, y - 26, 66, 60), skin, depth=34, shadow=3, width=2.4, edge="#a85843")
    c.solid([(x - 122, y - 18), (x - 150, y + 4), (x - 114, y + 14)], "#f3d08a", depth=6, width=2, edge="#a57a2c")
    c.solid(ellipse(x - 78, y - 28, 25, 25), "#3a3440", depth=12, width=2)
    c.shape(ellipse(x - 86, y - 37, 7, 7), "#ffffff", depth=0)


def make_chick_egg(spec) -> Path:
    c = Canvas(1200, 860)
    cx, cy = 580, 430

    def egg(gap):
        return [(cx + (440 - gap) * math.cos(a) * (1 if math.cos(a) < 0 else 1.05),
                 cy + (366 - gap) * math.sin(a) * (1 - 0.10 * math.cos(a)))
                for a in (2 * math.pi * k / 160 for k in range(160))]
    c.solid(egg(0), "#e9d3b4", depth=26, shadow=10, edge="#a98a62", width=3)
    c.solid(egg(16), "#fbf8ee", depth=20, light=0.2, shade=0.12, edge="#cdb891", width=2)
    before = c.pixels.copy()                # the air space at the blunt end
    c.solid(egg(20), "#dfeaf3", depth=18, width=2, edge="#a9bccb")
    c.restore(before, [(262, 0), (236, 430), (262, 860), (1200, 860), (1200, 0)])
    c.line(smooth([(256, 196), (240, 430), (256, 664)]), 5, "#b9a37c")
    ring = smooth([(292, 430), (330, 250), (480, 138), (660, 118), (860, 160), (978, 300), (1000, 440), (960, 590), (840, 700),
                   (640, 742), (440, 712), (326, 600)], True)
    c.solid(ring, "#f7efe2", depth=12, light=0.2, shade=0.1, edge="#7a9a58", width=9)
    c.solid(smooth([(700, 330), (760, 226), (870, 230), (940, 330), (948, 470), (890, 588), (800, 610), (742, 520), (748, 420),
                    (690, 392)], True), "#cfe0ee", depth=36, shadow=3, edge="#56779a", width=5)
    _veins(c, 846, 420, 104, 178, (756, 400), 9, 5)
    c.solid(ellipse(540, 566, 190, 112), YOLK, depth=40, shadow=3, edge="#b98a2f", width=5)
    _veins(c, 540, 566, 190, 112, (532, 474), 11, 8)
    c.solid(ellipse(545, 318, 190, 132), "#dcedf7", depth=30, light=0.4, shade=0.14, edge="#4f9aa8", width=5)
    c.tube(smooth([(560, 360), (546, 420), (530, 480)]), 25, "#e79b80", depth=12)
    c.tube(smooth([(600, 372), (660, 398), (724, 392), (766, 402)]), 20, "#e79b80", depth=10)
    _chick(c, 532, 314)
    places = {"amnion": ((414, 246), (170, 80)), "yolk_sac": ((424, 618), (190, 800)), "allantois": ((890, 344), (1140, 200)),
              "chorion": ((902, 660), (1120, 760))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q93: which layer becomes what ------------------------------------------

def make_germ_layers(spec) -> Path:
    """A backboned animal's embryo cut across, soon after its nerve tube closes."""
    c = Canvas(1200, 830)
    cx, cy = 560, 418
    c.solid(ellipse(cx, cy, 386, 376), ECTODERM, depth=16, shadow=8, width=3)
    c.solid(ellipse(cx, cy, 362, 352), "#fbf3ea", depth=14, light=0.2, shade=0.1, width=2, edge="#54779c")
    for k in range(64):
        a = 2 * math.pi * k / 64
        _nut(c, cx + 374 * math.cos(a), cy + 364 * math.sin(a), 5.5)
    for side in (-1, 1):                    # the side plates, split by the body cavity
        def rim(rx, ry, drop, turns, side=side):
            return [(cx + side * rx * math.cos(math.radians(a)), cy + drop + ry * math.sin(math.radians(a))) for a in turns]
        c.solid(smooth([*rim(338, 328, 0, (2, 20, 40, 60, 75)), *rim(140, 148, 142, (72, 45, 15, -15, -44))], True), MESODERM,
                depth=12, width=2.2)
        c.solid(smooth([*rim(314, 304, 0, (9, 24, 40, 55)), *rim(164, 172, 142, (36, 14, -12, -34))], True), CAVITY, depth=18,
                light=0.2, shade=0.16, width=2.2, edge="#a8473d")
        c.solid(blob(cx + side * 262, cy - 58, 50, 42, 0.05, 5), mix(MESODERM, "#7a2f6a", 0.28), depth=20, shadow=2, width=2.4)
        c.solid(ellipse(cx + side * 262, cy - 58, 15, 12), "#fbe3dc", depth=6, width=1.8, edge="#8a2f4a")
        c.solid(rounded(cx + side * 142 - 62, cy - 196, cx + side * 142 + 62, cy - 34, 40), MESODERM, depth=28, shadow=2,
                width=2.4)
        for k in range(12):
            _nut(c, cx + side * 142 - 34 + 34 * (k % 3), cy - 169 + 36 * (k // 3), 5.5)
    c.solid(ellipse(cx, cy - 206, 66, 86), mix(ECTODERM, "#2f4f9a", 0.35), depth=22, shadow=3, width=2.6)
    c.solid(ellipse(cx, cy - 206, 13, 52), CAVITY, depth=8, width=2)
    for k in range(18):
        a = 2 * math.pi * k / 18
        _nut(c, cx + 42 * math.cos(a), cy - 206 + 67 * math.sin(a), 6)
    c.solid(ellipse(cx, cy - 66, 38, 38), "#b8432f", depth=22, shadow=3, width=2.6)
    for k in range(3):
        c.outline(ellipse(cx, cy - 66, 28 - 9 * k, 28 - 9 * k), 1.6, "#8a2b1c", 0.7)
    c.solid(ellipse(cx, cy + 142, 116, 124), MESODERM, depth=10, width=2.4)
    c.solid(ellipse(cx, cy + 142, 102, 110), ENDODERM, depth=16, width=2.4)
    c.solid(ellipse(cx, cy + 142, 64, 72), "#fffaf0", depth=22, light=0.2, shade=0.18, width=2.2, edge="#a8842a")
    for k in range(22):
        a = 2 * math.pi * k / 22
        _nut(c, cx + 83 * math.cos(a), cy + 142 + 91 * math.sin(a), 6.5)
    places = {"neural_tube": ((cx + 40, cy - 232), (840, 44)), "notochord": ((cx - 10, cy - 62), (128, 130)),
              "kidney_tissue": ((cx + 280, cy - 70), (1080, 220)), "gut": ((cx + 78, cy + 180), (1060, 720))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q94: inside a placenta -------------------------------------------------

def _villus(c: Canvas, x: float, foot: float) -> None:
    """A tree of tissue standing in the mother's blood, with the embryo's vessels inside."""
    trunk = smooth([(x, foot + 30), (x - 4, 480), (x + 4, 350), (x, 250)])
    arms = [smooth([(x, 500), (x + side * 60, 440), (x + side * 92, 360 + dy)]) for side, dy in ((-1, 0), (1, -20))]
    skin, core = "#a8577a", "#f7cfd0"
    for path, wide in ((arms[0], 62), (arms[1], 62), (trunk, 84)):
        c.tube(path, wide, skin, depth=16, shadow=3)
    for path, wide in ((arms[0], 46), (arms[1], 46), (trunk, 66)):
        c.tube(path, wide, core, depth=10, light=0.3, shade=0.12)
    blue, red = "#3f6fb5", "#c8352c"
    for path in (*arms, trunk):
        reach = path[6:] if path is not trunk else path
        for off, colour in ((-11, blue), (11, red)):
            c.tube([(px + off, py) for px, py in reach], 11, colour, depth=6)
        ex, ey = reach[-1]
        loop = [(ex - 11 * math.cos(a), ey - 13 * math.sin(a)) for a in (math.pi * k / 10 for k in range(11))]
        c.tube(loop, 9, "#7d4a8f", depth=5)


def make_placenta(spec) -> Path:
    c = Canvas(1200, 900)
    blank = c.pixels.copy()
    c.shape(rounded(20, 30, 1060, 170, 0.1), "#c97a70", depth=0)
    rng = Random(3)
    for _ in range(80):
        px, py = rng.uniform(20, 1060), rng.uniform(36, 150)
        c.line(place(smooth([(-26, 0), (0, 5), (26, 0)]), px, py, rng.uniform(-14, 14)), 3, "#b0625a", 0.7)
    c.shape([(20, 160), *smooth([(20, 164), (260, 152), (520, 170), (800, 154), (1060, 166)]), (1060, 660), (20, 660)], "#e58f86",
            depth=0)
    for x in (330, 745):                    # the mother's arteries open into the pool
        coil = smooth([(x, 0), (x + 22, 40), (x - 20, 74), (x + 20, 108), (x, 140), (x, 176)])
        c.tube(coil, 32, "#a8241d", depth=14, shadow=2)
        for dx in (-34, 0, 34):
            c.arrow([(x + dx * 0.4, 186), (x + dx, 232)], 6, "#a8241d", 22)
    for _ in range(150):
        px, py = rng.uniform(34, 1046), rng.uniform(190, 640)
        c.solid(ellipse(px, py, 11, 8, rng.uniform(0, 180)), "#cc3a32", depth=6, width=1.2, edge="#8a1c18")
    for x in (180, 540, 900):
        _villus(c, x, 640)
    c.solid(rounded(-60, 640, 1140, 742, 10), "#f3d3c2", depth=18, width=2.4, edge="#a87860")
    c.solid([(436, 736), (460, 1000), (640, 1000), (664, 736)], "#f7e3d6", depth=26, width=2.4, edge="#a87860")
    c.shape(rounded(440, 716, 660, 760, 8), "#f5dccd", depth=0)
    blue, red = "#3f6fb5", "#c8352c"
    for x in (180, 540, 900):
        c.tube([(x - 11, 600), (x - 11, 668)], 11, blue, depth=6)
        c.tube([(x + 11, 600), (x + 11, 704)], 11, red, depth=6)
    c.tube([(169, 668), (889, 668)], 14, blue, depth=8)
    c.tube([(191, 704), (911, 704)], 16, red, depth=8)
    for x in (492, 608):
        c.tube([(x, 668), (x, 960)], 24, blue, depth=13, shadow=2)
    c.tube([(550, 704), (550, 960)], 38, red, depth=20, shadow=2)
    for x, y0, y1 in ((492, 870, 800), (608, 870, 800), (550, 780, 860)):
        c.arrow([(x, y0), (x, y1)], 5, "#ffffff", 18)
    for x0, y0, x1, y1 in ((0, 0, 21, 900), (1060, 0, 1200, 900), (0, 0, 1200, 31), (0, 892, 1200, 900)):
        c.restore(blank, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    c.text(150, 90, "Mother", 30, "#ffffff")
    c.text(236, 790, "To the embryo", 30, "#7a5a48")
    places = {"umbilical_vein": ((546, 876), (370, 850)), "umbilical_artery": ((608, 778), (760, 778)),
              "maternal_pool": ((1022, 540), (1134, 560)), "villus_wall": ((941, 306), (1134, 290))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q95: from one cell to three layers -------------------------------------

def _stage(c: Canvas, x: float, y: float, stage: str) -> None:
    c.solid(ellipse(x, y, 170, 170), "#e3edf5", depth=14, shadow=5, edge="#a9bccb", width=2.2)
    if stage == "zygote":
        c.solid(ellipse(x, y, 140, 140), PLAIN, depth=26, width=2.6)
        c.solid(ellipse(x, y, 42, 42), "#cdb2e2", depth=18, width=2.4, edge="#7d5bb0")
        c.solid(ellipse(x + 9, y - 6, 12, 12), "#7d5bb0", depth=6, width=1.4)
    elif stage == "morula":
        for ring, count, turn in ((104, 11, 0), (52, 6, 0.4), (0, 1, 0)):
            for k in range(count):
                a = 2 * math.pi * k / count + turn
                px, py = x + ring * math.cos(a), y + ring * math.sin(a)
                c.solid(blob(px, py, 35, 34, 0.03, k + count), PLAIN, depth=20, width=2.2)
                _nut(c, px, py, 9)
    elif stage == "blastula":
        c.solid(ellipse(x, y, 122, 122), CAVITY, depth=30, light=0.2, shade=0.16)
        _shell(c, x, y, 124, 38, 26, PLAIN)
    else:
        c.solid(ellipse(x, y, 122, 122), CAVITY, depth=30, light=0.2, shade=0.16)
        _shell(c, x, y, 128, 32, 24, ECTODERM, 104, 436)
        path = smooth([(x - 34, y + 118), (x - 52, y + 40), (x - 50, y - 30), (x, y - 66), (x + 50, y - 30), (x + 52, y + 40),
                       (x + 34, y + 118)])
        c.shape(path, "#fffaf0", depth=10, light=0.2, shade=0.16)
        for k in range(3, len(path) - 3, 5):
            px, py = path[k]
            c.solid(ellipse(px, py, 15, 15), ENDODERM, depth=10, width=1.8)
            _nut(c, px, py, 5)
        for dx, dy in ((78, 76), (84, 40), (86, 2), (76, -34), (54, -68), (18, -92)):
            for side in (-1, 1):
                c.solid(ellipse(x + side * dx, y + dy, 13, 13), MESODERM, depth=9, width=1.7)
                _nut(c, x + side * dx, y + dy, 4.5)


def make_embryo_stages(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for (x, y), part in zip(corners, spec.parts):
        _stage(c, x + 306, y + 196, part)
    _letters(c, corners)
    return c.save(spec.asset_id)
