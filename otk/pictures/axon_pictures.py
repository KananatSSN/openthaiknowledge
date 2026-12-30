"""Nerve chains, racing axons, a cleared gap, cuts near the cord, sense paths and sight in the dark.

Drawn with the illustration kit from ``otk.sets._support.axon_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.axon_diagrams import AXONS, CORD_CUTS, DARK, SENSES

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _cord(c, x, y, k=1.0):
    """A slice of spinal cord with its butterfly of gray matter."""
    c.solid(place(ellipse(0, 0, 78, 62), x, y, 0, k), "#fbf3dc", depth=12 * k, shadow=3, width=3, edge="#7a6a3a")
    wing = [(0, -9), (17, -13), (30, -42), (43, -43), (39, -13), (35, 6), (47, 27), (36, 42), (17, 30), (8, 9), (0, 9)]
    c.solid(place(smooth(wing + [(-a, b) for a, b in wing[::-1]], True, 4), x, y, 0, k), "#c8b4b8", depth=5 * k, width=2.2, edge="#6a4a54")
    c.solid(place(ellipse(0, 0, 4, 4), x, y, 0, k), "#ffffff", depth=1, width=1.4, edge="#6a4a54")


def _cell(c, x, y, tone, r=15):
    for j in range(7):
        a = math.tau * j / 7 + 0.3
        c.line([(x, y), (x + (r + 9) * math.cos(a), y + (r + 9) * math.sin(a))], 4, _dark(tone))
    c.solid(ellipse(x, y, r, r), tone, depth=5, shadow=1, width=2.4, edge=_dark(tone))
    c.solid(ellipse(x, y, 5, 5), mix(tone, "#ffffff", 0.6), depth=1, width=1.4, edge=_dark(tone))


def _nerve(c, path, tone, width=7):
    path = smooth(path)
    c.line(path, width + 4, _dark(tone))
    c.line(path, width, tone)


# ---- Q31: four ways out of the spinal cord -------------------------------------------------------
def make_four_ways_out_of_the_cord(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8f8fc")
    first, second = "#e0823a", "#3f86d0"
    for part, (px, py) in zip(spec.parts, corners):
        sx, sy = px + 160, py + 206
        _cord(c, sx, sy, 0.96)
        start = (sx + 34, sy + 24)
        end = (px + 452, py + 212)
        if part in ("fight", "rest"):
            node = (px + 290, py + 226) if part == "fight" else (px + 426, py + 214)
            c.solid(ellipse(px + 500, py + 206, 56, 66), "#e8a0a0", depth=17, shadow=4, width=3.2, edge="#6a2424")
            for k in range(3):
                c.line(smooth([(px + 474, py + 176 + 30 * k), (px + 500, py + 164 + 30 * k), (px + 530, py + 178 + 30 * k)]), 4, "#b8605f")
            _nerve(c, [start, ((start[0] + node[0]) / 2, sy + 34), node], first)
            _nerve(c, [node, ((node[0] + end[0] + 26) / 2, sy + 12), (end[0] + 26, end[1] - 4)], second)
            if part == "fight":
                c.solid(ellipse(node[0], node[1], 31, 29), "#dcd6f0", depth=5, width=2.4, edge="#5a4a8a")
                _nerve(c, [(node[0] - 34, node[1] + 1), (node[0] - 12, node[1])], first)
                _nerve(c, [(node[0] + 12, node[1]), (node[0] + 36, node[1] - 3)], second)
            _cell(c, *node, second, 11)
        elif part == "will":
            for k in range(5):
                y = py + 152 + 27 * k
                c.solid(smooth([(px + 440, y), (px + 496, y - 14), (px + 556, y), (px + 496, y + 14)], True), "#d0463e", depth=9, shadow=1, width=2.6, edge="#5a1512")
                for j in range(7):
                    c.line([(px + 464 + 11 * j, y - 7), (px + 464 + 11 * j, y + 7)], 1.8, "#8a2520")
            _nerve(c, [start, (px + 300, sy + 42), (px + 442, sy)], first)
        else:
            c.solid(smooth([(px + 424, py + 250), (px + 440, py + 180), (px + 490, py + 150), (px + 540, py + 184), (px + 552, py + 250), (px + 490, py + 270)], True), "#f0c04a", depth=15, shadow=4, width=3.2, edge="#7a4a08")
            c.solid(smooth([(px + 452, py + 240), (px + 464, py + 198), (px + 490, py + 182), (px + 518, py + 200), (px + 526, py + 240), (px + 490, py + 250)], True), "#d88a5a", depth=6, width=2.4, edge="#6a2f10")
            c.line([(px + 424, py + 332), (px + 556, py + 332)], 34, "#7a1f1f")
            c.line([(px + 424, py + 332), (px + 556, py + 332)], 26, "#e88078")
            for k in range(6):
                c.solid(ellipse(px + 446 + 20 * k, py + (290 if k % 2 else 332), 6, 6), "#8a3ab0", depth=2, width=1.6, edge="#3a0f50")
            _nerve(c, [start, (px + 300, sy + 42), (px + 466, sy + 12)], first)
        _cell(c, *start, first, 11)
    _nerve(c, [(60, 857), (106, 857)], first)
    c.text(240, 857, "first nerve cell", 25)
    _nerve(c, [(384, 857), (430, 857)], second)
    c.text(574, 857, "second nerve cell", 25)
    c.solid(ellipse(736, 857, 19, 16), "#dcd6f0", depth=4, width=2.2, edge="#5a4a8a")
    c.text(830, 857, "ganglion", 25)
    c.solid(ellipse(944, 857, 7, 7), "#8a3ab0", depth=2, width=1.6, edge="#3a0f50")
    c.text(1028, 857, "hormone", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q32: how far a signal ran in the same time ------------------------------------------------------------
def make_four_axons_race(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f6fafb")
    axon, edge = "#f0b06a", "#7a4410"
    for part, (px, py) in zip(spec.parts, corners):
        wide, wrapped = AXONS[part]
        r = 7 + 1.9 * wide
        y = py + 176
        left, right = px + 92, px + 556
        c.solid(rounded(left, y - r, right, y + r, min(r, 12)), axon, depth=min(12, r), shadow=2, width=2.8, edge=edge)
        if wrapped:
            for k in range(6):
                x = left + 13 + 75 * k
                fat = r + 9 + 0.8 * wide
                c.solid(rounded(x, y - fat, x + 62, y + fat, 15), "#cfe0f6", depth=12, shadow=2, width=2.8, edge="#2f4f80")
                c.line([(x + 9, y - fat * 0.45), (x + 53, y - fat * 0.45)], 2, "#8aa8d0")
                c.line([(x + 9, y + fat * 0.45), (x + 53, y + fat * 0.45)], 2, "#8aa8d0")
        # speed grows with the width when wrapped, with its square root when bare
        speed = 6 * wide if wrapped else 1.8 * math.sqrt(wide)
        run = 26 + 8.6 * speed
        yy = py + 300
        c.solid(rounded(left, yy - 9, right, yy + 9, 9), "#e6eaee", depth=2, width=1.8, edge="#a0aab4")
        c.solid(rounded(left, yy - 9, left + run, yy + 9, 9), "#d9343a", depth=4, width=2, edge="#5a0f14")
        tip = left + run
        c.solid([(tip + 4, yy - 27), (tip - 12, yy + 3), (tip - 2, yy + 3), (tip - 8, yy + 29), (tip + 14, yy - 6), (tip + 3, yy - 6)], "#f8d03a", depth=2, width=2.2, edge="#7a5208")
    c.solid(rounded(50, 847, 104, 867, 9), axon, depth=6, width=2.4, edge=edge)
    c.text(148, 857, "axon", 25)
    c.solid(rounded(234, 843, 290, 871, 10), "#cfe0f6", depth=6, width=2.4, edge="#2f4f80")
    c.text(406, 857, "myelin sheath", 25)
    c.solid(rounded(562, 849, 616, 865, 8), "#d9343a", depth=4, width=2, edge="#5a0f14")
    c.text(870, 857, "how far the signal ran in one time", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q33: how a messenger leaves the gap --------------------------------------------------------------------------
def make_clearing_the_gap(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f9f8fb")
    sender, taker, dot = "#a8c8ec", "#f2c0a0", "#7a3ab8"
    for part, (px, py) in zip(spec.parts, corners):
        x = px + 292
        c.solid(smooth([(x - 34, py + 28), (x - 40, py + 74), (x - 118, py + 112), (x - 128, py + 176), (x - 60, py + 194), (x + 60, py + 194), (x + 128, py + 176), (x + 118, py + 112), (x + 40, py + 74), (x + 34, py + 28)], True), sender, depth=18, shadow=3, width=3.2, edge="#24456e")
        c.solid(smooth([(x - 180, py + 372), (x - 172, py + 300), (x - 120, py + 278), (x, py + 274), (x + 120, py + 278), (x + 172, py + 300), (x + 180, py + 372)]), taker, depth=14, shadow=2, width=3.2, edge="#7a3a1a")
        for a, b in ((-62, 128), (-6, 112), (52, 130)):
            c.solid(ellipse(x + a, py + b, 25, 23), "#f4f8fc", depth=5, width=2.4, edge="#24456e")
            for j in range(5):
                t = math.tau * j / 5
                c.solid(ellipse(x + a + 11 * math.cos(t), py + b + 10 * math.sin(t), 5, 5), dot, depth=2, width=1.4, edge="#32104f")
        for k in range(5):
            a = x - 108 + 54 * k
            for s in (-1, 1):
                c.solid(rounded(a + 11 * s - 7, py + 262, a + 11 * s + 7, py + 302, 6), "#5ab07a", depth=5, shadow=1, width=2.2, edge="#154a2c")
        spots = [(-96, 224), (-52, 238), (-14, 220), (30, 240), (70, 222), (104, 240)]
        if part == "stuck":
            spots += [(-76, 246), (6, 246), (52, 216), (-34, 210), (92, 214)]
            for k in range(5):
                c.solid(ellipse(x - 108 + 54 * k, py + 266, 7, 7), dot, depth=2, width=1.6, edge="#32104f")
        for k, (a, b) in enumerate(spots):
            if part == "cut" and k % 2:
                for s in (-1, 1):
                    c.solid([(x + a + 5 * s, py + b - 7), (x + a + 13 * s, py + b), (x + a + 5 * s, py + b + 7)], dot, depth=1, width=1.4, edge="#32104f")
            else:
                c.solid(ellipse(x + a, py + b, 7, 7), dot, depth=2, width=1.6, edge="#32104f")
        if part == "cut":
            for a, b, t in ((-30, 246, 20), (50, 216, 200), (128, 226, 160)):
                shape = [(17, -8), (27, -26), (4, -36), (-24, -26), (-34, 0), (-24, 26), (4, 36), (27, 26), (17, 8), (2, 0)]
                c.solid(place(smooth(shape, True, 4), x + a, py + b, t, 0.52), "#f0a83a", depth=5, shadow=1, width=2.4, edge="#6a3f08")
        elif part == "back":
            for s in (-1, 1):
                c.solid(rounded(x + 98 * s - 15, py + 156, x + 98 * s + 15, py + 206, 9), "#f0d03a", depth=6, shadow=1, width=2.6, edge="#6a5208")
                c.arrow([(x + 98 * s, py + 236), (x + 98 * s, py + 148)], 6, "#c0202a", 21)
        elif part == "glia":
            c.solid(smooth([(px + 474, py + 120), (px + 546, py + 128), (px + 556, py + 214), (px + 540, py + 290), (px + 486, py + 300), (px + 452, py + 256), (px + 462, py + 214), (px + 446, py + 178)], True), "#b8dcb0", depth=15, shadow=3, width=3, edge="#2a5a24")
            c.solid(ellipse(px + 516, py + 170, 21, 18), "#6a9a5f", depth=5, width=2.2, edge="#1f3f1a")
            for a, b in ((492, 226), (520, 246), (506, 268)):
                c.solid(ellipse(px + a, py + b, 7, 7), dot, depth=2, width=1.6, edge="#32104f")
            c.arrow([(px + 414, py + 230), (px + 470, py + 230)], 6, "#c0202a", 21)
    c.solid(ellipse(60, 857, 9, 9), dot, depth=2, width=1.8, edge="#32104f")
    c.text(156, 857, "messenger", 25)
    c.solid(rounded(290, 838, 304, 876, 6), "#5ab07a", depth=5, width=2.2, edge="#154a2c")
    c.text(382, 857, "receptor", 25)
    shape = [(17, -8), (27, -26), (4, -36), (-24, -26), (-34, 0), (-24, 26), (4, 36), (27, 26), (17, 8), (2, 0)]
    c.solid(place(smooth(shape, True, 4), 512, 857, 0, 0.5), "#f0a83a", depth=5, width=2.4, edge="#6a3f08")
    c.text(600, 857, "enzyme", 25)
    c.solid(rounded(722, 840, 748, 874, 8), "#f0d03a", depth=5, width=2.4, edge="#6a5208")
    c.text(808, 857, "pump", 25)
    c.solid(rounded(904, 841, 944, 873, 12), "#b8dcb0", depth=6, width=2.4, edge="#2a5a24")
    c.text(1036, 857, "helper cell", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q34: cuts beside the spinal cord ---------------------------------------------------------------------------------
def make_four_cuts_near_the_cord(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfaf7")
    sense, move = "#3f7fd0", "#d0504a"
    for part, (px, py) in zip(spec.parts, corners):
        sx, sy = px + 168, py + 206
        _cord(c, sx, sy, 1.12)
        # two roots join into one nerve and part again
        upper = [(sx + 44, sy - 38), (sx + 92, sy - 66), (sx + 140, sy - 52), (sx + 190, sy - 8), (sx + 260, sy - 6), (sx + 316, sy - 40), (px + 512, py + 104)]
        lower = [(sx + 40, sy + 30), (sx + 92, sy + 58), (sx + 140, sy + 46), (sx + 190, sy + 8), (sx + 260, sy + 6), (sx + 316, sy + 40), (px + 486, py + 300)]
        c.solid(ellipse(sx + 122, sy - 63, 32, 24), "#dce6f6", depth=7, shadow=1, width=2.6, edge="#24456e")
        _nerve(c, upper, sense, 9)
        _nerve(c, lower, move, 9)
        c.solid(ellipse(sx + 122, sy - 72, 12, 11), sense, depth=4, width=2.2, edge=_dark(sense))
        _cell(c, sx + 38, sy + 28, move, 10)
        c.solid(rounded(px + 502, py + 62, px + 558, py + 146, 8), "#f6d0b4", depth=9, shadow=3, width=2.8, edge="#7a4a2a")
        for k in range(3):
            c.line([(px + 504, py + 82 + 23 * k), (px + 522, py + 82 + 23 * k)], 4, sense)
        for k in range(3):
            c.solid(smooth([(px + 474, py + 284 + 22 * k), (px + 516, py + 272 + 22 * k), (px + 558, py + 284 + 22 * k), (px + 516, py + 296 + 22 * k)], True), "#d0463e", depth=7, shadow=1, width=2.4, edge="#5a1512")
        cuts = {"back": (sx + 74, sy - 58), "front": (sx + 88, sy + 57), "mixed": (sx + 226, sy)}
        if part in cuts:
            x, y = cuts[part]
            tall = 36 if part == "mixed" else 27
            c.line([(x, y - tall), (x, y + tall)], 15, "#fbfaf7")
            c.line([(x - 7, y - tall - 6), (x + 7, y + tall + 6)], 5, INK)
            c.line([(x + 7, y - tall - 6), (x - 7, y + tall + 6)], 5, INK)
        assert part in cuts or all(CORD_CUTS[part])
    _nerve(c, [(56, 857), (102, 857)], sense, 9)
    c.text(242, 857, "from skin to cord", 25)
    _nerve(c, [(420, 857), (466, 857)], move, 9)
    c.text(622, 857, "from cord to muscle", 25)
    c.line([(840, 840), (854, 874)], 5, INK)
    c.line([(854, 840), (840, 874)], 5, INK)
    c.text(900, 857, "cut", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q35: the stops of four senses -------------------------------------------------------------------------------------------
def make_four_sense_paths(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#faf8f6")
    tones = {"taste": "#c0402a", "smell": "#c0402a", "sight": "#c0402a", "hearing": "#c0402a"}
    for part, (px, py) in zip(spec.parts, corners):
        # the brain from the left, front on the left
        c.solid(smooth([(px + 300, py + 270), (px + 312, py + 306), (px + 318, py + 372), (px + 356, py + 372), (px + 358, py + 300), (px + 372, py + 262)]), "#e8c8a0", depth=9, shadow=2, width=3, edge="#6a4a24")
        c.solid(ellipse(px + 438, py + 270, 62, 43), "#d8a090", depth=13, shadow=3, width=3, edge="#6a2f24")
        for k in range(4):
            c.line(smooth([(px + 392, py + 250 + 13 * k), (px + 440, py + 242 + 15 * k), (px + 488, py + 254 + 11 * k)]), 2.2, "#9a5a4a")
        c.solid(smooth([(px + 146, py + 214), (px + 138, py + 146), (px + 190, py + 78), (px + 290, py + 46), (px + 400, py + 52), (px + 490, py + 104), (px + 520, py + 180), (px + 500, py + 232), (px + 420, py + 240), (px + 350, py + 262), (px + 270, py + 276), (px + 216, py + 246)], True), "#f0bcb0", depth=25, shadow=5, width=3.6, edge="#7a3428")
        for path in ([(230, 98), (262, 124), (236, 158)], [(300, 62), (318, 104), (296, 140)], [(372, 62), (366, 106), (394, 142)], [(436, 90), (430, 128), (458, 156)], [(188, 190), (236, 204), (288, 196), (346, 176), (396, 176)], [(480, 176), (448, 196), (420, 194)], [(270, 246), (320, 230), (376, 220)]):
            c.line(smooth([(px + a, py + b) for a, b in path]), 3, "#c07a6c")
        spots = {"medulla": (336, 318), "thalamus": (340, 206)}
        organ = {"taste": (120, 336), "smell": (98, 236), "sight": (96, 256), "hearing": (222, 338)}[part]
        end = {"taste": (262, 176), "smell": (232, 226), "sight": (492, 178), "hearing": (326, 168)}[part]
        stops = [organ]
        for stop in SENSES[part][1:]:
            stops.append(end if stop == "cortex" else (170, 238) if stop == "bulb" else spots[stop])
        path = [(px + a, py + b) for a, b in stops]
        c.line(path, 11, "#ffffff")
        c.line(path, 6.4, tones[part])
        ox, oy = path[0]
        if part == "taste":
            c.solid(smooth([(ox - 38, oy + 6), (ox - 26, oy - 21), (ox + 8, oy - 26), (ox + 36, oy - 7), (ox + 36, oy + 17), (ox - 8, oy + 24)], True), "#e8707a", depth=11, shadow=2, width=2.8, edge="#6a1420")
            for a, b in ((-20, -4), (-4, -11), (12, -7), (-10, 8), (8, 7)):
                c.solid(ellipse(ox + a, oy + b, 4, 4), "#f8b0b4", depth=1, width=1.2, edge="#8a2434")
        elif part == "smell":
            c.solid(smooth([(ox + 24, oy - 44), (ox + 4, oy - 8), (ox - 20, oy + 22), (ox - 4, oy + 36), (ox + 26, oy + 32)]), "#f6d0b4", depth=9, shadow=2, width=2.8, edge="#7a4a2a")
            c.solid(ellipse(ox + 8, oy + 27, 9, 5), "#6a3a2a", depth=1, width=1.6, edge="#3a1a10")
        elif part == "sight":
            c.solid(ellipse(ox, oy, 31, 31), "#ffffff", depth=9, shadow=2, width=2.8, edge="#3a4a5a")
            c.solid(ellipse(ox - 19, oy, 9, 17), "#5a9ad0", depth=4, width=2, edge="#1f3f5a")
            c.solid(ellipse(ox - 23, oy, 4, 9), "#101820", depth=1, width=1, edge="#101820")
        else:
            c.solid(smooth([(ox + 4, oy + 34), (ox - 22, oy + 12), (ox - 28, oy - 20), (ox - 4, oy - 38), (ox + 22, oy - 22), (ox + 18, oy + 2), (ox + 6, oy + 14)], True), "#f6d0b4", depth=10, shadow=2, width=2.8, edge="#7a4a2a")
            c.line(smooth([(ox - 14, oy + 2), (ox - 14, oy - 18), (ox, oy - 25), (ox + 10, oy - 14), (ox + 1, oy + 2)]), 3, "#a86a44")
        for k, (x, y) in enumerate(path[1:]):
            tone = "#ffd23a" if k < len(path) - 2 else "#c0402a"
            c.solid(ellipse(x, y, 14, 14), tone, depth=4, shadow=1, width=2.8, edge="#5a1a10")
    c.line([(60, 857), (108, 857)], 6.4, "#c0402a")
    c.text(252, 857, "path of the signal", 25)
    c.solid(ellipse(420, 857, 14, 14), "#ffd23a", depth=4, width=2.6, edge="#5a1a10")
    c.text(560, 857, "stop on the way", 25)
    c.solid(ellipse(720, 857, 14, 14), "#c0402a", depth=4, width=2.6, edge="#5a1a10")
    c.text(884, 857, "end in the big brain", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q36: the weakest light seen, minute by minute in the dark --------------------------------------------------------------------
def make_seeing_in_the_dark_curves(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8f9fc")
    for part, (px, py) in zip(spec.parts, corners):
        cones, takeover = DARK[part]
        left, right, base, top = px + 128, px + 548, py + 300, py + 52
        c.solid([(left, top), (right, top), (right, base), (left, base)], "#ffffff", depth=0, width=1, edge="#dde2ea")
        wide = right - left
        for k in range(1, 4):
            c.line([(left + wide * k / 4, top), (left + wide * k / 4, base)], 1.4, "#e4e8ef")
        path, turn = [], None
        for step in range(0, 201):
            t = 40 * step / 200
            cone = 4.0 + 3.2 * math.exp(-t / 2.4) if cones else 99.0
            rod = 99.0
            if takeover is not None:
                rod = 0.6 + (3.4 * math.exp(-(t - takeover) / 5) if takeover else 7.2 * math.exp(-t / 6.4))
                if takeover and t < takeover:
                    rod = 99.0
            level = min(cone, rod)
            path.append((left + wide * t / 40, base - 14 - 28 * level, rod < cone))
        for a, b in zip(path, path[1:]):
            c.line([a[:2], b[:2]], 6.4, "#3a4a8a" if b[2] else "#e08a1e")
        for a, b in zip(path, path[1:]):
            if turn is None and b[2] and not a[2]:
                turn = b
                c.solid(ellipse(b[0], b[1], 7, 7), "#ffffff", depth=1, width=3, edge="#3a4a8a")
        c.arrow([(left, base), (left, top - 16)], 4, INK, 16)
        c.arrow([(left, base), (right + 8, base)], 4, INK, 16)
        for k in range(5):
            c.text(left + wide * k / 4, base + 24, str(10 * k), 21)
        c.text((left + right) / 2, base + 56, "minutes in the dark", 22)
        c.solid(ellipse(px + 102, py + 92, 14, 14), "#f8d03a", depth=3, width=2.2, edge="#a86a08")
        for j in range(8):
            a = math.tau * j / 8
            c.line([(px + 102 + 18 * math.cos(a), py + 92 + 18 * math.sin(a)), (px + 102 + 24 * math.cos(a), py + 92 + 24 * math.sin(a))], 3, "#e8a01e")
        c.solid(ellipse(px + 104, py + 276, 6, 6), "#f8d03a", depth=2, width=1.8, edge="#a86a08")
    c.line([(60, 857), (108, 857)], 6.4, "#e08a1e")
    c.text(214, 857, "cones at work", 25)
    c.line([(360, 857), (408, 857)], 6.4, "#3a4a8a")
    c.text(506, 857, "rods at work", 25)
    c.solid(ellipse(652, 857, 13, 13), "#f8d03a", depth=3, width=2.2, edge="#a86a08")
    for j in range(8):
        a = math.tau * j / 8
        c.line([(652 + 17 * math.cos(a), 857 + 17 * math.sin(a)), (652 + 22 * math.cos(a), 857 + 22 * math.sin(a))], 3, "#e8a01e")
    c.text(872, 857, "weakest light that is seen", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
