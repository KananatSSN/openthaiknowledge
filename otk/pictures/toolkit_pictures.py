"""Dividing plant cells, tRNA, cut DNA, DNA profiles and carriers of genes.

Drawn with the illustration kit from ``otk.sets._support.toolkit_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, rounded, smooth
from .organelle_pictures import BLUE, RED, _double, _spindle
from .process_pictures import _letters, _panels

BASES = {"A": "#4f9a5a", "G": "#e0a02e", "C": "#4f8fd0", "U": "#8c5fc0", "T": "#d9543f"}


# ---- Q21: dividing cells of an onion ----------------------------------------
def _single(c: Canvas, x: float, y: float, long: float, colour: str, side: int) -> None:
    """One chromatid pulled by its centromere towards ``side``."""
    line = smooth([(x - side * long * 0.8, y - long * 0.5), (x - side * long * 0.25, y - long * 0.28), (x, y), (x - side * long * 0.25, y + long * 0.28), (x - side * long * 0.8, y + long * 0.5)])
    c.line(line, 14.6, mix(colour, "#1c2430", 0.5))
    c.tube(line, 11, colour, depth=4)
    c.solid(ellipse(x, y, 7, 7), "#f4e3a0", depth=4, width=1.8)


def make_squash_cells(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    rows = ((-102, 36, RED), (-34, 27, BLUE), (34, 36, BLUE), (102, 27, RED))
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 196
        round_cell = part in ("anaphase1", "metaphase2")
        boxes = [(cx - 114, cx - 4), (cx + 4, cx + 114)] if part == "metaphase2" else [(cx - 218, cx + 218)]
        if part == "metaphase2":
            c.solid(ellipse(cx, cy, 236, 176), "#dfeccb", depth=14, shadow=5, width=3.4, edge="#8aa85a")
            for side in (-1, 1):
                arc = [(cx + side * (6 + 200 * math.sin(math.radians(a))), cy - 154 * math.cos(math.radians(a))) for a in range(0, 181, 6)]
                c.solid(arc, "#fdf6e4", depth=14, width=3.4, edge="#c9883a")
            boxes = [(cx - 200, cx - 6), (cx + 6, cx + 200)]
        elif round_cell:
            c.solid(ellipse(cx, cy, 236, 176), "#dfeccb", depth=14, shadow=5, width=3.4, edge="#8aa85a")
            c.solid(ellipse(cx, cy, 216, 158), "#fdf6e4", depth=16, width=3.4, edge="#c9883a")
        else:
            c.solid(rounded(cx - 232, cy - 166, cx + 232, cy + 166, 22), "#c9dca0", depth=14, shadow=5, width=3.4, edge="#5a7a34")
            c.solid(rounded(cx - 216, cy - 150, cx + 216, cy + 150, 14), "#fdf6e4", depth=10, width=3, edge="#c9883a")
        if part == "metaphase":
            _spindle(c, cx, cy, 186, [cy + dy for dy, _, _ in rows], poles=False)
            for dy, long, colour in rows:
                _double(c, cx, cy + dy, long * 0.86, colour)
        elif part == "anaphase":
            for side in (-1, 1):
                for dy, long, colour in rows:
                    c.line([(cx + side * 194, cy), (cx + side * 118, cy + dy * 0.86)], 2.4, "#9ab0c4")
                    _single(c, cx + side * 118, cy + dy * 0.86, long * 1.7, colour, side)
        elif part == "anaphase1":
            for side, colour, other in ((-1, RED, BLUE), (1, BLUE, RED)):
                for dy, long in ((-48, 48), (56, 32)):
                    c.line([(cx + side * 194, cy), (cx + side * 106, cy + dy)], 2.4, "#9ab0c4")
                    _double(c, cx + side * 106, cy + dy, long, colour, side * 8, other)
        else:
            for (x0, x1), colour, other in zip(boxes, (RED, BLUE), (BLUE, RED)):
                x = (x0 + x1) / 2 + (8 if x0 < cx - 100 else -8)
                _spindle(c, x, cy, 72, (cy - 46, cy + 54), poles=False)
                _double(c, x, cy - 48, 44, colour, 0, other)
                _double(c, x, cy + 58, 29, colour, 0, other)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q22: tRNA --------------------------------------------------------------
def make_codon_partners(spec) -> Path:
    from otk.sets._support.toolkit_diagrams import ANTICODONS
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 306
        body = smooth([(cx - 24, py + 118), (cx - 28, py + 150), (cx - 108, py + 138), (cx - 142, py + 176), (cx - 108, py + 212), (cx - 34, py + 200), (cx - 34, py + 236), (cx - 74, py + 286),
                       (cx + 74, py + 286), (cx + 34, py + 236), (cx + 34, py + 200), (cx + 108, py + 212), (cx + 142, py + 176), (cx + 108, py + 138), (cx + 28, py + 150), (cx + 24, py + 118)], True)
        c.solid(body, "#a9c9e8", depth=22, shadow=5, width=3.2, edge="#33618f")
        c.line([(cx + 12, py + 122), (cx + 12, py + 88)], 9, "#33618f")
        c.solid(ellipse(cx + 12, py + 56, 46, 34), "#e8a03a", depth=20, shadow=4, width=2.8)
        c.text(cx + 12, py + 56, part.capitalize(), 27)
        for k, base in enumerate(ANTICODONS[part]):
            x = cx - 58 + 58 * k
            c.solid(rounded(x - 24, py + 276, x + 24, py + 326, 8), BASES[base], depth=9, shadow=3, width=2.4)
            c.text(x, py + 301, base, 31, "#ffffff")
        c.text(cx - 118, py + 302, "3′", 28)
        c.text(cx + 118, py + 302, "5′", 28)
        c.text(cx, py + 356, "anticodon", 24, "#4a5a69")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q28: cut DNA -----------------------------------------------------------
def make_cut_ends(spec) -> Path:
    from otk.sets._support.toolkit_diagrams import SITES
    c = Canvas(1200, 830)
    corners = _panels(c)
    partner = dict(zip("ACGT", "TGCA"))
    for part, (px, py) in zip(spec.parts, corners):
        site, top_cut, low_cut = SITES[part]
        apart = 0 if low_cut is None else 20
        step, x0 = 44, px + 306 - 2.5 * 44
        for row, letters, cut, dy in ((0, site, top_cut, 156), (1, "".join(partner[b] for b in site), low_cut, 236)):
            y = py + dy
            split = len(site) if cut is None else cut
            gap = 9 if part == "nick" and row == 0 else 0

            def at(k, split=split, gap=gap):
                return x0 + step * k + (-apart - gap if k < split else apart + gap if low_cut is not None or gap else 0)
            for lo, hi in ((0, split), (split, len(site))):
                if lo == hi:
                    continue
                a, b = at(lo) - 21, at(hi - 1) + 21
                if lo == 0:
                    a -= 50
                if hi == len(site):
                    b += 50
                bar = y - 34 if row == 0 else y + 34
                c.line([(a, bar), (b, bar)], 17, "#33618f")
                c.tube([(a, bar), (b, bar)], 12, "#8fb4dc", depth=5)
            for k, base in enumerate(letters):
                c.solid(rounded(at(k) - 18, y - 27, at(k) + 18, y + 27, 7), BASES[base], depth=8, shadow=1.5, width=2.2)
                c.text(at(k), y, base, 29, "#ffffff")
        far = apart + (9 if part == "nick" else 0)
        for x, dy, words in ((x0 - 96 - far, 122, "5′"), (x0 - 96 - apart, 270, "3′"), (x0 + 5 * step + 96 + far, 122, "3′"), (x0 + 5 * step + 96 + apart, 270, "5′")):
            c.text(x, py + dy, words, 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q29: DNA profiles ------------------------------------------------------
def make_profile_gels(spec) -> Path:
    from otk.sets._support.toolkit_diagrams import PROFILES
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        c.solid(rounded(px + 122, py + 50, px + 506, py + 378, 12), "#2f4a72", depth=10, shadow=5, width=3, edge="#16263f")
        for lane, places in enumerate(PROFILES[part]):
            x = px + 220 + 188 * lane
            c.text(x, py + 28, f"sample {lane + 1}", 24)
            c.shape(rounded(x - 52, py + 60, x + 52, py + 72, 3), "#131f33", depth=0)
            for place_ in places:
                for length in place_:
                    y = py + 366 - (length - 4) * 17.2
                    c.shape(rounded(x - 58, y - 8, x + 58, y + 8, 8), "#9fd0f5", depth=0, alpha=0.35)
                    c.shape(rounded(x - 52, y - 4.5, x + 52, y + 4.5, 4), "#f2faff", depth=0)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q30: carriers of genes -------------------------------------------------
def _loop(c: Canvas, x: float, y: float, r: float, gene: tuple[int, int], colour: str = "#5f7fc4") -> None:
    ring = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(0, 361, 4)]
    c.line(ring, r * 0.2 + 4, mix(colour, "#1c2430", 0.5))
    c.tube(ring, r * 0.2, colour, depth=4)
    arc = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(*gene, 4)]
    c.line(arc, r * 0.24 + 4, "#6a1a10")
    c.tube(arc, r * 0.24, "#d9543f", depth=5)


def make_gene_carriers(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 200
        if part == "virus":                                # a many-sided coat with fibres
            for k in range(6):
                a = math.radians(60 * k - 90)
                tip = (cx + 160 * math.cos(a), cy + 160 * math.sin(a))
                c.line([(cx + 112 * math.cos(a), cy + 112 * math.sin(a)), tip], 7, "#5f4a94")
                c.solid(ellipse(*tip, 12, 12), "#b9a5dc", depth=7, width=2.2, edge="#5f4a94")
            corner = [(cx + 122 * math.cos(math.radians(60 * k - 90)), cy + 122 * math.sin(math.radians(60 * k - 90))) for k in range(6)]
            c.solid(corner, "#c9b8e8", depth=26, shadow=6, width=4, edge="#5f4a94")
            inner = [(cx + 70 * math.cos(math.radians(120 * k - 90)), cy + 70 * math.sin(math.radians(120 * k - 90))) for k in range(3)]
            for k in range(3):
                c.line([inner[k], inner[(k + 1) % 3]], 3, "#7f6ab4")
                for j in (2 * k - 1, 2 * k, 2 * k + 1):
                    c.line([inner[k], corner[j % 6]], 3, "#7f6ab4")
            c.line(smooth([(cx - 34, cy + 12), (cx - 14, cy - 14), (cx + 8, cy + 14), (cx + 32, cy - 8)]), 11, "#6a1a10")
            c.tube(smooth([(cx - 34, cy + 12), (cx - 14, cy - 14), (cx + 8, cy + 14), (cx + 32, cy - 8)]), 7, "#d9543f", depth=3)
        elif part == "plasmid":
            _loop(c, cx, cy, 116, (-70, 11))
            for a in (-72, 10):                            # where it was cut and joined
                t = math.radians(a)
                c.line([(cx + 98 * math.cos(t), cy + 98 * math.sin(t)), (cx + 134 * math.cos(t), cy + 134 * math.sin(t))], 5, INK)
        elif part == "crown_gall":
            for k in range(5):
                x = cx + 196
                y = cy - 40 + 20 * k
                c.line(smooth([(x, y), (x + 20, y - 12 + 4 * k), (x + 36, y + 10), (x + 54, y - 4 + 5 * k)]), 4.4, "#7a6a3a")
            c.solid(rounded(cx - 210, cy - 100, cx + 206, cy + 100, 98), "#d9b46a", depth=22, shadow=6, width=3.6, edge="#7a5a1c")
            c.solid(rounded(cx - 194, cy - 84, cx + 190, cy + 84, 83), "#fbf1d6", depth=10, width=2.6, edge="#b98a3a")
            line = [(cx - 78 + (76 + 15 * math.sin(5 * t)) * math.cos(t), cy + (44 + 9 * math.cos(6 * t)) * math.sin(t)) for t in (math.tau * k / 90 for k in range(91))]
            c.line(line, 7, "#8a97a5")
            _loop(c, cx + 104, cy, 48, (-80, 21))
        else:                                              # a ball of two lipid layers
            for r, turn in ((146, 0), (92, 1)):
                count = 34 if r > 100 else 21
                for k in range(count):
                    a = math.tau * k / count
                    for d in (-0.035, 0.035):
                        reach = -24 if turn == 0 else 24
                        c.line([(cx + r * math.cos(a + d), cy + r * math.sin(a + d)), (cx + (r + reach) * math.cos(a + d), cy + (r + reach) * math.sin(a + d))], 3, "#c9a15a")
                    c.solid(ellipse(cx + r * math.cos(a), cy + r * math.sin(a), 12, 12), "#e88a4a", depth=7, shadow=1.5, width=1.8)
            _loop(c, cx, cy, 45, (-80, 21))
    c.line([(420, 857), (470, 857)], 15, "#6a1a10")
    c.tube([(420, 857), (470, 857)], 11, "#d9543f", depth=5)
    c.text(652, 857, "gene to be carried", 27)
    _letters(c, corners)
    return c.save(spec.asset_id)
