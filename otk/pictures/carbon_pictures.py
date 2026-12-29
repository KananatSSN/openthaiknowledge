"""The road from glucose, acids of the Krebs cycle, ATP ledgers, amino acids and long sugars.

Drawn with the illustration kit from ``otk.sets._support.carbon_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, rounded, smooth
from .process_pictures import _letters, _panels

CARBON, OXYGEN, NITROGEN, HYDROGEN, PHOSPHORUS = "#4a5560", "#e0584a", "#4f7fd8", "#ffffff", "#f0a030"


def _atom(c: Canvas, x: float, y: float, colour: str, r: float = 17, word: str = "") -> None:
    c.solid(ellipse(x, y, r, r), colour, depth=r * 0.45, shadow=1, width=2.2)
    if word:
        c.text(x, y, word, round(r * 1.1), "#ffffff" if colour in (CARBON, OXYGEN, NITROGEN) else INK)


def _token(c: Canvas, x: float, y: float, colour: str = "#f5d23a", r: float = 34) -> None:
    star = [(x + (r if j % 2 else r * 0.64) * math.cos(math.pi * j / 8), y + (r if j % 2 else r * 0.64) * math.sin(math.pi * j / 8)) for j in range(16)]
    c.solid(star, colour, depth=8, shadow=2, width=2.2, edge="#8a6410")
    c.text(x, y, "ATP", round(r * 0.6))


# ---- Q3: from glucose to acetyl CoA -----------------------------------------
def make_glucose_road(spec) -> Path:
    c = Canvas(1240, 860)
    c.solid(rounded(12, 12, 1228, 848, 30), "#fbf7ee", depth=0, width=2.2, edge="#c3ced9")
    c.solid(smooth([(860, 500), (1000, 470), (1150, 490), (1206, 600), (1190, 760), (1060, 818), (880, 806), (820, 700), (822, 570)], True), "#f0b48a", depth=26, shadow=5, width=4, edge="#8a3f1c")
    c.solid(smooth([(870, 520), (1000, 492), (1140, 510), (1186, 606), (1170, 746), (1050, 796), (890, 786), (842, 694), (844, 580)], True), "#fbe3d3", depth=10, width=3, edge="#8a3f1c")

    def chain(x, y, n, phosphates=()):
        c.line([(x + 34 * k, y) for k in range(n)], 7, INK)
        for end in phosphates:
            X = x - 36 if end == 0 else x + 34 * (n - 1) + 36
            c.line([(X, y), (x if end == 0 else x + 34 * (n - 1), y)], 7, INK)
            _atom(c, X, y, PHOSPHORUS, 16, "P")
        for k in range(n):
            _atom(c, x + 34 * k, y, CARBON, 16)
    chain(66, 130, 6)
    c.arrow([(262, 130), (366, 130)], 9, INK, 26)
    chain(424, 130, 6, (0, 1))
    c.arrow([(660, 130), (742, 96)], 9, INK, 26)
    c.arrow([(660, 130), (742, 164)], 9, INK, 26)
    for y in (84, 178):
        chain(772, y, 3, (1,))
    c.arrow([(920, 130), (1010, 130)], 9, INK, 26)
    for y in (84, 178):
        chain(1062, y, 3, (0, 1))
    c.arrow(smooth([(1096, 214), (1090, 300), (980, 344), (800, 346)]), 9, INK, 28)
    for y in (322, 372):
        chain(684, y, 3)
    c.arrow(smooth([(658, 372), (560, 440), (640, 640), (900, 650)]), 9, INK, 28)
    for y in (622, 682):
        chain(950, y, 2)
        c.line([(984, y), (1026, y)], 7, INK)
        c.solid(rounded(1022, y - 18, 1100, y + 18, 9), "#a5c8e8", depth=8, width=2.4)
        c.text(1061, y, "CoA", 22)
    # what is spent, taken or given at each step
    _token(c, 290, 48)
    _token(c, 344, 58)
    c.arrow([(312, 78), (314, 118)], 6, "#8a6410", 18)
    c.solid(rounded(918, 26, 1010, 62, 16), "#a9d0f0", depth=8, shadow=2, width=2.4)
    c.text(964, 44, "NADH", 23)
    c.arrow([(964, 116), (964, 70)], 6, "#2f6fa0", 18)
    for x, y in ((1150, 330), (1090, 372), (1160, 410), (1080, 436)):
        _token(c, x, y)
    c.arrow([(1078, 296), (1112, 312)], 6, "#8a6410", 18)
    for y in (560, 620):                                   # carbon dioxide leaves
        c.line([(440, y), (520, y)], 7, INK)
        _atom(c, 440, y, OXYGEN, 14)
        _atom(c, 480, y, CARBON, 16)
        _atom(c, 520, y, OXYGEN, 14)
    c.arrow([(590, 556), (546, 572)], 6, INK, 18)
    c.text(112, 176, "glucose", 26)
    c.text(716, 414, "pyruvate", 26)
    c.text(1010, 744, "acetyl CoA", 26)
    places = {"spend": ((302, 142), (240, 240)), "oxidise": ((966, 142), (880, 260)), "earn": ((1040, 326), (940, 420)), "release": ((571, 520), (690, 520))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    for x, colour, words, gap in ((70, CARBON, "carbon", 74), (70, OXYGEN, "oxygen", 74), (70, PHOSPHORUS, "phosphate", 96)):
        y = {CARBON: 690, OXYGEN: 738, PHOSPHORUS: 786}[colour]
        _atom(c, x, y, colour, 15, "P" if colour == PHOSPHORUS else "")
        c.text(x + gap, y, words, 24)
    return c.save(spec.asset_id)


# ---- Q4: acids of the Krebs cycle -------------------------------------------
def make_acid_skeletons(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c)
    plan = {"ketoglutarate": "AKCCA", "succinate": "ACCA", "citrate": "ACXCA", "oxaloacetate": "AKCA"}
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy, word = px + 312, py + 200, plan[part]
        step = 74
        xs = [cx + step * (k - (len(word) - 1) / 2) for k in range(len(word))]
        flip = -1 if part == "citrate" else 1              # citrate's third acid group hangs below
        ys = [cy + flip * (16 if k % 2 else -16) - (20 if part == "citrate" else 0) for k in range(len(word))]
        c.line(list(zip(xs, ys)), 10, INK)

        def double(x, y, dx, dy):
            for s in (-5, 5):
                n = math.hypot(dx, dy)
                c.line([(x + s * dy / n, y - s * dx / n), (x + dx + s * dy / n, y + dy - s * dx / n)], 4.6, INK)
            _atom(c, x + dx, y + dy, OXYGEN, 21)

        def acid(x, y, side, up=-1):
            """A carboxyl group: C=O and O-H."""
            double(x, y, side * 22, up * 58)
            c.line([(x, y), (x + side * 54, y + 20), (x + side * 90, y + 6)], 8, INK)
            _atom(c, x + side * 54, y + 20, OXYGEN, 21)
            _atom(c, x + side * 90, y + 6, HYDROGEN, 13)
        for k, (x, y, letter) in enumerate(zip(xs, ys, word)):
            if letter == "A":
                acid(x, y, -1 if k == 0 else 1)
            elif letter == "K":
                s = 1 if k % 2 else -1
                double(x, y, 0, s * 62)
            else:
                s = flip if k % 2 else -flip
                if letter == "X":
                    c.line([(x, y), (x, y - 58), (x + 20, y - 88)], 8, INK)
                    _atom(c, x, y - 58, OXYGEN, 21)
                    _atom(c, x + 20, y - 88, HYDROGEN, 13)
                    c.line([(x, y), (x, y + 78)], 10, INK)
                    double(x, y + 78, -50, 28)
                    c.line([(x, y + 78), (x + 48, y + 106), (x + 84, y + 94)], 8, INK)
                    _atom(c, x + 48, y + 106, OXYGEN, 21)
                    _atom(c, x + 84, y + 94, HYDROGEN, 13)
                    _atom(c, x, y + 78, CARBON, 25)
                else:
                    for dx in (-19, 19):
                        c.line([(x, y), (x + dx, y + s * 42)], 7, INK)
                        _atom(c, x + dx, y + s * 42, HYDROGEN, 13)
        for x, y in zip(xs, ys):
            _atom(c, x, y, CARBON, 25)
    for x, colour, words in ((330, CARBON, "carbon"), (560, OXYGEN, "oxygen"), (790, HYDROGEN, "hydrogen")):
        _atom(c, x, 857, colour, 15)
        c.text(x + 38 + 7.4 * len(words), 857, words, 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q5: ATP ledgers --------------------------------------------------------
def make_atp_ledgers(spec) -> Path:
    from otk.sets._support.carbon_diagrams import LEDGERS
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7f8f2")
    for part, (px, py) in zip(spec.parts, corners):
        used, made, left = LEDGERS[part]
        for k in range(6):                                 # glucose, six carbons in a ring
            a = math.pi * k / 3 + 0.52
            b = a + math.pi / 3
            c.line([(px + 124 + 36 * math.cos(a), py + 116 + 36 * math.sin(a)), (px + 124 + 36 * math.cos(b), py + 116 + 36 * math.sin(b))], 7, INK)
        for k in range(6):
            a = math.pi * k / 3 + 0.52
            _atom(c, px + 124 + 36 * math.cos(a), py + 116 + 36 * math.sin(a), CARBON, 14)
        c.arrow([(px + 184, py + 116), (px + 382, py + 116)], 10, INK, 30)
        rows = {"ethanol": 2, "lactate": 2, "pyruvate": 2, "carbon dioxide": 3}[left]
        for r in range(rows):
            y = py + (122 if rows == 3 else 116) + (50 if rows == 3 else 62) * (r - (rows - 1) / 2)
            if left == "ethanol":
                c.line([(px + 412, y), (px + 446, y)], 7, INK)
                _atom(c, px + 412, y, CARBON, 14)
                _atom(c, px + 446, y, CARBON, 14)
                c.line([(px + 490, y), (px + 542, y)], 6, INK)
                _atom(c, px + 490, y, OXYGEN, 11)
                _atom(c, px + 516, y, CARBON, 14)
                _atom(c, px + 542, y, OXYGEN, 11)
            elif left in ("lactate", "pyruvate"):
                c.line([(px + 416, y), (px + 484, y)], 7, INK)
                for k in range(3):
                    _atom(c, px + 416 + 34 * k, y, CARBON, 14)
            else:
                for k in range(2):
                    x = px + 420 + 82 * k
                    c.line([(x, y), (x + 52, y)], 6, INK)
                    _atom(c, x, y, OXYGEN, 11)
                    _atom(c, x + 26, y, CARBON, 14)
                    _atom(c, x + 52, y, OXYGEN, 11)
        c.text(px + 482, py + 30, "CO₂" if left == "carbon dioxide" else left, 23, "#4a5a69", italic=True)
        for top, count, words, tone in ((206, used, "ATP used", "#f3b8b0"), (270, made, "ATP made", "#bfe3a8")):
            c.solid(rounded(px + 26, py + top, px + 552, py + top + (50 if count < 9 else 106), 12), "#ffffff", depth=0, width=1.8, edge="#c3ced9")
            c.text(px + 92, py + top + 25, words, 21)
            for k in range(count):
                if count < 9:
                    x, y = px + 190 + 48 * k, py + top + 25
                else:
                    x, y = px + 176 + 33.6 * (k % 11), py + top + 21 + 32 * (k // 11)
                c.solid(ellipse(x, y, 14.6, 14.6), tone, depth=6, width=2, edge="#4a5a30" if tone == "#bfe3a8" else "#8a3a34")
    _atom(c, 410, 857, CARBON, 14)
    c.text(490, 857, "carbon", 26)
    _atom(c, 660, 857, OXYGEN, 13)
    c.text(742, 857, "oxygen", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q6: what happens to an amino acid --------------------------------------
def make_amino_changes(spec) -> Path:
    c = Canvas(1240, 860)
    c.solid(rounded(12, 12, 1228, 848, 30), "#f7f8fb", depth=0, width=2.2, edge="#c3ced9")

    def amino(x, y, amine=True, acid=True, phosphate=False, size=1.0):
        """H2N-CH(R)-COOH, less whatever has been taken off."""
        def at(dx, dy):
            return x + size * dx, y + size * dy
        if amine:
            c.line([at(0, 0), at(-58, 0)], 8, INK)
            for dy in (-26, 26):
                c.line([at(-58, 0), at(-86, dy)], 6, INK)
                _atom(c, *at(-86, dy), HYDROGEN, 12 * size)
            _atom(c, *at(-58, 0), NITROGEN, 23 * size, "N")
        if acid:
            c.line([at(0, 0), at(58, 0), at(92, 30)], 8, INK)
            for s in (-4, 4):
                c.line([at(58 + s, 0), at(76 + s, -44)], 4, INK)
            _atom(c, *at(76, -44), OXYGEN, 20 * size, "O")
            _atom(c, *at(92, 30), OXYGEN, 20 * size, "O")
            _atom(c, *at(58, 0), CARBON, 23 * size, "C")
        c.line([at(0, 0), at(0, 66)], 8, INK)
        c.solid(rounded(at(-24, 0)[0], at(0, 48)[1], at(24, 0)[0], at(0, 90)[1], 10), "#8fc98a", depth=9, width=2.4)
        c.text(*at(0, 69), "R", 24)
        if phosphate:
            c.line([at(0, 88), at(0, 122)], 8, INK)
            _atom(c, *at(0, 128), PHOSPHORUS, 22 * size, "P")
        _atom(c, *at(0, 0), CARBON, 23 * size, "C")
    amino(620, 390)
    arrows = {"deamination": ((500, 350), (376, 236)), "decarboxylation": ((742, 350), (862, 236)), "dehydration": ((500, 470), (376, 590)), "phosphorylation": ((742, 470), (862, 590))}
    for a, b in arrows.values():
        c.arrow([a, b], 11, INK, 32)
    # each corner: what is left, and what came off
    amino(230, 170, amine=False)
    for dx, dy in ((-26, 17), (26, 17), (0, -30)):
        c.line([(420, 110), (420 + dx, 110 + dy)], 6, INK)
        _atom(c, 420 + dx, 110 + dy, HYDROGEN, 12)
    _atom(c, 420, 110, NITROGEN, 21, "N")
    amino(1000, 170, acid=False)
    c.line([(800, 110), (872, 110)], 7, INK)
    for x, colour, word in ((800, OXYGEN, "O"), (836, CARBON, "C"), (872, OXYGEN, "O")):
        _atom(c, x, 110, colour, 18, word)
    c.line([(146, 650), (324, 650)], 8, INK)               # two joined, water lost
    amino(146, 650, acid=False, size=0.86)
    amino(324, 650, amine=False, size=0.86)
    c.line([(274, 650), (274, 684)], 6, INK)
    _atom(c, 274, 688, HYDROGEN, 11)
    for s in (-4, 4):
        c.line([(196 + s, 650), (212 + s, 612)], 4, INK)
    _atom(c, 212, 610, OXYGEN, 17, "O")
    _atom(c, 196, 650, CARBON, 20, "C")
    _atom(c, 274, 650, NITROGEN, 20, "N")
    for dx in (-19, 19):
        c.line([(470, 700), (470 + dx, 720)], 6, INK)
        _atom(c, 470 + dx, 722, HYDROGEN, 12)
    _atom(c, 470, 700, OXYGEN, 20, "O")
    amino(1000, 610, phosphate=True)
    places = {"deamination": (438, 312), "decarboxylation": (806, 312), "dehydration": (438, 512), "phosphorylation": (806, 512)}
    for i, part in enumerate(spec.parts):
        c.badge(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q9: long sugars --------------------------------------------------------
def make_wall_polymers(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f8f3")

    def ring(x, y, up=1, colour="#a9cbe8", acetyl=False, size=1.0):
        """A six-membered sugar ring; ``up`` is the side its CH2OH group points to."""
        body = [(-34, 0), (-17, -23), (17, -23), (34, 0), (17, 23), (-17, 23)]
        c.line([(x + 17 * size, y - up * 23 * size), (x + 17 * size, y - up * 46 * size)], 5, INK)
        c.solid(ellipse(x + 17 * size, y - up * 49 * size, 9 * size, 9 * size), "#f0a030", depth=4, width=1.8)
        if acetyl:
            c.line([(x + 17 * size, y + up * 23 * size), (x + 17 * size, y + up * 44 * size)], 5, INK)
            c.solid(rounded(x + 1 * size, y + up * 52 * size - 11, x + 33 * size, y + up * 52 * size + 11, 6), "#8a6fd0", depth=5, width=1.8)
        c.solid([(x + size * a, y + size * b) for a, b in body], colour, depth=9 * size, width=2.6)
        c.solid(ellipse(x + 17 * size, y - up * 23 * size, 7 * size, 7 * size), OXYGEN, depth=2, width=1.6)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 200
        if part in ("cellulose", "chitin"):                # straight chains, every other ring turned over
            for row in range(3 if part == "cellulose" else 2):
                y = cy + (118 * (row - 1) if part == "cellulose" else 158 * (row - 0.5))
                c.line([(px + 66, y), (px + 562, y)], 7, INK)
                for k in range(6):
                    ring(px + 104 + 84 * k, y, 1 if (k + row) % 2 else -1, "#a9cbe8" if part == "cellulose" else "#f3c0cc", part == "chitin", 0.92)
        elif part == "amylose":                            # one unbranched coil, all rings the same way up
            pts = [(cx - 210 + 84 * k, cy + 54 * math.sin(1.05 * k)) for k in range(6)]
            c.line(smooth([(pts[0][0] - 40, pts[0][1] - 10), *pts, (pts[-1][0] + 40, pts[-1][1] - 14)]), 7, INK)
            for x, y in pts:
                ring(x, y, 1)
        else:                                              # a branch grows from the main chain
            main = [(px + 104 + 84 * k, cy + 96) for k in range(6)]
            side = [(px + 278 + 84 * k, cy - 78) for k in range(4)]
            c.line([(px + 66, cy + 96), (px + 562, cy + 96)], 7, INK)
            c.line([(px + 240, cy - 78), (px + 562, cy - 78)], 7, INK)
            c.line([(main[2][0] + 17, cy + 50), (main[2][0] + 17, cy - 20), (side[0][0] - 34, cy - 78)], 8, "#d9483f")
            for x, y in main + side:
                ring(x, y, 1)
    _letters(c, corners)
    return c.save(spec.asset_id)
