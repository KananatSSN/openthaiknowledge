"""Uptake bars, leaf stalks, X chromosomes, hair and sight genes, and defending cells.

Drawn with the illustration kit from ``otk.sets._support.carrier_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.carrier_diagrams import PEOPLE, SONS, STALKS, UPTAKES

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q11: uptake with and without an ATP poison -------------------------------------------
def make_uptake_with_poison(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfcfd")
    for part, (px, py) in zip(spec.parts, corners):
        x0, base = px + 118, py + 334
        y = lambda v, base=base: base - 2.42 * v
        for v in (0, 50, 100):
            c.line([(x0, y(v)), (px + 552, y(v))], 2.4, "#ccd5de")
            c.text(px + 82, y(v), str(v), 24)
        for k, (value, tone) in enumerate(((100, "#aab6c2"), (UPTAKES[part][0], "#3f9a6a"), (UPTAKES[part][1], "#d9702a"))):
            x = px + 192 + 134 * k
            c.solid(rounded(x - 40, y(value), x + 40, base, 6), tone, depth=12, shadow=2, width=2.8, edge=_dark(tone))
        c.line([(x0, base), (px + 556, base)], 4.5, INK)
        c.line([(x0, base), (x0, py + 74)], 4.5, INK)
    for x, tone, words, tx in ((90, "#aab6c2", "start", 148), (290, "#3f9a6a", "after 30 min", 398), (580, "#d9702a", "30 min with ATP poison", 760)):
        c.solid(rounded(x - 17, 842, x + 17, 872, 6), tone, depth=5, width=2.2, edge=_dark(tone))
        c.text(tx + 10, 857, words, 25)
    c.text(1076, 857, "% left outside", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q12: leaves on stalks of different length -----------------------------------------------
def _split_leaf(c: Canvas, x: float, y: float, k: float) -> None:
    edge = [(0, 0), (-34, 14), (-70, -6), (-88, -44), (-56, -46), (-90, -66), (-86, -92), (-52, -80), (-78, -112), (-58, -130), (-32, -106), (-40, -146), (-14, -154), (0, -178),
            (14, -154), (40, -146), (32, -106), (58, -130), (78, -112), (52, -80), (86, -92), (90, -66), (56, -46), (88, -44), (70, -6), (34, 14)]
    at = lambda pts: [(x + k * a, y + k * b) for a, b in pts]
    c.solid(at(smooth(edge, True, 5)), "#4aa04a", depth=13, shadow=3, width=2.8, edge="#1f5a24")
    c.line(at([(0, 2), (0, -166)]), 5, "#bfe0a0")
    for b, far in ((-22, (66, -34)), (-52, (68, -82)), (-84, (56, -118)), (-114, (26, -140))):
        for s in (-1, 1):
            c.line(at(smooth([(0, b), (s * far[0] * 0.55, (b + far[1]) / 2 - 2), (s * far[0], far[1])])), 2.8, "#bfe0a0")
    for a, b in ((-20, -58), (20, -58), (-18, -90), (18, -90)):
        c.solid(at(ellipse(a, b, 5, 8, 30 if a < 0 else -30)), "#f6faf2", depth=0, width=1.6, edge="#1f5a24")


def make_leaf_stalk_lengths(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6faf2")
    for part, (px, py) in zip(spec.parts, corners):
        size = STALKS[part]
        x, base, long = px + 232, py + 366, 3.4 * size
        stalk = smooth([(x - 4, base), (x + 6, base - long * 0.5), (x, base - long)])
        c.line(stalk, 15, "#1f5a24")
        c.line(stalk, 9.6, "#8fc45a")
        _split_leaf(c, x, base - long + 3, 0.72)
        rx = px + 392
        c.line([(rx, base), (rx, base - long)], 4.6, INK)
        for y in (base, base - long):
            c.line([(rx - 17, y), (rx + 17, y)], 4.6, INK)
        c.text(rx + 88, base - long / 2, f"{size} cm", 38)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q13: two genes at one end of the X -------------------------------------------------------
def _long_chromosome(c: Canvas, x: float, top: float, tall: float, tone: str = "#d5dce4") -> None:
    c.solid(rounded(x - 23, top, x + 23, top + tall, 23), tone, depth=13, shadow=3, width=3, edge="#4a5562")
    c.solid(ellipse(x, top + tall * 0.4, 17, 11), "#8a96a4", depth=3, width=2)


def make_sons_with_two_genes(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f9f9fc")
    for part, (px, py) in zip(spec.parts, corners):
        fragile, ald = SONS[part]
        x, y = px + 246, px + 420
        _long_chromosome(c, x, py + 58, 296)
        for band in (24, 70, 166):
            c.solid(rounded(x - 21, py + 58 + band, x + 21, py + 74 + band, 3), "#aeb9c4", depth=0, width=1, edge="#aeb9c4")
        for b, sick, tone in ((212, fragile, "#d9484a"), (252, ald, "#7a4fc0")):
            c.solid(rounded(x - 32, py + 58 + b, x + 32, py + 88 + b, 7), tone if sick else "#ffffff", depth=6 if sick else 0, width=3, edge=_dark(tone))
        _long_chromosome(c, y, py + 58, 142, "#dfe6d8")
        c.text(x, py + 28, "X", 32)
        c.text(y, py + 28, "Y", 32)
    for x0, tone, words, tx in ((170, "#d9484a", "fragile X allele", 316), (520, "#7a4fc0", "ALD allele", 636), (830, None, "normal alleles", 966)):
        edge = _dark(tone) if tone else "#4a5562"
        c.solid(rounded(x0 - 24, 843, x0 + 24, 871, 7), tone or "#ffffff", depth=5 if tone else 0, width=2.8, edge=edge)
        c.text(tx, 857, words, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q16: hair and sight genes ---------------------------------------------------------------------
def make_hair_and_sight_genes(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fafaf7")
    for part, (px, py) in zip(spec.parts, corners):
        hair, sex = PEOPLE[part]
        for k, allele in enumerate(hair):
            x = px + 138 + 82 * k
            _long_chromosome(c, x, py + 84, 236)
            tone = "#e0862a" if allele == "1" else "#ffffff"
            c.solid(rounded(x - 34, py + 226, x + 34, py + 270, 9), tone, depth=8 if allele == "1" else 0, width=3, edge="#7a4408")
            c.text(x, py + 248, "B₁" if allele == "1" else "B₂", 29, "#ffffff" if allele == "1" else "#7a4408")
        c.line([(px + 306, py + 84), (px + 306, py + 322)], 2.6, "#c3ced9")
        for k, allele in enumerate(sex):
            x = px + 398 + 104 * k
            if allele == "Y":
                _long_chromosome(c, x, py + 84, 122, "#dfe6d8")
                c.text(x, py + 348, "Y", 32)
                continue
            _long_chromosome(c, x, py + 84, 236)
            blind = allele == "c"
            c.solid(rounded(x - 33, py + 246, x + 33, py + 286, 9), "#2f7fae" if blind else "#ffffff", depth=8 if blind else 0, width=3, edge="#17486a")
            c.text(x, py + 266, "c" if blind else "+", 32, "#ffffff" if blind else "#17486a")
            c.text(x, py + 348, "X", 32)
    for x0, tone, edge, word, words, tx in ((90, "#e0862a", "#7a4408", "B₁", "bald", 166), (320, "#ffffff", "#7a4408", "B₂", "not bald", 418),
                                            (590, "#2f7fae", "#17486a", "c", "colour blind", 716), (890, "#ffffff", "#17486a", "+", "normal sight", 1022)):
        c.solid(rounded(x0 - 28, 839, x0 + 28, 875, 8), tone, depth=5 if tone != "#ffffff" else 0, width=2.6, edge=edge)
        c.text(x0, 857, word, 25, "#ffffff" if tone != "#ffffff" else edge)
        c.text(tx, 857, words, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q20: cells of the defence -----------------------------------------------------------------------
def _round_cell(c: Canvas, x: float, y: float, r: float, tone: str, seed: int = 3) -> None:
    c.solid(blob(x, y, r, r * 0.97, 0.035, seed), tone, depth=r * 0.26, shadow=3, width=3, edge=_dark(tone))
    c.solid(ellipse(x, y, r * 0.6, r * 0.58), "#7a68b8", depth=r * 0.14, width=2.4, edge="#3f3570")


def _antibody(c: Canvas, x: float, y: float, turn: float, k: float = 1) -> None:
    for arm in (((0, 24), (0, 0)), ((0, 0), (-15, -18)), ((0, 0), (15, -18))):
        c.line(place(list(arm), x, y, turn, k), 8.6 * k, "#1f5a34")
    for arm in (((0, 24), (0, 0)), ((0, 0), (-15, -18)), ((0, 0), (15, -18))):
        c.line(place(list(arm), x, y, turn, k), 5 * k, "#5ac07a")


def _germ(c: Canvas, x: float, y: float, turn: float, k: float = 1) -> None:
    c.solid(place(rounded(-31, -15, 31, 15, 15), x, y, turn, k), "#e8893a", depth=7 * k, width=2.6, edge="#7a3a08")
    for a in (-14, 0, 14):
        c.solid(place(ellipse(a, 0, 3.4, 3.4), x, y, turn, k), "#7a3a08", depth=0, width=0.8)


def make_four_defenders(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f9f8fb")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "helper":
            _round_cell(c, px + 184, py + 206, 84, "#8fc4ea")
            _round_cell(c, px + 456, py + 206, 84, "#a8dcae", 6)
            for a in (-26, 26):                             # receptors on the T cell
                c.line([(px + 265, py + 206 + a), (px + 286, py + 206 + a)], 10, "#1f5a8a")
            for a in range(0, 360, 45):
                t = math.radians(a + 22)
                c.line([(px + 456 + 82 * math.cos(t), py + 206 + 80 * math.sin(t)), (px + 456 + 100 * math.cos(t), py + 206 + 98 * math.sin(t))], 5, "#2f7a44")
            for a, b in ((304, 168), (324, 198), (302, 228), (338, 232), (344, 164), (322, 262)):
                c.solid(ellipse(px + a, py + b, 9, 9), "#f2c230", depth=4, width=2, edge="#7a5a00")
            c.arrow([(px + 278, py + 318), (px + 372, py + 318)], 8, INK, 25)
        elif part == "killer":
            _round_cell(c, px + 178, py + 206, 80, "#f0a0a8")
            burst = [(px + 446 + (104 if k % 2 else 78) * math.cos(math.tau * k / 22), py + 206 + (104 if k % 2 else 78) * math.sin(math.tau * k / 22)) for k in range(22)]
            c.solid(burst, "#e6dcc6", depth=9, shadow=3, width=3, edge="#7a6a4a")
            c.solid(blob(px + 452, py + 206, 40, 38, 0.1, 5), "#a596c8", depth=8, width=2.4, edge="#4a3f7a")
            for a, b in ((410, 164), (486, 158), (404, 244), (480, 256), (446, 146)):
                c.solid(ellipse(px + a, py + b, 7, 7), "#c0303a", depth=2, width=1.8, edge="#6a1018")
            for a, b in ((276, 172), (300, 190), (278, 208), (306, 220), (284, 240)):
                c.solid(place([(0, -10), (9, 7), (-9, 7)], px + a, py + b, 90), "#c0303a", depth=3, width=1.8, edge="#6a1018")
            c.arrow([(px + 262, py + 306), (px + 344, py + 306)], 8, INK, 25)
        elif part == "eater":
            body = smooth([(px + 116, py + 218), (px + 142, py + 118), (px + 236, py + 84), (px + 318, py + 108), (px + 408, py + 92), (px + 424, py + 130), (px + 350, py + 170), (px + 346, py + 240), (px + 420, py + 286), (px + 400, py + 326), (px + 300, py + 322), (px + 196, py + 338), (px + 128, py + 298)], True)
            c.solid(body, "#f2cc8a", depth=20, shadow=4, width=3.2, edge="#7a5410")
            c.solid(smooth([(px + 162, py + 250), (px + 156, py + 188), (px + 200, py + 160), (px + 226, py + 190), (px + 208, py + 220), (px + 226, py + 254), (px + 196, py + 280)], True), "#7a68b8", depth=9, width=2.4, edge="#3f3570")
            c.solid(ellipse(px + 284, py + 262, 46, 34), "#fff4d8", depth=5, width=2.4, edge="#a5803a")
            _germ(c, px + 284, py + 262, 20, 0.85)
            _germ(c, px + 420, py + 206, -14)
            _germ(c, px + 512, py + 252, 40)
            for a, b, t in ((228, 90, -90), (166, 104, -120), (118, 176, -165)):
                q = (px + a, py + b)
                u, v = math.cos(math.radians(t)), math.sin(math.radians(t))
                c.line([q, (q[0] + 21 * u, q[1] + 21 * v)], 8, "#2a6a9a")
                c.solid(ellipse(q[0] + 25 * u, q[1] + 25 * v, 8.4, 8.4), "#e8893a", depth=3, width=2, edge="#7a3a08")
        else:
            c.solid(ellipse(px + 208, py + 212, 122, 92), "#a8dcae", depth=22, shadow=4, width=3, edge="#2f6a3c")
            for k in range(4):
                c.line(smooth([(px + 214 + 24 * k, py + 156 + 6 * k), (px + 228 + 24 * k, py + 212), (px + 214 + 24 * k, py + 268 - 6 * k)]), 5, "#4a9a5a")
            c.solid(ellipse(px + 146, py + 212, 44, 44), "#7a68b8", depth=10, width=2.6, edge="#3f3570")
            for a, b, t in ((370, 126, 30), (440, 96, 80), (516, 144, 120), (384, 212, 90), (462, 196, 40), (532, 236, 70), (376, 300, 150), (450, 286, 100), (522, 326, 20)):
                _antibody(c, px + a, py + b, t)
    _letters(c, corners)
    return c.save(spec.asset_id)
