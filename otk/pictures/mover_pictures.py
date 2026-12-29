"""Rows of DNA, counts of recessive turtles, a muscle fibre, soft bodies and joints.

Drawn with the illustration kit from ``otk.sets._support.mover_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

BONE, BONE_EDGE = "#f3ead6", "#8a7a5a"
VIOLET = "#8a6fc0"


# ---- Q91: rows of DNA letters -----------------------------------------------
def make_dna_letter_rows(spec) -> Path:
    from otk.sets._support.mover_diagrams import ROWS, STANDARD
    c = Canvas(1240, 640)
    c.solid(rounded(12, 12, 1228, 628, 30), "#fbfcfd", depth=0, width=2.2, edge="#c3ced9")
    c.solid(rounded(30, 30, 1210, 138, 20), "#fdf3d8", depth=0, width=2, edge="#d9c07a")
    tones = {"A": "#4fae5a", "T": "#e8902a", "G": "#5a5fc0", "C": "#2f9fc0"}

    def row(y, letters):
        for k, letter in enumerate(letters):
            x = 150 + 51.5 * k + 6 * (k // 5)
            c.solid(rounded(x, y - 27, x + 46, y + 27, 7), tones[letter], depth=6, width=1.8)
            c.text(x + 23, y, letter, 31, "#ffffff")
    c.solid(place([(0, -30), (9, -9), (31, -9), (14, 5), (20, 27), (0, 14), (-20, 27), (-14, 5), (-31, -9), (-9, -9)], 88, 85), "#f0b82a", depth=7, width=2.4, edge="#7a5414")
    row(84, STANDARD)
    for i, part in enumerate(spec.parts):
        y = 198 + 112 * i
        c.solid(ellipse(88, y, 27, 27), "#ffffff", depth=0, shadow=3, width=3)
        c.text(88, y, str(i + 1), 32)
        row(y, ROWS[part])
    return c.save(spec.asset_id)


# ---- Q92: recessive turtles in a hundred ------------------------------------
def make_recessive_counts(spec) -> Path:
    from otk.sets._support.mover_diagrams import RECESSIVES
    c = Canvas(1200, 885)
    corners = _panels(c, "#d5edf5")

    def turtle(x, y, tone, edge):
        for a in (-40, 40, 140, 220):
            c.solid(place(ellipse(16, 0, 6, 3.4), x, y, a), mix(tone, "#ffffff", 0.2), depth=0, width=1.4, edge=edge)
        c.solid(ellipse(x + 17, y, 5.4, 4.6), mix(tone, "#ffffff", 0.2), depth=0, width=1.4, edge=edge)
        c.solid(ellipse(x, y, 13.5, 11), tone, depth=4, width=1.8, edge=edge)
        c.line([(x - 5, y - 8), (x - 5, y + 8)], 1.4, edge)
        c.line([(x + 5, y - 8), (x + 5, y + 8)], 1.4, edge)
    for number, (part, (px, py)) in enumerate(zip(spec.parts, corners)):
        pale = {(k * 37 + 13 * number + 5) % 100 for k in range(RECESSIVES[part])}
        for k in range(100):
            x, y = px + 118 + 46 * (k % 10), py + 31 + 36.5 * (k // 10)
            if k in pale:
                turtle(x, y, "#ffd84a", "#a5341a")
            else:
                turtle(x, y, "#4f8f5a", "#1f4a2a")
    turtle(320, 857, "#4f8f5a", "#1f4a2a")
    c.text(432, 857, "AA or Aa", 27)
    turtle(610, 857, "#ffd84a", "#a5341a")
    c.text(664, 857, "aa", 27)
    c.text(870, 857, "100 turtles each", 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q98: calcium in a muscle fibre -----------------------------------------
def make_calcium_store(spec) -> Path:
    c = Canvas(1240, 880)
    c.solid(rounded(12, 12, 1228, 868, 30), "#fdf3f0", depth=0, width=2.2, edge="#c3ced9")
    # surface membrane dipping in as a tubule between two sacs
    for x0, x1 in ((40, 556), (684, 1200)):
        c.solid(rounded(x0, 150, x1, 184, 16), "#e8b04a", depth=9, width=2.8, edge="#7a5414")
    for s in (-1, 1):
        c.solid(rounded(620 + s * 48 - 16, 150, 620 + s * 48 + 16, 486, 16), "#e8b04a", depth=9, width=2.8, edge="#7a5414")
    c.solid(rounded(556, 466, 684, 500, 16), "#e8b04a", depth=9, width=2.8, edge="#7a5414")
    c.solid([(589, 140), (651, 140), (651, 466), (589, 466)], "#fdf3f0", depth=0, width=0.1, edge="#fdf3f0")
    for y in (176, 256, 336):
        c.solid([(626, y - 34), (650, y - 34), (634, y - 8), (650, y - 8), (610, y + 32), (624, y + 2), (608, y + 2)], "#f0a81a", depth=5, width=2, edge="#7a4a0a")
    for s in (-1, 1):
        sac = [(620 + s * 92, 240), *smooth([(620 + s * 92, 240), (620 + s * 250, 226), (620 + s * 470, 246), (620 + s * 540, 330), (620 + s * 470, 420), (620 + s * 250, 440), (620 + s * 92, 470)])[1:]]
        c.solid(sac, "#bcd8f0", depth=26, shadow=4, width=4, edge="#2f5a8a")
        for k in range(24):
            x, y = 620 + s * (130 + 47 * (k % 8) + 21 * (k // 8 % 2)), 276 + 46 * (k // 8) + 9 * (k * 2 % 3)
            c.solid(ellipse(x, y, 10, 10), "#d0304a", depth=4, width=1.6, edge="#5a0f1c")
        x = 620 + s * 300                                  # open channel letting calcium out
        c.solid([(x - 36, 412), (x - 13, 412), (x - 13, 470), (x - 36, 470)], VIOLET, depth=7, width=2.6, edge="#4a2f7a")
        c.solid([(x + 13, 412), (x + 36, 412), (x + 36, 470), (x + 13, 470)], VIOLET, depth=7, width=2.6, edge="#4a2f7a")
        for k in range(6):
            c.solid(ellipse(x + (7 if k % 2 else -7) * (1 + k * 0.5), 428 + 28 * k, 10, 10), "#d0304a", depth=4, width=1.6, edge="#5a0f1c")
    # one thin and one thick filament
    for k in range(38):
        c.solid(ellipse(60 + 30 * k, 640 + (9 if k % 2 else -9), 18, 16), "#f0a090", depth=7, width=2, edge="#8a3a34")
    c.line(smooth([(46 + 38 * k, 640 + (12 if k % 2 else -12)) for k in range(31)]), 7, "#3f7a5a")
    for k in range(5):
        x = 176 + 222 * k
        c.solid(ellipse(x, 616, 24, 16), "#6fb88a", depth=6, width=2.4, edge="#1f5a3a")
        c.solid(ellipse(x, 598, 10, 10), "#d0304a", depth=4, width=1.6, edge="#5a0f1c")
    c.solid(rounded(110, 784, 1130, 826, 20), "#8f9fc4", depth=17, shadow=3, width=3, edge="#2f3f6a")
    for k in range(6):
        x = 196 + 158 * k
        c.line(smooth([(x, 790), (x + 18, 754), (x + 30, 712)]), 17, "#2f3f6a")
        c.line(smooth([(x, 790), (x + 18, 754), (x + 30, 712)]), 11, "#8f9fc4")
        c.solid(place(ellipse(0, 0, 29, 20), x + 34, 694, -52), "#5a6fb0", depth=10, width=2.8, edge="#1f2f5a")
    places = {"store": ((300, 300), (110, 90)), "actin": ((1064, 616), (1160, 540)), "head": ((546, 690), (628, 740)), "tubule": ((572, 300), (440, 90))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q99: soft bodies and a hard one ----------------------------------------
def make_soft_body_moves(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#e6f3f9")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 200
        if part == "earthworm":                            # thick and thin stretches along the body
            c.solid(rounded(px + 74, py + 268, px + 562, py + 372, 22), "#b98a5a", depth=0, width=2, edge="#6a4420")
            spine = smooth([(px + 104, py + 246), (px + 200, py + 176), (px + 310, py + 222), (px + 420, py + 150), (px + 536, py + 190)])
            for k in range(43):
                q = spine[int((len(spine) - 1) * k / 42)]
                r = 25 + 10 * math.sin(k * 0.42)
                tone = "#d98a80" if not 11 < k < 16 else "#eeb49a"
                c.solid(ellipse(*q, r * 0.72, r), tone, depth=6, width=2, edge="#8a3f3a")
            for x, y, d in ((196, 118, 1), (424, 92, 1)):
                c.arrow([(px + x - 34 * d, py + y), (px + x + 40 * d, py + y - 14)], 7, INK, 21)
        elif part == "jellyfish":
            bell = [(cx - 128, cy + 6), *smooth([(cx - 128, cy + 6), (cx - 112, cy - 92), (cx, cy - 158), (cx + 112, cy - 92), (cx + 128, cy + 6)])[1:], *smooth([(cx + 128, cy + 6), (cx + 78, cy - 14), (cx, cy + 12), (cx - 78, cy - 14), (cx - 128, cy + 6)])[1:-1]]
            for k in range(7):
                x = cx - 102 + 34 * k
                c.line(smooth([(x, cy), (x + 13, cy + 48), (x - 11, cy + 100), (x + 7, cy + 160)]), 5, "#b05a9a")
            for k in range(3):
                x = cx - 34 + 34 * k
                pts = smooth([(x, cy), (x - 12, cy + 38), (x + 12, cy + 76), (x, cy + 118)])
                c.line(pts, 17, "#a54a8a")
                c.line(pts, 11, "#f2b0d8")
            c.solid(bell, "#eba5d2", depth=32, shadow=4, width=3.4, edge="#a54a8a")
            for k in range(4):
                c.solid(ellipse(cx - 48 + 32 * k, cy - 72, 13, 17), "#f7d3ea", depth=4, width=2, edge="#a54a8a")
            for s in (-1, 1):
                c.arrow([(cx + s * 196, cy - 40), (cx + s * 140, cy - 34)], 7, INK, 21)
            c.arrow([(cx + 188, cy + 40), (cx + 188, cy + 122)], 9, "#2f7fb8", 26)
        elif part == "sea_cucumber":
            c.solid(rounded(px + 74, py + 300, px + 562, py + 374, 22), "#ecd9a5", depth=0, width=2, edge="#b9a06a")
            for k in range(15):
                x = px + 168 + 23 * k
                c.line([(x, py + 278), (x + 5, py + 310)], 8, "#7a4a2a")
                c.solid(ellipse(x + 5, py + 313, 9, 5), "#e8b98a", depth=2, width=1.6, edge="#7a4a2a")
            c.solid(smooth([(px + 124, py + 214), (px + 172, py + 156), (px + 300, py + 134), (px + 430, py + 148), (px + 508, py + 194), (px + 506, py + 248), (px + 424, py + 288), (px + 270, py + 292), (px + 158, py + 272)], True), "#a5653a", depth=34, shadow=5, width=3.6, edge="#4a2410")
            for k in range(19):
                x, y = px + 178 + 44 * (k % 7) + 20 * (k // 7 % 2), py + 172 + 34 * (k // 7) + 6 * (k * 2 % 3)
                c.solid(ellipse(x, y, 9, 8), "#d9945a", depth=4, width=1.6, edge="#5a2a10")
            for k in range(7):
                a = math.radians(-66 + 22 * k)
                tip = (px + 506 + 50 * math.cos(a), py + 220 + 56 * math.sin(a))
                c.line([(px + 500, py + 220), tip], 7, "#7a4a2a")
                for b in (-0.5, 0.5):
                    c.line([tip, (tip[0] + 14 * math.cos(a + b), tip[1] + 14 * math.sin(a + b))], 5, "#d9945a")
        else:                                              # lobster seen from above
            shell, edge = "#c8452f", "#5a140c"
            for s in (-1, 1):
                for k in range(4):
                    x = cx + 10 - 27 * k
                    c.line([(x, cy + s * 36), (x - 12, cy + s * 82), (x + 14 - 20 * k, cy + s * 118)], 8, edge)
                c.line([(cx + 58, cy + s * 34), (cx + 108, cy + s * 86), (cx + 148, cy + s * 88)], 21, edge)
                c.line([(cx + 58, cy + s * 34), (cx + 108, cy + s * 86), (cx + 148, cy + s * 88)], 14, shell)
                claw = [(134, 88), (156, 56), (206, 52), (246, 72), (204, 80), (244, 96), (206, 122), (158, 118)]
                c.solid(smooth([(cx + u, cy + s * v) for u, v in claw], True), shell, depth=13, shadow=2, width=3, edge=edge)
                c.line(smooth([(cx + 104, cy + s * 10), (cx + 176, cy + s * 28), (cx + 238, cy + s * 14)]), 3.4, edge)
            for k in range(6):
                x, half = cx - 62 - 26 * k, 40 - 3.4 * k
                c.solid(rounded(x - 20, cy - half, x + 16, cy + half, 14), shell, depth=9, width=2.8, edge=edge)
            for a in (-50, -25, 0, 25, 50):
                c.solid(place(ellipse(-32, 0, 24, 13), cx - 204, cy, a), shell, depth=6, width=2.4, edge=edge)
            c.solid(smooth([(cx - 58, cy - 44), (cx + 20, cy - 54), (cx + 88, cy - 34), (cx + 122, cy), (cx + 88, cy + 34), (cx + 20, cy + 54), (cx - 58, cy + 44)], True), shell, depth=24, shadow=3, width=3.2, edge=edge)
            c.line(smooth([(cx - 20, cy - 46), (cx - 4, cy), (cx - 20, cy + 46)]), 3.4, edge)
            for s in (-1, 1):
                c.solid(ellipse(cx + 98, cy + s * 19, 8, 8), "#1f1a18", depth=3, width=1.4)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q100: shapes of joints -------------------------------------------------
def make_joint_shapes(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f4f7fb")
    red = "#c0202a"
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 200
        if part == "ball":
            c.solid(smooth([(cx - 176, cy - 150), (cx - 40, cy - 168), (cx + 6, cy - 128), (cx - 34, cy - 60), (cx - 48, cy), (cx - 26, cy + 62), (cx - 62, cy + 112), (cx - 150, cy + 84), (cx - 186, cy - 30)], True), BONE, depth=28, shadow=5, width=3.4, edge=BONE_EDGE)
            c.line(smooth([(cx + 6, cy - 122), (cx - 30, cy - 60), (cx - 42, cy), (cx - 24, cy + 58)]), 13, "#9fc8e0")
            shaft = [(cx + 62, cy - 34), *smooth([(cx + 62, cy - 34), (cx + 130, cy - 26), (cx + 168, cy + 40), (cx + 176, cy + 184)])[1:], (cx + 112, cy + 184), *smooth([(cx + 112, cy + 184), (cx + 104, cy + 84), (cx + 78, cy + 40), (cx + 40, cy + 34)])[1:]]
            c.solid(shaft, BONE, depth=22, shadow=4, width=3.4, edge=BONE_EDGE)
            c.solid(ellipse(cx + 24, cy - 14, 64, 64), BONE, depth=26, width=3.4, edge=BONE_EDGE)
            c.arrow(smooth([(cx + 200, cy + 120), (cx + 224, cy + 40), (cx + 196, cy - 34)]), 8, red, 24)
            c.arrow([(cx + 60, cy + 132), (cx - 2, cy + 156)], 8, red, 24)
            c.arrow(smooth([(cx + 88, cy + 114), (cx + 142, cy + 138), (cx + 200, cy + 112)]), 8, red, 24)
        elif part == "hinge":
            c.solid([(cx - 50, cy - 182), (cx + 34, cy - 182), *smooth([(cx + 34, cy - 182), (cx + 30, cy - 90), (cx + 58, cy - 38)])[1:], *smooth([(cx + 58, cy - 38), (cx + 34, cy + 28), (cx - 34, cy + 30), (cx - 66, cy - 30)])[1:], *smooth([(cx - 66, cy - 30), (cx - 42, cy - 92), (cx - 50, cy - 182)])[1:-1]], BONE, depth=24, shadow=4, width=3.4, edge=BONE_EDGE)
            c.solid([(cx - 82, cy - 14), *smooth([(cx - 82, cy - 14), (cx - 46, cy + 42), (cx + 26, cy + 46), (cx + 78, cy + 6)])[1:], *smooth([(cx + 78, cy + 6), (cx + 150, cy + 56), (cx + 238, cy + 82)])[1:], (cx + 222, cy + 146), *smooth([(cx + 222, cy + 146), (cx + 112, cy + 126), (cx - 10, cy + 112), (cx - 84, cy + 60), (cx - 104, cy + 10)])[1:]], BONE, depth=22, shadow=4, width=3.4, edge=BONE_EDGE)
            c.line(smooth([(cx - 72, cy - 10), (cx - 40, cy + 38), (cx + 26, cy + 41), (cx + 70, cy + 8)]), 9, "#9fc8e0")
            c.arrow(smooth([(cx + 212, cy + 56), (cx + 196, cy - 36), (cx + 130, cy - 108)]), 9, red, 26)
        elif part == "pivot":                              # a ring turning about a peg
            c.solid(rounded(cx - 33, cy - 172, cx + 33, cy + 70, 30), BONE, depth=22, shadow=3, width=3.4, edge=BONE_EDGE)
            c.solid(smooth([(cx - 134, cy + 116), (cx - 70, cy + 58), (cx + 70, cy + 58), (cx + 134, cy + 116), (cx + 90, cy + 172), (cx - 90, cy + 172)], True), BONE, depth=26, shadow=4, width=3.4, edge=BONE_EDGE)
            ring = [(cx + 146 * math.cos(math.radians(t)), cy - 20 + 52 * math.sin(math.radians(t))) for t in range(-24, 205, 4)]
            c.line(ring, 50, BONE_EDGE)
            c.line(ring, 43, "#e6d5b0")
            back = [(cx + 146 * math.cos(math.radians(t)), cy - 20 + 52 * math.sin(math.radians(t))) for t in range(204, 337, 4)]
            for pts in (back[:13], back[-13:]):
                c.line(pts, 50, BONE_EDGE)
                c.line(pts, 43, "#d6c49c")
            c.line(ring[:4], 43, "#e6d5b0")
            c.line(ring[-4:], 43, "#e6d5b0")
            c.arrow(smooth([(cx - 96, cy - 124), (cx, cy - 98), (cx + 96, cy - 124)]), 9, red, 26)
        else:                                              # two flat faces sliding
            c.solid(smooth([(cx - 170, cy - 26), (cx - 150, cy - 116), (cx - 20, cy - 150), (cx + 110, cy - 116), (cx + 124, cy - 28), (cx - 20, cy - 16)], True), BONE, depth=26, shadow=4, width=3.4, edge=BONE_EDGE)
            c.solid(smooth([(cx - 112, cy + 26), (cx + 30, cy + 14), (cx + 172, cy + 24), (cx + 162, cy + 112), (cx + 30, cy + 146), (cx - 104, cy + 112)], True), BONE, depth=26, shadow=4, width=3.4, edge=BONE_EDGE)
            c.line(smooth([(cx - 140, cy - 6), (cx, cy), (cx + 142, cy - 2)]), 13, "#9fc8e0")
            c.arrow([(cx - 76, cy - 76), (cx + 56, cy - 76)], 9, red, 26)
            c.arrow([(cx + 90, cy + 80), (cx - 42, cy + 80)], 9, red, 26)
    _letters(c, corners)
    return c.save(spec.asset_id)
