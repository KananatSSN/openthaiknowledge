"""Guts of four animals, places in the intestine, gastrin, pancreatic juice and proteases.

Drawn with the illustration kit from ``otk.sets._support.digestion_diagrams``. Every picture
is original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, LEADER, Canvas, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels

STOMACH, SMALL, LARGE, CAECUM = "#e8917f", "#f0b48e", "#c98a63", "#9fb86a"


def _tube(c: Canvas, path, width, colour, depth=None) -> None:
    c.line(path, width + 6, mix(colour, "#3a1c10", 0.5))
    c.tube(path, width, colour, depth=depth or width * 0.6)


def _coil(x0, x1, y, rows, step) -> list:
    path = []
    for row in range(rows):
        ends = (x0, x1) if row % 2 == 0 else (x1, x0)
        path += [(ends[0], y + step * row), ((x0 + x1) / 2, y + step * row), (ends[1], y + step * row)]
        if row < rows - 1:
            path.append((ends[1] + (11 if ends[1] > ends[0] else -11), y + step * (row + 0.5)))
    return smooth(path, steps=8)


# ---- Q61: guts and diets ----------------------------------------------------

def _sacculated(c: Canvas, path, width) -> None:
    _tube(c, path, width, LARGE)
    gone = 0.0
    for (ax, ay), (bx, by) in zip(path, path[1:]):
        step = math.hypot(bx - ax, by - ay)
        gone += step
        if gone > 24 and step:
            gone = 0.0
            nx, ny = (ay - by) / step * width * 0.42, (bx - ax) / step * width * 0.42
            c.line([(ax + nx, ay + ny), (ax - nx, ay - ny)], 2.4, "#8a5638", 0.7)


def make_animal_guts(spec) -> Path:
    from otk.sets._support.digestion_diagrams import GUTS
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        length, caecum, chambers = GUTS[part]
        c.text(px + 340, py + 34, f"gut length : body length = {length} : 1", 24, "#5b6876")
        rows, step = {"carnivore": (2, 40), "omnivore": (4, 34), "hindgut": (5, 31), "ruminant": (8, 25)}[part]
        wide = {"carnivore": 17, "omnivore": 17, "hindgut": 16, "ruminant": 14}[part]
        top = py + (200 if chambers == 1 else 178) - step * (rows - 1) / 2
        x0, x1 = px + 246, px + 392
        coil = _coil(x0, x1, top, rows, step)
        end = coil[-1]
        # Colon and the pouch where it begins.
        cx = px + 452
        colon = smooth([(end[0], end[1]), (cx - 26, end[1] + 4), (cx, end[1] - 20), (cx + 4, py + 170), (cx + 34, py + 118), (cx + 74, py + 150), (cx + 78, py + 262),
                        (cx + 78, py + 338)]) if end[0] > px + 300 else smooth(
            [(end[0], end[1]), (end[0] - 10, end[1] + 24), (px + 300, end[1] + 40), (cx - 10, end[1] + 30), (cx + 6, py + 190), (cx + 36, py + 118),
             (cx + 74, py + 150), (cx + 78, py + 262), (cx + 78, py + 338)])
        _sacculated(c, colon, {"carnivore": 24, "omnivore": 27, "hindgut": 30, "ruminant": 25}[part])
        low = max(y for _, y in colon[:len(colon) // 2])
        if caecum:
            size = {1: (24, 20), 2: (58, 25), 3: (120, 40)}[caecum]
            bx = cx - 26
            by = low + 6
            if caecum == 3:
                sac = smooth([(bx + 22, by - 14), (bx + 44, by + 30), (bx - 20, by + 56), (bx - 150, by + 52), (bx - 196, by + 30), (bx - 150, by + 14), (bx - 30, by + 10)], True)
            else:
                sac = smooth([(bx + 10, by - 10), (bx + 18, by + size[0] * 0.5), (bx + 4, by + size[0]), (bx - size[1] + 6, by + size[0] * 0.8), (bx - size[1] + 8, by + 4)], True)
            c.solid(sac, CAECUM, depth=18, shadow=3, width=2.6)
        _tube(c, coil, wide, SMALL)
        # Gullet and stomach, or the four chambers of a ruminant.
        if chambers == 4:
            _tube(c, smooth([(px + 104, py + 78), (px + 110, py + 110), (px + 120, py + 146)]), 13, "#d98677")
            c.solid(ellipse(px + 112, py + 208, 82, 88), STOMACH, depth=44, shadow=5, width=2.6)
            c.line(smooth([(px + 60, py + 180), (px + 110, py + 200), (px + 172, py + 186)]), 3, "#b5604f", 0.8)
            for x, y, rx, ry in ((px + 62, py + 296, 36, 32), (px + 130, py + 312, 35, 30), (px + 194, py + 278, 39, 26)):
                c.solid(ellipse(x, y, rx, ry, -12), mix(STOMACH, "#ffffff", 0.18), depth=20, shadow=3, width=2.6)
            _tube(c, smooth([(px + 226, py + 262), (px + 236, py + 190), (x0 - 12, top + 2), (x0, top)]), wide, SMALL)
        else:
            _tube(c, smooth([(px + 104, py + 84), (px + 106, py + 120), (px + 116, py + 160)]), 14, "#d98677")
            c.solid(smooth([(px + 106, py + 150), (px + 160, py + 134), (px + 192, py + 176), (px + 178, py + 246), (px + 124, py + 276), (px + 74, py + 262),
                            (px + 70, py + 236), (px + 108, py + 222), (px + 122, py + 190)], True), STOMACH, depth=34, shadow=5, width=2.6)
            _tube(c, smooth([(px + 80, py + 252), (px + 86, py + 304), (px + 158, py + 318), (px + 214, py + 270), (x0 - 16, top + 12), (x0, top)]), wide, SMALL)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q62: what each part of the intestine takes in --------------------------

def make_intestine_places(spec) -> Path:
    c = Canvas(1200, 860)
    colon = smooth([(330, 720), (300, 640), (300, 420), (320, 250), (420, 196), (600, 226), (790, 190), (890, 250), (906, 430), (900, 640), (850, 740), (740, 752),
                    (650, 748), (614, 776), (606, 806)], steps=16)
    _tube(c, colon, 66, LARGE)
    gone = 0.0
    for (ax, ay), (bx, by) in zip(colon, colon[1:]):
        step = math.hypot(bx - ax, by - ay)
        gone += step
        if gone > 50 and step:
            gone = 0.0
            nx, ny = (ay - by) / step * 29, (bx - ax) / step * 29
            c.line([(ax + nx, ay + ny), (ax - nx, ay - ny)], 3.4, "#8a5638", 0.7)
    c.solid(smooth([(300, 706), (286, 770), (322, 806), (366, 786), (366, 706)], True), LARGE, depth=26, width=3, edge="#7a4a2e")
    _tube(c, smooth([(330, 806), (334, 834), (362, 838)]), 11, LARGE)
    coil = _coil(420, 790, 330, 6, 56)
    end = coil[-1]
    _tube(c, coil, 32, SMALL)
    # The last stretch, tinted, runs into the colon.
    _tube(c, smooth([(600, end[1]), (500, end[1] + 2), (420, end[1] + 20), (346, end[1] + 6)]), 32, "#e0703c")
    _tube(c, smooth(
        [(520, 60), (450, 66), (396, 110), (390, 290), (404, 322), (440, 330)]), 34, "#f6cf6a")
    c.solid(smooth([(520, 30), (600, 26), (690, 40), (748, 20), (770, 60), (730, 110), (640, 118), (540, 92), (510, 78)], True), STOMACH, depth=34, shadow=5, width=2.8)
    c.solid(smooth([(424, 130), (470, 116), (590, 150), (720, 140), (738, 156), (690, 176), (560, 186), (450, 176)], True), "#f0d58a", depth=16, shadow=3, width=2.4,
            edge="#a98a34")
    c.line(smooth([(700, 156), (580, 168), (470, 146), (412, 160)]), 5, "#c9a43c")
    c.text(860, 66, "Stomach", 27)
    c.text(844, 142, "Pancreas", 27)
    c.line([(790, 142), (742, 154)], 3, LEADER)
    c.line([(796, 62), (768, 56)], 3, LEADER)
    tips = {"duodenum": ((392, 214), (170, 130)), "jejunum": ((604, 380), (1040, 400)), "ileum_end": ((440, end[1] + 15), (170, end[1] + 40)),
            "colon": ((904, 540), (1040, 600))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q63: gastrin, acid and pepsin ------------------------------------------

def make_gastrin_cases(spec) -> Path:
    from otk.sets._support.digestion_diagrams import GASTRIN_CASES
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        base, tall = py + 322, 1.0
        c.text(px + 170, py + 36, "% of healthy", 21, "#5b6876")
        for value in (0, 100, 200):
            y = base - tall * value
            c.line([(px + 130, y), (px + 540, y)], 1.8 if value else 4, "#c3ccd6" if value else INK)
            c.text(px + 92, y, str(value), 23, "#5b6876")
        c.line([(px + 130, base - 100), (px + 540, base - 100)], 3, "#8b98a6")
        for k, (words, colour, value) in enumerate(zip(("Gastrin", "Acid", "Pepsin"), ("#8c6bb8", "#d9704a", "#4f9a78"), GASTRIN_CASES[part])):
            x = px + 204 + 131 * k
            if value:
                c.solid(rounded(x - 40, base - tall * value, x + 40, base, 8), colour, depth=18, shadow=4, width=2.4)
            else:
                c.solid(rounded(x - 40, base - 5, x + 40, base, 2), colour, depth=2, width=1.4)
            c.text(x, base + 32, words, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q64: what comes out of the pancreas ------------------------------------

def make_pancreatic_juice(spec) -> Path:
    from otk.sets._support.digestion_diagrams import DUODENUM_TESTS
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        # A loop of duodenum round the head of the pancreas.
        _tube(c, smooth([(px + 176, py + 84), (px + 98, py + 98), (px + 78, py + 200), (px + 100, py + 306), (px + 196, py + 324)]), 44, SMALL)
        c.solid(smooth([(px + 122, py + 158), (px + 176, py + 134), (px + 240, py + 168), (px + 312, py + 158), (px + 326, py + 180), (px + 262, py + 214),
                        (px + 188, py + 236), (px + 130, py + 262), (px + 114, py + 210)], True), "#f0d58a", depth=22, shadow=4, width=2.4, edge="#a98a34")
        for dx, dy in ((150, 176), (182, 162), (170, 206), (212, 186), (246, 192), (144, 226), (284, 176)):
            c.solid(ellipse(px + dx, py + dy, 14, 11), "#f7e5ae", depth=7, width=1.3, edge="#c9a43c")
        c.line(smooth([(px + 300, py + 170), (px + 210, py + 200), (px + 94, py + 214)]), 5, "#b98f2c")
        # Two tubes of juice, one tested for bicarbonate and one for enzymes.
        for k, (words, colour, value) in enumerate(zip(("HCO₃⁻", "Enzymes"), ("#4f8fc4", "#d9704a"), DUODENUM_TESTS[part])):
            x, top, low = px + 386 + 122 * k, py + 62, py + 314
            glass = [(x - 27, top), (x - 27, low - 26), (x - 19, low - 7), (x, low), (x + 19, low - 7), (x + 27, low - 26), (x + 27, top)]
            c.solid(smooth(glass[1:-1]) + [(x + 27, top), (x - 27, top)], "#f4f9fc", depth=8, shadow=4, width=3, edge="#7d9bb0")
            level = low - (low - top - 16) * value / 100
            c.solid(smooth([(x - 23, low - 28), (x - 16, low - 10), (x, low - 4), (x + 16, low - 10), (x + 23, low - 28)]) + [(x + 23, level), (x - 23, level)], colour,
                    depth=14, width=1.4)
            c.solid(ellipse(x, level, 23, 5), mix(colour, "#ffffff", 0.45), depth=0, width=1.4)
            for j in range(1, 5):
                c.line([(x + 14, low - 50 * j), (x + 26, low - 50 * j)], 2.4, "#5b6876", 0.8)
            c.solid(rounded(x - 33, top - 9, x + 33, top + 5, 6), "#e3edf3", depth=5, width=2.4, edge="#7d9bb0")
            c.text(x, low + 32, words, 24)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q65: how the protein enzymes switch on ---------------------------------

def _enzyme(c: Canvas, x, y, r, colour, awake: bool) -> None:
    """A round enzyme; asleep it wears a cap over its mouth."""
    ring = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(34, 327, 6)]
    c.solid([*ring, (x + 0.18 * r, y)], colour, depth=r * 0.6, shadow=4, width=2.6)
    if not awake:
        c.solid(smooth([(x + 0.30 * r, y), (x + 1.02 * r, y - 0.56 * r), (x + 1.24 * r, y), (x + 1.02 * r, y + 0.56 * r)], True), "#5b6876", depth=r * 0.3, shadow=2, width=2.2)


def make_protease_cascade(spec) -> Path:
    c = Canvas(1200, 860)
    # The brush border of the duodenum along the bottom.
    c.shape(rounded(14, 14, 1186, 846, 26), "#fdf3ea", depth=0)
    c.solid(rounded(14, 742, 1186, 846, 20), "#f0b48e", depth=20, width=2.6)
    for k in range(58):
        x = 34 + 19.8 * k
        c.solid(rounded(x - 6.5, 700, x + 6.5, 752, 6), "#f6c9a8", depth=5, width=1.5, edge="#b9714f")
    c.text(1040, 806, "Duodenum wall", 27, "#7a4a2e")
    asleep = {"trypsin": (180, 470, "#7fa6d8", "Trypsinogen"), "chymotrypsin": (560, 150, "#e0a04a", "Chymotrypsinogen"),
              "carboxypeptidase": (560, 420, "#86bf86", "Procarboxypeptidase")}
    awake = {"trypsin": (180, 200, "#4f82c4", ""), "chymotrypsin": (960, 150, "#d9822a", ""), "carboxypeptidase": (960, 420, "#4f9a5a", "")}
    for x, y, colour, words in asleep.values():
        _enzyme(c, x, y, 52, colour, False)
        c.text(x, y + 82, words, 25, "#5b6876")
    for x, y, colour, _ in awake.values():
        _enzyme(c, x, y, 62, colour, True)
    # The enzyme fixed in the wall switches on the first one.
    c.line([(180, 706), (180, 660)], 14, "#7a4fa3")
    _enzyme(c, 180, 640, 44, "#9a6cc4", True)
    c.arrow([(180, 410), (180, 276)], 9, LEADER, 34)
    c.arrow(smooth([(110, 610), (66, 520), (72, 400), (160, 346)]), 6, "#7a4fa3", 24)
    c.arrow([(646, 150), (884, 150)], 9, LEADER, 34)
    c.arrow([(646, 420), (884, 420)], 9, LEADER, 34)
    c.arrow(smooth([(256, 176), (420, 40), (700, 40), (758, 128)]), 6, "#4f82c4", 24)
    c.arrow(smooth([(252, 216), (400, 290), (690, 280), (758, 396)]), 6, "#4f82c4", 24)
    # What the two last enzymes do to a chain.
    def chain(x, y, count, colour="#c9ccd6"):
        c.line([(x, y), (x + 24 * (count - 1), y)], 4, "#7d8a99")
        for k in range(count):
            c.solid(ellipse(x + 24 * k, y, 11, 11), colour, depth=7, width=1.5)
    chain(832, 268, 5)
    chain(1000, 268, 6)
    c.line([(950, 246), (978, 290)], 4, "#d9822a")
    c.line([(978, 246), (950, 290)], 4, "#d9822a")
    chain(822, 540, 10)
    chain(1100, 540, 1, "#4f9a5a")
    c.line([(1058, 518), (1058, 562)], 4, "#4f9a5a")
    c.text(948, 316, "cuts inside the chain", 23, "#5b6876")
    c.text(948, 590, "cuts off the last amino acid", 23, "#5b6876")
    spots = {"enterokinase": (290, 640), "trypsin": (180 - 104, 200), "chymotrypsin": (1064, 110), "carboxypeptidase": (1064, 390)}
    anchors = {"enterokinase": (226, 640), "trypsin": (122, 200), "chymotrypsin": (1010, 130), "carboxypeptidase": (1010, 405)}
    for i, part in enumerate(spec.parts):
        c.line([anchors[part], spots[part]], 3, LEADER)
        c.badge(*spots[part], str(i + 1), 30)
    return c.save(spec.asset_id)
