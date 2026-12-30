"""Counts from crosses, chromosomes parting, pea crosses, paired coins and two-trait counts.

Drawn with the illustration kit from ``otk.sets._support.mosaic_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.mosaic_diagrams import COINS, COUNTS, CROSSES, TRAITS

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

PURPLE, PINK, WHITE = "#9a4ac0", "#f29ac0", "#fbfbf6"


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _pea_flower(c, x, y, k, tone):
    """A pea flower from the front: banner, two wings and a keel."""
    edge = _dark(tone) if tone != WHITE else "#7a8478"
    c.solid(place(smooth([(0, 26), (-40, 8), (-46, -26), (-20, -44), (0, -34), (20, -44), (46, -26), (40, 8)], True), x, y, 0, k), tone, depth=12 * k, shadow=2, width=2.6, edge=edge)
    c.line(place([(0, -30), (0, 0)], x, y, 0, k), 2, mix(tone, "#1c2430", 0.3))
    for s in (-1, 1):
        c.solid(place(smooth([(0, -8), (s * 24, 2), (s * 22, 26), (s * 4, 34)], True), x, y, 0, k), mix(tone, "#ffffff", 0.3), depth=6 * k, shadow=1, width=2.2, edge=edge)
    c.solid(place(smooth([(-7, 6), (7, 6), (9, 30), (0, 38), (-9, 30)], True), x, y, 0, k), mix(tone, "#ffffff", 0.6), depth=4 * k, width=2, edge=edge)


# ---- Q81: flowers counted in four crosses -----------------------------------------------------
def make_four_cross_counts(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6f8f4")
    for part, (px, py) in zip(spec.parts, corners):
        base = py + 284
        for n in (100, 200, 300, 400):
            y = base - 0.46 * n
            c.line([(px + 128, y), (px + 550, y)], 1.6, "#dfe5da")
            c.text(px + 92, y, str(n), 23)
        for k, (n, tone) in enumerate(zip(COUNTS[part], (PURPLE, PINK, WHITE))):
            x = px + 204 + 136 * k
            if n:
                c.solid([(x - 37, base - 0.46 * n), (x + 37, base - 0.46 * n), (x + 37, base), (x - 37, base)], tone, depth=9, shadow=2, width=2.8, edge=_dark(tone) if tone != WHITE else "#7a8478")
            else:
                c.text(x, base - 20, "0", 25)
            _pea_flower(c, x, py + 336, 0.82, tone)
        c.arrow([(px + 128, base + 2), (px + 128, py + 46)], 4, INK, 16)
        c.line([(px + 126, base), (px + 550, base)], 4, INK)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q82: what parts in a dividing cell ----------------------------------------------------------
def make_four_partings(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7f8fb")
    red, blue = "#d9484a", "#3f7fd0"

    def rod(x, y, tone, long, tilt=0.0, bend=0.0):
        pts = place(smooth([(-long, bend), (0, 0), (long, bend)]), x, y, tilt)
        c.line(pts, 17, _dark(tone))
        c.line(pts, 11, tone)

    def double(x, y, tone, long, tilt=90.0):
        """A chromosome of two halves, tied in the middle."""
        for s in (-1, 1):
            pts = place(smooth([(-long, 13 * s), (0, 4 * s), (long, 13 * s)]), x, y, tilt)
            c.line(pts, 16, _dark(tone))
            c.line(pts, 10, tone)
        c.solid(ellipse(x, y, 8, 8), "#f6e05a", depth=2, width=2, edge="#5a4a08")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 200
        c.solid(ellipse(cx, cy, 232, 152), "#eef4e4", depth=17, shadow=5, width=3.6, edge="#5a7a4a")
        for k in range(-3, 4):
            c.line(smooth([(cx - 200, cy), (cx - 90, cy + 29 * k), (cx + 90, cy + 29 * k), (cx + 200, cy)]), 1.8, "#b4c0ae")
        for s in (-1, 1):
            c.solid(ellipse(cx + 200 * s, cy, 8, 13), "#7a9a6a", depth=3, width=2, edge="#3a5a2a")
        if part == "homologs":
            for s, long_tone, short_tone in ((-1, red, blue), (1, blue, red)):
                double(cx + 112 * s, cy - 42, long_tone, 43)
                double(cx + 112 * s, cy + 50, short_tone, 25)
        elif part == "pairing":
            for s, tone in ((-1, red), (1, blue)):
                double(cx + 23 * s, cy - 42, tone, 43)
                double(cx + 23 * s, cy + 50, tone, 25)
        elif part == "sisters":
            for s in (-1, 1):
                rod(cx + 106 * s, cy - 36, red, 40, 90, 15 * s)
                rod(cx + 106 * s, cy + 50, blue, 23, 90, 9 * s)
        else:
            for s in (-1, 1):
                for y, tone, long in ((-92, red, 26), (-16, blue, 26), (48, red, 14), (100, blue, 14)):
                    rod(cx + 104 * s, cy + y, tone, long, 90, 11 * s)
    for x, tone, name in ((250, red, "from the mother"), (700, blue, "from the father")):
        c.solid(rounded(x, 847, x + 64, 867, 10), tone, depth=5, width=2.2, edge=_dark(tone))
        c.text(x + 190, 857, name, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q83: crosses between pea plants ----------------------------------------------------------------
def make_four_pea_crosses(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f5f9f3")
    look = lambda genes: PURPLE if "P" in genes else WHITE
    for part, (px, py) in zip(spec.parts, corners):
        one, other, same = CROSSES[part]
        cx = px + 318

        def plant(x, genes):
            stem = smooth([(x, py + 362), (x + 7, py + 280), (x - 4, py + 190)])
            c.line(stem, 11, "#235a1f")
            c.line(stem, 6, "#6ab04a")
            for y, a in ((324, -22), (306, 202), (258, -26), (242, 206)):
                c.solid(place(smooth([(0, 0), (24, -17), (62, 0), (24, 17)], True), x + 2, py + y, a), "#6ab04a", depth=7, shadow=1, width=2.6, edge="#235a1f")
            _pea_flower(c, x - 4, py + 160, 1.16, look(genes))
            c.text(x + 88, py + 160, genes, 33)
        if same:
            plant(cx - 20, one)
            loop = [(cx - 24 + 74 * math.cos(math.radians(t)), py + 112 + 56 * math.sin(math.radians(t))) for t in range(148, 400, 12)]
            c.arrow(loop, 7, "#d98a1a", 25)
        else:
            plant(px + 180, one)
            plant(px + 440, other)
            c.arrow(smooth([(px + 194, py + 98), (px + 304, py + 52), (px + 420, py + 96)]), 7, "#d98a1a", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q84: two kinds of coin thrown together --------------------------------------------------------------
def make_coins_in_pairs(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f4f7f6")
    for part, (px, py) in zip(spec.parts, corners):
        small, big = COINS[part]
        for side, x, y, r, tone in ((small[0], 172, 128, 53, "#c8ced4"), (small[1], 172, 278, 53, "#c8ced4"), (big[0], 412, 116, 81, "#e2b04a"), (big[1], 412, 290, 81, "#e2b04a")):
            x, y = px + x, py + y
            edge = _dark(tone)
            c.solid(ellipse(x, y, r, r), tone, depth=r * 0.2, shadow=5, width=3.4, edge=edge)
            for k in range(48):
                a = math.tau * k / 48
                c.line([(x + (r - 7) * math.cos(a), y + (r - 7) * math.sin(a)), (x + (r - 2.6) * math.cos(a), y + (r - 2.6) * math.sin(a))], 1.8, edge)
            c.solid(ellipse(x, y, r * 0.78, r * 0.78), mix(tone, "#ffffff", 0.45 if side == "H" else 0.12), depth=4, width=2.4, edge=edge)
            c.text(x, y, side, 50 if r > 60 else 38)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q85: peas counted for two traits -----------------------------------------------------------------------
def make_two_trait_counts(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f8f3")
    kinds = (("#f2cc3a", True), ("#f2cc3a", False), ("#7ab84a", True), ("#7ab84a", False))
    for part, (px, py) in zip(spec.parts, corners):
        base = py + 292
        for n in (400, 800, 1200):
            y = base - 0.155 * n
            c.line([(px + 132, y), (px + 556, y)], 1.6, "#e2e2d8")
            c.text(px + 92, y, str(n), 23)
        for k, (n, (tone, plump)) in enumerate(zip(TRAITS[part], kinds)):
            x = px + 190 + 104 * k
            edge = _dark(tone)
            if n:
                c.solid([(x - 33, base - 0.155 * n), (x + 33, base - 0.155 * n), (x + 33, base), (x - 33, base)], tone, depth=8, shadow=2, width=2.8, edge=edge)
                c.text(x, base - 0.155 * n - 18, str(n), 21)
            else:
                c.text(x, base - 18, "0", 21)
            if plump:
                c.solid(ellipse(x, py + 338, 27, 27), tone, depth=13, shadow=2, width=2.8, edge=edge)
                c.solid(ellipse(x - 9, py + 329, 6, 5), "#ffffff", depth=0, width=0.5, edge="#ffffff")
            else:
                ring = [math.tau * j / 40 for j in range(40)]
                c.solid(smooth([(x + 26 * (1 + 0.12 * math.sin(6 * t)) * math.cos(t), py + 338 + 25 * (1 + 0.12 * math.sin(6 * t)) * math.sin(t)) for t in ring], True, 2), tone, depth=9, shadow=2, width=2.8, edge=edge)
                for j in range(6):
                    t = math.tau * (j + 0.75) / 6
                    c.line([(x + r * math.cos(t + 0.02 * r), py + 338 + r * math.sin(t + 0.02 * r)) for r in (6, 13, 21)], 2.6, edge)
        c.arrow([(px + 132, base + 2), (px + 132, py + 40)], 4, INK, 16)
        c.line([(px + 130, base), (px + 556, base)], 4, INK)
    _letters(c, corners)
    return c.save(spec.asset_id)
