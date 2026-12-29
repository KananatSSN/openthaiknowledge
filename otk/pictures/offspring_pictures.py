"""Shares, tiles, bars, flowers and chromosomes for counting offspring.

Drawn with the illustration kit from ``otk.sets._support.offspring_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

from pathlib import Path

from otk.sets._support.offspring_diagrams import PRIMES, RATIOS, SHARES, TILES, grid_looks

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

GENES = {"A": "#d9484a", "B": "#3f7fd0", "C": "#4a9a4a", "D": "#c98a1a"}


# ---- Q81: share that shows every dominant look --------------------------------
def make_dominant_in_all(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f9faf6")
    for part, (px, py) in zip(spec.parts, corners):
        n, x0, y0 = SHARES[part], px + 96, py + 44
        c.solid(rounded(x0 - 12, y0 - 12, x0 + 306, y0 + 306, 14), "#ffffff", depth=0, shadow=3, width=2.4, edge="#a5b1bd")
        for k in range(256):
            x, y = x0 + 9 + 18.4 * (k % 16), y0 + 9 + 18.4 * (k // 16)
            on = k < n
            c.solid(ellipse(x, y, 7.4, 7.4), "#7a4fc0" if on else "#e4e2ea", depth=2.4 if on else 0, width=1.3, edge="#35205f" if on else "#b9b6c4")
        c.text(px + 482, py + 160, str(n), 44, "#4a2f8a")
        c.line([(px + 434, py + 192), (px + 530, py + 192)], 5, INK)
        c.text(px + 482, py + 226, "256", 44)
    c.solid(ellipse(296, 857, 12, 12), "#7a4fc0", depth=4, width=2, edge="#35205f")
    c.text(620, 857, "shows the dominant look in every trait", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q82: genotypes as tiles --------------------------------------------------------
def make_allele_tiles(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7f9fc")
    for part, (px, py) in zip(spec.parts, corners):
        word = TILES[part]
        for g in range(4):
            x = px + 146 + 114 * g
            c.solid(rounded(x - 48, py + 74, x + 48, py + 336, 26), "#ffffff", depth=5, shadow=3, width=2.4, edge="#a5b1bd")
            for j in range(2):
                letter = word[2 * g + j]
                y, tone = py + 144 + 122 * j, GENES[letter.upper()]
                big = letter.isupper()
                c.solid(rounded(x - 37, y - 48, x + 37, y + 48, 16), tone if big else mix(tone, "#ffffff", 0.72), depth=12, width=2.8, edge=mix(tone, "#1c2430", 0.55))
                c.text(x, y, letter, 56 if big else 52, "#ffffff" if big else mix(tone, "#1c2430", 0.45))
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q83: ratios as bars ---------------------------------------------------------------
def make_ratio_bars(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f9fafb")
    tones = ("#5a62c4", "#3f9fc0", "#4aae7a", "#8fb83a", "#e0b02a", "#e8842e", "#d9504a", "#a04a9a")
    for part, (px, py) in zip(spec.parts, corners):
        values = RATIOS[part]
        x0, x1, base = px + 96, px + 554, py + 336
        step, top = (x1 - x0) / len(values), max(values)
        c.line([(x0, base), (x1, base)], 4.5, INK)
        for k, v in enumerate(values):
            x, h, w = x0 + step * (k + 0.5), 222 * v / top, min(26, step * 0.36)
            c.solid(rounded(x - w, base - h, x + w, base, 5), tones[k], depth=10, shadow=2, width=2.4, edge=mix(tones[k], "#1c2430", 0.55))
            c.text(x, base - h - 23, str(v), 30)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q84: flowers in a grid of sixteen --------------------------------------------------
def _flower(c: Canvas, x: float, y: float, k: float, colour: int, width: int) -> None:
    tone = ("#ffffff", "#f6a8c0", "#d9283f")[colour]
    edge = ("#8a94a0", "#a5405f", "#6a0f1c")[colour]
    half = (6, 12, 19)[width] * k
    for j in range(5):
        c.solid(place(smooth([(4 * k, 0), (17 * k, -half), (32 * k, 0), (17 * k, half)], True), x, y, 72 * j - 90), tone, depth=5 * k, width=2, edge=edge)
    c.solid(ellipse(x, y, 7.5 * k, 7.5 * k), "#f6c83a", depth=3 * k, width=1.8, edge="#7a5a0a")


def make_flower_grids(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef5ea")
    for part, (px, py) in zip(spec.parts, corners):
        for k, (colour, width) in enumerate(grid_looks(part)):
            x, y = px + 142 + 116 * (k % 4), py + 60 + 90 * (k // 4)
            c.solid(rounded(x - 54, y - 41, x + 54, y + 41, 10), "#fbfdf8", depth=0, width=1.8, edge="#a5b99a")
            _flower(c, x, y + 2, 1.08, colour, width)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q85: parents as pairs of chromosomes ---------------------------------------------------
def make_prime_pairs(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8f7fb")
    for part, (px, py) in zip(spec.parts, corners):
        for side in (0, 1):
            x0 = px + 86 + 256 * side
            c.solid(rounded(x0, py + 74, x0 + 212, py + 352, 60), "#fdf3e6" if side else "#e9f2fb", depth=11, shadow=3, width=3, edge="#b98a4a" if side else "#5a84a4")
            for g, letter in enumerate("ABC"):
                for j in range(2):
                    x = x0 + 40 + 62 * g + 27 * j - 8
                    plain = j < PRIMES[part][g][side]
                    tone = GENES[letter]
                    c.solid(rounded(x - 10, py + 114, x + 10, py + 312, 10), "#d3dae2", depth=5, width=2.2, edge="#4a5562")
                    c.solid(ellipse(x, py + 196, 7, 7), "#8a96a4", depth=2, width=1.6)
                    y = py + (150, 250, 280)[g]
                    c.solid(rounded(x - 12, y - 19, x + 12, y + 19, 5), tone if plain else "#ffffff", depth=5 if plain else 0, width=2.4, edge=mix(tone, "#1c2430", 0.5))
                    if not plain:
                        for d in (-9, 1, 11):
                            c.line([(x - 9, y + d + 4), (x + 9, y + d - 5)], 3, tone)
        for s in (-1, 1):
            c.line([(px + 306, py + 213 - 15 * s), (px + 334, py + 213 + 15 * s)], 7, INK)
    for x, letter, words, tx in ((180, "A", "A", 218), (300, "B", "B", 338), (420, "C", "C", 458)):
        c.solid(rounded(x - 13, 841, x + 13, 873, 5), GENES[letter], depth=5, width=2.4, edge=mix(GENES[letter], "#1c2430", 0.5))
        c.text(tx, 857, words, 26)
    c.solid(rounded(587, 841, 613, 873, 5), "#ffffff", depth=0, width=2.4, edge=INK)
    for d in (-9, 1, 11):
        c.line([(591, 857 + d + 4), (609, 857 + d - 5)], 3, INK)
    c.text(790, 857, "other allele (A′ B′ C′)", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)
