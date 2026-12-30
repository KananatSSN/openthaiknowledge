"""Kinds of sex cell, gene squares, flowers from a cross, pairs of limbs and changing beetles.

Drawn with the illustration kit from ``otk.sets._support.snapdragon_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from itertools import product
from pathlib import Path

from otk.sets._support.snapdragon_diagrams import FLOWERS, GAMETES, SQUARES

from .illustration import Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

ARROW = "#3a4a60"
GENE = {"t": "#3a9a5a", "p": "#9a5ad0", "r": "#d8702a", "y": "#c89a10"}


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q81: kinds of sex cell --------------------------------------------------------------------------------
def make_kinds_of_sex_cell(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f6fc")
    for part, (px, py) in zip(spec.parts, corners):
        plant = GAMETES[part][0]
        cells = sorted({"".join(cell) for cell in product(*(plant[i:i + 2] for i in range(0, 8, 2)))}, key=lambda word: [ch.islower() for ch in word])
        across = {2: 2, 4: 2, 8: 4, 16: 4}[len(cells)]
        down = len(cells) // across
        for k, cell in enumerate(cells):
            x = px + 316 + (k % across - (across - 1) / 2) * (122 if across == 4 else 210)
            y = py + 198 + (k // across - (down - 1) / 2) * (86 if down == 4 else 124)
            grow = 1.0 if len(cells) > 4 else 1.45
            c.solid(ellipse(x, y, 57 * grow, 36 * grow), "#fdf2d4", depth=9, shadow=2, width=2.8, edge="#a88a40")
            for j, ch in enumerate(cell):
                a = x + (j - 1.5) * 23 * grow
                tone = GENE[ch.lower()]
                c.solid(rounded(a - 10.5 * grow, y - 16 * grow, a + 10.5 * grow, y + 16 * grow, 5), tone if ch.isupper() else mix(tone, "#ffffff", 0.72), depth=3, width=2, edge=_dark(tone))
                c.text(a, y, ch, 21 * grow, "#ffffff" if ch.isupper() else _dark(tone))
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q82: gene squares ---------------------------------------------------------------------------------------
def make_four_squares_of_one_gene(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6f9fc")
    for part, (px, py) in zip(spec.parts, corners):
        top, side = SQUARES[part][:2]
        x0, y0, wide, high = px + 180, py + 112, 154, 116
        kinds = {}
        for row, one in enumerate(side):
            for col, other in enumerate(top):
                pair = "".join(sorted(one + other))
                tone = "#8ab8e4" if pair.isupper() else "#fbf4dc" if pair.islower() else "#b8d8a0"
                kinds[pair] = tone
                c.solid(rounded(x0 + col * wide + 3, y0 + row * high + 3, x0 + (col + 1) * wide - 3, y0 + (row + 1) * high - 3, 10), tone, depth=6, shadow=2, width=2.8, edge=_dark(tone))
                c.text(x0 + (col + 0.5) * wide, y0 + (row + 0.5) * high, pair, 42)
        for col, ch in enumerate(top):
            c.solid(ellipse(x0 + (col + 0.5) * wide, y0 - 39, 29, 29), "#fdf2d4", depth=6, shadow=1, width=2.6, edge="#a88a40")
            c.text(x0 + (col + 0.5) * wide, y0 - 39, ch, 32)
        for row, ch in enumerate(side):
            c.solid(ellipse(x0 - 46, y0 + (row + 0.5) * high, 29, 29), "#fdf2d4", depth=6, shadow=1, width=2.6, edge="#a88a40")
            c.text(x0 - 46, y0 + (row + 0.5) * high, ch, 32)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q83: flowers from a cross -----------------------------------------------------------------------------------
def make_sixteen_flowers_from_a_cross(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef6ea")
    tones = {"red": "#d8303c", "pink": "#f49ab4", "white": "#fdfcf6", "purple": "#9a5ad0", "blue": "#5a8ae0", "red and white": "#fdfcf6"}
    for part, (px, py) in zip(spec.parts, corners):
        looks = [look for look, n in FLOWERS[part][0] for _ in range(n)]
        for k, look in enumerate(looks):
            x, y = px + 142 + 104 * (k % 4), py + 62 + 89 * (k // 4)
            tone = tones[look]
            edge = "#8a8468" if "white" in look else _dark(tone)
            for j in range(5):
                petal = place(smooth([(4, -5), (18, -19), (37, -13), (41, 2), (35, 15), (17, 18), (4, 6)], True), x, y, 72 * j - 90)
                c.solid(petal, tone, depth=5, shadow=1 if j == 0 else 0, width=2.2, edge=edge)
                if look == "red and white":
                    for a, b, r in ((22, -7, 6.4), (31, 5, 5), (15, 7, 4)):
                        c.shape(place(ellipse(a, b, r * 1.2, r * 0.8), x, y, 72 * j - 90), "#d8303c", depth=0)
            c.solid(ellipse(x, y, 9.5, 9.5), "#f8d040", depth=4, width=2, edge="#8a6a10")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q89: pairs of limbs ----------------------------------------------------------------------------------------------
UPPER, FORE_A, FORE_B, WRIST, DIGIT = "#e0605a", "#5a94d8", "#8ac0ec", "#8a6ab8", "#f0c040"


def _bone(c, a, b, tone, wide=15):
    t = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    far = math.hypot(b[0] - a[0], b[1] - a[1])
    w = wide / 2
    c.solid(place(smooth([(0, -w), (w * 1.1, -w * 0.72), (far - w * 1.1, -w * 0.72), (far, -w), (far + w * 0.5, 0), (far, w), (far - w * 1.1, w * 0.72), (w * 1.1, w * 0.72), (0, w), (-w * 0.5, 0)], True), *a, t), tone, depth=wide * 0.35, width=2, edge=_dark(tone))


def _hand(c, x, y, k, tone, fur=False):
    c.solid(smooth([(x - 29 * k, y - 160 * k), (x + 29 * k, y - 160 * k), (x + 23 * k, y - 30 * k), (x + 25 * k, y + 32 * k), (x + 42 * k, y + 66 * k), (x + 45 * k, y + 126 * k), (x + 31 * k, y + 134 * k), (x + 16 * k, y + 154 * k), (x + 1 * k, y + 160 * k), (x - 15 * k, y + 154 * k), (x - 28 * k, y + 138 * k), (x - 34 * k, y + 86 * k), (x - 62 * k, y + 94 * k), (x - 64 * k, y + 76 * k), (x - 34 * k, y + 40 * k), (x - 24 * k, y - 30 * k)], True), tone, depth=9, shadow=3, width=2.8, edge=_dark(tone))
    if fur:
        for j in range(8):
            for s in (-1, 1):
                c.line([(x + s * 25 * k, y - 140 * k + 20 * j * k), (x + s * 34 * k, y - 131 * k + 20 * j * k)], 2.4, _dark(tone))
    _bone(c, (x, y - 152 * k), (x, y - 72 * k), UPPER, 19 * k)
    _bone(c, (x - 8 * k, y - 62 * k), (x - 8 * k, y + 20 * k), FORE_A, 13 * k)
    _bone(c, (x + 9 * k, y - 62 * k), (x + 9 * k, y + 20 * k), FORE_B, 11 * k)
    for a, b in ((-12, 34), (2, 35), (15, 34)):
        c.solid(ellipse(x + a * k, y + b * k, 8 * k, 7 * k), WRIST, depth=3, width=1.8, edge=_dark(WRIST))
    for a, b, d, e in ((-19, 44, -54, 82), (-13, 48, -20, 134), (-3, 50, -4, 146), (8, 50, 13, 138), (18, 46, 32, 120)):
        _bone(c, (x + a * k, y + b * k), (x + (a + d) / 2 * k, y + (b + e) / 2 * k), DIGIT, 9 * k)
        _bone(c, (x + ((a + d) / 2 + (d - a) * 0.06) * k, y + ((b + e) / 2 + (e - b) * 0.06) * k), (x + d * k, y + e * k), DIGIT, 7.4 * k)


def _flipper(c, x, y):
    c.solid(smooth([(x - 32, y - 150), (x + 34, y - 150), (x + 60, y - 60), (x + 66, y + 40), (x + 38, y + 128), (x - 6, y + 160), (x - 30, y + 118), (x - 46, y + 20), (x - 44, y - 70)], True), "#5a7490", depth=12, shadow=3, width=2.8, edge="#14202e")
    _bone(c, (x, y - 142), (x + 4, y - 102), UPPER, 27)
    _bone(c, (x - 7, y - 90), (x - 8, y - 46), FORE_A, 21)
    _bone(c, (x + 17, y - 90), (x + 21, y - 46), FORE_B, 18)
    for a in (-13, 6, 25):
        c.solid(ellipse(x + a, y - 28, 10, 9), WRIST, depth=3, width=1.8, edge=_dark(WRIST))
    for a, tip, n in ((-19, (-29, 62), 3), (-5, (-14, 138), 6), (9, (8, 144), 6), (23, (30, 104), 4), (35, (48, 34), 2)):
        for j in range(n):
            p = [(x + a + (tip[0] - a) * f, y - 13 + (tip[1] + 13) * f) for f in ((j + 0.06) / n, (j + 0.84) / n)]
            _bone(c, *p, DIGIT, 10)


def _butterfly_wing(c, x, y, k=1.0):
    c.solid(place(smooth([(0, 0), (30, -72), (100, -118), (150, -104), (140, -40), (84, 6), (20, 14)], True), x, y, 0, k), "#f09030", depth=9, shadow=3, width=3, edge="#3a1c08")
    c.solid(place(smooth([(0, 8), (64, 14), (108, 52), (98, 104), (52, 112), (16, 66)], True), x, y, 0, k), "#f8b850", depth=8, shadow=2, width=3, edge="#3a1c08")
    for a, b in ((130, -100), (142, -58), (106, -20), (70, 0), (60, -92)):
        c.line(place([(4, 0), (a, b)], x, y, 0, k), 2.8, "#3a1c08")
    for a, b in ((94, 56), (84, 98), (44, 96)):
        c.line(place([(6, 14), (a, b)], x, y, 0, k), 2.8, "#3a1c08")
    for a, b in ((130, -82), (124, -54), (92, 76)):
        c.solid(place(ellipse(a, b, 7, 7), x, y, 0, k), "#fdf4e0", depth=2, width=1.8, edge="#3a1c08")


def make_limbs_with_and_without_shared_bones(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7f8f4")
    for part, (px, py) in zip(spec.parts, corners):
        left, right = px + 176, px + 424
        y = py + 176
        if part == "arm_fin":
            _hand(c, left, y, 0.92, "#f4ccb0")
            _flipper(c, right, y)
            words = ("human arm", "whale flipper")
        elif part == "hands":
            _hand(c, left, y, 0.92, "#f4ccb0")
            _hand(c, right, y, 0.92, "#a87a54", fur=True)
            words = ("human hand", "monkey hand")
        elif part == "wings":
            # bat wing: the finger bones hold the skin
            x = left + 12
            c.solid(smooth([(x - 108, y + 10), (x - 78, y - 62), (x - 28, y - 112), (x + 34, y - 124), (x + 92, y - 72), (x + 116, y + 22), (x + 78, y + 24), (x + 50, y + 72), (x + 8, y + 58), (x - 30, y + 98), (x - 62, y + 62), (x - 96, y + 74)], True), "#a88a7a", depth=9, shadow=3, width=2.8, edge="#3a241c")
            _bone(c, (x - 96, y + 30), (x - 66, y - 34), UPPER, 13)
            _bone(c, (x - 62, y - 42), (x - 8, y - 92), FORE_A, 11)
            c.solid(ellipse(x + 2, y - 100, 8, 8), WRIST, depth=3, width=1.8, edge=_dark(WRIST))
            for d, e in ((104, 12), (54, 56), (-26, 80)):
                m = (x + 4 + (d - 4) * 0.46 + (10 if d > 60 else 4), y - 96 + (e + 96) * 0.44)
                _bone(c, (x + 6, y - 92), m, DIGIT, 7)
                _bone(c, m, (x + d, y + e), DIGIT, 6)
            _bone(c, (x + 4, y - 108), (x + 14, y - 134), DIGIT, 7)
            _butterfly_wing(c, right - 74, y - 2)
            words = ("bat wing", "butterfly wing")
        else:
            _butterfly_wing(c, left - 74, y - 2)
            x = right
            c.solid(smooth([(x - 38, y - 146), (x + 42, y - 146), (x + 40, y - 76), (x + 16, y - 14), (x + 15, y + 78), (x + 25, y + 118), (x + 12, y + 140), (x - 34, y + 140), (x - 42, y + 122), (x - 12, y + 92), (x - 14, y - 4), (x - 32, y - 70)], True), "#d8b088", depth=11, shadow=3, width=2.8, edge="#5a3a1c")
            _bone(c, (x + 14, y - 134), (x - 6, y - 72), UPPER, 18)
            _bone(c, (x - 3, y - 60), (x - 3, y + 38), FORE_A, 11)
            _bone(c, (x + 8, y - 60), (x + 6, y + 38), FORE_B, 8)
            for a in (-4, 7):
                c.solid(ellipse(x + a, y + 50, 7, 7), WRIST, depth=3, width=1.8, edge=_dark(WRIST))
            for d in (-4, 6):
                _bone(c, (x + d, y + 62), (x + d - 2, y + 104), DIGIT, 7)
                _bone(c, (x + d - 5, y + 112), (x + d - 25, y + 129), DIGIT, 7)
            words = ("butterfly wing", "cat foreleg")
        c.text(left, py + 360, words[0], 24)
        c.text(right, py + 360, words[1], 24)
    for a, tone, word, off in ((178, UPPER, "upper arm", 106), (430, FORE_A, "forearm", 92), (658, WRIST, "wrist", 68), (850, DIGIT, "fingers", 82)):
        c.solid(rounded(a - 17, 843, a + 17, 871, 8), tone, depth=4, width=2.4, edge=_dark(tone))
        c.text(a + off, 857, word, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q90: beetles before and after ---------------------------------------------------------------------------------------
def _beetle(c, x, y, tone, k=1.0, turn=0):
    for s in (-1, 1):
        for a, b in ((-13, -20), (1, 2), (14, 24)):
            c.line(place([(a, s * 13), (b, s * 27)], x, y, turn, k), 3 * k, "#1c1410")
        c.line(place(smooth([(-27, s * 3), (-36, s * 8), (-42, s * 5)]), x, y, turn, k), 2.2 * k, "#1c1410")
    c.solid(place(ellipse(-20, 0, 10, 10), x, y, turn, k), "#2a2018", depth=3, width=1.8, edge="#0f0c08")
    c.solid(place(ellipse(4, 0, 23, 18), x, y, turn, k), tone, depth=7 * k, shadow=1, width=2.4, edge=_dark(tone))
    c.line(place([(-18, 0), (27, 0)], x, y, turn, k), 2, _dark(tone))


def make_beetles_before_and_after(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef2e2")
    green, brown = "#5ab84a", "#a8683a"
    grid = [(-62, -72), (0, -84), (62, -70), (-74, -14), (-12, -22), (50, -10), (-50, 46), (14, 40), (72, 48), (-4, 94)]
    for part, (px, py) in zip(spec.parts, corners):
        c.text(px + 146, py + 38, "before", 24)
        c.text(px + 440, py + 38, "after", 24)
        for x in (px + 146, px + 440):
            c.solid(ellipse(x, py + 210, 118, 146), "#fdf8e8", depth=4, shadow=2, width=2.8, edge="#b8b088")
        x, y = px + 146, py + 210
        for k, (a, b) in enumerate(grid):
            _beetle(c, x + a, y + b, green if k % 2 == 0 else brown, 0.76, 30 * (k % 5) - 60)
        x = px + 440
        c.arrow([(px + 272, py + 214), (px + 314, py + 214)], 8, ARROW, 25)
        if part == "disaster":
            for a, b, r in ((-56, -80, 32), (4, -96, 29), (58, -66, 33), (-70, -16, 28), (-18, -30, 33), (76, 6, 27)):
                c.solid(blob(x + a, y + b, r, r * 0.8, 0.13, a), "#a89a8a", depth=9, shadow=2, width=2.8, edge="#4a4034")
            for a, b, tone in ((-46, 58, brown), (18, 44, brown), (-8, 100, green), (54, 76, brown)):
                _beetle(c, x + a, y + b, tone, 0.76, a)
        elif part == "arrivals":
            for k, (a, b) in enumerate(grid):
                _beetle(c, x + a, y + b, green if k % 2 == 0 else brown, 0.62, 30 * (k % 5) - 60)
            for a, b in ((-34, -50), (30, -44), (-26, 14), (44, 78), (-38, 76)):
                _beetle(c, x + a, y + b, "#4a78d8", 0.62, 180 + a)
            c.arrow(smooth([(px + 564, py + 352), (px + 548, py + 316), (px + 520, py + 290)]), 8, "#4a78d8", 25)
        elif part == "eaten":
            for k, (a, b) in enumerate(grid):
                if k % 2 == 0 and k != 6:
                    continue
                _beetle(c, x + a, y + b, green if k == 6 else brown, 0.76, 30 * (k % 5) - 60)
            u, v = px + 294, py + 118
            c.solid(place([(30, 2), (60, -16), (58, 10)], u, v), "#2a5a8a", depth=3, width=2, edge="#0f2a44")
            c.solid(smooth([(u - 34, v - 14), (u - 18, v - 30), (u + 2, v - 20), (u + 30, v - 10), (u + 38, v + 4), (u + 14, v + 24), (u - 14, v + 20), (u - 30, v + 4)], True), "#4a8ad0", depth=8, shadow=2, width=2.6, edge="#0f2a44")
            c.solid(smooth([(u - 4, v - 8), (u + 26, v - 6), (u + 16, v + 10), (u, v + 8)], True), "#2a5a8a", depth=4, width=2, edge="#0f2a44")
            c.solid([(u - 33, v - 17), (u - 54, v - 6), (u - 31, v - 3)], "#f0b030", depth=2, width=2, edge="#7a4a08")
            c.solid(ellipse(u - 20, v - 17, 4, 4), "#14181e", depth=1, width=1, edge="#14181e")
            for a in (0, 12):
                c.line([(u + a, v + 22), (u + a, v + 38)], 3, "#c8801c")
            _beetle(c, u - 74, v + 3, green, 0.5, 20)
        else:
            for a, b, tone in ((-46, -84, green), (48, -72, brown), (-50, -10, brown), (50, 6, green), (-38, 66, green), (42, 84, brown)):
                _beetle(c, x + a - 19, y + b, tone, 0.6, 180)
                _beetle(c, x + a + 19, y + b + 3, tone, 0.6, 0)
    _letters(c, corners)
    return c.save(spec.asset_id)
