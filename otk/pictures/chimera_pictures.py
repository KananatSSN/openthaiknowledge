"""Kidney filters, ions in and out of a cell, ADH and urine, mixed viruses and a yeast message.

Drawn with the illustration kit from ``otk.sets._support.chimera_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.chimera_diagrams import FILTERS, IONS, PHAGES, WATERS

from .illustration import INK, Canvas, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels

TONES = {"A": "#e0862a", "B": "#3f7fd0"}


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q45: pressures at the kidney filter ---------------------------------------------------
def make_through_the_filter(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbf9f7")
    red, blue, gold = "#c0303a", "#2f6ab0", "#c8861a"
    for part, (px, py) in zip(spec.parts, corners):
        blood, back, pull = FILTERS[part]
        c.solid(smooth([(px + 224, py + 60), (px + 330, py + 74), (px + 392, py + 150), (px + 398, py + 226), (px + 356, py + 314), (px + 224, py + 350), (px + 108, py + 300), (px + 76, py + 206), (px + 110, py + 108)], True), "#dcecf6", depth=9, shadow=4, width=3.6, edge="#4a7a9a")
        tube = [(px + 380, py + 186), (px + 470, py + 186), (px + 544, py + 186)]
        c.line([(x, y + 17) for x, y in tube], 41, "#4a7a9a")
        c.line([(x - (6 if k == 0 else 0), y + 17) for k, (x, y) in enumerate(tube)], 34, "#dcecf6")
        if part == "blocked":
            c.solid(ellipse(px + 500, py + 203, 27, 20), "#8a7a6a", depth=8, width=3, edge="#3a2f24")
        wide = 24 if part != "bled" else 17
        for wide_, tone in ((wide + 8, "#7a1a1a"), (wide, "#e8746a")):
            c.line(smooth([(px + 94, py + 80), (px + 134, py + 120), (px + 176, py + 144)]), wide_, tone)
            c.line(smooth([(px + 94, py + 334), (px + 134, py + 290), (px + 176, py + 264)]), wide_ * 0.8, tone)
            for y0, a in ((150, 62), (186, 108), (226, 108), (262, 62)):
                c.line(smooth([(px + 168, py + 150), (px + 168 + a * 0.7, py + y0 - 16), (px + 176 + a, py + y0), (px + 168 + a * 0.6, py + y0 + 17), (px + 168, py + 262)]), wide_ * 0.7, tone)
        size = lambda v: 24 + v * 0.98
        rows = ((blood, red, 1, 88), (back, blue, -1, 130), (pull, gold, -1, 290))
        for value, tone, way, y in rows:
            x0 = px + (262 if way > 0 else 240)
            ends = [(x0, py + y), (x0 + size(value) * 1.5, py + y)]
            c.arrow(ends if way > 0 else ends[::-1], 9, tone, 26)
            c.text(x0 + size(value) * 1.5 + 32, py + y, str(value), 27, tone)
        for k in range(9 if part != "thin" else 3):
            t = k * 2.3
            c.solid(ellipse(px + 170 + 5 * k, py + 206 + 44 * math.sin(t), 6, 6), "#f6d23a", depth=2, width=1.6, edge="#7a5a08")
    for x, tone, name, tx in ((44, red, "blood pushes", 198), (352, blue, "capsule pushes back", 560), (752, gold, "blood proteins pull back", 976)):
        c.arrow([(x, 857), (x + 52, 857)], 8, tone, 22)
        c.text(tx, 857, name, 23)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q46: ions in and out of a cell -------------------------------------------------------------
def make_salts_in_and_out(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#eef6fb")
    look = {"+": ("#e8743a", "+"), "−": ("#4a86d0", "−")}
    spots_in = [(-66, -52), (-20, -66), (28, -60), (70, -44), (-88, -8), (-44, -18), (0, -26), (44, -14), (86, 2), (-66, 28), (-22, 18), (22, 20), (64, 40), (-34, 56), (12, 62)]
    spots_out = [(-218, -96), (-214, -34), (-220, 30), (-206, 96), (-168, 140), (-96, 150), (-20, 156), (56, 152), (128, 142), (190, 108), (222, 44), (224, -24), (212, -90), (150, -134), (84, -148), (8, -152), (-60, -148), (-136, -136)]
    for part, (px, py) in zip(spec.parts, corners):
        sign, inside, outside = IONS[part]
        tone, mark = look[sign]
        cx, cy = px + 318, py + 206
        c.solid(smooth([(cx - 150, cy - 14), (cx - 108, cy - 98), (cx, cy - 118), (cx + 112, cy - 94), (cx + 152, cy + 4), (cx + 104, cy + 96), (cx - 8, cy + 116), (cx - 112, cy + 92)], True), "#f2a86a", depth=12, shadow=4, width=3.2, edge="#8a4a14")
        c.solid(smooth([(cx - 136, cy - 13), (cx - 98, cy - 86), (cx, cy - 104), (cx + 101, cy - 82), (cx + 138, cy + 4), (cx + 94, cy + 84), (cx - 7, cy + 102), (cx - 101, cy + 80)], True), "#fdf3e4", depth=6, width=2.4, edge="#c88a4a")
        big = part == "protein"
        for spots, value in ((spots_in, inside), (spots_out, outside)):
            count = max(1, round(value / 10.4)) if value > 5 else 1
            chosen = [spots[int(k * len(spots) / count)] for k in range(count)]
            for a, b in chosen:
                r = 17 if big else 12.5
                q = smooth([(cx + a - 21, cy + b), (cx + a - 6, cy + b - 15), (cx + a + 17, cy + b - 11), (cx + a + 20, cy + b + 9), (cx + a - 2, cy + b + 15)], True, 7) if big else ellipse(cx + a, cy + b, r, r)
                c.solid(q, tone if not big else "#7a9ae0", depth=5, shadow=1, width=2.2, edge=_dark(tone))
                c.text(cx + a, cy + b, mark, 23, "#ffffff")
    c.solid(ellipse(60, 857, 12.5, 12.5), look["+"][0], depth=5, width=2.2, edge=_dark(look["+"][0]))
    c.text(60, 857, "+", 23, "#ffffff")
    c.text(196, 857, "positive ion", 25)
    c.solid(ellipse(382, 857, 12.5, 12.5), look["−"][0], depth=5, width=2.2, edge=_dark(look["−"][0]))
    c.text(382, 857, "−", 23, "#ffffff")
    c.text(520, 857, "negative ion", 25)
    c.solid(smooth([(689, 857), (704, 842), (727, 846), (730, 866), (708, 872)], True, 7), "#7a9ae0", depth=5, width=2.2, edge=_dark("#4a86d0"))
    c.text(709, 857, "−", 23, "#ffffff")
    c.text(932, 857, "large negative molecule", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q47: ADH and urine --------------------------------------------------------------------------------
def make_water_and_urine(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fafbf8")
    for part, (px, py) in zip(spec.parts, corners):
        adh, urine = WATERS[part]
        gates = adh > 3 and part != "deaf"
        c.solid(rounded(px + 74, py + 74, px + 134, py + 366, 24), "#f0a098", depth=9, shadow=3, width=3, edge="#7a1a1a")
        for k in range(adh):
            c.solid(ellipse(px + 93 + 22 * (k % 2), py + 104 + 29 * k, 8, 8), "#7a4ac0", depth=3, width=1.8, edge="#3a1f6a")
        c.solid([(px + 210, py + 36), (px + 320, py + 36), (px + 320, py + 226), (px + 292, py + 250), (px + 238, py + 250), (px + 210, py + 226)], "#f0cfa0", depth=9, shadow=3, width=3, edge="#7a4a14")
        tone = {25: "#d98a1a", 60: "#f0c43a"}.get(urine, "#fbf0b0")
        c.solid([(px + 238, py + 37), (px + 292, py + 37), (px + 292, py + 249), (px + 238, py + 249)], mix(tone, "#ffffff", 0.25), depth=4, width=2.4, edge="#7a4a14")
        for k in range(5):
            y = py + 66 + 36 * k
            c.line([(px + 211, y + 18), (px + 237, y + 18)], 2.4, "#b0804a")
            c.line([(px + 293, y + 18), (px + 319, y + 18)], 2.4, "#b0804a")
        if gates:
            many = 5 if part == "thirsty" else 2
            for k in range(many):
                y = py + (66 + 36 * k if many == 5 else 102 + 72 * k)
                for s in (-1, 1):
                    c.solid(rounded(px + 208, y + 7 * s - 4, px + 240, y + 7 * s + 4, 3), "#2f8a6a", depth=2, width=1.6, edge="#0f4a34")
                c.arrow([(px + 232, y), (px + 150, y)], 5, "#3f8ac8", 18)
        # a measuring jar whose level is the urine made in an hour
        jx0, jx1, jb, jt = px + 404, px + 530, py + 352, py + 74
        level = jb - 6 - urine * 0.96
        c.solid(rounded(jx0 - 6, jt - 6, jx1 + 6, jb + 7, 10), "#f4f9fb", depth=6, shadow=4, width=3, edge="#5a7a8a")
        c.solid([(jx0, level), (jx1, level), (jx1, jb), (jx0, jb)], tone, depth=6, width=2, edge=_dark(tone))
        for v in range(50, 251, 50):
            c.line([(jx0 - 4, jb - 6 - v * 0.96), (jx0 + (25 if v % 100 == 0 else 15), jb - 6 - v * 0.96)], 3, "#5a7a8a")
        c.text((jx0 + jx1) / 2, py + 44, f"{urine} mL/h", 25)
        drip = smooth([(px + 265, py + 262), (px + 270, py + 322), (px + 330, py + 344), (px + 392, py + 344)])
        c.line(drip, 13, "#7a4a14")
        c.line(drip, 8, mix(tone, "#ffffff", 0.1))
    c.solid(ellipse(70, 857, 8, 8), "#7a4ac0", depth=3, width=1.8, edge="#3a1f6a")
    c.text(190, 857, "ADH in blood", 24)
    c.arrow([(388, 857), (324, 857)], 5, "#3f8ac8", 18)
    c.text(522, 857, "water taken back", 24)
    for s in (-1, 1):
        c.solid(rounded(700, 857 + 7 * s - 4, 734, 857 + 7 * s + 4, 3), "#2f8a6a", depth=2, width=1.6, edge="#0f4a34")
    c.text(836, 857, "water channel", 24)
    c.solid(rounded(972, 842, 1006, 872, 5), "#f0c43a", depth=4, width=2, edge="#7a5a08")
    c.text(1054, 857, "urine", 24)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q48: viruses with mixed parts ---------------------------------------------------------------------
def make_mixed_phage(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8f9fb")
    for part, (px, py) in zip(spec.parts, corners):
        dna, coat = (TONES[k] for k in PHAGES[part])
        cx, cy = px + 318, py + 200
        edge, soft = _dark(coat), mix(coat, "#ffffff", 0.55)
        for s in (-1, 1):
            for a, b, d in ((66, 60, 122), (98, 82, 158)):
                c.line([(cx + s * 16, cy + 124), (cx + s * a, cy + b), (cx + s * d, cy + 166)], 7, edge)
        c.solid(rounded(cx - 18, cy + 10, cx + 18, cy + 124, 5), coat, depth=8, width=2.8, edge=edge)
        for k in range(6):
            c.line([(cx - 17, cy + 28 + 16 * k), (cx + 17, cy + 28 + 16 * k)], 2.6, edge)
        c.solid(rounded(cx - 34, cy - 4, cx + 34, cy + 12, 5), coat, depth=5, width=2.6, edge=edge)
        c.solid(rounded(cx - 37, cy + 118, cx + 37, cy + 138, 5), coat, depth=5, width=2.6, edge=edge)
        head = [(cx, cy - 176), (cx + 84, cy - 132), (cx + 84, cy - 46), (cx, cy - 2), (cx - 84, cy - 46), (cx - 84, cy - 132)]
        c.solid(head, coat, depth=12, shadow=4, width=3.4, edge=edge)
        c.solid([(cx + (x - cx) * 0.84, cy - 89 + (y - cy + 89) * 0.84) for x, y in head], soft, depth=5, width=2.2, edge=edge)
        coil = smooth([(cx - 44, cy - 120), (cx + 44, cy - 128), (cx + 50, cy - 108), (cx - 48, cy - 100), (cx - 50, cy - 80), (cx + 48, cy - 86), (cx + 46, cy - 64), (cx - 40, cy - 58), (cx - 10, cy - 36), (cx + 14, cy - 32)])
        c.line(coil, 11.4, "#ffffff")
        c.line(coil, 7.6, mix(dna, "#1c2430", 0.18))
    for x, key in ((150, "A"), (680, "B")):
        c.solid(rounded(x, 842, x + 40, 872, 6), TONES[key], depth=5, width=2.2, edge=_dark(TONES[key]))
        c.text(x + 206, 857, f"type {key} DNA or coat", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q49: from gene to protein in yeast --------------------------------------------------------------------
def make_yeast_message(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f9faf7")
    blue, red, soft = "#3f6fc0", "#d9484a", "#b8bec8"
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 206
        if part == "copy":
            for s, tone in ((-1, blue), (1, "#7a9ae0")):
                strand = smooth([(px + 78, cy + 24 * s), (px + 190, cy + 24 * s), (px + 250, cy + 58 * s), (px + 386, cy + 58 * s), (px + 446, cy + 24 * s), (px + 560, cy + 24 * s)])
                c.line(strand, 11, tone)
            for k in range(6):
                for x in (px + 88 + 19 * k, px + 456 + 19 * k):
                    c.line([(x, cy - 19), (x, cy + 19)], 4, "#9aa6c0")
            c.solid(blob_shape(cx, cy), "#f2d28a", depth=17, shadow=4, width=3, edge="#7a5410")
            for s, tone in ((-1, blue), (1, "#7a9ae0")):
                c.line(smooth([(px + 246, cy + 57 * s), (px + 276, cy + 60 * s), (px + 360, cy + 60 * s), (px + 390, cy + 57 * s)]), 11, tone)
            for k in range(7):
                x = px + 258 + 19 * k
                c.line([(x, cy - 56), (x, cy - 38)], 4, blue)
                c.line([(x, cy + 56), (x, cy + 44)], 4, "#7a9ae0")
                c.line([(x, cy - 36), (x, cy - 20)], 4, red)
            rna = smooth([(px + 384, cy - 17), (px + 280, cy - 17), (px + 220, cy - 60), (px + 196, cy - 140)])
            c.line(rna, 10, red)
            c.arrow([(cx + 20, cy + 108), (cx + 110, cy + 108)], 7, INK, 22)
        elif part == "splice":
            def message(y, blocks, x):
                for tone, wide in blocks:
                    c.solid(rounded(x, y - 17, x + wide, y + 17, 4), tone, depth=6, width=2.4, edge=_dark(tone))
                    x += wide
            message(py + 104, ((red, 104), (soft, 92), (red, 88), (soft, 78), (red, 108)), px + 84)
            for x0, x1 in ((188, 280), (368, 446)):
                c.line([(px + x0, py + 78), (px + (x0 + x1) / 2, py + 52), (px + x1, py + 78)], 4, INK)
            c.arrow([(cx, py + 146), (cx, py + 224)], 9, INK, 27)
            message(py + 268, ((red, 104), (red, 88), (red, 108)), cx - 150)
            for k, x in enumerate((px + 146, px + 490)):
                ring = ellipse(x, py + 332, 26 - 3 * k, 22 - 2 * k)
                c.line([*ring, ring[0]], 12, _dark(soft))
                c.line([*ring, ring[0]], 7, soft)
        elif part == "load":
            enzyme = smooth([(cx - 154, cy - 40), (cx - 96, cy - 122), (cx + 30, cy - 142), (cx + 140, cy - 92), (cx + 158, cy + 16), (cx + 116, cy + 104), (cx + 72, cy + 60), (cx + 66, cy - 20), (cx - 40, cy - 34), (cx - 62, cy + 26), (cx - 118, cy + 30)], True)
            c.solid(enzyme, "#a8d8c0", depth=20, shadow=4, width=3.2, edge="#1f5a44")
            path = smooth([(cx + 6, cy - 66), (cx + 6, cy + 12), (cx + 52, cy + 2), (cx + 82, cy + 28), (cx + 52, cy + 52), (cx + 12, cy + 40), (cx + 20, cy + 82), (cx + 34, cy + 122), (cx, cy + 150), (cx - 34, cy + 122), (cx - 20, cy + 82), (cx - 12, cy + 40), (cx - 52, cy + 52), (cx - 82, cy + 28), (cx - 52, cy + 2), (cx - 8, cy + 12), (cx - 8, cy - 20)])
            c.line(path, 15, "#7a4a14")
            c.line(path, 9, "#f0b060")
            for k in (-14, 0, 14):
                c.line([(cx + k, cy + 146 - abs(k) * 0.4), (cx + k, cy + 164)], 5, "#7a4a14")
            c.solid(ellipse(cx + 6, cy - 84, 21, 21), "#c04a9a", depth=8, shadow=1, width=2.8, edge="#5a1444")
            for a, b, tone in ((-196, -90, "#4aa86a"), (-206, -10, "#e8c03a"), (206, 60, "#4a86d0")):
                c.solid(ellipse(cx + a, cy + b, 21, 21), tone, depth=8, shadow=1, width=2.8, edge=_dark(tone))
                c.line([(cx + a - 26, cy + b + 26), (cx + a + 26, cy + b - 26)], 4.4, "#8a2a2a")
        else:
            c.solid(smooth([(cx - 146, cy + 20), (cx - 150, cy - 70), (cx - 70, cy - 138), (cx + 60, cy - 140), (cx + 146, cy - 70), (cx + 144, cy + 20), (cx, cy + 34)], True), "#c8b0e0", depth=20, shadow=4, width=3.2, edge="#4a2f6a")
            c.solid(smooth([(cx - 128, cy + 66), (cx - 60, cy + 52), (cx + 60, cy + 52), (cx + 128, cy + 66), (cx + 104, cy + 126), (cx, cy + 140), (cx - 104, cy + 126)], True), "#a88ad0", depth=16, shadow=3, width=3.2, edge="#4a2f6a")
            c.line([(px + 78, cy + 50), (px + 560, cy + 50)], 11, red)
            for k in range(25):
                c.line([(px + 86 + 19.4 * k, cy + 46), (px + 86 + 19.4 * k, cy + 30)], 4, red)
            for x in (cx - 34, cx + 34):
                c.solid(smooth([(x - 13, cy + 24), (x + 13, cy + 24), (x + 11, cy - 20), (x + 21, cy - 52), (x - 21, cy - 52), (x - 11, cy - 20)], True, 7), "#f0b060", depth=6, width=2.6, edge="#7a4a14")
            tones = ("#c04a9a", "#4aa86a", "#e8c03a", "#4a86d0", "#e0703a", "#4aa86a")
            for k, tone in enumerate(tones):
                x, y = (cx + 34, cy - 74) if k == 0 else (cx - 2 - 38 * k + 4 * max(k - 3, 0), cy - 74 - (10 * k if k < 4 else 30 + 24 * (k - 3)))
                c.solid(ellipse(x, y, 19, 19), tone, depth=7, shadow=1, width=2.6, edge=_dark(tone))
            c.arrow([(cx + 70, cy + 160), (cx + 150, cy + 160)], 7, INK, 22)
            c.text(px + 92, cy + 82, "5′", 25)
            c.text(px + 546, cy + 82, "3′", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


def blob_shape(cx: float, cy: float) -> list:
    """The rounded body of the copying enzyme."""
    return smooth([(cx - 104, cy - 10), (cx - 84, cy - 82), (cx, cy - 100), (cx + 88, cy - 80), (cx + 108, cy), (cx + 80, cy + 80), (cx, cy + 96), (cx - 84, cy + 76)], True)
