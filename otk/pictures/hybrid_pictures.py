"""Skulls from the side, children of two flowers, allele slots, flower spikes and hybrid fates.

Drawn with the illustration kit from ``otk.sets._support.hybrid_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.hybrid_diagrams import FATES, SKULLS, SLOTS, SPIKES

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

GREEN, LEAF_EDGE = "#7ab85a", "#2a5a1f"
RED, WHITE, PINK, PETAL_EDGE = "#d9303e", "#fdfdfb", "#f4a0b0", "#6a2030"


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q82: four skulls -------------------------------------------------------------------------------
def make_four_skulls_side(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f6f7f9")
    bone, edge = "#f0e4c8", "#6a5430"
    shapes = {
        "chimp": ([(-128, 6), (-112, -48), (-62, -76), (-4, -74), (34, -56), (52, -58), (66, -38), (66, -14), (104, 16), (142, 50), (150, 84), (110, 92), (40, 78), (-30, 62), (-96, 52)], [(48, -26), 21], [(-20, 66), (36, 84), (104, 96), (148, 92), (146, 122), (100, 138), (28, 130), (-22, 108)], 128),
        "lucy": ([(-118, 0), (-102, -58), (-52, -88), (6, -84), (40, -60), (56, -58), (68, -38), (66, -12), (94, 18), (122, 48), (128, 78), (92, 86), (34, 74), (-30, 60), (-90, 48)], [(50, -24), 20], [(-18, 64), (34, 80), (90, 90), (126, 86), (124, 116), (84, 132), (24, 124), (-20, 104)], 30),
        "erectus": ([(-136, 2), (-126, -52), (-80, -96), (-14, -106), (40, -82), (62, -66), (76, -44), (70, -14), (86, 18), (104, 46), (106, 72), (74, 80), (28, 72), (-36, 62), (-104, 48)], [(52, -26), 20], [(-22, 66), (30, 78), (74, 84), (104, 80), (104, 110), (70, 126), (18, 120), (-22, 102)], 20),
        "modern": ([(-134, -20), (-124, -86), (-74, -134), (0, -142), (56, -112), (74, -66), (74, -34), (70, -8), (84, 18), (88, 42), (88, 62), (62, 70), (24, 66), (-36, 58), (-108, 34)], [(52, -20), 19], [(-20, 62), (26, 72), (60, 74), (86, 70), (94, 106), (72, 118), (16, 112), (-22, 96)], 14),
    }
    for part, (px, py) in zip(spec.parts, corners):
        brain, under = SKULLS[part]
        skull, (eye, r), jaw, _ = shapes[part]
        cx, cy = px + 306, py + 190
        sx, sy, lean = (cx - 40, cy + 64, -8) if under else (cx - 116, cy + 50, -52)
        for k in range(4):
            a = math.radians(90 - lean)
            x, y = sx + 27 * k * math.cos(a), sy + 14 + 27 * k * math.sin(a)
            c.solid(place(rounded(-24, -11, 24, 11, 6), x, y, -lean), "#a8c0d8", depth=5, width=2.2, edge="#2f4a64")
        c.solid([(cx + a, cy + b) for a, b in smooth(jaw, True)], bone, depth=9, shadow=3, width=3, edge=edge)
        c.solid([(cx + a, cy + b) for a, b in smooth(skull, True)], bone, depth=19, shadow=3, width=3.2, edge=edge)
        c.solid(ellipse(cx + eye[0], cy + eye[1], r, r * 0.95), "#5a4a3a", depth=4, width=2.6, edge="#2f2214")
        nose = {"chimp": (100, 26), "lucy": (90, 24), "erectus": (80, 22), "modern": (77, 20)}[part]
        c.solid(place([(-9, 11), (0, -13), (9, 11)], cx + nose[0], cy + nose[1], 24), "#5a4a3a", depth=2, width=2, edge="#2f2214")
        c.solid(ellipse(cx - 34, cy + 38, 8, 7), "#5a4a3a", depth=1, width=2, edge="#2f2214")
        c.line(smooth([(cx - 26, cy + 26), (cx + 8, cy + 24), (cx + 38, cy + 10)]), 7, edge)
        c.line(smooth([(cx - 26, cy + 26), (cx + 8, cy + 24), (cx + 38, cy + 10)]), 3.4, bone)
        x0, x1, low = {"chimp": (52, 142, 88), "lucy": (42, 120, 82), "erectus": (34, 98, 76), "modern": (28, 80, 68)}[part]
        n = 7
        for k in range(n):
            x = cx + x0 + (x1 - x0) * k / (n - 1)
            fang = part == "chimp" and k == 5
            c.solid([(x - 6, cy + low - 3), (x + 6, cy + low - 3), (x + (1 if fang else 5), cy + low + (25 if fang else 11)), (x - (1 if fang else 5), cy + low + (25 if fang else 11))], "#ffffff", depth=1, width=1.6, edge=edge)
        c.text(px + 452, py + 366, f"brain {brain} cm³", 23)
    c.solid(rounded(464, 846, 512, 868, 6), "#a8c0d8", depth=5, width=2.2, edge="#2f4a64")
    c.text(646, 857, "top of the spine", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


def _bloom(c, x, y, r, tone, patch=None):
    """A five-petalled flower seen from the front."""
    for k in range(5):
        a = math.degrees(math.tau * k / 5) - 90
        shape = smooth([(r * 0.16, 0), (r * 0.44, -r * 0.38), (r * 0.86, -r * 0.34), (r, 0), (r * 0.86, r * 0.34), (r * 0.44, r * 0.38)], True)
        c.solid(place(shape, x, y, a), tone, depth=r * 0.13, shadow=2, width=2.6, edge=PETAL_EDGE)
        if patch:
            for u, v, s in ((0.56, -0.13, 0.15), (0.8, 0.12, 0.11)):
                c.solid(place(ellipse(r * u, r * v, r * s, r * s * 0.8), x, y, a), patch, depth=0, width=1, edge=patch)
    c.solid(ellipse(x, y, r * 0.2, r * 0.2), "#f4c83a", depth=r * 0.07, width=2.4, edge="#7a5208")


# ---- Q87: child of a red and a white flower ---------------------------------------------------------------
def make_child_of_red_and_white(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f4f8f4")
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 318
        _bloom(c, cx - 118, py + 96, 62, RED)
        _bloom(c, cx + 118, py + 96, 62, WHITE)
        for s in (-1, 1):
            c.line([(cx - 17, py + 96 - 17 * s), (cx + 17, py + 96 + 17 * s)], 6, INK)
        c.arrow([(cx, py + 136), (cx, py + 184)], 7, INK, 24)
        _bloom(c, cx, py + 284, 88, {"red": RED, "white": WHITE, "blend": PINK, "both": WHITE}[part], RED if part == "both" else None)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q88: allele slots -----------------------------------------------------------------------------------------
def make_allele_slots_in_a_cell(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7f8fb")
    tones = ("#e0503a", "#3f8ad0", "#f0b83a")
    for part, (px, py) in zip(spec.parts, corners):
        copies, kinds = SLOTS[part]
        cx, cy = px + 318, py + 206
        c.solid(ellipse(cx, cy, 206, 164), "#dfeedd", depth=19, shadow=5, width=3.4, edge="#4a6a4a")
        c.solid(ellipse(cx, cy, 158, 126), "#fbf6fd", depth=7, width=2.6, edge="#7a5a9a")
        for k in range(copies):
            x = cx + 78 * (k - (copies - 1) / 2)
            c.solid(rounded(x - 17, cy - 88, x + 17, cy + 88, 17), "#c8b4e0", depth=7, shadow=1, width=2.8, edge="#4a2f6a")
            c.solid(ellipse(x, cy + 6, 11, 9), "#a890c8", depth=2, width=2, edge="#4a2f6a")
            tone = tones[k if kinds > 1 else 0]
            c.solid(rounded(x - 19, cy - 58, x + 19, cy - 26, 5), tone, depth=5, width=2.6, edge=_dark(tone))
        if part == "single":
            c.solid(rounded(cx + 58, cy - 34, cx + 88, cy + 36, 15), "#dcdcd4", depth=6, shadow=1, width=2.6, edge="#5a5a50")
            c.text(cx + 73, cy + 62, "Y", 25)
            c.text(cx - 38, cy + 62, "X", 25)
    for k, tone in enumerate(tones):
        c.solid(rounded(390 + 46 * k, 845, 426 + 46 * k, 869, 5), tone, depth=4, width=2.2, edge=_dark(tone))
    c.text(672, 857, "alleles of one gene", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q89: flower-spike families ----------------------------------------------------------------------------------
def make_flower_spike_families(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f5f9f2")
    reach = {"short": 3, "middle": 6, "long": 9}

    def spike(x, base, name, tone):
        n = reach[name]
        top = base - 26 - 12.4 * n
        c.line([(x, base), (x, top)], 7, LEAF_EDGE)
        c.line([(x, base), (x, top)], 3.6, GREEN)
        for s in (-1, 1):
            c.solid(smooth([(x, base - 2), (x + 13 * s, base - 21), (x + 26 * s, base - 25), (x + 17 * s, base - 7)], True), GREEN, depth=3, width=1.8, edge=LEAF_EDGE)
        for k in range(n):
            y = base - 32 - 12.4 * k
            wide = 15 - 0.6 * k
            for s in (-1, 1):
                c.solid(ellipse(x + wide * 0.62 * s, y, wide * 0.72, 7.6), tone, depth=3, shadow=1, width=1.8, edge="#4a2060")
        c.solid(ellipse(x, top, 6, 8), tone, depth=2, width=1.8, edge="#4a2060")
    for part, (px, py) in zip(spec.parts, corners):
        one, two, children = SPIKES[part]
        for x, name in ((236, one), (404, two)):
            spike(px + x, py + 182, name, "#b07ad8")
        for s in (-1, 1):
            c.line([(px + 306, py + 138 - 13 * s), (px + 332, py + 138 + 13 * s)], 5.5, INK)
        c.arrow([(px + 319, py + 168), (px + 319, py + 202)], 6, INK, 19)
        c.line([(px + 84, py + 374), (px + 556, py + 374)], 5, "#a87a4a")
        row = {1: [0] * 4, 2: [0, 1, 0, 1], 3: [0, 1, 1, 2]}[len(children)]
        for k, j in enumerate(row):
            spike(px + 134 + 122 * k, py + 372, children[j], "#d49af0")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q90: the fate of a hybrid plant -----------------------------------------------------------------------------------
def make_fate_of_a_hybrid_plant(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6f9f7")

    def pot(x, base):
        c.solid([(x - 45, base - 52), (x + 45, base - 52), (x + 34, base), (x - 34, base)], "#d9784a", depth=8, shadow=2, width=2.6, edge="#6a2a10")
        c.solid(ellipse(x, base - 52, 44, 9), "#6a4424", depth=2, width=2, edge="#3a2008")

    def plant(x, base, k, tone=GREEN, droop=False, flower=False):
        top = base - 52 - 132 * k
        c.line(smooth([(x, base - 54), (x + 3, (base + top) / 2 - 26), (x + (17 if droop else 0), top + (13 if droop else 0))]), 7, LEAF_EDGE)
        c.line(smooth([(x, base - 54), (x + 3, (base + top) / 2 - 26), (x + (17 if droop else 0), top + (13 if droop else 0))]), 3.6, tone)
        for s, h in ((-1, 0.3), (1, 0.46), (-1, 0.64), (1, 0.8)):
            y = base - 52 - 132 * k * h
            turn = (28 if droop else -28) if s > 0 else (152 if droop else 208)
            c.solid(place([(k * a, k * b) for a, b in smooth([(0, 0), (22, -15), (54, 0), (22, 15)], True)], x + 2, y, turn), tone, depth=5 * k, shadow=1, width=2.2, edge=LEAF_EDGE if not droop else "#6a5a1a")
        if flower:
            for j in range(6):
                a = math.tau * j / 6
                c.solid(ellipse(x + 13 * math.cos(a), top + 13 * math.sin(a), 10, 10), "#f0a0c8", depth=3, width=1.8, edge="#7a2a54")
            c.solid(ellipse(x, top, 8, 8), "#f4c83a", depth=2, width=1.8, edge="#7a5208")
    for part, (px, py) in zip(spec.parts, corners):
        grows, seeds, strong = FATES[part]
        one, two = px + 158, px + 484
        base = py + 326
        pot(one, base)
        plant(one, base, 1.0 if grows else 0.42, GREEN if grows else "#c8a84a", not grows, grows)
        c.text(one, py + 356, "F1", 25)
        if not grows:
            c.text(one, py + 118, "dies young", 22, "#8a1f1a")
        else:
            c.arrow([(px + 238, py + 206), (px + 392, py + 206)], 6, INK if seeds else "#b0b4ba", 23)
            for a, b in ((290, 158), (312, 168), (334, 156)):
                c.solid(place(ellipse(0, 0, 11, 7), px + a, py + b, 20), "#8a5a2a" if seeds else "#f4f4f2", depth=3 if seeds else 0, width=2, edge="#3f2408" if seeds else "#a8acb0")
            c.text(px + 312, py + 242, "good seed" if seeds else "empty seed", 21)
        if seeds:
            pot(two, base)
            plant(two, base, 1.0 if strong else 0.5, GREEN if strong else "#c8c04a", not strong, strong)
            c.text(two, py + 356, "F2", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
