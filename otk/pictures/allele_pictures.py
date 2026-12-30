"""Blood alleles, flowers of mixed parents, tall and short plants, viruses and shifting alleles.

Drawn with the illustration kit from ``otk.sets._support.allele_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.allele_diagrams import BLOOD, FLOWERS, YOUNG

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

LEAF, LEAF_EDGE = "#6ab04a", "#235a1f"
TONES = {"red": "#d9343a", "white": "#fbfbf6", "pink": "#f59ab4", "purple": "#9a4ac0"}


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _flower(c, x, y, k, look):
    """A five-petalled flower; ``look`` may name two colours in patches."""
    patchy = "patches" in look
    tone = TONES["white" if patchy else look]
    edge = "#8a5a5a" if tone == TONES["white"] else _dark(tone)
    for a in range(-90, 270, 72):
        petal = smooth([(8, 0), (30, -29), (62, -23), (70, 0), (62, 23), (30, 29)], True)
        c.solid(place(petal, x, y, a, k), tone, depth=10 * k, shadow=2, width=2.6, edge=edge)
        if patchy:
            c.solid(place(smooth([(14, 0), (30, -24), (52, -20), (50, -3), (32, 3)], True), x, y, a, k), TONES["red"], depth=4 * k, width=1, edge=TONES["red"])
            c.solid(place(ellipse(57, 12, 7, 6), x, y, a, k), TONES["red"], depth=2 * k, width=1, edge=TONES["red"])
    c.solid(ellipse(x, y, 17 * k, 17 * k), "#f6cc3a", depth=6 * k, width=2.4, edge="#7a5208")
    for j in range(6):
        t = math.tau * j / 6
        c.solid(ellipse(x + 9 * k * math.cos(t), y + 9 * k * math.sin(t), 2.6 * k, 2.6 * k), "#a5700a", depth=0, width=0.6, edge="#a5700a")


# ---- Q86: a pair of chromosomes with blood-group alleles ----------------------------------------
def make_abo_allele_pairs(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fcf7f6")
    looks = {"A": ("#d9582a", "Iᴬ"), "B": ("#3f7fd0", "Iᴮ"), "i": ("#8a94a0", "i")}
    for part, (px, py) in zip(spec.parts, corners):
        for s, gene in zip((-1, 1), BLOOD[part]):
            x = px + 318 + 62 * s
            tone, name = looks[gene]
            for top, low in ((44, 146), (146, 366)):
                c.solid(rounded(x - 27, py + top, x + 27, py + low, 27), "#e6dcee", depth=12, shadow=3, width=3.2, edge="#5a4a6a")
            for y0, y1 in ((76, 90), (112, 120), (182, 196), (222, 230), (330, 340)):
                c.solid([(x - 25, py + y0), (x + 25, py + y0), (x + 25, py + y1), (x - 25, py + y1)], "#b8a4c8", depth=0, width=0.6, edge="#b8a4c8")
            c.solid([(x - 27, py + 256), (x + 27, py + 256), (x + 27, py + 300), (x - 27, py + 300)], tone, depth=6, width=3, edge=_dark(tone))
            c.line([(x + 30 * s, py + 278), (x + 64 * s, py + 278)], 3.4, INK)
            if gene == "i":
                c.text(x + 92 * s, py + 278, "i", 46)
            else:
                c.text(x + (84 if s > 0 else -106), py + 284, "I", 46)
                c.text(x + (106 if s > 0 else -84), py + 262, gene, 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q87: flowers of mixed parents --------------------------------------------------------------------
def make_four_mixed_offspring(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f5faf4")
    for part, (px, py) in zip(spec.parts, corners):
        one, other, young = FLOWERS[part]
        cx = px + 318
        for x, look in ((px + 178, one), (px + 458, other)):
            _flower(c, x, py + 108, 0.94, look)
        for s in (-1, 1):
            c.line([(cx - 16, py + 108 - 16 * s), (cx + 16, py + 108 + 16 * s)], 8, INK)
        c.arrow([(cx, py + 150), (cx, py + 206)], 8, INK, 25)
        c.line(smooth([(cx, py + 300), (cx + 6, py + 344), (cx - 2, py + 376)]), 9, LEAF_EDGE)
        for a in (24, 156):
            c.solid(place(smooth([(0, 0), (34, -15), (82, 0), (34, 15)], True), cx, py + 346, a - 40 if a < 90 else a + 40), LEAF, depth=6, shadow=1, width=2.4, edge=LEAF_EDGE)
        _flower(c, cx, py + 288, 1.0, young)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q88: tall or short, red, pink or white --------------------------------------------------------------
def make_tall_pink_offspring(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef6fb")
    for part, (px, py) in zip(spec.parts, corners):
        height, look = YOUNG[part]
        cx, ground = px + 318, py + 346
        c.solid(rounded(px + 4, ground, px + 572, py + 388, 14), "#a87c50", depth=0, width=1.6, edge="#6a4a28")
        top = py + (96 if height == "tall" else 246)
        stem = smooth([(cx, ground + 6), (cx + 6, (ground + top) / 2), (cx, top)])
        c.line(stem, 15, LEAF_EDGE)
        c.line(stem, 9, LEAF)
        for k, y in enumerate((ground - 26, ground - 52, ground - 104, ground - 132, ground - 182)[: 5 if height == "tall" else 2]):
            c.solid(place(smooth([(0, 0), (36, -20), (98, 0), (36, 20)], True), cx, y, -18 if k % 2 else 198), LEAF, depth=8, shadow=1, width=2.8, edge=LEAF_EDGE)
        _flower(c, cx, top, 0.86, look)
        c.line([(px + 112, ground), (px + 112, py + 60)], 5, "#8a94a0")
        for k in range(6):
            c.line([(px + 112, ground - 54 * k), (px + 130, ground - 54 * k)], 4, "#8a94a0")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q89: four viruses ----------------------------------------------------------------------------------------
def make_four_virus_kinds(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7f9fc")
    rna, dna = "#e0702a", "#2f6ac0"

    def strand(pts, wide=7):
        c.line(pts, wide + 5, _dark(rna))
        c.line(pts, wide, rna)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 204
        if part in ("corona", "flu", "hiv"):
            coat, spike = {"corona": ("#d9c4e8", "#c0384a"), "flu": ("#cfe4c4", "#3f8a6a"), "hiv": ("#f4dcb8", "#8a5ac0")}[part]
            count = {"corona": 18, "flu": 26, "hiv": 14}[part]
            for k in range(count):
                a = 360 * k / count
                if part == "corona":
                    c.line(place([(124, 0), (150, 0)], cx, cy, a), 7, _dark(spike))
                    c.solid(place(smooth([(146, -8), (166, -17), (172, 0), (166, 17), (146, 8)], True), cx, cy, a), spike, depth=6, shadow=1, width=2.4, edge=_dark(spike))
                elif part == "flu":
                    tone = spike if k % 3 else "#e0a02a"
                    c.solid(place(rounded(124, -5, 160, 5, 4), cx, cy, a), tone, depth=3, width=2, edge=_dark(tone))
                else:
                    c.line(place([(124, 0), (144, 0)], cx, cy, a), 8, _dark(spike))
                    c.solid(place(ellipse(152, 0, 13, 13), cx, cy, a), spike, depth=5, shadow=1, width=2.4, edge=_dark(spike))
            c.solid(ellipse(cx, cy, 130, 130), coat, depth=17, shadow=5, width=3.6, edge=_dark(coat))
            c.solid(ellipse(cx, cy, 110, 110), "#fdfcfa", depth=5, width=2.4, edge=_dark(coat))
            if part == "corona":
                strand(smooth([(cx - 78, cy - 26), (cx - 46, cy - 66), (cx - 20, cy - 26), (cx + 8, cy - 70), (cx + 36, cy - 28), (cx + 70, cy - 48), (cx + 74, cy + 2), (cx + 32, cy + 8), (cx, cy + 20), (cx - 38, cy + 6), (cx - 76, cy + 26), (cx - 42, cy + 60), (cx - 6, cy + 48), (cx + 26, cy + 76), (cx + 62, cy + 42)]))
            elif part == "flu":
                for k in range(8):
                    x = cx - 70 + 20 * k
                    tall = 74 - 2.3 * (k - 3.5) ** 2
                    strand(smooth([(x - 3, cy - tall), (x + 5, cy - tall * 0.4), (x - 5, cy + tall * 0.2), (x + 4, cy + tall * 0.65), (x, cy + tall)]), 5)
            else:
                c.solid(smooth([(cx - 66, cy - 78), (cx - 20, cy - 92), (cx + 28, cy - 80), (cx + 46, cy - 30), (cx + 26, cy + 78), (cx - 4, cy + 90), (cx - 34, cy + 78), (cx - 74, cy - 30)], True), "#c8d8ea", depth=11, shadow=1, width=3, edge="#3a5a7a")
                for x in (-34, 6):
                    strand(smooth([(cx + x, cy - 62), (cx + x + 12, cy - 34), (cx + x - 4, cy - 6), (cx + x + 8, cy + 22), (cx + x * 0.5, cy + 54)]), 6)
                for a, b in ((-18, -46), (-12, 40)):
                    c.solid(ellipse(cx + a, cy + b, 14, 12), "#4aa86a", depth=5, width=2.4, edge="#164a2a")
        else:
            head = [(cx, py + 26), (cx + 66, py + 62), (cx + 66, py + 134), (cx, py + 170), (cx - 66, py + 134), (cx - 66, py + 62)]
            for s in (-1, 1):
                for a, b, d, e in ((60, 240, 104, 356), (90, 226, 154, 346)):
                    c.line([(cx + s * 12, py + 296), (cx + s * a, py + b), (cx + s * d, py + e)], 8, "#3a5a7a")
            c.solid(rounded(cx - 19, py + 164, cx + 19, py + 300, 6), "#b8cce0", depth=9, width=3, edge="#3a5a7a")
            for k in range(7):
                c.line([(cx - 18, py + 184 + 16 * k), (cx + 18, py + 184 + 16 * k)], 2.6, "#5a7a9a")
            c.solid(rounded(cx - 40, py + 294, cx + 40, py + 314, 7), "#8aa8c8", depth=6, width=3, edge="#3a5a7a")
            c.solid(head, "#dce8f4", depth=14, shadow=5, width=3.6, edge="#3a5a7a")
            for shift in (0, math.pi):
                pts = [(cx - 45 + 90 * k / 48, py + 98 + 25 * math.sin(k * 0.52 + shift)) for k in range(49)]
                c.line(pts, 8, _dark(dna))
                c.line(pts, 5, dna if shift else "#7ab0f0")
    c.line([(150, 857), (210, 857)], 10, _dark(rna))
    c.line([(150, 857), (210, 857)], 6, rna)
    c.text(252, 857, "RNA", 25)
    for y, tone in ((852, "#7ab0f0"), (863, dna)):
        c.line([(420, y), (480, y)], 7, _dark(dna))
        c.line([(420, y), (480, y)], 4, tone)
    c.text(524, 857, "DNA", 25)
    c.solid(ellipse(704, 857, 14, 12), "#4aa86a", depth=5, width=2.4, edge="#164a2a")
    c.text(906, 857, "enzyme that makes DNA", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q90: beetles whose alleles shift -------------------------------------------------------------------------
def make_four_ways_alleles_shift(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#e8f2d8")
    green, brown = "#5aa84a", "#b0683a"

    def beetle(x, y, tone, a=-90, k=1.0):
        edge = _dark(tone)
        for s in (-1, 1):
            for u in (-14, 0, 14):
                c.line(place([(u, 15 * s), (u + 4, 30 * s)], x, y, a, k), 3, "#2a2018")
        c.solid(place(ellipse(0, 0, 30, 20), x, y, a, k), tone, depth=10 * k, shadow=2, width=2.6, edge=edge)
        c.solid(place(ellipse(29, 0, 11, 13), x, y, a, k), "#3a2c20", depth=4 * k, width=2, edge="#1a120a")
        c.line(place([(-28, 0), (20, 0)], x, y, a, k), 2.4, edge)
    for part, (px, py) in zip(spec.parts, corners):
        if part == "river":
            bank = smooth([(px + 276, py + 4), (px + 300, py + 120), (px + 262, py + 230), (px + 290, py + 388)])
            far = smooth([(px + 372, py + 388), (px + 344, py + 230), (px + 382, py + 120), (px + 358, py + 4)])
            c.solid([*bank, *far], "#6ab4e4", depth=0, width=3, edge="#2f6a9a")
            for y in (70, 150, 232, 318):
                c.line(smooth([(px + 290, py + y), (px + 308, py + y - 8), (px + 326, py + y), (px + 346, py + y - 8)]), 3.4, "#d8eefa")
            for x, y, tone, a in ((116, 130, green, -60), (206, 108, green, -100), (148, 220, green, -80), (228, 262, brown, -120), (122, 316, green, -70), (218, 344, green, -95)):
                beetle(px + x, py + y, tone, a)
            for x, y, tone, a in ((436, 84, brown, -80), (520, 122, brown, -110), (450, 188, brown, -70), (524, 232, green, -95), (436, 294, brown, -100), (520, 334, brown, -75)):
                beetle(px + x, py + y, tone, a)
        elif part == "bird":
            for x, y, tone, a in ((124, 210, green, -70), (216, 262, green, -100), (128, 320, green, -80), (306, 330, green, -60), (400, 338, brown, -95), (506, 320, green, -110), (220, 346, green, -88)):
                beetle(px + x, py + y, tone, a)
            bx, by = px + 392, py + 132
            c.solid([(bx + 84, by - 16), (bx + 158, by - 46), (bx + 166, by - 16), (bx + 92, by + 18)], "#3a5a8a", depth=7, width=2.8, edge="#1a2a44")
            c.solid(ellipse(bx + 28, by, 80, 47, -10), "#5a86c0", depth=20, shadow=4, width=3.2, edge="#1a2a44")
            c.solid(smooth([(bx + 8, by - 18), (bx + 70, by - 30), (bx + 116, by - 6), (bx + 62, by + 20)], True), "#3a5a8a", depth=9, width=2.6, edge="#1a2a44")
            c.solid(ellipse(bx - 58, by - 22, 34, 31), "#5a86c0", depth=12, width=3, edge="#1a2a44")
            c.solid(ellipse(bx - 68, by - 29, 6, 6), INK, depth=0, width=2, edge="#ffffff")
            c.solid([(bx - 86, by - 28), (bx - 132, by - 6), (bx - 86, by - 6)], "#f0a82a", depth=3, width=2.4, edge="#7a4a08")
            beetle(bx - 142, by + 6, brown, -40, 0.86)
            for x in (20, 46):
                c.line([(bx + x, by + 42), (bx + x - 3, by + 84)], 6, "#c8781a")
        elif part == "newcomer":
            for x, y, a in ((126, 150, -80), (220, 112, -100), (150, 246, -70), (238, 208, -95), (126, 334, -88), (232, 312, -60)):
                beetle(px + x, py + y, green, a)
            for x, y in ((478, 118), (522, 204), (470, 290)):
                beetle(px + x, py + y, brown, 180)
            for y in (118, 204, 290):
                c.arrow([(px + 418, py + y), (px + 318, py + y)], 8, INK, 26)
        else:
            c.solid(smooth([(px + 84, py + 104), (px + 160, py + 50), (px + 300, py + 44), (px + 396, py + 130), (px + 370, py + 256), (px + 250, py + 352), (px + 110, py + 344), (px + 66, py + 230)], True), "#c86a3a", depth=12, width=3, edge="#5a2408")
            for x, y, r in ((146, 176, 31), (258, 122, 27), (188, 292, 33), (310, 224, 23)):
                flame = [(0, 1), (-0.75, 0.45), (-0.55, -0.3), (-0.2, 0.05), (0.05, -1.25), (0.4, -0.15), (0.75, -0.35), (0.72, 0.5)]
                c.solid(smooth([(px + x + r * 1.3 * a, py + y + r * 1.3 * b) for a, b in flame], True), "#f0801a", depth=6, shadow=1, width=2.6, edge="#7a2a04")
                c.solid(smooth([(px + x + r * 0.62 * a, py + y + 12 + r * 0.62 * b) for a, b in flame], True), "#fbd84a", depth=2, width=1, edge="#fbd84a")
            for x, y, tone, a in ((466, 92, brown, -80), (518, 196, brown, -110), (458, 300, green, -70)):
                beetle(px + x, py + y, tone, a)
    _letters(c, corners)
    return c.save(spec.asset_id)
