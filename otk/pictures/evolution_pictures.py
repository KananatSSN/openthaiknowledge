"""Rock cement, chromosome changes, evidence of evolution, birds' bills and genetic drift.

Drawn with the illustration kit from ``otk.sets._support.evolution_diagrams``. Every
picture is original.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from otk.sets._support.evolution_diagrams import CHROMOSOME_CHANGES, GENERATIONS, drift

from .illustration import INK, Canvas, Point, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


# ---- Q116: sediment turning to rock -----------------------------------------

GRAINS = ("#d9b98a", "#c99f74", "#e3cfa6", "#b98f6c", "#cdb9a2", "#d6a58c")


def _crystals(c: Canvas, x: float, y: float, r: float, rng: Random, step: float) -> None:
    """Blocky cement crystals over a disc."""
    count = int(2 * r / step) + 1
    for row in range(count):
        for k in range(count):
            px, py = x - r + step * (k + 0.5 * (row % 2)), y - r + step * row
            if math.hypot(px - x, py - y) < r + step:
                ring = [(px + step * 0.66 * math.cos(a), py + step * 0.66 * math.sin(a))
                        for a in (math.pi / 3 * j + rng.uniform(-0.25, 0.25) for j in range(6))]
                c.solid(ring, rng.choice(("#f4f1fb", "#e6e0f4", "#d9d2ee")), depth=6, width=1.3, edge="#8d7fb8")


def _thin_section(c: Canvas, x: float, y: float, stage: str) -> None:
    before, r, rng = c.pixels.copy(), 168, Random(5)
    disc = ellipse(x, y, r, r)
    c.shape(disc, "#a8d5ee", depth=0)
    if stage == "cemented":
        _crystals(c, x, y, r, rng, 13)
    step, size = (88, 29) if stage == "loose" else (72, 34)
    for row in range(-4, 5):
        for k in range(-3, 4):
            px, py = x + step * (k + (0.5 if stage == "loose" else 0.2) * (row % 2)), y + step * (0.87 if stage == "loose" else 0.97) * row
            if math.hypot(px - x, py - y) > r + size:
                continue
            if stage == "loose":
                px, py = px + rng.uniform(-10, 10), py + rng.uniform(-10, 10)
            else:
                px, py = px + 3 * math.sin(5 * k + row), py + 3 * math.sin(3 * row + 7 * k)
            if stage == "rimmed":
                for j in range(17):
                    a = 360 / 17 * j
                    c.solid(place([(size - 5, -5.4), (size + 3, -4.4), (size + 7, 0), (size + 3, 4.4), (size - 5, 5.4)], px, py, a), "#efeafa",
                            depth=3, width=1.2, edge="#8d7fb8")
            c.solid(blob(px, py, size, size * rng.uniform(0.92, 1.0), 0.06, rng.randrange(999)), rng.choice(GRAINS), depth=16, width=2)
    outside = [(x - r - 90, y - r - 90), (x + r + 90, y - r - 90), (x + r + 90, y + r + 90), (x - r - 90, y + r + 90), (x - r - 90, y)]
    ring = [place([(r, 0)], x, y, 180 - a)[0] for a in range(0, 361, 3)]
    c.restore(before, [*outside, *ring, (x - r - 90, y)])
    c.outline(disc, 6, "#4b5763")


def make_rock_cement(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for (x, y), part in zip(corners, spec.parts):
        _thin_section(c, x + 300, y + 196, part)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q117: changes to whole stretches of a chromosome -----------------------

STRETCH = dict(zip("ABCDEFMNOPQ", ("#e06a5c", "#f0a13c", "#f2d04a", "#7dbb58", "#4aa7b8", "#4f78c8", "#d9dfe6", "#b4bec9", "#8f9cab",
                                   "#c79ad8", "#8f5fb5")))


def _bar(c: Canvas, x: float, y: float, genes: str, wide: float = 40) -> None:
    """A chromosome centred on (x, y), one coloured block for each lettered stretch."""
    x0, half, last = x - wide * len(genes) / 2, 25, len(genes) - 1
    c.shape(rounded(x0, y - half, x0 + wide * len(genes), y + half, 20), "#26323f", depth=0, shadow=4)
    for k in sorted(range(len(genes)), key=lambda k: k not in (0, last)):
        left, right = x0 + wide * k, x0 + wide * (k + 1)
        if k in (0, last):
            shape = rounded(left if k == 0 else left - 20, y - half, right + 20 if k == 0 else right, y + half, 20)
        else:
            shape = [(left, y - half), (right, y - half), (right, y + half), (left, y + half)]
        c.solid(shape, STRETCH[genes[k]], depth=16, width=2)
    for k, gene in enumerate(genes):
        c.text(x0 + wide * (k + 0.5), y, gene, 24)


def make_chromosome_changes(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for (x, y), part in zip(corners, spec.parts):
        for genes, py in zip(CHROMOSOME_CHANGES[part], (y + 112, y + 292)):
            if len(genes) == 1:
                _bar(c, x + 300, py, genes[0], 44)
            else:
                _bar(c, x + 170, py, genes[0], 38)
                _bar(c, x + 425, py, genes[1], 38)
        c.arrow([(x + 300, y + 158), (x + 300, y + 246)], 8, "#8b98a6", 28)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q118: kinds of evidence ------------------------------------------------

def _wings(c: Canvas, x: float, y: float) -> None:
    # A bird's wing: long flight feathers under rows of shorter ones.
    for row, (count, long, colour) in enumerate(((11, 172, "#7b8fa6"), (10, 116, "#9fb0c2"), (9, 68, "#c3cfdb"))):
        for k in range(count):
            share = k / (count - 1)
            bx, by = x + 52 + 160 * share, y + 150 - 62 * math.sin(math.pi * 0.62 * share)
            turn = 100 - 54 * share
            tall = long * (0.62 + 0.38 * share)
            c.solid(place(smooth([(0, -9), (tall * 0.6, -14), (tall, -3), (tall * 0.94, 9), (tall * 0.5, 13), (0, 9)], True), bx, by, turn),
                    mix(colour, "#5b6f86", 0.3 * (k % 2)), depth=8, width=1.6)
    c.tube(smooth([(x + 46, y + 156), (x + 100, y + 112), (x + 162, y + 88), (x + 218, y + 90)]), 26, "#aebccb", depth=14)
    # An insect's wing: a clear sheet held out by veins.
    edge = smooth([(330, 306), (372, 216), (440, 118), (506, 62), (548, 74), (548, 144), (506, 232), (430, 300), (352, 324)], True)
    c.solid([(x + px, y + py) for px, py in edge], "#e6eef5", depth=14, shadow=3, width=3.4, edge="#55616e", alpha=0.96)
    for ends in (((336, 312), (420, 180), (520, 72)), ((336, 314), (440, 206), (542, 96)), ((338, 316), (450, 240), (540, 152)),
                 ((340, 318), (430, 270), (506, 226)), ((344, 320), (400, 298), (446, 284))):
        c.line(smooth([(x + px, y + py) for px, py in ends]), 3, "#55616e")
    for a, b in (((398, 212), (414, 236)), ((452, 144), (474, 170)), ((436, 210), (458, 236)), ((490, 142), (506, 180)),
                 ((414, 236), (404, 280)), ((474, 170), (480, 214)), ((458, 236), (452, 260))):
        c.line([(x + a[0], y + a[1]), (x + b[0], y + b[1])], 2.4, "#55616e")


BONES = {"upper": "#5f8fd0", "radius": "#e8903a", "ulna": "#f0c544", "wrist": "#6bb06a", "digits": "#b07ac8"}


def _bone(c: Canvas, a: Point, b: Point, wide: float, colour: str) -> None:
    turn = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    long = math.dist(a, b)
    c.solid(place(smooth([(0, -wide * 0.62), (long * 0.18, -wide * 0.36), (long * 0.82, -wide * 0.36), (long, -wide * 0.62),
                          (long + wide * 0.2, 0), (long, wide * 0.62), (long * 0.82, wide * 0.36), (long * 0.18, wide * 0.36),
                          (0, wide * 0.62), (-wide * 0.2, 0)], True), *a, turn), colour, depth=wide * 0.5, width=1.8)


def _limbs(c: Canvas, x: float, y: float) -> None:
    def at(points, dx):
        return [(x + dx + px, y + py) for px, py in points]
    # A person's arm.
    c.solid(at(smooth([(-34, 22), (32, 22), (32, 130), (28, 236), (54, 262), (72, 296), (58, 306), (38, 288), (44, 366), (10, 380), (-26, 374),
                       (-36, 330), (-26, 236), (-36, 130)], True), 190), "#f3d6c0", depth=18, shadow=3, width=2.2, edge="#b98a6c")
    _bone(c, (x + 190, y + 36), (x + 190, y + 126), 26, BONES["upper"])
    _bone(c, (x + 200, y + 140), (x + 203, y + 236), 17, BONES["radius"])
    _bone(c, (x + 178, y + 140), (x + 180, y + 236), 17, BONES["ulna"])
    for px, py in ((174, 252), (191, 250), (208, 253), (182, 267), (200, 267)):
        c.solid(ellipse(x + px, y + py, 9, 8), BONES["wrist"], depth=5, width=1.4)
    for k, (fx, long) in enumerate(((168, 66), (184, 82), (201, 88), (217, 76))):
        for a, b in ((0, 0.4), (0.46, 0.72), (0.78, 1)):
            _bone(c, (x + fx + 3 * (k - 1.5) * a, y + 281 + long * a), (x + fx + 3 * (k - 1.5) * b, y + 281 + long * b), 11, BONES["digits"])
    _bone(c, (x + 224, y + 264), (x + 238, y + 278), 10, BONES["digits"])
    _bone(c, (x + 243, y + 284), (x + 251, y + 297), 9, BONES["digits"])
    # A whale's flipper.
    c.solid(at(smooth([(-46, 26), (44, 26), (74, 110), (84, 220), (62, 330), (30, 378), (2, 368), (-34, 290), (-62, 190), (-62, 100)], True), 420),
            "#b9c8d8", depth=22, shadow=3, width=2.2, edge="#5f7389")
    _bone(c, (x + 420, y + 42), (x + 421, y + 82), 42, BONES["upper"])
    _bone(c, (x + 442, y + 102), (x + 450, y + 160), 28, BONES["radius"])
    _bone(c, (x + 400, y + 102), (x + 396, y + 160), 28, BONES["ulna"])
    for px, py in ((388, 182), (410, 180), (433, 180), (456, 182), (400, 200), (424, 200), (447, 200)):
        c.solid(ellipse(x + px, y + py, 11, 9), BONES["wrist"], depth=6, width=1.4)
    for fx, slant, count in ((384, 10, 4), (408, 16, 6), (432, 14, 7), (458, 8, 5)):
        for k in range(count):
            top = 220 + 20 * k
            _bone(c, (x + fx + slant * k / 5, y + top), (x + fx + slant * (k + 0.6) / 5, y + top + 13), 12, BONES["digits"])


def _embryo(c: Canvas, x: float, y: float, fish: bool) -> None:
    body = "#f0b9a6" if not fish else "#e9c7a0"
    line = "#9a5b4a"
    spine = smooth([(x - 4, y - 104), (x + 46, y - 62), (x + 56, y + 6), (x + 30, y + 72), (x - 20, y + 108), (x - 62, y + 92),
                    (x - 68, y + 60)])
    c.solid(ellipse(x - 34, y + 18, 58 if fish else 44, 52 if fish else 40), "#f6d873", depth=26, shadow=2, width=2, edge="#b08a2a")
    for k, p in enumerate(spine[::2]):             # the body tapers to its tail
        r = 38 - 30 * k / len(spine[::2])
        c.shape(ellipse(*p, r + 2.4, r + 2.4), line, depth=0)
    for k, p in enumerate(spine[::2]):
        r = 38 - 30 * k / len(spine[::2])
        c.shape(ellipse(*p, r, r), body, depth=0)
    c.solid(smooth([(x + 8, y - 146), (x - 40, y - 142), (x - 74, y - 110), (x - 66, y - 74), (x - 24, y - 56), (x + 24, y - 66),
                    (x + 38, y - 108)], True), body, depth=24, width=2.4, edge=line)
    c.solid(ellipse(x - 40, y - 106, 15, 15), "#5b4a52", depth=7, width=1.8)
    c.shape(ellipse(x - 44, y - 110, 4, 4), "#ffffff", depth=0)
    for k in range(4):                             # gill slits
        c.line(smooth([(x - 14 + 13 * k, y - 62 + 2 * k), (x - 8 + 13 * k, y - 48 + 3 * k), (x - 10 + 13 * k, y - 32 + 3 * k)]), 5, line)
    for p, q in zip(spine[22:-8:5], spine[25:-5:5]):    # blocks of muscle along the back
        a = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))
        c.line(place([(0, -13), (5, 0), (0, 5)], *p, a), 3, line, 0.65)
    if not fish:
        for px, py, turn in ((20, 8, 150), (-2, 76, 200)):
            c.solid(place(smooth([(0, -10), (24, -9), (32, 0), (24, 9), (0, 10)], True), x + px, y + py, turn), mix(body, "#ffffff", 0.2),
                    depth=8, width=2, edge=line)


def _decay(c: Canvas, x: float, y: float) -> None:
    x0, x1, top, foot = x + 140, x + 524, y + 66, y + 312
    for k in range(5):
        level = foot - (foot - top) * k / 4
        c.line([(x0, level), (x1, level)], 1.6, "#d5dde5")
        c.text(x0 - 32, level, str(25 * k), 20)
    wide = (x1 - x0) / 4.4
    curve = [(x0 + wide * t / 20, foot - (foot - top) * 0.5 ** (t / 20)) for t in range(88)]
    c.shape([*curve, (curve[-1][0], foot), (x0, foot)], "#cfe0f3", depth=0)
    c.line(curve, 6, "#2f6fb5")
    for k in range(5):
        px, py = x0 + wide * k, foot - (foot - top) * 0.5 ** k
        c.line([(px, py), (px, foot)], 2, "#7d93ab")
        c.solid(ellipse(px, py, 8, 8), "#ffffff", depth=0, width=3, edge="#2f6fb5")
        c.text(px, foot + 21, str(k), 20)
    c.line([(x0, top - 8), (x0, foot), (x1, foot)], 3, INK)
    c.text((x0 + x1) / 2, foot + 50, "half-lives", 22)
    c.text(x0 + 104, y + 34, "% of isotope left", 22)


def make_evolution_evidence(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for (x, y), part in zip(corners, spec.parts):
        if part == "two_wings":
            _wings(c, x, y)
        elif part == "limb_bones":
            _limbs(c, x, y)
        elif part == "embryos":
            _embryo(c, x + 200, y + 210, True)
            _embryo(c, x + 430, y + 210, False)
        else:
            _decay(c, x, y)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q119: birds' bills -----------------------------------------------------

#: bird: (back, breast, bill, upper half of the bill, lower half), points from the front of the face
BIRDS = {
    "cone": ("#8a6a4a", "#e3c9a0", "#d9a35c", [(-6, -48), (42, -34), (84, 2), (92, 14), (-4, 12)], [(-4, 12), (88, 16), (52, 40), (-8, 46)]),
    "needle": ("#7d9148", "#f0d85e", "#4b535c", [(-2, -10), (50, -5), (108, 6), (-2, 7)], [(-2, 7), (104, 8), (50, 13), (-4, 15)]),
    "curved": ("#2f8f6a", "#d8483e", "#39414a", [(-4, -12), (70, -14), (140, 10), (186, 60), (132, 22), (66, 2), (-4, 5)],
               [(-4, 5), (66, 3), (130, 24), (180, 58), (122, 34), (62, 13), (-4, 15)]),
    "hooked": ("#6d5140", "#ead9c0", "#4b535c", [(-10, -36), (34, -38), (72, -18), (82, 18), (74, 44), (62, 18), (36, 10), (-6, 12)],
               [(-6, 12), (36, 12), (58, 20), (44, 30), (-10, 30)]),
}


def _bird(c: Canvas, x: float, y: float, kind: str) -> None:
    before = c.pixels.copy()
    back, breast, bill, upper, lower = BIRDS[kind]
    hx, hy = x + 262, y + 160
    bust = smooth([(hx - 20, hy - 96), (hx - 78, hy - 74), (hx - 104, hy - 10), (hx - 112, hy + 70), (hx - 158, hy + 160), (hx - 190, hy + 290),
                   (hx + 90, hy + 290), (hx + 122, hy + 200), (hx + 84, hy + 100), (hx + 84, hy + 30), (hx + 78, hy - 40), (hx + 40, hy - 84)],
                  True)
    c.solid(bust, back, depth=40, shadow=5, width=3)
    c.shape(smooth([(hx + 62, hy + 46), (hx + 70, hy + 104), (hx + 108, hy + 200), (hx + 80, hy + 300), (hx - 40, hy + 300), (hx - 50, hy + 170),
                    (hx - 6, hy + 80)], True), breast, depth=22)
    for points, tone in ((lower, mix(bill, "#1c2430", 0.18)), (upper, bill)):
        c.solid([(hx + 78 + px, hy - 6 + py) for px, py in points] if kind in ("cone", "needle")
                else smooth([(hx + 78 + px, hy - 6 + py) for px, py in points], True), tone, depth=12, shadow=2, width=2.4)
    if kind != "curved":
        c.shape(ellipse(hx + 96, hy - 20 if kind != "needle" else hy - 9, 5, 3), "#22282f", depth=0)
    c.solid(ellipse(hx + 26, hy - 26, 18, 18), "#f0c93c" if kind == "hooked" else "#5b4030", depth=7, width=2.2)
    c.shape(ellipse(hx + 27, hy - 26, 11, 11), "#14181d", depth=0)
    c.shape(ellipse(hx + 23, hy - 31, 4, 4), "#ffffff", depth=0)
    if kind == "hooked":
        c.line([(hx - 2, hy - 52), (hx + 52, hy - 38)], 9, mix(back, "#1c2430", 0.4))
    rng = Random(3)
    for _ in range(46):                            # feathers
        px, py = hx + rng.uniform(-150, -20), hy + rng.uniform(40, 212)
        if px > hx - 104 - 0.36 * (py - hy - 40):
            c.line(smooth([(px - 8, py - 4), (px, py + 4), (px + 8, py - 4)]), 2.4, mix(back, "#1c2430", 0.35), 0.7)
    c.restore(before, [(x - 6, y + 390), (x + 582, y + 390), (x + 582, y + 520), (x - 6, y + 520)])
    c.outline(rounded(x, y, x + 576, y + 391, 24), 2, "#c3ced9")


def make_bird_bills(spec) -> Path:
    c = Canvas(1200, 960)
    corners = _panels(c)
    for corner, part in zip(corners, spec.parts):
        _bird(c, *corner, part)
    _letters(c, corners)
    c.crop(830)
    return c.save(spec.asset_id)


# ---- Q120: chance changes in an allele's frequency --------------------------

def make_allele_drift(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for (x, y), part in zip(corners, spec.parts):
        x0, x1, top, foot = x + 130, x + 512, y + 66, y + 306
        for k in range(6):
            level = foot - (foot - top) * k / 5
            c.line([(x0, level), (x1, level)], 1.6, "#d5dde5")
            c.text(x0 - 28, level, f"{k / 5:.1f}", 19)
        for k in range(0, GENERATIONS + 1, 10):
            px = x0 + (x1 - x0) * k / GENERATIONS
            c.line([(px, foot), (px, foot + 7)], 2.4, INK)
            c.text(px, foot + 24, str(k), 19)
        c.line([(x0, top - 6), (x0, foot), (x1, foot)], 3, INK)
        path = drift(part)
        for name, colour, values in (("r", "#3f78c4", [1 - v for v in path]), ("R", "#d23c3c", path)):
            line = [(x0 + (x1 - x0) * k / GENERATIONS, foot - (foot - top) * v) for k, v in enumerate(values)]
            c.line(line, 8, "#ffffff", 0.9)
            c.line(line, 4.6, colour)
            c.text(x1 + 24, line[-1][1], name, 27, colour, italic=True)
        c.text((x0 + x1) / 2, foot + 54, "generation", 21)
        c.text(x0 + 84, y + 36, "allele frequency", 21)
    _letters(c, corners)
    return c.save(spec.asset_id)
