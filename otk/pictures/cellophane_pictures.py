"""Cellophane bags, root hairs in fertiliser, a gene on the X, trait charts, hair and family squares.

Drawn with the illustration kit from ``otk.sets._support.cellophane_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.cellophane_diagrams import BAGS, CHARTS, COUPLES, HAIRS, HEADS, SEXES

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

SKIN, SKIN_EDGE, HAIR = "#f0d2b4", "#8a5a38", "#3a2a22"


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q11: bags in water ------------------------------------------------------------------------------
def _starch(c, x, y, turn):
    pts = place([(-34, 8), (-17, -6), (0, 8), (17, -6), (34, 8)], x, y, turn)
    c.line(pts, 5, "#7a5a1a")
    for a, b in pts:
        c.solid([(a + 10 * math.cos(math.radians(60 * j)), b + 10 * math.sin(math.radians(60 * j))) for j in range(6)], "#f4c84a", depth=3, width=2, edge="#7a5a1a")


def _amino(c, x, y):
    c.solid(ellipse(x, y, 9, 9), "#4a78d0", depth=4, width=1.8, edge="#1c3560")


def make_bag_after_an_hour(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        s_in, s_out, a_in, a_out = BAGS[part]
        c.solid([(px + 96, py + 40), (px + 104, py + 350), (px + 124, py + 372), (px + 516, py + 372), (px + 536, py + 350), (px + 544, py + 40)], "#eef6fb", depth=4, shadow=4, width=4, edge="#7a94a8")
        c.solid([(px + 100, py + 84), (px + 107, py + 346), (px + 126, py + 366), (px + 514, py + 366), (px + 533, py + 346), (px + 540, py + 84)], "#d6eaf6", depth=5, width=2, edge="#8ab0c8")
        x, y = px + 320, py + 222
        for s in (-1, 1):
            c.solid(smooth([(x + s * 164, y - 10), (x + s * 196, y - 38), (x + s * 206, y - 8), (x + s * 204, y + 20), (x + s * 194, y + 38), (x + s * 164, y + 10)], True), "#e8dcc0", depth=5, width=2.4, edge="#8a7a54")
        body = rounded(x - 166, y - 74, x + 166, y + 74, 62)
        c.shape(body, "#f6efdc", depth=8, shadow=3)
        c.outline(body, 5, "#8a7a54")
        for k in range(0, len(body), 2):
            if part != "sealed":
                c.shape(ellipse(*body[k], 3.6, 3.6), "#d6eaf6", depth=0)
        c.line([(x + s * 168, y - 12) for s in (-1,)] + [(x - 168, y + 12)], 5, "#8a3a2a")
        c.line([(x + 168, y - 12), (x + 168, y + 12)], 5, "#8a3a2a")
        if part == "torn":
            c.shape([(x + 20, y + 62), (x + 40, y + 88), (x + 66, y + 80), (x + 84, y + 60), (x + 60, y + 66), (x + 44, y + 58)], "#d6eaf6", depth=0)
            c.line([(x + 18, y + 74), (x + 34, y + 60), (x + 44, y + 72), (x + 58, y + 58), (x + 72, y + 72), (x + 88, y + 72)], 3.4, "#8a7a54")
        if s_in:
            for a, b, t in ((-94, -28, 14), (6, -40, -10), (98, -18, 20), (-52, 30, -16), (54, 28, 8)):
                _starch(c, x + a, y + b, t)
        if s_out:
            for a, b, t in ((-150, -108, 10), (30, -108, -8), (150, 114, 12), (-60, 116, -10), (174, -96, 16)):
                _starch(c, x + a, y + b, t)
        if a_in:
            spots = [(-128, 6), (-62, -58), (-6, 0), (52, -48), (92, 24), (134, 12), (-100, 48), (2, 56)]
            for a, b in spots if a_out else spots + [(-28, -14), (30, -10), (-134, -30), (112, -56), (-20, 34), (-72, 4), (124, 44), (68, -6)]:
                _amino(c, x + a, y + b)
        if a_out:
            for a, b in ((-186, -74), (-84, -116), (-24, -98), (96, -112), (196, -60), (-190, 86), (-130, 108), (24, 118), (86, 98), (194, 72)):
                _amino(c, x + a, y + b)
    _starch(c, 190, 857, 0)
    c.text(288, 857, "starch", 25)
    _amino(c, 440, 857)
    c.text(540, 857, "amino acid", 25)
    c.solid(rounded(700, 842, 780, 872, 14), "#f6efdc", depth=4, width=4, edge="#8a7a54")
    c.text(904, 857, "cellophane bag", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q12: root hairs -----------------------------------------------------------------------------------------
def make_root_hair_in_four_soils(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#e8d4b4")
    wall, plasm, sap = "#7ab04a", "#f4e4a8", "#a8d4ee"
    for part, (px, py) in zip(spec.parts, corners):
        one, two = HAIRS[part]
        strong = part != "watered"
        for a, b, r in ((64, 118, 25), (52, 214, 31), (64, 320, 29), (140, 72, 22), (150, 346, 24), (232, 60, 25), (232, 340, 27), (178, 250, 12)):
            c.solid(ellipse(px + a, py + b, r, r * 0.84), "#a8743c", depth=9, width=2.4, edge="#5a3410")
        for k in range(26 if strong else 5):
            a, b = px + 24 + 262 * (k * 0.7549 % 1), py + 90 + 282 * (k * 0.5698 % 1)
            if not (py + 140 < b < py + 256 and a > px + 84):
                c.solid(ellipse(a, b, 6.4, 6.4), "#fdfdfd", depth=2, width=1.8, edge="#8a4a9a")
        hair = [(px + 308, py + 46), (px + 430, py + 46), (px + 430, py + 350), (px + 308, py + 350), (px + 308, py + 238), (px + 126, py + 232), (px + 96, py + 198), (px + 126, py + 164), (px + 308, py + 158)]
        c.solid(hair, wall, depth=7, shadow=3, width=3, edge="#2f5a14")
        c.solid(rounded(px + 434, py + 46, px + 556, py + 350, 8), wall, depth=7, shadow=3, width=3, edge="#2f5a14")
        # cell contents pull away from the wall as the vacuole empties
        gap = {100: 0, 62: 7, 52: 6, 30: 13, 16: 19}
        g = gap[one]
        inner = [(px + 320 + g, py + 58 + g), (px + 420 - g, py + 58 + g), (px + 420 - g, py + 338 - g), (px + 320 + g, py + 338 - g), (px + 320 + g, py + 227 - g * 0.8), (px + 132 + g * 3.4, py + 221 - g * 0.8), (px + 112 + g * 3.4, py + 198), (px + 132 + g * 3.4, py + 175 + g * 0.8), (px + 320 + g, py + 169 + g * 0.8)]
        c.shape([(px + 319, py + 57), (px + 421, py + 57), (px + 421, py + 339), (px + 319, py + 339), (px + 319, py + 228), (px + 131, py + 222), (px + 111, py + 198), (px + 131, py + 174), (px + 319, py + 168)], "#f3ead6", depth=0)
        c.solid(inner, plasm, depth=5, width=2.6, edge="#a08430")
        g = gap[two]
        c.shape(rounded(px + 445, py + 57, px + 545, py + 339, 6), "#f3ead6", depth=0)
        c.solid(rounded(px + 446 + g, py + 58 + g, px + 544 - g, py + 338 - g, 7 + g), plasm, depth=5, width=2.6, edge="#a08430")
        for x, size in ((px + 370, one), (px + 495, two)):
            share = math.sqrt(size / 100)
            c.solid(smooth([(x + 34 * share * a, py + 190 + 116 * share * b) for a, b in ((0, -1), (0.8, -0.86), (1, 0), (0.8, 0.86), (0, 1), (-0.8, 0.86), (-1, 0), (-0.8, -0.86))], True), sap, depth=7, width=2.6, edge="#3f7aa0")
            c.solid(ellipse(x + (30 if size > 60 else 14), py + 300 - (0 if size > 60 else 16), 12, 14), "#8a6ab0", depth=4, width=2, edge="#3a2456")
        c.text(px + 369, py + 24, "hair cell", 20)
        c.text(px + 495, py + 24, "next cell", 20)
    c.solid(ellipse(130, 857, 11, 11), "#fdfdfd", depth=2, width=2.2, edge="#8a4a9a")
    c.text(184, 857, "urea", 25)
    c.solid(ellipse(370, 857, 23, 15), sap, depth=5, width=2.6, edge="#3f7aa0")
    c.text(456, 857, "vacuole", 25)
    c.solid(rounded(620, 842, 666, 872, 6), plasm, depth=4, width=2.6, edge="#a08430")
    c.text(748, 857, "cytoplasm", 25)
    c.solid(rounded(900, 842, 946, 872, 6), wall, depth=4, width=2.6, edge="#2f5a14")
    c.text(1022, 857, "cell wall", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q13: a gene on the X ---------------------------------------------------------------------------------------
def make_one_gene_on_the_x(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8f8fb")
    tones = {"A": "#4a9a5a", "a": "#e8a030"}

    def chromosome(x, y, up, down, tone, allele):
        c.solid(rounded(x - 23, y - up, x + 23, y - 5, 22), tone, depth=9, shadow=3, width=3, edge=_dark(tone))
        c.solid(rounded(x - 23, y + 5, x + 23, y + down, 22), tone, depth=9, shadow=3, width=3, edge=_dark(tone))
        c.solid(ellipse(x, y, 13, 9), _dark(tone), depth=2, width=1.6, edge=_dark(tone))
        if allele:
            c.solid(rounded(x - 24, y + 98, x + 24, y + 134, 5), tones[allele], depth=5, width=3, edge=_dark(tones[allele]))
            c.line([(x + 28, y + 116), (x + 56, y + 116)], 3, "#5a6474")
            c.text(x + 76, y + 116, allele, 36)
    for part, (px, py) in zip(spec.parts, corners):
        first, second = SEXES[part]
        y = py + 176
        chromosome(px + 214, y, 104, 178, "#9ab0d8", first)
        c.text(px + 214, py + 40, "X", 30)
        if second:
            chromosome(px + 398, y, 104, 178, "#9ab0d8", second)
            c.text(px + 398, py + 40, "X", 30)
        else:
            chromosome(px + 398, y, 44, 66, "#d8b0c0", None)
            c.text(px + 398, py + 40, "Y", 30)
    c.solid(rounded(214, 841, 262, 873, 5), tones["A"], depth=4, width=2.8, edge=_dark(tones["A"]))
    c.text(382, 857, "dominant allele", 25)
    c.solid(rounded(646, 841, 694, 873, 5), tones["a"], depth=4, width=2.8, edge=_dark(tones["a"]))
    c.text(816, 857, "recessive allele", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q14: charts of a trait ------------------------------------------------------------------------------------------
def make_classes_of_a_trait(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fbfcfd")
    tone = "#4a86c0"
    for part, (px, py) in zip(spec.parts, corners):
        counts = CHARTS[part]
        x0, x1, base = px + 104, px + 540, py + 312
        top = max(counts)
        c.text(px + 196, py + 42, "number of young", 22)
        for k in (0.5, 1.0):
            c.line([(x0, base - 220 * k), (x1, base - 220 * k)], 1.8, "#d4dae2")
        wide = (x1 - x0 - 24) / len(counts)
        for k, n in enumerate(counts):
            a, b = x0 + 14 + wide * k, x0 + 14 + wide * (k + 1)
            m = 1 if len(counts) == 8 else 16
            c.solid([(a + m, base), (a + m, base - 220 * n / top), (b - m, base - 220 * n / top), (b - m, base)], tone, depth=5, width=2, edge="#1c3f6a")
        c.line([(x0, py + 74), (x0, base), (x1, base)], 4, INK)
        if part == "smooth":
            c.text(px + 128, base + 26, "short", 21)
            c.text(px + 506, base + 26, "tall", 21)
            c.text(px + 322, base + 54, "height", 22)
        else:
            names = {"dominant": ("purple", "white"), "blend": ("red", "pink", "white"), "letters": ("A", "B", "AB", "O")}[part]
            for k, word in enumerate(names):
                c.text(x0 + 14 + wide * (k + 0.5), base + 26, word, 21)
            c.text(px + 322, base + 54, "blood group" if part == "letters" else "flower colour", 22)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q15: heads of hair ---------------------------------------------------------------------------------------------
def make_four_heads_of_hair(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef3f8")
    for part, (px, py) in zip(spec.parts, corners):
        sex, bald = HEADS[part]
        x, y = px + 300, py + 186
        shirt = "#5a8ac0" if sex == "man" else "#c0688a"
        if sex == "woman" and not bald:
            c.solid(smooth([(x - 96, y - 40), (x - 60, y - 122), (x, y - 142), (x + 60, y - 122), (x + 96, y - 40), (x + 108, y + 60), (x + 100, y + 138), (x + 50, y + 146), (x - 50, y + 146), (x - 100, y + 138), (x - 108, y + 60)], True), HAIR, depth=12, shadow=3, width=3, edge="#1a100c")
        if sex == "woman" and bald:
            for s in (-1, 1):
                c.solid(smooth([(x + s * 70, y - 34), (x + s * 96, y - 24), (x + s * 104, y + 50), (x + s * 98, y + 122), (x + s * 62, y + 128), (x + s * 70, y + 40)], True), HAIR, depth=8, shadow=2, width=3, edge="#1a100c")
        c.solid(smooth([(x - 168, py + 390), (x - 152, y + 162), (x - 62, y + 130), (x + 62, y + 130), (x + 152, y + 162), (x + 168, py + 390)]), shirt, depth=12, width=3, edge=_dark(shirt))
        c.solid(rounded(x - 33, y + 78, x + 33, y + 154, 22), mix(SKIN, "#b0703c", 0.14), depth=5, width=2.8, edge=SKIN_EDGE)
        for s in (-1, 1):
            c.solid(ellipse(x + s * 84, y + 6, 15, 24), SKIN, depth=5, width=2.8, edge=SKIN_EDGE)
        jaw = 78 if sex == "man" else 66
        c.solid(smooth([(x, y - 116), (x + 60, y - 98), (x + 84, y - 36), (x + 80, y + 40), (x + jaw * 0.62, y + 92), (x, y + 110), (x - jaw * 0.62, y + 92), (x - 80, y + 40), (x - 84, y - 36), (x - 60, y - 98)], True), SKIN, depth=14, shadow=2, width=3.2, edge=SKIN_EDGE)
        if sex == "man" and not bald:
            c.solid(smooth([(x - 86, y - 14), (x - 92, y - 76), (x - 52, y - 132), (x + 12, y - 142), (x + 72, y - 112), (x + 92, y - 60), (x + 86, y - 14), (x + 72, y - 52), (x + 28, y - 74), (x - 30, y - 66), (x - 70, y - 48)], True), HAIR, depth=9, width=3, edge="#1a100c")
        elif sex == "woman" and not bald:
            c.solid(smooth([(x - 92, y + 14), (x - 90, y - 64), (x - 44, y - 130), (x + 14, y - 136), (x + 70, y - 104), (x + 92, y - 40), (x + 92, y + 14), (x + 70, y - 38), (x + 26, y - 72), (x - 14, y - 92), (x - 44, y - 56), (x - 72, y - 24)], True), HAIR, depth=9, width=3, edge="#1a100c")
        else:
            if sex == "man":
                for s in (-1, 1):
                    c.solid(smooth([(x + s * 80, y - 58), (x + s * 95, y - 46), (x + s * 97, y - 4), (x + s * 86, y + 16), (x + s * 78, y - 14)], True), HAIR, depth=5, width=2.6, edge="#1a100c")
            c.line(smooth([(x - 34, y - 94), (x - 8, y - 101), (x + 20, y - 97)]), 6, "#fdf0e2")
        for s in (-1, 1):
            c.line(smooth([(x + s * 50, y - 28), (x + s * 32, y - 36), (x + s * 16, y - 30)]), 6 if sex == "man" else 4, HAIR)
            c.solid(ellipse(x + s * 33, y - 4, 13, 9), "#ffffff", depth=0, width=2.4, edge="#3a2a22")
            c.shape(ellipse(x + s * 33, y - 4, 7, 7), "#3a2a22", depth=0)
        c.line(smooth([(x + 2, y - 2), (x + 11, y + 30), (x - 5, y + 34)]), 3.4, SKIN_EDGE)
        c.line(smooth([(x - 25, y + 60), (x, y + 70), (x + 25, y + 60)]), 5, "#b0484a")
        # the sign for the sex
        gx, gy = px + 510, py + 66
        tone = "#2f62b0" if sex == "man" else "#b02f62"
        c.outline(ellipse(gx, gy, 22, 22), 6, tone)
        if sex == "man":
            c.arrow([(gx + 15, gy - 15), (gx + 40, gy - 40)], 6, tone, 20)
        else:
            c.line([(gx, gy + 22), (gx, gy + 58)], 6, tone)
            c.line([(gx - 15, gy + 42), (gx + 15, gy + 42)], 6, tone)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q16: family squares ----------------------------------------------------------------------------------------------
def make_four_sight_couples(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8f8fb")

    def chrom(x, y, letter):
        """An X with its allele, or a Y."""
        if letter == "Y":
            c.text(x, y, "Y", 33, "#4a5a70")
            return
        tone = "#e8a030" if letter == "b" else "#4a9a5a"
        c.text(x, y, "X", 33, "#4a5a70")
        c.solid(ellipse(x + 22, y - 12, 9, 9), tone, depth=3, width=2, edge=_dark(tone))
    for part, (px, py) in zip(spec.parts, corners):
        mother, father = COUPLES[part]
        x0, y0, wide, tall = px + 194, py + 116, 168, 120
        c.text(px + 362, py + 26, "eggs", 22)
        c.text(px + 66, py + 236, "sperm", 22)
        for k, letter in enumerate(mother):
            chrom(x0 + wide * (k + 0.5) - 8, py + 76, letter)
        for r, letter in enumerate((father, "Y")):
            chrom(px + 148, y0 + tall * (r + 0.5), letter)
            for k, egg in enumerate(mother):
                a, b = x0 + wide * k, y0 + tall * r
                boy = letter == "Y"
                blind = egg == "b" and (boy or letter == "b")
                c.solid(rounded(a + 3, b + 3, a + wide - 3, b + tall - 3, 10), "#fbe2b8" if blind else "#ffffff", depth=0, width=2.6, edge="#7a8694")
                chrom(a + 50, b + 40, egg)
                chrom(a + 104, b + 40, letter)
                fill = "#e8a030" if blind else "#ffffff"
                if boy:
                    c.solid(rounded(a + 68, b + 72, a + 100, b + 104, 3), fill, depth=3, width=3, edge=INK)
                else:
                    c.solid(ellipse(a + 84, b + 88, 17, 17), fill, depth=3, width=3, edge=INK)
    c.solid(rounded(76, 842, 106, 872, 3), "#ffffff", depth=2, width=3, edge=INK)
    c.text(140, 857, "boy", 22)
    c.solid(ellipse(216, 857, 16, 16), "#ffffff", depth=2, width=3, edge=INK)
    c.text(262, 857, "girl", 22)
    c.solid(rounded(330, 842, 360, 872, 3), "#e8a030", depth=2, width=3, edge=INK)
    c.solid(ellipse(386, 857, 16, 16), "#e8a030", depth=2, width=3, edge=INK)
    c.text(490, 857, "colour-blind", 22)
    for x, tone, word in ((632, "#4a9a5a", "normal allele"), (868, "#e8a030", "recessive allele")):
        c.solid(ellipse(x, 857, 10, 10), tone, depth=3, width=2, edge=_dark(tone))
        c.text(x + (104 if x < 800 else 118), 857, word, 22)
    _letters(c, corners)
    return c.save(spec.asset_id)
