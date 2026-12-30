"""A plant's life wheel, young of four phyla, animal skins, a codon wheel and enzymes at work.

Drawn with the illustration kit from ``otk.sets._support.codex_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.codex_diagrams import CODONS, COPIERS, HEATS

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


GREEN, LEAF_EDGE = "#7ab85a", "#2a5a1f"


# ---- Q41: the life wheel of a fern ---------------------------------------------------------------
def make_plant_life_wheel(spec) -> Path:
    c = Canvas(1200, 830)
    c.solid([(60, 50), (1140, 50), (1140, 410), (60, 410)], "#eaf4e0", depth=0, width=1.4, edge="#b8d0a0")
    c.solid([(60, 418), (1140, 418), (1140, 780), (60, 780)], "#fbf2d8", depth=0, width=1.4, edge="#dcc890")
    c.text(150, 84, "2n half", 26)
    c.text(146, 748, "n half", 26)
    # the fern
    for turn in (-58, -28, 4, 34, 62):
        a = math.radians(turn - 90)
        path = [(600 + 24 * k * math.cos(a + 0.03 * k * (1 if turn > 0 else -1)), 330 + 24 * k * math.sin(a + 0.03 * k * (1 if turn > 0 else -1))) for k in range(10)]
        c.line(path, 6, LEAF_EDGE)
        for k in range(2, 10):
            (x0, y0), (x1, y1) = path[k - 1], path[k]
            way = math.degrees(math.atan2(y1 - y0, x1 - x0))
            for s in (-1, 1):
                c.solid(place(smooth([(0, 0), (17, -6), (36 - 2.6 * k, 0), (17, 6)], True), x1, y1, way + 62 * s), "#6aae4a", depth=3, width=1.8, edge=LEAF_EDGE)
    c.solid(smooth([(560, 334), (600, 320), (640, 334), (630, 356), (570, 356)], True), "#a8784a", depth=6, shadow=2, width=2.6, edge="#4a2a10")
    for k in range(5):
        c.line(smooth([(570 + 15 * k, 352), (564 + 18 * k, 372), (572 + 15 * k, 392)]), 3, "#7a5a30")
    # spore case, meiosis, spores
    c.solid(ellipse(960, 230, 55, 55), "#c8903a", depth=13, shadow=4, width=3.6, edge="#5a3408")
    for k in range(4):
        c.solid(ellipse(960 + 21 * math.cos(math.pi * (0.25 + 0.5 * k)), 230 + 21 * math.sin(math.pi * (0.25 + 0.5 * k)), 14, 14), "#f6dc9a", depth=4, width=2, edge="#6a4408")
    c.arrow([(828, 236), (892, 234)], 7, INK, 24)
    c.arrow([(960, 298), (946, 474)], 8, INK, 26)
    for x, y in ((906, 510), (942, 530), (980, 508), (956, 566)):
        c.solid(ellipse(x, y, 15, 15), "#f6dc9a", depth=5, shadow=1, width=2.4, edge="#6a4408")
    c.arrow([(888, 556), (754, 608)], 8, INK, 26)
    # the heart-shaped plant and its gametes
    x, y = 632, 606
    c.solid(smooth([(x, y - 62), (x + 42, y - 98), (x + 92, y - 58), (x + 82, y + 12), (x + 30, y + 78), (x, y + 92), (x - 30, y + 78), (x - 82, y + 12), (x - 92, y - 58), (x - 42, y - 98)], True), "#a4d47a", depth=15, shadow=4, width=3.4, edge=LEAF_EDGE)
    for a, b in ((-40, -26), (-14, -14), (16, -20), (42, -30)):
        c.solid(ellipse(x + a, y + b, 9, 9), "#f0a0b8", depth=3, width=2, edge="#7a2444")
    for a, b in ((-32, 36), (0, 52), (30, 34)):
        c.solid(ellipse(x + a, y + b, 7, 7), "#5a9ad8", depth=3, width=2, edge="#1f3f6a")
    c.arrow([(532, 606), (456, 606)], 8, INK, 26)
    c.solid(ellipse(386, 618, 29, 29), "#f0a0b8", depth=9, shadow=2, width=3, edge="#7a2444")
    for a, b, t in ((318, 556, 40), (304, 640, -14), (372, 706, -76)):
        c.solid(place(ellipse(0, 0, 14, 8), a, b, t), "#5a9ad8", depth=4, shadow=1, width=2.2, edge="#1f3f6a")
        tail = place(smooth([(-13, 0), (-26, -7), (-38, 5), (-50, -4)]), a, b, t)
        c.line(tail, 3, "#1f3f6a")
    c.arrow([(360, 566), (268, 344)], 8, INK, 26)
    c.solid(ellipse(246, 290, 34, 34), "#c8a0e0", depth=10, shadow=3, width=3.2, edge="#4a1f6a")
    c.solid(ellipse(246, 290, 13, 13), "#f4e8fc", depth=3, width=2, edge="#4a1f6a")
    c.arrow([(294, 294), (364, 298)], 8, INK, 26)
    tips = {"meiosis": ((980, 206), (1090, 130)), "spore": ((820, 582), (860, 690)), "gametes": ((492, 606), (480, 720)), "join": ((314, 455), (170, 470))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q45: young animals of four phyla ------------------------------------------------------------------
def make_young_of_four_phyla(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eff7fb")

    def hairs(points, long=13):
        n = len(points)
        cx, cy = sum(p[0] for p in points) / n, sum(p[1] for p in points) / n
        for x, y in points:
            size = math.hypot(x - cx, y - cy) or 1
            c.line([(x, y), (x + long * (x - cx) / size, y + long * (y - cy) / size)], 2.4, "#3a5a7a")
    for part, (px, py) in zip(spec.parts, corners):
        x, y = px + 318, py + 206
        if part == "trochophore":
            for s in (-1, 1):
                for k in range(9):
                    c.line(smooth([(x + (118 - 1.5 * k) * s, y - 20 + 5 * k), (x + 146 * s, y - 36 + 8 * k), (x + 166 * s, y - 24 + 9 * k)]), 3, "#3a5a7a")
            for k in range(-3, 4):
                c.line(smooth([(x + 5 * k, y - 126), (x + 9 * k, y - 146), (x + 15 * k, y - 160)]), 3, "#3a5a7a")
            c.solid(smooth([(x, y - 130), (x + 86, y - 90), (x + 122, y - 10), (x + 92, y + 58), (x + 38, y + 128), (x, y + 146), (x - 38, y + 128), (x - 92, y + 58), (x - 122, y - 10), (x - 86, y - 90)], True), "#cfe8c8", depth=20, shadow=4, width=3.4, edge="#2f5f3a")
            c.solid(smooth([(x - 120, y - 24), (x, y - 6), (x + 120, y - 24), (x + 116, y + 18), (x, y + 36), (x - 116, y + 18)], True), "#8ac48a", depth=6, width=2.4, edge="#2f5f3a")
            c.solid(smooth([(x - 92, y + 40), (x - 30, y + 36), (x + 22, y + 26), (x + 36, y + 66), (x + 8, y + 128), (x - 10, y + 100), (x - 26, y + 66)], True), "#f0c878", depth=6, width=2.4, edge="#7a5010")
            c.solid(ellipse(x, y - 98, 16, 11), "#8a5ab0", depth=3, width=2, edge="#3a1a5a")
        elif part == "nauplius":
            for s in (-1, 1):
                for (a0, b0), (a1, b1), (a2, b2) in (((58, -58), (128, -104), (196, -120)), ((78, -6), (152, -14), (212, 24)), ((62, 48), (126, 80), (174, 130))):
                    c.line([(x + a0 * s, y + b0), (x + a1 * s, y + b1), (x + a2 * s, y + b2)], 17, "#8a4a14")
                    c.line([(x + a0 * s, y + b0), (x + a1 * s, y + b1), (x + a2 * s, y + b2)], 11, "#f0b070")
                    c.solid(ellipse(x + a1 * s, y + b1, 9, 9), "#f8cc98", depth=3, width=2, edge="#8a4a14")
                    for k in (-1, 0, 1):
                        c.line([(x + a2 * s, y + b2), (x + (a2 + 26) * s, y + b2 + 14 * k + (b2 - b1) * 0.2)], 2.6, "#8a4a14")
            c.solid(smooth([(x, y - 118), (x + 68, y - 86), (x + 88, y - 10), (x + 58, y + 78), (x + 17, y + 142), (x, y + 120), (x - 17, y + 142), (x - 58, y + 78), (x - 88, y - 10), (x - 68, y - 86)], True), "#f8c890", depth=19, shadow=4, width=3.4, edge="#8a4a14")
            c.solid(ellipse(x, y - 78, 14, 14), "#c0202a", depth=5, width=2.4, edge="#4a0a10")
            c.solid(smooth([(x, y - 44), (x + 24, y - 6), (x + 14, y + 56), (x, y + 86), (x - 14, y + 56), (x - 24, y - 6)], True), "#e89a50", depth=6, width=2.2, edge="#8a4a14")
        elif part == "pluteus":
            body = [(0, 142), (-40, 74), (-78, -20), (-132, -112), (-150, -152), (-128, -150), (-88, -76), (-54, -20), (-44, -106), (-32, -146), (-16, -110), (-8, -30), (8, -30), (16, -110), (32, -146), (44, -106), (54, -20), (88, -76), (128, -150), (150, -152), (132, -112), (78, -20), (40, 74)]
            c.solid(place(smooth(body, True, 5), x, y), "#d8ccf0", depth=15, shadow=4, width=3.4, edge="#4a3a80")
            for s in (-1, 1):
                c.line(smooth([(x, y + 132), (x + 36 * s, y + 50), (x + 80 * s, y - 46), (x + 138 * s, y - 146)]), 5, "#ffffff")
                c.line(smooth([(x + 30 * s, y + 52), (x + 28 * s, y - 40), (x + 31 * s, y - 136)]), 4, "#ffffff")
            c.solid(ellipse(x, y + 34, 27, 33), "#f0c878", depth=8, width=2.6, edge="#7a5010")
            c.solid(ellipse(x, y - 8, 12, 14), "#f0c878", depth=4, width=2.2, edge="#7a5010")
        else:
            oval = place(ellipse(0, 0, 172, 92), x, y, -14)
            hairs(oval[::max(1, len(oval) // 54)], 17)
            c.solid(oval, "#f8c8b8", depth=21, shadow=4, width=3.4, edge="#8a3f2a")
            c.solid(place(ellipse(0, 0, 134, 58), x, y, -14), "#f0a08a", depth=9, width=2.6, edge="#8a3f2a")
            for k in range(26):
                a, b = -112 + 224 * (k * 0.7549 % 1), -38 + 76 * (k * 0.5698 % 1)
                if (a / 122) ** 2 + (b / 46) ** 2 < 1:
                    c.solid(place(ellipse(a, b, 11, 9), x, y, -14), "#f8bca8", depth=3, width=1.6, edge="#a8604a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q46: skins of four backboned animals -------------------------------------------------------------------
def make_four_animal_skins(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f6fafc")
    for part, (px, py) in zip(spec.parts, corners):
        left, right = px + 80, px + 558
        top = py + 176
        c.solid([(left, top + 28), (right, top + 28), (right, py + 366), (left, py + 366)], "#fbd8c4", depth=5, width=2.4, edge="#a86a50")
        for k in range(12):
            c.solid(ellipse(left + 24 + 39.4 * k, py + 350, 19, 13), "#f8e08a", depth=4, width=1.8, edge="#a8862a")
        for x in (left + 130, left + 350):
            c.line(smooth([(x - 40, py + 326), (x, py + 312), (x + 46, py + 328)]), 6, "#c0302a")
        thick = {"frog": 13, "lizard": 30, "bird": 17, "mammal": 27}[part]
        c.solid([(left, top + 28 - thick), (right, top + 28 - thick), (right, top + 28), (left, top + 28)], "#e8a890", depth=3, width=2.2, edge="#8a4a34")
        if part == "frog":
            for k in range(5):
                x = left + 56 + 92 * k
                c.solid(ellipse(x, top + 74, 33, 32), "#a8dcc8", depth=9, width=2.6, edge="#1f5a48")
                c.solid(ellipse(x, top + 74, 17, 16), "#e4f8f0", depth=3, width=1.8, edge="#1f5a48")
                c.line([(x, top + 58), (x, top + 14)], 10, "#1f5a48")
                c.line([(x, top + 60), (x, top + 12)], 5.4, "#e4f8f0")
            c.solid(smooth([(left, top + 4), (left + 110, top + 9), (left + 230, top + 2), (left + 360, top + 9), (right, top + 3)]) + [(right, top + 15), (left, top + 15)], "#bfe8f0", depth=2, width=1.8, edge="#3f8aa0")
        elif part == "lizard":
            for k in range(6):
                x = left + 4 + 78 * k
                c.solid(smooth([(x, top + 4), (x + 30, top - 34), (x + 84, top - 27), (x + 82, top - 12), (x + 40, top + 4)], True), "#9ab06a", depth=10, shadow=2, width=2.8, edge="#38441a")
                c.line(smooth([(x + 14, top - 6), (x + 38, top - 24), (x + 74, top - 20)]), 2.4, "#c8d89a")
        elif part == "bird":
            for k in range(5):
                x = left + 48 + 92 * k
                c.solid(smooth([(x - 13, top + 80), (x - 16, top + 30), (x - 8, top + 6), (x + 8, top + 6), (x + 16, top + 30), (x + 13, top + 80), (x, top + 92)], True), "#f0b8a0", depth=5, width=2.2, edge="#8a4a34")
                lean = 17
                c.solid(place(smooth([(0, 0), (22, -34), (28, -92), (12, -136), (0, -146), (-12, -136), (-26, -92), (-20, -34)], True), x, top - 2, lean), "#8ab4dc", depth=9, shadow=2, width=2.6, edge="#24486a")
                for j in range(6):
                    for s in (-1, 1):
                        c.line(place([(0, -30 - 18 * j), (21 * s, -46 - 18 * j)], x, top - 2, lean), 1.8, "#4a789e")
                c.line([(x, top + 78), *place([(0, 0), (0, -138)], x, top - 2, lean)], 5, "#f6f2e4")
        else:
            for k in range(4):
                x = left + 62 + 104 * k
                c.solid(smooth([(x - 9, top + 6), (x - 13, top + 78), (x - 21, top + 112), (x, top + 126), (x + 21, top + 112), (x + 13, top + 78), (x + 9, top + 6)], True), "#f0b8a0", depth=5, width=2.2, edge="#8a4a34")
                c.line(smooth([(x, top + 108), (x + 1, top + 20), (x + 8, top - 60), (x + 28, top - 128)]), 7, "#5a3a1a")
                c.solid(ellipse(x + 23, top + 52, 14, 19), "#f8e08a", depth=5, width=2.2, edge="#8a6a14")
                c.line(smooth([(x + 56, top + 2), (x + 52, top + 40), (x + 58, top + 92)]), 5, "#3f7fa8")
                coil = [(x + 56 + 11 * math.cos(j * 0.9), top + 108 + 11 * math.sin(j * 0.9)) for j in range(14)]
                c.line(coil, 5, "#3f7fa8")
    c.line([(60, 857), (108, 857)], 6, "#c0302a")
    c.text(212, 857, "blood vessel", 25)
    c.solid(ellipse(344, 857, 19, 13), "#f8e08a", depth=4, width=1.8, edge="#a8862a")
    c.text(394, 857, "fat", 25)
    c.solid(rounded(466, 846, 514, 868, 3), "#e8a890", depth=3, width=2.2, edge="#8a4a34")
    c.text(660, 857, "outer layer of skin", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q48: the codon wheel ------------------------------------------------------------------------------------------
BASES = "UCAG"
TABLE = ("Phe Phe Leu Leu Ser Ser Ser Ser Tyr Tyr Stop Stop Cys Cys Stop Trp "
         "Leu Leu Leu Leu Pro Pro Pro Pro His His Gln Gln Arg Arg Arg Arg "
         "Ile Ile Ile Met Thr Thr Thr Thr Asn Asn Lys Lys Ser Ser Arg Arg "
         "Val Val Val Val Ala Ala Ala Ala Asp Asp Glu Glu Gly Gly Gly Gly").split()
MEANING = {a + b + d: TABLE[16 * i + 4 * j + k] for i, a in enumerate(BASES) for j, b in enumerate(BASES) for k, d in enumerate(BASES)}


def make_codon_wheel(spec) -> Path:
    c = Canvas(1200, 900)
    cx, cy = 600, 450
    tones = ("#f4b860", "#8ac07a", "#7ab0e0", "#d89ac8")

    def wedge(r0, r1, a0, a1, tone):
        steps = max(2, int((a1 - a0) / 2))
        out = [(cx + r1 * math.sin(math.radians(a0 + (a1 - a0) * t / steps)), cy - r1 * math.cos(math.radians(a0 + (a1 - a0) * t / steps))) for t in range(steps + 1)]
        inn = [(cx + r0 * math.sin(math.radians(a1 - (a1 - a0) * t / steps)), cy - r0 * math.cos(math.radians(a1 - (a1 - a0) * t / steps))) for t in range(steps + 1)]
        c.solid(out + inn, tone, depth=0, width=2, edge="#4a5262")

    def put(r, angle, words, size):
        c.text(cx + r * math.sin(math.radians(angle)), cy - r * math.cos(math.radians(angle)), words, size)
    c.solid(ellipse(cx, cy, 392, 392), "#ffffff", depth=6, shadow=8, width=3, edge="#4a5262")
    slot = 0
    while slot < 64:
        end = slot
        while end < 64 and TABLE[end] == TABLE[slot] and end // 16 == slot // 16:
            end += 1
        a0, a1 = slot * 5.625, end * 5.625
        special = TABLE[slot] in ("Stop", "Met")
        wedge(292, 388, a0, a1, "#f6c4c0" if TABLE[slot] == "Stop" else "#cfeccb" if special else "#fbfaf5")
        put(341, (a0 + a1) / 2, TABLE[slot], 22 if end - slot > 1 else 15)
        slot = end
    for k in range(64):
        wedge(226, 292, k * 5.625, (k + 1) * 5.625, mix(tones[k % 4], "#ffffff", 0.55))
        put(260, (k + 0.5) * 5.625, BASES[k % 4], 20)
    for k in range(16):
        wedge(134, 226, k * 22.5, (k + 1) * 22.5, mix(tones[k % 4], "#ffffff", 0.3))
        put(182, (k + 0.5) * 22.5, BASES[k % 4], 32)
    for k in range(4):
        wedge(0.5, 134, k * 90, (k + 1) * 90, tones[k])
        put(82, (k + 0.5) * 90, BASES[k], 46)
    lean = {"start": 14, "stop": -3, "single": 5, "four": -19}
    for k, part in enumerate(spec.parts):
        codon, name = CODONS[part]
        assert MEANING[codon] == name
        same = [n for n in range(64) if TABLE[n] == name and abs(n - [*MEANING].index(codon)) < 4]
        middle = (same[0] + same[-1] + 1) / 2 * 5.625
        a, b = math.radians(middle), math.radians(middle + lean[part])
        c.label((cx + 376 * math.sin(a), cy - 376 * math.cos(a)), (cx + 446 * math.sin(b), cy - 446 * math.cos(b)), str(k + 1))
    return c.save(spec.asset_id)


# ---- Q49: four enzymes that copy strands -----------------------------------------------------------------------------------
def make_four_copying_enzymes(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8f9fc")
    blue, rust = "#3f6fc8", "#e0702a"

    def strand(x0, x1, y, kind, up):
        tone = blue if kind == "DNA" else rust
        c.line([(x0, y), (x1, y)], 13, _dark(tone))
        c.line([(x0, y), (x1, y)], 8, tone)
        x = x0 + 10
        while x < x1 - 4:
            c.line([(x, y), (x, y + (23 if up else -23))], 5, tone)
            x += 18
    for part, (px, py) in zip(spec.parts, corners):
        template, product, primer = COPIERS[part]
        c.solid(smooth([(px + 260, py + 206), (px + 282, py + 126), (px + 360, py + 92), (px + 444, py + 122), (px + 470, py + 206), (px + 444, py + 288), (px + 360, py + 318), (px + 282, py + 288)], True), "#d8ccec", depth=20, shadow=5, width=3.6, edge="#46327a")
        strand(px + 88, px + 556, py + 246, template, False)
        strand(px + 88, px + 372, py + 172, product, True)
        if primer:
            c.solid(rounded(px + 84, py + 157, px + 164, py + 187, 9), "#4ab07a", depth=6, shadow=1, width=2.6, edge="#0f4a2a")
        c.arrow([(px + 380, py + 172), (px + 440, py + 172)], 6, INK, 22)
        c.text(px + 200, py + 292, "template", 24)
        c.text(px + 172, py + 126, "new strand", 24)
    for x, kind in ((120, "DNA"), (380, "RNA")):
        strand(x, x + 66, 862, kind, False)
        c.text(x + 112, 857, kind, 25)
    c.solid(rounded(640, 843, 706, 871, 8), "#4ab07a", depth=5, width=2.4, edge="#0f4a2a")
    c.text(772, 857, "primer", 25)
    c.solid(ellipse(900, 857, 25, 17), "#d8ccec", depth=6, width=2.6, edge="#46327a")
    c.text(988, 857, "enzyme", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q50: the warmth at which enzymes work best --------------------------------------------------------------------------------
def make_best_heat_of_four_enzymes(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fafafb")
    for part, (px, py) in zip(spec.parts, corners):
        best = HEATS[part]
        left, right, base, top = px + 104, px + 546, py + 292, py + 56
        wide = right - left
        c.solid([(left, top), (right, top), (right, base), (left, base)], "#ffffff", depth=0, width=1, edge="#dde2ea")
        for k in range(1, 5):
            c.line([(left + wide * k / 5, top), (left + wide * k / 5, base)], 1.4, "#e6e9ef")
        fall = 6.0 if best < 60 else 11.0
        curve = []
        for step in range(0, 201):
            t = step / 2
            v = math.exp(-((t - best) / (19 if best > 20 else 14)) ** 2) if t < best else math.exp(-((t - best) / fall) ** 2)
            curve.append((left + wide * t / 100, base - 4 - 196 * v))
        c.solid([(left, base - 2), *curve, (right, base - 2)], "#f8d0b8", depth=0, width=0.8, edge="#f8d0b8")
        c.line(curve, 6, "#c8482a")
        c.arrow([(left, base), (left, top - 18)], 4, INK, 16)
        c.arrow([(left, base), (right + 14, base)], 4, INK, 16)
        for k in range(6):
            c.text(left + wide * k / 5, base + 24, str(20 * k), 21)
        c.text((left + right) / 2, base + 60, "temperature (°C)", 23)
        c.text(px + 226, py + 34, "speed of work", 23)
    _letters(c, corners)
    return c.save(spec.asset_id)
