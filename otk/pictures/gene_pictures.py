"""DNA, replication, transcription, translation and cloning plates, drawn with the illustration kit.

The specs are in ``otk.sets._support.gene_diagrams``. Every picture is original.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import Canvas, Point, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

FLOW = "#54606e"
BASES = {"A": "#d9604f", "T": "#e8b23c", "U": "#a878c0", "G": "#4f9d6a", "C": "#4f86c0"}
OLD, NEW = "#4f6fb0", "#c8504a"
SUGAR, PHOSPHATE = "#a9c4de", "#f0b23c"


# ---- Q66: the parts of DNA --------------------------------------------------

def make_dna_ladder(spec) -> Path:
    """Four base pairs laid flat, the strands running opposite ways."""
    c = Canvas(1200, 900)
    rows = [142, 338, 534, 730]
    pairs = ("AT", "GC", "TA", "CG")
    left, right = 262, 938
    pent = [(0, -44), (44, -10), (28, 40), (-28, 40), (-44, -10)]
    for x, out in ((left, -1), (right, 1)):
        for k in range(5):                  # one phosphate above each sugar, and one at the foot
            y = rows[0] - 98 + 196 * k
            if (k == 0 and out == 1) or (k == 4 and out == -1):
                continue
            px = x + out * 62
            if k > 0:
                c.line([(x + out * 20, rows[k - 1] + 20), (px, y)], 9, FLOW)
            if k < 4:
                c.line([(px, y), (x + out * 20, rows[k] - 20)], 9, FLOW)
    for y, pair in zip(rows, pairs):
        wide = 500 / 2 + (34 if pair[0] in "AG" else -34)
        split = 350 + wide
        c.line([(left, y), (360, y)], 9, FLOW)
        c.line([(840, y), (right, y)], 9, FLOW)
        for a, b, letter, side in ((350, split - 24, pair[0], 1), (split + 24, 850, pair[1], -1)):
            tip = 20
            block = ([(a, y - 46), (b - tip, y - 46), (b, y), (b - tip, y + 46), (a, y + 46)] if side == 1 else
                     [(a + tip, y - 46), (b, y - 46), (b, y + 46), (a + tip, y + 46), (a, y)])
            c.solid(block, BASES[letter], depth=22, shadow=4, width=2.6)
            c.text((a + b) / 2, y, letter, 42, "#ffffff")
        for k in ((-1, 1) if pair in ("AT", "TA") else (-1, 0, 1)):
            yy = y + 27 * k
            for d in range(4):
                c.shape(ellipse(split - 18 + 12 * d, yy, 3.6, 3.6), "#26323f", depth=0)
        for x, out in ((left, 1), (right, -1)):
            c.solid(place(pent, x, y, 0 if out == 1 else 180), SUGAR, depth=20, shadow=4, edge="#4a6a8c", width=3)
    for x, out in ((left, -1), (right, 1)):
        for k in range(5):
            if (k == 0 and out == 1) or (k == 4 and out == -1):
                continue
            c.solid(ellipse(x + out * 62, rows[0] - 98 + 196 * k, 32, 32), PHOSPHATE, depth=20, shadow=4,
                    edge="#94661a", width=3)
    for x, y, words in ((290, 44, "5′"), (left, 836, "3′"), (right, 44, "3′"), (910, 836, "5′")):
        c.text(x, y, words, 32)
    places = {"phosphate": ((200, 436), (76, 436)), "sugar": ((938, 338), (1112, 300)),
              "base": ((450, 116), (450, 42)), "hydrogen_bond": ((566, 730), (566, 842))}
    for i, part in enumerate(spec.parts):
        tip, at = places[part]
        c.label(tip, at, str(i + 1))
    return c.save(spec.asset_id)


# ---- Q67: the replication fork ----------------------------------------------

def _strand(x: float, side: int) -> Point:
    """A template left of the fork; ``side`` is -1 for the upper one."""
    return x, 410 + side * (22 + 216 * (1 - math.exp(-((800 - x) / 190) ** 1.4)))


def make_replication_fork(spec) -> Path:
    c = Canvas(1200, 740)

    def inner(x, side, gap=58):
        px, py = _strand(x, side)
        return px, py - side * gap

    def rungs(start, stop, side):
        for x in range(start, stop, 17):
            c.line([_strand(x, side), inner(x, side)], 5, "#a9b4c0")
    rungs(66, 626, -1)
    rungs(66, 288, 1)
    rungs(314, 556, 1)
    for x in range(842, 1172, 17):
        c.line([(x, 386), (x, 434)], 5, "#a9b4c0")
    for side in (-1, 1):
        path = [_strand(x, side) for x in range(50, 801, 10)] + [(820, 410 + side * 26), (1174, 410 + side * 26)]
        c.line(path, 19, mix(OLD, "#1c2430", 0.45))
        c.tube(path, 14, OLD)

    def new(start, stop, side, colour=NEW):
        path = [inner(x, side) for x in range(start, stop + 1, 6)]
        c.line(path, 19, mix(colour, "#1c2430", 0.45))
        c.tube(path, 14, colour)
    primer = "#5aa565"
    new(96, 620, -1)
    new(56, 98, -1, primer)
    new(56, 252, 1)
    new(252, 288, 1, NEW)
    new(314, 514, 1)
    new(514, 556, 1, primer)
    new(612, 654, 1, primer)
    # Helicase: a ring of six at the fork.
    for k in range(6):
        a = math.pi * k / 3 + math.pi / 6
        c.solid(ellipse(822 + 42 * math.cos(a), 410 + 62 * math.sin(a), 40, 38), "#e8924a", depth=22, shadow=4,
                edge="#94501c", width=2.6)
    c.shape(ellipse(822, 410, 24, 34), "#f3c08e", depth=0)
    # Polymerase: a hand closed round the growing end.
    px, py = inner(622, -1, 34)
    c.solid(smooth([(px - 74, py - 24), (px - 40, py - 74), (px + 36, py - 70), (px + 78, py - 16),
                    (px + 60, py + 48), (px - 6, py + 66), (px - 66, py + 40)], True), "#7fb3d4", depth=36, shadow=6,
            edge="#2f6284", width=3)
    c.line([inner(x, -1) for x in range(548, 632, 6)], 12, mix(NEW, "#ffffff", 0.25), 0.9)
    c.line([_strand(x, -1) for x in range(552, 690, 6)], 12, mix(OLD, "#ffffff", 0.35), 0.9)
    # Primase, small, on the lower template near the fork.
    px, py = inner(660, 1, 36)
    c.solid(ellipse(px + 8, py, 48, 42, -30), "#69b8a0", depth=24, shadow=5, edge="#23644f", width=3)
    c.line([inner(x, 1) for x in range(614, 656, 6)], 12, mix(primer, "#ffffff", 0.3), 0.9)
    # Ligase closes the gap between two pieces.
    px, py = inner(301, 1)
    ring = [(px + 48 * math.cos(math.radians(a)), py - 4 + 42 * math.sin(math.radians(a))) for a in range(150, 391, 8)]
    c.line(ring, 36, "#5c3f86")
    c.tube(ring, 30, "#a884cc", depth=16)
    for x, y, words in ((28, _strand(50, -1)[1], "3′"), (28, inner(56, -1)[1] + 4, "5′"),
                        (28, _strand(50, 1)[1], "5′"), (28, inner(56, 1)[1] - 4, "3′")):
        c.text(x, y, words, 28)
    c.text(1160, 356, "5′", 28)
    c.text(1160, 466, "3′", 28)
    lead = [inner(x, -1, 104) for x in (170, 230, 290, 350)]
    c.arrow(lead, 6, NEW, 26)
    lag = [inner(x, 1, 104) for x in (520, 470, 420)]
    c.arrow(lag, 6, NEW, 26)
    places = {"helicase": ((850, 376), (930, 240)), "polymerase": ((640, 236), (720, 110)),
              "primase": ((676, 500), (790, 640)), "ligase": ((300, 536), (300, 440))}
    for i, part in enumerate(spec.parts):
        tip, at = places[part]
        c.label(tip, at, str(i + 1))
    return c.save(spec.asset_id)


# ---- Q68: transcription -----------------------------------------------------

def make_transcription(spec) -> Path:
    """The template with its bases, its partner and the RNA with theirs left blank."""
    c = Canvas(1200, 800)
    xs = [280 + 128 * k for k in range(6)]

    def strand(y, side, colour, letters, number, ends):
        """``side`` is where the bases hang from the backbone: 1 below it."""
        c.solid(rounded(196, y - 13, 1004, y + 13, 13), colour, depth=12, shadow=4)
        for k, x in enumerate(xs):
            c.line([(x, y + side * 12), (x, y + side * 34)], 9, mix(colour, "#1c2430", 0.3))
            letter = letters[k] if letters else None
            y0, y1 = sorted((y + side * 32, y + side * 124))
            c.solid(rounded(x - 48, y0, x + 48, y1, 14), BASES[letter] if letter else "#eef2f6",
                    depth=18 if letter else 8, shadow=3, edge=None if letter else "#7d8c9b", width=2.6)
            c.text(x, (y0 + y1) / 2, letter or "?", 46, "#ffffff" if letter else "#9aa7b4")
        c.text(160, y, ends[0], 32)
        c.text(1040, y, ends[1], 32)
        c.badge(1122, y + side * 50, str(number), 34)
    strand(60, 1, OLD, spec.bases, 1, ("3′", "5′"))
    strand(338, -1, OLD, None, 2, ("5′", "3′"))
    for x in xs:
        for d in range(3):
            c.shape(ellipse(x - 14 + 14 * d, 199, 3.6, 3.6), "#26323f", depth=0)
    c.text(74, 199, "DNA", 34)
    c.arrow([(642, 392), (642, 540)], 22, FLOW, 70)
    c.text(810, 456, "Transcription", 30, FLOW)
    strand(738, -1, "#a55a8c", None, 3, ("5′", "3′"))
    c.text(74, 660, "RNA", 34)
    return c.save(spec.asset_id)


# ---- Q69: translation -------------------------------------------------------

AMINO = ("#d9604f", "#4f86c0", "#4f9d6a", "#e8b23c", "#a878c0", "#e08a4f", "#5fb0b0", "#c95f92")


def _rna(c: Canvas, x: float, y: float) -> None:
    c.line([(x + 34, y + 276), (x + 542, y + 276)], 15, "#6e3358")
    c.tube([(x + 34, y + 276), (x + 542, y + 276)], 10, "#b8649c")
    for k in range(29):
        c.line([(x + 46 + 17 * k, y + 270), (x + 46 + 17 * k, y + 256)], 4.5, "#b8649c")
    for px, words in ((165, "AUG"), (488, "UAA")):
        c.solid(rounded(x + px - 32, y + 293, x + px + 32, y + 325, 9), "#ffffff", depth=0, edge="#6e3358")
        c.text(x + px, y + 309, words, 21, "#6e3358")


def _small(c: Canvas, x: float, y: float) -> None:
    c.solid(smooth([(x - 96, y - 6), (x - 60, y - 24), (x + 60, y - 24), (x + 96, y - 6), (x + 82, y + 34),
                    (x, y + 48), (x - 82, y + 34)], True), "#8fc0a4", depth=26, shadow=4, edge="#3a7455", width=3)


def _large(c: Canvas, x: float, y: float) -> None:
    c.solid(smooth([(x - 112, y + 66), (x - 122, y - 6), (x - 86, y - 70), (x - 20, y - 74), (x + 20, y - 88),
                    (x + 88, y - 68), (x + 122, y - 4), (x + 112, y + 66), (x, y + 74)], True), "#b9dcc6", depth=36,
            shadow=4, edge="#3a7455", width=3)


def _carrier(c: Canvas, x: float, y: float) -> None:
    """A tRNA whose foot stands at (x, y); its head is 96 higher."""
    for part in ([(x, y - 8), (x, y - 96)], [(x - 20, y - 54), (x + 20, y - 54)]):
        c.line(part, 21, "#8a5a1e")
        c.tube(part, 15, "#eeb45e")
    c.solid(rounded(x - 21, y - 16, x + 21, y, 5), "#eeb45e", depth=6, edge="#8a5a1e", width=2)


def _residues(c: Canvas, path: list[Point], first: int = 0) -> None:
    c.line(path, 6, FLOW)
    for k, (x, y) in enumerate(path):
        c.solid(ellipse(x, y, 16, 16), AMINO[(k + first) % len(AMINO)], depth=10, shadow=2, width=1.8)


def _translation(c: Canvas, step: str, x: float, y: float) -> None:
    if step == "small_subunit":
        _small(c, x + 175, y + 316)
        _rna(c, x, y)
        c.arrow([(x + 372, y + 356), (x + 284, y + 330)], 7, FLOW, 26)
    elif step == "large_subunit":
        _small(c, x + 192, y + 316)
        _large(c, x + 192, y + 188)
        _rna(c, x, y)
        _carrier(c, x + 165, y + 254)
        _residues(c, [(x + 165, y + 144)])
        c.arrow([(x + 350, y + 60), (x + 286, y + 112)], 7, FLOW, 26)
    elif step == "growing":
        _small(c, x + 310, y + 316)
        _large(c, x + 310, y + 188)
        _rna(c, x, y)
        for px in (284, 336):
            _carrier(c, x + px, y + 254)
        _residues(c, [(x + 336, y + 144)], 4)
        _residues(c, [(x + 152, y + 62), (x + 186, y + 74), (x + 220, y + 92), (x + 254, y + 116), (x + 284, y + 144)])
        c.arrow([(x + 428, y + 338), (x + 508, y + 338)], 7, FLOW, 26)
    else:
        _large(c, x + 440, y + 112)
        _rna(c, x, y)
        _small(c, x + 330, y + 340)
        _residues(c, [(x + 70, y + 164), (x + 98, y + 136), (x + 134, y + 124), (x + 168, y + 142), (x + 192, y + 172),
                      (x + 226, y + 184), (x + 258, y + 164), (x + 268, y + 128)])
        c.arrow([(x + 404, y + 232), (x + 420, y + 194)], 7, FLOW, 24)
        c.arrow([(x + 440, y + 288), (x + 412, y + 318)], 7, FLOW, 24)


def make_translation_steps(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for corner, step in zip(corners, spec.parts):
        _translation(c, step, *corner)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q70: making recombinant DNA --------------------------------------------

def _ring(c: Canvas, x: float, y: float, r: float, colour: str, start: float = 0, stop: float = 360,
          width: float = 20) -> None:
    path = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a)))
            for a in range(int(start), int(stop) + 1, 4)]
    c.line(path, width + 6, mix(colour, "#1c2430", 0.45))
    c.tube(path, width, colour)


def _bacterium(c: Canvas, x: float, y: float, size: float) -> None:
    """A rod with its own chromosome and the new plasmid."""
    c.solid(rounded(x - 180 * size, y - 84 * size, x + 180 * size, y + 84 * size, 82 * size), "#f3dcae",
            depth=36 * size, shadow=5 * size, edge="#94703a", width=5 * size)
    tangle = [(-128, 4), (-96, -44), (-66, 14), (-34, -42), (-4, 18), (20, -30), (30, 30), (-10, 48), (-60, 40),
              (-104, 44), (-128, 4)]
    c.line(smooth(place(tangle, x, y, 0, size)), 7 * size, "#7d8a99")
    _ring(c, x + 102 * size, y, 34 * size, OLD, width=11 * size)
    _ring(c, x + 102 * size, y, 34 * size, NEW, -140, -40, width=11 * size)


def make_gene_cloning(spec) -> Path:
    c = Canvas(1200, 900)
    ring = 82
    _ring(c, 150, 150, ring, OLD)
    c.text(150, 150, "Plasmid", 23)

    def bar(x0, x1, y, colour):
        c.solid(rounded(x0, y - 13, x1, y + 13, 5), colour, depth=11, shadow=3)
    bar(30, 100, 420, "#9aa7b4")
    bar(100, 212, 420, NEW)
    bar(212, 282, 420, "#9aa7b4")
    c.text(156, 462, "Gene", 25)
    _ring(c, 520, 150, ring, OLD, -52, 232)
    bar(462, 578, 420, NEW)
    bar(400, 442, 392, "#9aa7b4")
    bar(598, 640, 392, "#9aa7b4")
    _ring(c, 960, 285, 112, OLD, -40, 220)
    _ring(c, 960, 285, 112, NEW, -140, -40)
    _bacterium(c, 960, 700, 1.08)
    for x, y, size in ((160, 620, 0.62), (400, 610, 0.62), (278, 716, 0.62), (150, 812, 0.62), (408, 818, 0.62)):
        _bacterium(c, x, y, size)
    ways = {"cut": ([[(268, 150), (404, 150)], [(306, 420), (384, 420)]], (336, 286)),
            "join": ([smooth([(636, 160), (720, 190), (800, 246)]), smooth([(664, 410), (736, 384), (800, 326)])],
                     (704, 286)),
            "insert": ([[(960, 424), (960, 580)]], (1040, 500)),
            "copy": ([[(748, 700), (556, 700)]], (652, 632))}
    for i, part in enumerate(spec.parts):
        paths, at = ways[part]
        for path in paths:
            c.arrow(path, 9, FLOW, 34)
        c.badge(*at, str(i + 1), 34)
    return c.save(spec.asset_id)
