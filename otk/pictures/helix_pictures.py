"""Rabbits and their alleles, a piece of DNA, codons, enzymes at work and tubes for PCR.

Drawn with the illustration kit from ``otk.sets._support.helix_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.helix_diagrams import CODONS, TUBES

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

ARROW = "#3a4a60"
BASE = {"A": "#4a9a5a", "T": "#d8503c", "U": "#d8803c", "G": "#d8a020", "C": "#4a78d0"}
PAIR = {"A": "T", "T": "A", "G": "C", "C": "G"}


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q84: rabbits ----------------------------------------------------------------------------------------------
def make_rabbits_and_their_alleles(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef6e6")
    alleles = ("#6a4a34", "#e8902a", "#4a90c8", "#c85a9a")
    groups = {
        "many": ((0, 1), (2, 3), (1, 1), (0, 3), (2, 0), (3, 1)),
        "couple": ((0, 1), (1, 1), (0, 0), (1, 0), (0, 1), (1, 1)),
        "single": ((0, 0),) * 6,
        "triple": ((0, 1, 2), (1, 1, 2), (0, 2, 2), (2, 1, 0), (0, 0, 1), (1, 0, 2)),
    }
    for part, (px, py) in zip(spec.parts, corners):
        for k, pair in enumerate(groups[part]):
            x, y = px + 138 + 158 * (k % 3), py + 104 + 180 * (k // 3)

            def rab(shape, dx, dy, turn=0.0):
                return place(shape, x + 0.86 * dx, y + 0.86 * dy, turn, 0.86)
            for s in (-1, 1):
                c.solid(rab(smooth([(0, 0), (-11, -20), (-9, -48), (0, -58), (9, -48), (11, -20)], True), s * 15, -28, s * 11), "#d8ccc0", depth=5, shadow=1, width=2.4, edge="#5a4c40")
                c.solid(rab(ellipse(0, -31, 4.6, 16), s * 15, -28, s * 11), "#f0b8b8", depth=2, width=1, edge="#d89a9a")
            c.solid(rab(ellipse(0, 0, 52, 42), 0, 48), "#d8ccc0", depth=11, shadow=2, width=2.6, edge="#5a4c40")
            c.solid(rab(ellipse(0, 0, 36, 32), 0, -8), "#e4dad0", depth=9, shadow=1, width=2.6, edge="#5a4c40")
            for s in (-1, 1):
                c.solid(rab(ellipse(0, 0, 5, 6), s * 14, -12), "#1c1410", depth=2, width=1, edge="#1c1410")
                c.solid(rab(ellipse(0, 0, 17, 9), s * 21, 84), "#e4dad0", depth=4, width=2.2, edge="#5a4c40")
            c.solid(rab([(-5, 1), (5, 1), (0, 7)], 0, 0), "#d87a7a", depth=1, width=1.6, edge="#8a3a3a")
            n = len(pair)
            for j, kind in enumerate(pair):
                a = x + (j - (n - 1) / 2) * 22
                c.solid(rounded(a - 8, y + 19, a + 8, y + 65, 8), "#fbfbfb", depth=2, width=2.2, edge="#4a5260")
                c.solid(rounded(a - 9, y + 31, a + 9, y + 53, 4), alleles[kind], depth=4, width=2.2, edge=_dark(alleles[kind]))
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q85: a piece of DNA ------------------------------------------------------------------------------------------
def make_short_piece_of_dna(spec) -> Path:
    c = Canvas(1200, 920)
    c.solid(rounded(30, 30, 1170, 890, 24), "#f6f9fc", depth=0, width=2.4, edge="#c4ccd8")
    left, right = 330, 870
    word = "AGCT"

    def ring(x, y, r, n, turn=0.0):
        return [(x + r * math.cos(math.radians(360 / n * j + turn)), y + r * math.sin(math.radians(360 / n * j + turn))) for j in range(n)]

    def base(x, y, letter, s):
        """A base whose sugar side is at x; s says which way it points."""
        tone = BASE[letter]
        if letter in "AG":
            c.solid(ring(x + s * 38, y, 38, 5, 180 if s < 0 else 0), tone, depth=8, shadow=2, width=3.2, edge=_dark(tone))
            c.solid(ring(x + s * 104, y, 45, 6, 0), tone, depth=9, shadow=2, width=3.2, edge=_dark(tone))
            c.text(x + s * 104, y, letter, 38, "#ffffff")
            return x + s * 149
        c.line([(x, y), (x + s * 34, y)], 8, _dark(tone))
        c.solid(ring(x + s * 72, y, 45, 6, 0), tone, depth=9, shadow=2, width=3.2, edge=_dark(tone))
        c.text(x + s * 72, y, letter, 38, "#ffffff")
        return x + s * 117
    for x, s in ((left, 1), (right, -1)):
        rows = [130 + 220 * k for k in range(4)]
        for k, y in enumerate(rows):
            if k < 3:
                c.line([(x - s * 34, y + 30), (x - s * 74, y + 110), (x - s * 34, y + 190)], 9, "#4a5260")
        for k, y in enumerate(rows):
            if k < 3:
                c.solid(ellipse(x - s * 74, y + 110, 33, 33), "#f0902a", depth=11, shadow=3, width=3.2, edge="#7a3a08")
                c.text(x - s * 74, y + 110, "P", 32, "#ffffff")
            c.line([(x + s * 26, y), (x + s * 62, y)], 9, "#4a5260")
            c.solid(ring(x, y, 48, 5, -90), "#b8a4e0", depth=10, shadow=3, width=3.2, edge="#4a3478")
            c.text(x, y + 3, "S", 31, "#ffffff")
    for k, letter in enumerate(word):
        y = 130 + 220 * k
        a = base(left + 58, y, letter, 1)
        b = base(right - 58, y, PAIR[letter], -1)
        n = 3 if letter in "GC" else 2
        for j in range(n):
            q = y + (j - (n - 1) / 2) * 21
            for i in range(3):
                far = b - a
                c.line([(a + far * (0.14 + 0.28 * i), q), (a + far * (0.30 + 0.28 * i), q)], 4.4, "#7a8694")
    tips = {"sugar": ((left - 26, 570), (120, 610)), "phosphate": ((right + 100, 226), (1090, 160)), "two_ring": ((left + 152, 384), (512, 462)), "one_ring": ((right - 136, 386), (668, 462))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q86: codons --------------------------------------------------------------------------------------------------------
def make_codons_and_what_they_say(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f7fc")
    beads = {"Met": "#e8b830", "Ala": "#5ab0a0", "Trp": "#d0609a"}
    for part, (px, py) in zip(spec.parts, corners):
        words, acid, _ = CODONS[part]
        c.line([(px + 40, py + 320), (px + 546, py + 320)], 13, "#7a4a9a")
        c.line([(px + 40, py + 320), (px + 546, py + 320)], 8, "#c8a4e0")
        for w, word in enumerate(words):
            x = px + 293 + (w - (len(words) - 1) / 2) * 246
            c.solid(rounded(x - 100, py + 214, x + 100, py + 336, 14), "#ffffff", depth=3, shadow=3, width=3, edge="#7a4a9a")
            for j, ch in enumerate(word):
                c.solid(rounded(x - 89 + 62 * j, py + 226, x - 35 + 62 * j, py + 306, 8), BASE[ch], depth=6, width=2.6, edge=_dark(BASE[ch]))
                c.text(x - 62 + 62 * j, py + 266, ch, 40, "#ffffff")
            if acid:
                c.arrow([(x, py + 202), (x, py + 160)], 7, ARROW, 23)
                c.solid(ellipse(x, py + 110, 45, 42), beads[acid], depth=13, shadow=3, width=3, edge=_dark(beads[acid]))
                c.text(x, py + 110, acid, 31)
            else:
                c.arrow([(x, py + 202), (x, py + 176)], 7, ARROW, 21)
                c.solid([(x + 52 * math.cos(math.radians(45 * j + 22.5)), py + 114 + 52 * math.sin(math.radians(45 * j + 22.5))) for j in range(8)], "#d8303c", depth=8, shadow=3, width=3.4, edge="#5a0a14")
                c.text(x, py + 114, "STOP", 29, "#ffffff")
        if part == "begin":
            c.arrow([(px + 356, py + 110), (px + 428, py + 110)], 7, ARROW, 23)
            for k in range(2):
                c.outline(ellipse(px + 462 + 62 * k, py + 110, 25, 24), 3, "#a8b0bc")
            c.text(px + 128, py + 110, "first", 26)
        elif part == "only":
            for s in (-1, 1):
                for k in range(2):
                    c.outline(ellipse(px + 293 + s * (92 + 62 * k), py + 110, 25, 24), 3, "#a8b0bc")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q87: enzymes ------------------------------------------------------------------------------------------------------------
def make_enzymes_on_a_piece_of_dna(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f4f8fa")

    def strand(points, up, word, tone="#5a7ab8"):
        """A back with base teeth; ``up`` turns the teeth upwards."""
        c.line(points, 13, _dark(tone))
        c.line(points, 8, tone)
        for k, ch in enumerate(word):
            x = points[0][0] + (points[-1][0] - points[0][0]) * (k + 0.5) / len(word)
            i = next(i for i in range(len(points) - 1) if points[i + 1][0] >= x)
            (a, b), (d, e) = points[i], points[i + 1]
            y = b + (e - b) * (x - a) / (d - a)
            s = -1 if up else 1
            c.solid(rounded(x - 11, min(y + s * 6, y + s * 41), x + 11, max(y + s * 6, y + s * 41), 4), BASE[ch], depth=4, width=2, edge=_dark(BASE[ch]))
            c.text(x, y + s * 24, ch, 19, "#ffffff")

    def run(x0, x1, y):
        return [(x0 + (x1 - x0) * k / 24, y) for k in range(25)]

    def partner(word):
        return "".join(PAIR[ch] for ch in word)
    for part, (px, py) in zip(spec.parts, corners):
        y = py + 214
        if part in ("cut", "join"):
            gap = 74 if part == "cut" else 12
            # sticky ends: the top strand is cut before the overhang, the lower one after it
            lx, rx = px + 44, px + 546
            mid = (lx + rx) / 2
            strand(run(lx, mid - gap / 2 - 50, y - 42), False, "CTGG")
            strand(run(lx, mid - gap / 2 + 50, y + 44), True, partner("CTGGAATT"))
            strand(run(mid + gap / 2 - 50, rx, y - 42), False, "AATTCAGC")
            strand(run(mid + gap / 2 + 50, rx, y + 44), True, partner("CAGC"))
            if part == "cut":
                sx, sy = mid - 16, y - 112
                for s in (-1, 1):
                    c.solid(place(smooth([(-6, 8), (0, 62), (7, 8), (4, -26), (-4, -26)], True), sx, sy, s * 19), "#c8d0da", depth=5, shadow=2, width=2.4, edge="#4a5664")
                    c.outline(place(ellipse(0, -46, 17, 21), sx, sy, s * 24), 9, "#d8503c")
                c.solid(ellipse(sx, sy + 3, 6, 6), "#4a5664", depth=2, width=1.6, edge="#1c2430")
            else:
                c.solid(smooth([(mid - 106, y - 74), (mid - 74, y - 114), (mid, y - 126), (mid + 74, y - 114), (mid + 106, y - 74), (mid + 60, y - 58), (mid - 60, y - 58)], True), "#e8b030", depth=13, shadow=4, width=3.2, edge="#7a4a08")
                for a, b in ((mid - 50, y - 42), (mid + 50, y + 44)):
                    c.solid(ellipse(a, b, 15, 15), "#f8e04a", depth=5, shadow=2, width=3, edge="#7a4a08")
                c.text(mid, y - 92, "seal", 24)
        elif part == "unzip":
            top = smooth([(px + 40, y - 92), (px + 160, y - 88), (px + 258, y - 54), (px + 340, y - 43), (px + 546, y - 43)])
            low = smooth([(px + 40, y + 94), (px + 160, y + 90), (px + 258, y + 56), (px + 340, y + 45), (px + 546, y + 45)])
            word = "TCAGGCTAACGTCG"
            strand(top, False, word)
            strand(low, True, partner(word))
            c.solid(smooth([(px + 214, y), (px + 246, y - 30), (px + 296, y - 22), (px + 322, y), (px + 296, y + 22), (px + 246, y + 30)], True), "#8ac46a", depth=10, shadow=3, width=3, edge="#2a5a1c")
            c.arrow([(px + 236, y), (px + 306, y)], 6, "#1c3c10", 21)
        else:
            word = "TCAGGCTAACGTCG"
            strand(run(px + 40, px + 546, y + 60), True, word)
            strand(run(px + 40, px + 40 + 506 * 7 / 14, y - 26), False, partner(word)[:7], tone="#e8902a")
            c.solid(smooth([(px + 246, y - 58), (px + 298, y - 92), (px + 360, y - 74), (px + 384, y - 18), (px + 346, y + 10), (px + 318, y - 20), (px + 286, y - 38)], True), "#d88ab8", depth=12, shadow=4, width=3.2, edge="#6a1c4a")
            for a, b, ch in ((420, -96, "T"), (470, -62, "G"), (522, -98, "A"), (506, -34, "C"), (424, -40, "G")):
                c.solid(rounded(px + a - 12, y + b - 17, px + a + 12, y + b + 17, 5), BASE[ch], depth=4, shadow=1, width=2.2, edge=_dark(BASE[ch]))
                c.text(px + a, y + b, ch, 21, "#ffffff")
            c.arrow([(px + 300, y - 118), (px + 376, y - 118)], 7, "#6a1c4a", 24)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q88: tubes for PCR ------------------------------------------------------------------------------------------------------------
def make_four_tubes_for_copying_dna(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6f8fb")
    for part, (px, py) in zip(spec.parts, corners):
        template, primer, enzyme, letters = TUBES[part]
        x = px + 122
        c.solid(smooth([(x - 48, py + 98), (x + 48, py + 98), (x + 46, py + 210), (x + 22, py + 322), (x, py + 344), (x - 22, py + 322), (x - 46, py + 210)], True), "#e8f4fa", depth=8, shadow=4, width=3.4, edge="#5a7a90")
        c.solid(smooth([(x - 43, py + 176), (x + 43, py + 176), (x + 41, py + 212), (x + 19, py + 318), (x, py + 336), (x - 19, py + 318), (x - 41, py + 212)], True), "#a4d4ec", depth=7, width=2, edge="#5aa0c4")
        c.solid(rounded(x - 58, py + 72, x + 58, py + 104, 10), "#5a94d0", depth=6, shadow=2, width=3, edge="#1c3f6a")
        rows = (("template", template), ("primers", primer), ("polymerase", enzyme), (f"{letters} letters", True))
        for k, (word, there) in enumerate(rows):
            y = py + 78 + 78 * k
            c.solid(rounded(px + 212, y - 33, px + 552, y + 33, 14), "#ffffff" if there else "#eceef2", depth=3, shadow=2 if there else 0, width=2.6, edge="#8a9ab0" if there else "#c0c6d0")
            a = px + 258
            if not there:
                c.text(px + 396, y, "no " + word, 25, "#98a0ae")
                for s in (-1, 1):
                    c.line([(a - 15, y - 15 * s), (a + 15, y + 15 * s)], 6, "#d8503c")
                continue
            c.text(px + 418, y, word, 25, INK)
            if k == 0:
                for s in (-1, 1):
                    c.line([(a - 34 + 4 * j, y + s * 13 * math.sin(j * 0.55)) for j in range(18)], 5, "#3a6ac0" if s > 0 else "#d0603c")
            elif k == 1:
                c.arrow([(a - 32, y - 9), (a + 26, y - 9)], 6, "#e8902a", 17)
                c.arrow([(a + 32, y + 11), (a - 26, y + 11)], 6, "#e8902a", 17)
            elif k == 2:
                c.solid(smooth([(a - 28, y + 4), (a - 18, y - 21), (a + 10, y - 23), (a + 29, y - 4), (a + 15, y + 7), (a + 25, y + 19), (a - 8, y + 23)], True), "#d88ab8", depth=7, shadow=1, width=2.6, edge="#6a1c4a")
            else:
                for j, ch in enumerate("AGC" + ("T" if letters == "DNA" else "U")):
                    u, v = a - 28 + 19 * j, y
                    c.solid(rounded(u - 8.4, v - 15, u + 8.4, v + 15, 4), BASE[ch], depth=3, width=1.8, edge=_dark(BASE[ch]))
                    c.text(u, v, ch, 17, "#ffffff")
    _letters(c, corners)
    return c.save(spec.asset_id)
