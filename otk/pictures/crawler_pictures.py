"""DNA strips, chromosome sets, food in the gullet, arm poses and a crawling earthworm.

Drawn with the illustration kit from ``otk.sets._support.crawler_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.crawler_diagrams import PARENT, POSES, SETS, YOUNG

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q91: strips of DNA ------------------------------------------------------------------------------
def make_parent_and_young_strips(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f9fb")
    tones = {"A": "#6ab86a", "T": "#e8705a", "G": "#f4c84a", "C": "#6a9ae0"}

    def strip(x0, y, word, wide):
        c.line([(x0 - 6, y - 33), (x0 + wide * len(word) + 6, y - 33)], 7, "#5a6474")
        for k, letter in enumerate(word):
            x = x0 + wide * k
            if letter == "-":
                c.line([(x + wide / 2 - 6, y), (x + wide / 2 + 6, y)], 3, "#9aa4b0")
                continue
            c.solid(rounded(x + 1.5, y - 30, x + wide - 1.5, y + 28, 4), tones[letter], depth=4, width=2, edge=_dark(tones[letter]))
            c.text(x + wide / 2, y, letter, 22)
    for part, (px, py) in zip(spec.parts, corners):
        c.text(px + 156, py + 74, "parent", 24)
        strip(px + 98, py + 142, PARENT, 30)
        c.text(px + 148, py + 230, "young", 24)
        strip(px + 98, py + 298, YOUNG[part], 30)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q92: sets of chromosomes ----------------------------------------------------------------------------
def make_chromosome_sets_in_four_plants(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7faf6")
    one, two = "#4a8ad0", "#e8803a"

    def stick(x, y, tall, tone):
        c.solid(rounded(x - 10, y - tall / 2, x + 10, y + tall / 2, 10), tone, depth=5, shadow=1, width=2.4, edge=_dark(tone))
        c.solid(ellipse(x, y - tall * 0.08, 12, 5), _dark(tone), depth=0, width=1, edge=_dark(tone))
    for part, (px, py) in zip(spec.parts, corners):
        first, second = SETS[part]
        c.solid(rounded(px + 92, py + 30, px + 548, py + 376, 38), "#cfe8b4", depth=15, shadow=5, width=3.4, edge="#3a6a24")
        c.solid(ellipse(px + 320, py + 203, 206, 152), "#fbfaf2", depth=7, width=2.6, edge="#7a6a9a")
        tones = [one] * first + [two] * second
        for row, tall in enumerate((88, 64, 42)):
            y = py + (112, 204, 278)[row]
            for k, tone in enumerate(tones):
                stick(px + 320 + 44 * (k - (len(tones) - 1) / 2), y, tall, tone)
    stick(262, 857, 42, one)
    c.text(396, 857, "from species 1", 25)
    stick(694, 857, 42, two)
    c.text(828, 857, "from species 2", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q95: food down the gullet ----------------------------------------------------------------------------------
def make_food_down_the_gullet(spec) -> Path:
    c = Canvas(1200, 900)
    c.solid(rounded(30, 30, 1170, 870, 24), "#f6f8fb", depth=0, width=2.4, edge="#c4ccd8")
    x = 470
    half = [(50, 40), (110, 40), (170, 28), (215, 13), (258, 13), (300, 50), (350, 70), (400, 66), (440, 50), (490, 44), (540, 40), (575, 26), (600, 22)]
    left, right = smooth([(x - w, y) for y, w in half]), smooth([(x + w, y) for y, w in half])
    stomach = smooth([(x - 24, 596), (x - 80, 560), (x - 190, 560), (x - 262, 640), (x - 250, 750), (x - 150, 826), (x + 10, 832), (x + 130, 806), (x + 236, 752), (x + 262, 720), (x + 236, 690), (x + 150, 716), (x + 60, 716), (x + 26, 660), (x + 22, 596)], True)
    c.solid(stomach, "#e88a80", depth=23, shadow=5, width=4, edge="#6a1f1a")
    c.solid([(x + (a - x) * 0.88 - 5, 694 + (b - 694) * 0.83) for a, b in stomach], "#fbe4c8", depth=8, width=2.6, edge="#8a3a30")
    c.solid([(x - 226 + 30 * k, 770 - 5 * math.sin(k)) for k in range(12)] + [(x + 90, 790), (x - 20, 802), (x - 130, 796), (x - 200, 778)], "#e8c85a", depth=4, width=1.8, edge="#8a6a14")
    for side, s in ((left, -1), (right, 1)):
        c.solid([*side, *[(a + 38 * s, b) for a, b in reversed(side)]], "#e88a80", depth=7, shadow=2, width=3.4, edge="#6a1f1a")
        for y in range(74, 590, 26):
            i = min(range(len(side)), key=lambda j: abs(side[j][1] - y))
            tight = 188 <= y <= 280
            c.solid(ellipse(side[i][0] + 19 * s, y, 13 if tight else 8.6, 12 if tight else 8), "#b0202a" if tight else "#f8c0b8", depth=3, width=2, edge="#6a1f1a")
    c.solid([*left, *reversed(right)], "#fdf3ea", depth=0, width=1.6, edge="#8a3a30")
    c.solid(smooth([(x, 292), (x + 38, 320), (x + 57, 362), (x + 44, 410), (x, 428), (x - 44, 410), (x - 57, 362), (x - 38, 320)], True), "#c8904a", depth=17, shadow=1, width=3, edge="#5a3410")
    c.arrow([(x, 452), (x, 540)], 9, INK, 28)
    for s in (-1, 1):
        c.solid(ellipse(x + 42 * s, 598, 21, 26), "#a83a34", depth=8, shadow=1, width=3, edge="#4a100c")
    # a closer look at the wall of the lower gullet
    c.line([(x + 80, 500), (790, 330)], 2.4, "#7a8694")
    c.line([(x + 80, 520), (790, 690)], 2.4, "#7a8694")
    c.solid(rounded(790, 300, 1130, 720, 20), "#fdeeea", depth=6, shadow=4, width=3, edge="#7a8694")
    for row in range(8):
        for k in range(3):
            cx, cy = 876 + 112 * k + (52 if row % 2 else 0), 338 + 49 * row
            if cx > 1080:
                continue
            c.solid(smooth([(cx - 72, cy), (cx - 28, cy - 14), (cx, cy - 17), (cx + 28, cy - 14), (cx + 72, cy), (cx + 28, cy + 14), (cx, cy + 17), (cx - 28, cy + 14)], True), "#e88a80", depth=7, shadow=1, width=2.4, edge="#6a1f1a")
            c.solid(ellipse(cx, cy, 15, 7), "#6a3a7a", depth=3, width=1.8, edge="#321a3c")
    c.text(960, 762, "wall muscle under a microscope", 20)
    tips = {"behind": ((x - 32, 236), (250, 170)), "ahead": ((x - 66, 490), (250, 450)), "gate": ((x + 44, 604), (640, 654)), "store": ((x - 110, 660), (110, 590))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q98: arm poses ------------------------------------------------------------------------------------------------
def make_four_arm_poses(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8f8fa")
    skin, skin_edge = "#f0dcc8", "#7a5a44"
    hot, cool, hot_edge, cool_edge = "#d9343a", "#f0b0a8", "#5a0f14", "#8a4a44"

    def muscle(a, b, off, fat, busy):
        """A belly of muscle beside the bone from a to b, bulging when it shortens."""
        (x0, y0), (x1, y1) = a, b
        far = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / far, (y1 - y0) / far
        nx, ny = -uy, ux
        rows = ((0.04, 0.0, 3), (0.26, 0.5, 0), (0.5, 1.0, 0), (0.74, 0.5, 0), (0.96, 0.0, 3))
        size = fat * (1.45 if busy else 0.8)
        outer = [(x0 + ux * far * t + nx * (off + math.copysign(size * k + w, off)), y0 + uy * far * t + ny * (off + math.copysign(size * k + w, off))) for t, k, w in rows]
        inner = [(x0 + ux * far * t + nx * (off - math.copysign(3, off)), y0 + uy * far * t + ny * (off - math.copysign(3, off))) for t, _, _ in reversed(rows)]
        c.solid(smooth([*outer, *inner], True), hot if busy else cool, depth=7, shadow=1, width=2.6, edge=hot_edge if busy else cool_edge)
    for part, (px, py) in zip(spec.parts, corners):
        upper, fore = POSES[part]
        bent = upper == "biceps"
        shoulder = (px + 124, py + (292 if bent else 206))
        elbow = (px + 330, py + (306 if bent else 214))
        wrist = (px + 372, py + 128) if bent else (px + 474, py + 210)
        for a, b, w in ((shoulder, elbow, 88), (elbow, wrist, 66)):
            c.line([a, b], w + 6, skin_edge)
        for a, b, w in ((shoulder, elbow, 88), (elbow, wrist, 66)):
            c.line([a, b], w, skin)
        for a, b in ((shoulder, elbow), (elbow, wrist)):
            c.line([a, b], 17, "#8a7a5a")
            c.line([a, b], 12, "#fbf4e0")
            for x, y in (a, b):
                c.solid(ellipse(x, y, 12, 12), "#fbf4e0", depth=3, width=2.2, edge="#8a7a5a")
        muscle(shoulder, elbow, -9, 20, upper == "biceps")
        muscle(shoulder, elbow, 9, 20, upper == "triceps")
        muscle(elbow, wrist, -8, 13, fore == "flexors")
        muscle(elbow, wrist, 8, 13, fore == "extensors")
        # the hand
        turn = math.degrees(math.atan2(wrist[1] - elbow[1], wrist[0] - elbow[0]))
        wx, wy = wrist
        if fore == "flexors":
            c.solid(place(smooth([(4, -27), (40, -34), (66, -20), (68, 14), (44, 31), (4, 27)], True), wx, wy, turn), skin, depth=9, shadow=2, width=3, edge=skin_edge)
            for k in range(4):
                c.line(place(smooth([(62, -20 + 12 * k), (44, -23 + 12 * k), (30, -18 + 12 * k)]), wx, wy, turn), 3, skin_edge)
        else:
            hx, hy = wx + 12 * math.cos(math.radians(turn)), wy + 12 * math.sin(math.radians(turn))
            lean = turn + 38
            c.solid(place(smooth([(-6, -20), (34, -25), (86, -10), (90, 4), (36, 21), (-6, 21)], True), hx, hy, lean), skin, depth=7, shadow=2, width=3, edge=skin_edge)
            c.solid(place(smooth([(8, -17), (24, -42), (40, -52), (44, -40), (30, -18)], True), hx, hy, lean), skin, depth=4, shadow=1, width=2.6, edge=skin_edge)
    c.solid(ellipse(226, 857, 37, 14), hot, depth=6, width=2.4, edge=hot_edge)
    c.text(408, 857, "shortened muscle", 25)
    c.solid(ellipse(690, 857, 39, 9), cool, depth=4, width=2.4, edge=cool_edge)
    c.text(858, 857, "resting muscle", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q100: a worm on the move -----------------------------------------------------------------------------------------
def make_worm_on_the_move(spec) -> Path:
    c = Canvas(1200, 800)
    c.solid(rounded(30, 30, 1170, 770, 22), "#c49a6a", depth=0, width=2.4, edge="#7a5428")
    for k in range(70):
        a, b = 50 + 1100 * (k * 0.7549 % 1), 50 + 700 * (k * 0.5698 % 1)
        c.solid(place(ellipse(0, 0, 9 + k % 4, 6 + k % 3), a, b, 50 * k), "#a87c4c" if k % 2 else "#d8b488", depth=1, width=1.2, edge="#8a6236")
    y = 240
    # segments: (centre, half width, half height)
    segs = []
    x = 96
    plan = [(17, 34), (17, 46), (15, 56), (14, 62), (14, 64), (14, 62), (15, 54)] + [(27, 38), (31, 31), (32, 30), (32, 30), (32, 30), (31, 31), (27, 38)] + [(15, 54), (14, 62), (14, 65), (14, 66), (14, 66), (14, 65), (14, 62), (15, 55)] + [(24, 42), (26, 32), (25, 24), (20, 15)]
    for w, h in plan:
        segs.append((x + w, w, h))
        x += 2 * w
    for cx, w, h in segs:
        c.solid(rounded(cx - w - 2, y - h, cx + w + 2, y + h, min(w, 13)), "#d98a80", depth=11, shadow=2, width=2.6, edge="#6a2a24")
    for cx, w, h in segs:
        if h > 54:
            c.line(smooth([(cx - 4, y + h - 3), (cx - 6, y + h + 11), (cx - 12, y + h + 21)]), 4, "#2a1a10")
        elif h < 40:
            c.line([(cx - 2, y + h - 4), (cx - 4, y + h + 4)], 4, "#2a1a10")
    c.arrow([(1010, 100), (870, 100)], 8, "#ffffff", 28)
    c.text(1074, 100, "crawls", 28, "#ffffff")
    c.solid(ellipse(103, y - 9, 4, 4), "#2a1a10", depth=0, width=1, edge="#2a1a10")
    # two cut-open pieces
    for x0, x1, h, thin in ((130, 510, 74, True), (690, 1010, 132, False)):
        mid = 580
        c.solid(rounded(x0 - 22, mid - h - 34, x1 + 22, mid + h + 34, 20), "#fdf6ee", depth=4, shadow=4, width=2.8, edge="#7a5428")
        c.solid(rounded(x0, mid - h, x1, mid + h, 12), "#d98a80", depth=6, width=3, edge="#6a2a24")
        c.solid(rounded(x0 + 4, mid - h + 27, x1 - 4, mid + h - 27, 8), "#cfe6f4", depth=4, width=2, edge="#3f6a84")
        n = 9
        for k in range(n):
            xx = x0 + (x1 - x0) * (k + 0.5) / n
            for s in (-1, 1):
                r = (11, 9) if thin else (6.4, 6.4)
                c.solid(ellipse(xx, mid + s * (h - 10), *r), "#b0202a" if thin else "#f8c0b8", depth=3, width=2, edge="#5a0f14")
        for s in (-1, 1):
            c.line([(x0 + 8, mid + s * (h - 24)), (x1 - 8, mid + s * (h - 24))], 5 if thin else 15, "#5a0f14")
            c.line([(x0 + 9, mid + s * (h - 24)), (x1 - 9, mid + s * (h - 24))], 2.4 if thin else 10, "#f8c0b8" if thin else "#b0202a")
        for k in range(1, 3):
            xx = x0 + (x1 - x0) * k / 3
            c.line([(xx, mid - h + 32), (xx, mid + h - 32)], 3, "#6a2a24")
    c.line([(388, 274), (220, 470)], 2.4, "#4a3418")
    c.line([(420, 274), (440, 470)], 2.4, "#4a3418")
    c.line([(800, 322), (700, 414)], 2.4, "#4a3418")
    c.line([(890, 322), (1000, 414)], 2.4, "#4a3418")
    tips = {"thin": ((404, 222), (420, 130)), "thick": ((850, 226), (740, 134)), "bristle": ((segs[4][0] - 6, 314), (96, 396)), "fluid": ((850, 590), (610, 640))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)
