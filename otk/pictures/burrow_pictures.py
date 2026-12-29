"""Blood families, rabbit litters, rules of dominance, Darwin's points and pools of alleles.

Drawn with the illustration kit from ``otk.sets._support.burrow_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.burrow_diagrams import FAMILIES, LITTERS, POOLS

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

GROUPS = {"A": "#f0a0a4", "B": "#9fc0f0", "AB": "#c8a8e8", "O": "#f3efe2"}


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.62)


# ---- Q86: families with blood groups ------------------------------------------------
def _person(c: Canvas, x: float, y: float, man: bool, group: str) -> None:
    shape = rounded(x - 28, y - 28, x + 28, y + 28, 5) if man else ellipse(x, y, 30, 30)
    c.solid(shape, GROUPS[group], depth=9, shadow=2, width=3.2, edge=INK)
    c.text(x, y, group, 29)


def make_blood_family_trees(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fbf9f6")
    for part, (px, py) in zip(spec.parts, corners):
        old, couple, young = FAMILIES[part]
        xs, y1, y2, y3 = (px + 126, px + 232, px + 402, px + 508), py + 78, py + 196, py + 320
        mids = (px + 179, px + 455)
        for k in (0, 2):
            c.line([(xs[k], y1), (xs[k + 1], y1)], 4, INK)
        for x in mids:
            c.line([(x, y1), (x, y2)], 4, INK)
        c.line([(mids[0], y2), (mids[1], y2)], 4, INK)
        spots = [px + 317 + 98 * (k - (len(young) - 1) / 2) for k in range(len(young))]
        c.line([(px + 317, y2), (px + 317, y2 + 62)], 4, INK)
        c.line([(spots[0], y2 + 62), (spots[-1], y2 + 62)], 4, INK)
        for x in spots:
            c.line([(x, y2 + 62), (x, y3)], 4, INK)
        for k, x in enumerate(xs):
            _person(c, x, y1, k % 2 == 0, old[k])
        for k, x in enumerate(mids):
            _person(c, x, y2, k == 0, couple[k])
        for k, x in enumerate(spots):
            _person(c, x, y3, k % 2 == 0, young[k])
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q87: litters of rabbits ------------------------------------------------------------
def _rabbit(c: Canvas, x: float, y: float, k: float, coat: str) -> None:
    fur, tips = {"full": ("#8a5a34", "#8a5a34"), "chinchilla": ("#aab2bc", "#aab2bc"), "himalayan": ("#fdfbf6", "#4a3a34"), "albino": ("#fdfbf6", "#fdfbf6")}[coat]
    edge = "#3f2814" if coat == "full" else "#4a5260" if coat == "chinchilla" else "#7a7468"
    at = lambda pts: [(x + k * a, y + k * b) for a, b in pts]
    c.solid(at(ellipse(68, 26, 17, 17)), mix(fur, "#ffffff", 0.5), depth=5 * k, width=2.4, edge=edge)
    c.solid(at(smooth([(-34, 8), (0, -26), (44, -18), (72, 18), (62, 52), (0, 56), (-36, 42)], True)), fur, depth=19 * k, shadow=2, width=2.8, edge=edge)
    c.solid(at(smooth([(16, 22), (46, 8), (64, 34), (50, 56), (12, 56)], True)), mix(fur, "#1c2430", 0.06), depth=8 * k, width=2.2, edge=edge)
    for a, b in ((-24, 54), (34, 56)):
        c.solid(at(ellipse(a, b, 20, 9)), tips, depth=4 * k, width=2.2, edge=edge if tips == fur else "#1f1814")
    for a, turn in ((-34, -8), (-52, -24)):
        c.solid(place(smooth([(0, 4), (-11, -28), (-6, -66), (6, -66), (12, -28)], True), x + k * a, y - k * 30, turn, k), tips, depth=6 * k, width=2.4, edge=edge if tips == fur else "#1f1814")
        c.solid(place(smooth([(0, -8), (-5, -30), (0, -56), (6, -30)], True), x + k * a, y - k * 30, turn, k), "#f0b0b0", depth=1, width=1, edge="#c98a8a")
    c.solid(at(ellipse(-46, -8, 34, 29)), fur, depth=12 * k, width=2.8, edge=edge)
    if coat == "himalayan":
        c.solid(at(ellipse(-68, 0, 13, 12)), tips, depth=3 * k, width=1.6, edge="#1f1814")
    c.solid(at(ellipse(-52, -15, 6.4, 6.4)), "#e0304a" if coat in ("albino", "himalayan") else INK, depth=1, width=1.4, edge="#5a1420" if coat in ("albino", "himalayan") else INK)
    c.solid(at(ellipse(-79, -3, 4.4, 3.6)), "#e88a94", depth=1, width=1.2)


def make_litter_colours(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef6ea")
    for part, (px, py) in zip(spec.parts, corners):
        _rabbit(c, px + 204, py + 116, 0.98, "full")
        _rabbit(c, px + 460, py + 116, 0.98, "himalayan")
        for s in (-1, 1):
            c.line([(px + 308, py + 122 - 15 * s), (px + 336, py + 122 + 15 * s)], 7, INK)
        c.arrow([(px + 322, py + 176), (px + 322, py + 222)], 7, INK, 23)
        c.solid(rounded(px + 74, py + 238, px + 562, py + 372, 40), "#f0dfb4", depth=8, width=2.6, edge="#a58a4a")
        for k, coat in enumerate(LITTERS[part]):
            _rabbit(c, px + 146 + 118 * k, py + 318, 0.62, coat)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q88: rules of dominance ----------------------------------------------------------------
def _bloom(c: Canvas, x: float, y: float, r: float, tone: str, patch: str | None = None) -> None:
    edge = "#8a94a0" if tone == "#ffffff" else _dark(tone)
    c.line(smooth([(x, y + r * 0.4), (x + 5, y + r * 1.2), (x, y + r * 1.95)]), 9, "#2f5a1f")
    c.line(smooth([(x, y + r * 0.4), (x + 5, y + r * 1.2), (x, y + r * 1.95)]), 5, "#6fb04a")
    for s in (-1, 1):
        c.solid(place(smooth([(0, 0), (14, -9), (36, 0), (14, 9)], True), x + 2, y + r * 1.5, -28 if s > 0 else 208, r / 48), "#6fb04a", depth=5, width=2.2, edge="#2f5a1f")
    for j in range(6):
        petal = smooth([(r * 0.12, 0), (r * 0.52, -r * 0.36), (r, -r * 0.1), (r, r * 0.1), (r * 0.52, r * 0.36)], True)
        c.solid(place(petal, x, y, 60 * j - 90), tone, depth=r * 0.2, width=2.4, edge=edge)
        if patch:
            for a, b, q in ((0.52, -0.12, 0.16), (0.8, 0.06, 0.12)):
                c.solid(place(ellipse(r * a, r * b, r * q, r * q * 0.8), x, y, 60 * j - 90), patch, depth=0, width=1, edge=patch)
    c.solid(ellipse(x, y, r * 0.23, r * 0.23), "#f6c83a", depth=5, width=2.2, edge="#7a5a0a")


def make_three_rules(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f4f8f0")
    red, pink, white = "#d9384a", "#f6a4ba", "#ffffff"
    for part, (px, py) in zip(spec.parts, corners):
        if part == "series":
            for k, tone in enumerate(("#8a1f5a", "#d95a9a", "#f6b8d4", white)):
                _bloom(c, px + 134 + 122 * k, py + 154, 44, tone)
                if k < 3:
                    c.text(px + 195 + 122 * k, py + 156, ">", 34)
            for k in range(4):
                c.text(px + 134 + 122 * k, py + 296, f"C{'¹²³⁴'[k]}", 32)
            continue
        middle = {"complete": (red, None), "blend": (pink, None), "patches": (red, white)}[part]
        for k, (tone, patch) in enumerate(((red, None), middle, (white, None))):
            _bloom(c, px + 160 + 158 * k, py + 154, 56, tone, patch)
            c.text(px + 160 + 158 * k, py + 316, ("RR", "RW", "WW")[k], 32)
    c.text(600, 857, "RW: hybrid of a red and a white parent", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q89: points behind natural selection ------------------------------------------------------
def _beetle(c: Canvas, x: float, y: float, k: float, tone: str, spots: int = 0, stripes: bool = False) -> None:
    at = lambda pts: [(x + k * a, y + k * b) for a, b in pts]
    for s in (-1, 1):
        for b in (-14, 4, 22):
            c.line(at([(s * 20, b), (s * 40, b - 5), (s * 48, b + 9)]), 3.6 * k, INK)
        c.line(at(smooth([(s * 7, -38), (s * 13, -56), (s * 26, -62)])), 3 * k, INK)
    c.solid(at(ellipse(0, -31, 17, 14)), "#2f343c", depth=4 * k, width=2.2)
    c.solid(at(ellipse(0, 5, 32, 37)), tone, depth=13 * k, shadow=2, width=2.8, edge=_dark(tone))
    if stripes:
        for b in (-12, 6, 24):
            half = 31 * math.sqrt(max(0, 1 - ((b - 5) / 37) ** 2)) - 3
            c.line(at([(-half, b), (half, b)]), 6 * k, _dark(tone))
    c.line(at([(0, -30), (0, 41)]), 3 * k, _dark(tone))
    for a, b in ((-15, -8), (15, -8), (-14, 14), (14, 14), (-8, 31), (8, 31))[:spots]:
        c.solid(at(ellipse(a, b, 5.4, 5.4)), INK, depth=0, width=0.8)


def _mouse(c: Canvas, x: float, y: float, k: float, tail: bool) -> None:
    at = lambda pts: [(x + k * a, y + k * b) for a, b in pts]
    tone, edge = "#c9b09a", "#5a4434"
    line = at(smooth([(54, 22), (84, 34), (112, 14), (130, 26)] if tail else [(54, 22), (64, 26), (70, 25)]))
    c.line(line, 9 * k, edge)
    c.line(line, 5 * k, "#e8b0b0")
    c.solid(at(smooth([(-76, 16), (-46, -16), (6, -34), (52, -10), (62, 24), (22, 38), (-46, 34)], True)), tone, depth=15 * k, shadow=2, width=2.8, edge=edge)
    c.solid(at(ellipse(-30, -28, 17, 17)), mix(tone, "#ffffff", 0.35), depth=5 * k, width=2.4, edge=edge)
    c.solid(at(ellipse(-54, 2, 5, 5)), INK, depth=0, width=1)
    c.solid(at(ellipse(-76, 14, 4.6, 4.6)), "#d9808a", depth=1, width=1)


def make_darwin_points(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f5f8f3")
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 317
        if part == "crowd":                                # a turtle and a beach full of hatchlings
            c.solid(rounded(px + 74, py + 120, px + 562, py + 372, 20), "#f3deaa", depth=0, width=2.2, edge="#b9964a")
            c.solid(rounded(px + 74, py + 40, px + 562, py + 132, 20), "#8fcbe4", depth=0, width=2.2, edge="#4f8fae")
            for k in range(33):
                x, y = px + 106 + 41.5 * (k % 11) + 13 * (k // 11 % 2), py + 176 + 67 * (k // 11) + 11 * math.sin(k * 2.2)
                for a, b in ((-13, -7), (13, -7), (-10, 10), (10, 10)):
                    c.solid(ellipse(x + a, y + b, 7, 4.4), "#6a8a4a", depth=1, width=1.4, edge="#2f4a1f")
                c.solid(ellipse(x, y - 17, 6.4, 6.8), "#6a8a4a", depth=2, width=1.5, edge="#2f4a1f")
                c.solid(ellipse(x, y, 13, 14.5), "#7a6a3a", depth=5, width=1.9, edge="#3a2f10")
                c.line([(x, y - 10), (x, y + 10)], 1.6, "#3a2f10")
        elif part == "scarce":                             # one leaf, many mouths
            c.line(smooth([(px + 84, py + 336), (px + 240, py + 260), (px + 420, py + 216), (px + 556, py + 134)]), 17, "#4a2f18")
            c.line(smooth([(px + 84, py + 336), (px + 240, py + 260), (px + 420, py + 216), (px + 556, py + 134)]), 11, "#8a6440")
            leaf = smooth([(cx + 48, py + 236), (cx + 40, py + 160), (cx + 90, py + 94), (cx + 118, py + 120), (cx + 142, py + 88), (cx + 178, py + 92), (cx + 150, py + 176), (cx + 116, py + 176), (cx + 104, py + 218)], True)
            c.solid(leaf, "#6fb84a", depth=11, shadow=2, width=2.8, edge="#2a5a1a")
            c.line(smooth([(cx + 58, py + 234), (cx + 100, py + 166), (cx + 160, py + 104)]), 3.4, "#2a5a1a")
            for x, y, a in ((132, 288, -27), (262, 228, -20), (392, 196, -14), (226, 306, -22), (362, 262, -15)):
                for j in range(6):
                    q = place([(-40 + 16 * j, -6 * math.sin(j * 1.1))], px + x, py + y, a)[0]
                    c.solid(ellipse(*q, 13, 13), ("#a8d05a", "#8fbc3f")[j % 2], depth=5, width=1.9, edge="#3f6a14")
                q = place([(56, -4)], px + x, py + y, a)[0]
                c.solid(ellipse(*q, 13, 13), "#e08a3a", depth=5, width=1.9, edge="#7a3a0a")
                c.solid(ellipse(q[0] + 4, q[1] - 2, 2.8, 2.8), INK, depth=0, width=0.6)
        elif part == "vary":
            looks = (("#d9384a", 6, False), ("#e8a02a", 4, False), ("#d9384a", 2, False), ("#4a9a5a", 0, False), ("#e8a02a", 0, True), ("#3f7fc0", 4, False), ("#d9384a", 0, True), ("#e8c84a", 6, False))
            for k, (tone, spots, stripes) in enumerate(looks):
                _beetle(c, px + 142 + 118 * (k % 4), py + 128 + 158 * (k // 4), 0.86 + 0.12 * (k * 3 % 4) / 3, tone, spots, stripes)
        else:                                              # tails lost by accident; young have tails
            _mouse(c, px + 204, py + 118, 0.98, False)
            _mouse(c, px + 432, py + 118, 0.98, False)
            for x in (px + 280, px + 508):
                for d in (-9, 9):
                    c.line([(x - 7, py + 140 + d - 5), (x + 9, py + 140 + d + 5)], 3, "#c0202a")
            c.arrow([(cx, py + 184), (cx, py + 236)], 8, INK, 26)
            for k in range(3):
                _mouse(c, px + 144 + 154 * k, py + 306, 0.66, True)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q90: pools of alleles -----------------------------------------------------------------------
def make_pool_of_alleles(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7f9f4")
    for part, (px, py) in zip(spec.parts, corners):
        c.solid(blob(px + 320, py + 208, 236, 150, 0.05, 9), "#dcecf6", depth=16, shadow=4, width=3.4, edge="#5a84a4")
        order = [(7 * k + 3) % 20 for k in range(20)]
        for k in range(20):
            row = (0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3)[k]
            start, n = ((0, 4), (4, 6), (10, 6), (16, 4))[row]
            x, y = px + 320 + 66 * (k - start - (n - 1) / 2), py + 106 + 68 * row
            big = order[k] < POOLS[part]
            tone = "#d9484a" if big else "#8fbbe8"
            c.solid(ellipse(x, y, 27, 27), tone, depth=10, shadow=2, width=2.6, edge=_dark(tone))
            c.text(x, y, "A" if big else "a", 30, "#ffffff" if big else "#1f3f6a")
    c.text(600, 857, "all the alleles of 10 animals for one gene", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
