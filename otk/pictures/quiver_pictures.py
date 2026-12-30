"""Heart traces, a mimosa joint, growth signals, sprays, stomata heights and cuts in the brainstem.

Drawn with the illustration kit from ``otk.sets._support.quiver_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.quiver_diagrams import CUTS, HEIGHTS, SPRAYS, TRACES

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


GREEN, LEAF_EDGE = "#7ab85a", "#2a5a1f"


# ---- Q21: heart traces --------------------------------------------------------------------------
def make_four_heart_traces(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fffafa")
    for part, (px, py) in zip(spec.parts, corners):
        small, tall = TRACES[part]
        left, right, top, low = px + 82, px + 558, py + 74, py + 342
        c.solid([(left, top), (right, top), (right, low), (left, low)], "#fff4f2", depth=0, width=2, edge="#e0a8a0")
        for k in range(1, 28):
            c.line([(left + 17 * k, top), (left + 17 * k, low)], 1 if k % 4 else 2, "#f2cfc8")
        for k in range(1, 16):
            c.line([(left, top + 16.8 * k), (right, top + 16.8 * k)], 1 if k % 4 else 2, "#f2cfc8")
        base = py + 236
        wide = right - left

        def bump(t, at, height, spread):
            return height * math.exp(-((t - at) / spread) ** 2)
        firsts = [wide * (k + 0.34) / small for k in range(small)]
        if part == "blocked":
            beats = [firsts[k] + 25 for k in (0, 1, 3, 4)]
        elif small:
            beats = [a + (25 if small < 8 else 17) for a in firsts]
        else:
            beats = [wide * (k + 0.5) / tall for k in range(tall)]
        k = 0.72 if small > 8 else 1
        path = []
        for step in range(0, 953):
            t = step / 2
            y = sum(bump(t, a, 14, 5.6 * k) for a in firsts)
            for b in beats:
                y += bump(t, b, 120, 2.6) - bump(t, b - 5, 13, 2.2) - bump(t, b + 5.4, 28, 2.4) + bump(t, b + 27 * k, 23, 8.4 * k)
            path.append((left + t, base - y))
        c.line(path, 4, "#a01f2a")
        c.arrow([(px + 252, py + 48), (px + 88, py + 48)], 3.4, INK, 13)
        c.arrow([(px + 388, py + 48), (px + 552, py + 48)], 3.4, INK, 13)
        c.text(px + 320, py + 48, "6 seconds", 22)
    x0 = 130
    c.line([(x0 + t / 2, 866 - 11 * math.exp(-((t / 2 - 20) / 8) ** 2)) for t in range(81)], 4, "#a01f2a")
    c.text(330, 857, "upper rooms fire", 25)
    c.line([(620, 868), (634, 868), (640, 841), (646, 874), (651, 868), (666, 868)], 4, "#a01f2a")
    c.text(828, 857, "lower rooms squeeze", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q26: a touched mimosa leaf ----------------------------------------------------------------------
def make_mimosa_joint(spec) -> Path:
    c = Canvas(1200, 800)
    # the whole leaf, small, on the left
    c.line(smooth([(150, 720), (146, 520), (152, 330), (146, 90)]), 25, "#3f5a2a")
    c.line(smooth([(150, 720), (146, 520), (152, 330), (146, 90)]), 18, "#8ab86a")
    c.line(smooth([(156, 330), (206, 352), (252, 430), (286, 520)]), 13, "#3f5a2a")
    c.line(smooth([(156, 330), (206, 352), (252, 430), (286, 520)]), 8, "#8ab86a")
    c.solid(place(ellipse(0, 0, 27, 16), 178, 338, 20), "#c8a85a", depth=8, shadow=2, width=2.8, edge="#5a4414")
    for turn in (62, 84, 108):
        a = math.radians(turn)
        tip = (286 + 176 * math.cos(a), 520 + 176 * math.sin(a))
        c.line([(286, 520), tip], 5, "#3f5a2a")
        for k in range(1, 9):
            q = (286 + 20 * k * math.cos(a), 520 + 20 * k * math.sin(a))
            for s in (-1, 1):
                c.solid(place(smooth([(0, 0), (16, -5), (31, 0), (16, 5)], True), *q, turn + 13 * s), "#6aa84a", depth=3, width=1.6, edge="#234a14")
    # the joint, large
    for a, b in (((190, 318), (520, 118)), ((190, 358), (520, 676))):
        c.line([a, b], 2.4, "#8a8a7a")
    c.solid(rounded(520, 100, 1130, 700, 30), "#fdfaf0", depth=8, shadow=5, width=3, edge="#8a8a7a")
    joint = smooth([(560, 230), (680, 190), (820, 226), (950, 330), (1056, 480)]) + smooth([(956, 560), (846, 474), (740, 440), (640, 470), (560, 500)])
    c.solid(joint, "#e8dfb0", depth=10, shadow=3, width=3.6, edge="#5a5a24")
    def between(points, x):
        for (x0, y0), (x1, y1) in zip(points, points[1:]):
            if x0 <= x <= x1:
                return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
        return points[-1][1]
    roof = [(560, 230), (680, 190), (820, 226), (950, 330), (1056, 480)]
    core = [(560, 372), (680, 348), (800, 378), (900, 448), (990, 540)]
    floor = [(560, 500), (640, 470), (740, 440), (846, 474), (956, 560)]
    for row in range(3):
        for k in range(6 - row // 2):
            x = 598 + 58 * k
            f = 0.2 + 0.29 * row

            def level(at, f=f):
                return between(roof, at) * (1 - f) + between(core, at) * f
            turn = math.degrees(math.atan2(level(x + 20) - level(x - 20), 40))
            c.solid(place(rounded(-24, -18, 24, 18, 12), x, level(x), turn), "#a8d8ee", depth=9, shadow=1, width=2.6, edge="#2f6a8a")
    for row in range(2):
        for k in range(5):
            x = 598 + 58 * k + 14 * row
            f = 0.36 + 0.36 * row

            def under(at, f=f):
                return between(core, at) * (1 - f) + between(floor, at) * f
            turn = math.degrees(math.atan2(under(x + 20) - under(x - 20), 40))
            shape = [(-22, -9), (-8, -4), (8, -11), (22, -5), (18, 8), (4, 4), (-9, 11), (-21, 6)]
            c.solid(place(smooth(shape, True), x, under(x), turn), "#d8c89a", depth=4, width=2.4, edge="#6a5a24")
    c.line(smooth([(566, 372), (680, 348), (800, 378), (900, 448), (990, 540)]), 14, "#8a4a2a")
    c.line(smooth([(566, 372), (680, 348), (800, 378), (900, 448), (990, 540)]), 8, "#d89a6a")
    for x, y in ((650, 482), (752, 462), (838, 494)):
        c.arrow([(x, y), (x + 6, y + 58)], 5, "#2f7fc0", 19)
    c.arrow([(1042, 556), (1006, 634)], 8, INK, 26)
    for x, y in ((660, 576), (764, 556), (852, 588)):
        c.solid(smooth([(x, y - 17), (x + 11, y + 4), (x, y + 14), (x - 11, y + 4)], True), "#7ac0e8", depth=4, shadow=1, width=2, edge="#1f5a80")
    c.solid(smooth([(330, 751), (341, 772), (330, 782), (319, 772)], True), "#7ac0e8", depth=4, width=2, edge="#1f5a80")
    c.text(498, 768, "water leaving cells", 25)
    c.arrow([(700, 768), (748, 768)], 7, INK, 22)
    c.text(874, 768, "leaf stalk drops", 25)
    tips = {"joint": ((176, 334), (290, 220)), "lower": ((714, 416), (570, 620)), "upper": ((740, 238), (880, 150)), "leaflet": ((300, 640), (430, 690))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q27: what makes a plant part bend ------------------------------------------------------------------------
def make_bent_by_which_signal(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f4f9fc")

    def stalk(path, wide=13, tone=GREEN, edge=LEAF_EDGE):
        path = smooth(path)
        c.line(path, wide + 5, edge)
        c.line(path, wide, tone)

    def leaf(x, y, turn, k=1.0):
        c.solid(place(smooth([(0, 0), (30, -15), (64, 0), (30, 15)], True), x, y, turn, k), "#8aca62", depth=6, shadow=1, width=2.4, edge=LEAF_EDGE)
    for part, (px, py) in zip(spec.parts, corners):
        if part in ("pull", "wet"):
            c.solid([(px + 78, py + 126), (px + 560, py + 126), (px + 560, py + 366), (px + 78, py + 366)], "#d8b88a", depth=5, width=2.4, edge="#7a5a30")
            if part == "wet":
                c.solid(smooth([(px + 392, py + 128), (px + 420, py + 200), (px + 396, py + 280), (px + 430, py + 364)]) + [(px + 558, py + 364), (px + 558, py + 128)], "#8a6a48", depth=0, width=1, edge="#8a6a48")
                for k in range(14):
                    a, b = 440 + 104 * (k * 0.618 % 1), 154 + 190 * (k * 0.7549 % 1)
                    x, y = px + a, py + b
                    c.solid(smooth([(x, y - 14), (x + 9, y + 3), (x, y + 12), (x - 9, y + 3)], True), "#7ac0e8", depth=3, width=1.8, edge="#1f5a80")
            for k in range(26):
                a, b = 90 + (456 if part == "pull" else 290) * (k * 0.618 % 1), 144 + 210 * (k * 0.5698 % 1)
                c.solid(ellipse(px + a, py + b, 3.4, 2.6), "#a8824e", depth=0, width=0.6, edge="#a8824e")
            if part == "pull":
                stalk([(px + 220, py + 194), (px + 340, py + 194), (px + 392, py + 214), (px + 410, py + 268), (px + 412, py + 340)], 12, "#f6f0dc", "#8a7a4a")
                stalk([(px + 220, py + 194), (px + 180, py + 190), (px + 156, py + 150), (px + 152, py + 76)])
                leaf(px + 152, py + 84, -35)
                leaf(px + 152, py + 84, 215)
                c.solid(ellipse(px + 226, py + 194, 36, 25), "#c8905a", depth=9, shadow=2, width=3, edge="#5a3410")
                c.arrow([(px + 506, py + 168), (px + 506, py + 312)], 11, "#8a4ac0", 33)
            else:
                stalk([(px + 216, py + 160), (px + 218, py + 200), (px + 262, py + 244), (px + 330, py + 270), (px + 414, py + 282)], 12, "#f6f0dc", "#8a7a4a")
                stalk([(px + 216, py + 156), (px + 214, py + 110), (px + 216, py + 66)])
                leaf(px + 216, py + 74, -28)
                leaf(px + 216, py + 74, 208)
                c.solid(ellipse(px + 216, py + 160, 25, 34), "#c8905a", depth=9, shadow=2, width=3, edge="#5a3410")
        elif part == "sun":
            c.solid([(px + 196, py + 284), (px + 332, py + 284), (px + 314, py + 366), (px + 214, py + 366)], "#d08050", depth=13, shadow=4, width=3, edge="#5a2a10")
            c.solid(rounded(px + 186, py + 266, px + 342, py + 292, 6), "#d99060", depth=7, width=3, edge="#5a2a10")
            stalk([(px + 264, py + 268), (px + 262, py + 190), (px + 292, py + 130), (px + 362, py + 90)])
            leaf(px + 264, py + 200, 200)
            leaf(px + 280, py + 150, 15)
            leaf(px + 356, py + 94, -62, 0.8)
            leaf(px + 356, py + 94, 0, 0.8)
            x, y = px + 510, py + 76
            for j in range(12):
                a = math.tau * j / 12
                c.line([(x + 41 * math.cos(a), y + 41 * math.sin(a)), (x + 54 * math.cos(a), y + 54 * math.sin(a))], 6, "#e8a01e")
            c.solid(ellipse(x, y, 32, 32), "#f8d03a", depth=11, shadow=1, width=2.8, edge="#a86a08")
        else:
            for x, wide, hot in ((190, 13, 0), (446, 50, 1)):
                x, y = px + x, py + 176
                stalk([(x, py + 366), (x - 4, py + 270), (x, y + 30)])
                leaf(x, py + 330, -52, 1.3)
                leaf(x, py + 340, 236, 1.3)
                for s, k in ((-1, 1), (1, 1), (0, 0)):
                    c.solid(place(smooth([(-24, 30), (-34, -16), (-13, -74), (0, -84), (13, -74), (34, -16), (24, 30)], True), x + wide * 0.5 * s, y + 4, (wide * 0.62) * s), "#e8506a" if k else "#f07a8e", depth=11, shadow=1, width=2.8, edge="#6a1428")
                tx = x + 100
                c.solid(rounded(tx - 11, py + 176, tx + 11, py + 312, 11), "#ffffff", depth=3, shadow=1, width=2.4, edge="#5a6672")
                c.solid(ellipse(tx, py + 316, 17, 17), "#d9343a", depth=5, width=2.4, edge="#5a0f14")
                c.line([(tx, py + 310), (tx, py + (204 if hot else 274))], 9, "#d9343a")
            c.arrow([(px + 310, py + 100), (px + 366, py + 100)], 8, INK, 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q28: before and after four sprays -----------------------------------------------------------------------------
def make_four_sprays(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f9f3")

    def pot(x, y, k=1.0):
        c.solid([(x - 52 * k, y - 60 * k), (x + 52 * k, y - 60 * k), (x + 40 * k, y), (x - 40 * k, y)], "#d08050", depth=9, shadow=3, width=2.8, edge="#5a2a10")
        c.solid(rounded(x - 60 * k, y - 73 * k, x + 60 * k, y - 53 * k, 5), "#d99060", depth=5, width=2.6, edge="#5a2a10")

    def leaf(x, y, turn, k=1.0, tone="#8aca62"):
        c.solid(place(smooth([(0, 0), (22, -14), (56, 0), (22, 14)], True), x, y, turn, k), tone, depth=5, shadow=1, width=2.2, edge=LEAF_EDGE if tone == "#8aca62" else "#7a6a1a")

    def bottle(x, y, tone):
        c.solid(rounded(x - 20, y - 26, x + 20, y + 30, 8), tone, depth=8, shadow=2, width=2.6, edge=_dark(tone))
        c.solid(rounded(x - 9, y - 42, x + 9, y - 25, 3), "#e8ecf0", depth=3, width=2.2, edge="#4a5662")
        c.solid(rounded(x - 23, y - 56, x + 12, y - 41, 4), "#e8ecf0", depth=3, width=2.2, edge="#4a5662")
        for d in (-9, 0, 9):
            c.solid(ellipse(x - 34, y - 48 + d, 2.6, 2.6), tone, depth=0, width=1, edge=_dark(tone))
    for part, (px, py) in zip(spec.parts, corners):
        c.line([(px + 318, py + 62), (px + 318, py + 372)], 2.4, "#c4ccc0")
        c.text(px + 196, py + 42, "water", 24)
        c.text(px + 448, py + 42, SPRAYS[part][0], 24)
        for x, on in ((px + 184, False), (px + 424, True)):
            if part == "cutting":
                c.solid(rounded(x - 52, py + 196, x + 52, py + 360, 8), "#d8eef8", depth=6, shadow=2, width=2.6, edge="#5a7a8a")
                c.line([(x, py + 90), (x, py + 316)], 18, LEAF_EDGE)
                c.line([(x, py + 90), (x, py + 316)], 12, GREEN)
                for y, t in ((104, -40), (112, 220), (152, -25), (160, 205)):
                    leaf(x, py + y, t)
                if on:
                    for k in range(8):
                        s = 1 if k % 2 else -1
                        y = py + 256 + 8 * k
                        c.line(smooth([(x + 6 * s, y), (x + 22 * s, y + 10), (x + (30 + 2 * k) * s, y + 26), (x + 34 * s, min(y + 44, py + 350))]), 4, "#8a7a4a")
            elif part == "dwarf":
                pot(x, py + 368, 0.9)
                top = 108 if on else 216
                c.line([(x, py + 302), (x, py + top)], 14, LEAF_EDGE)
                c.line([(x, py + 302), (x, py + top)], 9, GREEN)
                for k in range(4):
                    y = py + 290 + (top - 290) * (k + 0.6) / 4
                    leaf(x, y, -22, 0.94)
                    leaf(x, y, 202, 0.94)
                leaf(x, py + top + 5, -90, 0.7)
            elif part == "leaf":
                tone = "#7ac04e" if on else "#e8d45a"
                edge = LEAF_EDGE if on else "#8a7414"
                c.solid(smooth([(x, py + 306), (x - 62, py + 262), (x - 77, py + 190), (x - 40, py + 112), (x, py + 78), (x + 40, py + 112), (x + 77, py + 190), (x + 62, py + 262)], True), tone, depth=13, shadow=4, width=3, edge=edge)
                c.line([(x, py + 366), (x, py + 104)], 6, edge)
                for k in range(4):
                    for s in (-1, 1):
                        c.line(smooth([(x, py + 278 - 42 * k), (x + 28 * s, py + 258 - 42 * k), (x + (57 - 7 * abs(k - 1)) * s, py + 226 - 40 * k)]), 3, edge)
                if not on:
                    for a, b in ((-38, 238), (30, 158), (44, 222), (-30, 166)):
                        c.solid(ellipse(x + a, py + b, 9, 7), "#a8762a", depth=1, width=1.2, edge="#7a4e14")
            else:
                c.solid(ellipse(x, py + 252, 96, 82), "#eef4f8", depth=7, shadow=4, width=3, edge="#6a7a8a")
                c.solid(ellipse(x, py + 252, 80, 67), "#f8f4e4", depth=3, width=1.8, edge="#b8ae8a")
                for a, b, t in ((-42, 226, 10), (8, 216, -30), (48, 246, 40), (-28, 282, 70), (22, 288, -15)):
                    if not on:
                        c.line(smooth([(x + a, py + b), (x + a + 7, py + b - 25), (x + a - 4, py + b - 44)]), 7, "#5a8a3a")
                        c.line(smooth([(x + a, py + b), (x + a + 16, py + b + 12), (x + a + 13, py + b + 27)]), 5, "#f4ecd0")
                    c.solid(place(ellipse(0, 0, 14, 10), x + a, py + b, t), "#b8783a", depth=5, shadow=1, width=2.2, edge="#4a2a0c")
        bottle(px + 534, py + 130, {"cutting": "#e8a03a", "dwarf": "#5a9ad8", "leaf": "#a86ad0", "seed": "#d9584a"}[part])
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q29: pores above, level with and below the leaf's face ----------------------------------------------------------------
def make_stomata_heights(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f3f9fd")
    for part, (px, py) in zip(spec.parts, corners):
        height, hairs = HEIGHTS[part]
        cx = px + 318
        face = py + 196
        c.solid([(px + 98, face), (px + 538, face), (px + 538, py + 370), (px + 98, py + 370)], "#e4f2c8", depth=4, width=2, edge="#7aa05a")
        for row in range(3):
            for k in range(9):
                x, y = px + 124 + 48 * k + (row % 2) * 20, py + 290 + 32 * row
                if abs(x - cx) < 60 and row == 0 or x > px + 518:
                    continue
                c.solid(ellipse(x, y, 22, 14), "#8aca62", depth=6, width=2.2, edge=LEAF_EDGE)
        drop = {1: -46, 0: 0, -1: 62}[height]
        # the skin, stepping up or down beside the pore
        for s in (-1, 1):
            for k in range(4):
                x = cx + (76 + 41 * k) * s
                if height > 0 and k == 0:
                    c.solid(place(rounded(-27, -21, 27, 21, 9), cx + 62 * s, face - 13, -42 * s), "#c4e4a0", depth=7, shadow=1, width=2.6, edge=LEAF_EDGE)
                    continue
                if height < 0 and k == 0:
                    c.solid(rounded(x - 21, face, x + 21, face + 82, 9), "#c4e4a0", depth=7, shadow=1, width=2.6, edge=LEAF_EDGE)
                    continue
                c.solid(rounded(x - 20, face, x + 20, face + 40, 9), "#c4e4a0", depth=7, shadow=1, width=2.6, edge=LEAF_EDGE)
            c.line([(cx + (56 if height < 0 else 94 if height > 0 else 56) * s, face - 2), (cx + 220 * s, face - 2)], 7, "#e0b83a")
            if height < 0:
                c.line([(cx + 55 * s, face), (cx + 55 * s, face + 66)], 6, "#e0b83a")
        gy = face + 20 + drop
        c.solid([(cx - 52, gy), (cx + 52, gy), (cx + 44, gy + 60 - min(0, drop) * 0.5), (cx - 44, gy + 60 - min(0, drop) * 0.5)], "#f3f9fd", depth=0, width=1, edge="#f3f9fd")
        for s in (-1, 1):
            c.solid(place(smooth([(10, -12), (30, -21), (50, -8), (50, 12), (28, 20), (9, 10)], True), cx, gy, 0, 1) if s > 0 else [(2 * cx - a, b) for a, b in place(smooth([(10, -12), (30, -21), (50, -8), (50, 12), (28, 20), (9, 10)], True), cx, gy, 0, 1)], "#4a9a3a", depth=9, shadow=2, width=3, edge="#143f10")
        if hairs:
            for s in (-1, 1):
                for k in range(4):
                    y = face + 2 + 14 * k
                    c.line(smooth([(cx + 54 * s, y), (cx + 26 * s, y - 13), (cx + (8 - 4 * k) * s, y - 6)]), 4, "#8a7a5a")
                for k in range(4):
                    x = cx + (70 + 34 * k) * s
                    c.line(smooth([(x, face - 3), (x - 5 * s, face - 30), (x - 20 * s, face - 48)]), 4, "#8a7a5a")
        drops = {"raised": 9, "level": 6, "sunken": 3, "hairy": 1}[part]
        for k in range(drops):
            a = (k - (drops - 1) / 2) * 25
            top = (gy if height >= 0 else face) - 52 - (hairs * 14)
            x, y = cx + a, top - 11 * (k % 2) + 4
            c.solid(smooth([(x, y - 14), (x + 9, y + 3), (x, y + 12), (x - 9, y + 3)], True), "#7ac0e8", depth=3, shadow=1, width=1.8, edge="#1f5a80")
        if part != "hairy":
            c.arrow([(px + 92, py + 84), (px + 168, py + 84)], 6, "#5a7a9a", 21)
        else:
            c.arrow([(px + 92, py + 84), (px + 168, py + 84)], 6, "#5a7a9a", 21)
    c.solid(smooth([(120, 842), (129, 860), (120, 870), (111, 860)], True), "#7ac0e8", depth=3, width=1.8, edge="#1f5a80")
    c.text(246, 857, "water vapour", 25)
    c.solid(rounded(380, 846, 424, 868, 9), "#4a9a3a", depth=5, width=2.4, edge="#143f10")
    c.text(506, 857, "guard cell", 25)
    c.line([(650, 857), (694, 857)], 7, "#e0b83a")
    c.text(776, 857, "wax layer", 25)
    c.arrow([(910, 857), (964, 857)], 6, "#5a7a9a", 21)
    c.text(1010, 857, "wind", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q30: breathing after cuts across the brainstem ----------------------------------------------------------------------------
def make_cuts_in_the_brainstem(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbf9fb")
    for part, (px, py) in zip(spec.parts, corners):
        x = px + 176
        c.solid(rounded(x - 27, py + 262, x + 27, py + 374, 10), "#f2dca8", depth=10, shadow=2, width=2.8, edge="#7a5a1f")
        c.solid(smooth([(x - 44, py + 190), (x + 44, py + 190), (x + 40, py + 236), (x + 28, py + 276), (x - 28, py + 276), (x - 40, py + 236)], True), "#e8908a", depth=13, shadow=2, width=3, edge="#6a201c")
        c.solid(smooth([(x - 36, py + 98), (x - 66, py + 122), (x - 72, py + 150), (x - 60, py + 182), (x - 30, py + 196), (x + 30, py + 196), (x + 60, py + 182), (x + 72, py + 150), (x + 66, py + 122), (x + 36, py + 98)], True), "#8ab4e4", depth=16, shadow=3, width=3, edge="#1f4270")
        c.solid(smooth([(x - 46, py + 102), (x - 50, py + 66), (x - 34, py + 44), (x + 34, py + 44), (x + 50, py + 66), (x + 46, py + 102)], True), "#b8dca0", depth=12, shadow=2, width=3, edge="#2f5a24")
        y = py + {"high": 100, "middle": 148, "low": 193, "below": 278}[part]
        c.line([(x - 102, y), (x + 102, y)], 10, "#ffffff")
        for k in range(8):
            c.line([(x - 100 + 26 * k, y), (x - 85 + 26 * k, y)], 5, "#c0202a")
        left, right, mid = px + 300, px + 556, py + 206
        c.solid(rounded(left - 6, py + 104, right + 4, py + 308, 10), "#ffffff", depth=3, shadow=2, width=2.4, edge="#9a94a4")
        way = CUTS[part]
        path = []
        for t in range(0, 245):
            if way == "regular":
                y = 46 * math.sin(math.tau * t / 49)
            elif way == "long breaths held in":
                s = t % 122
                y = -20 + 76 * (min(s, 17) / 17 if s < 92 else max(0, 1 - (s - 92) / 14))
            elif way == "irregular gasps":
                y = -20 + sum(h * math.exp(-((t - at) / w) ** 2) for at, h, w in ((22, 92, 6), (72, 46, 5), (92, 84, 6), (158, 98, 6), (214, 62, 5)))
            else:
                y = -20
            path.append((left + 4 + t, mid - y))
        c.line(path, 5, "#5a3a9a")
        c.arrow([(left + 8, py + 330), (right - 58, py + 330)], 3.4, INK, 13)
        c.text(right - 26, py + 330, "time", 22)
        c.text((left + right) / 2, py + 82, "air in the lungs", 23)
    for at, tone, edge, name, tx in ((60, "#b8dca0", "#2f5a24", "midbrain", 158), (270, "#8ab4e4", "#1f4270", "pons", 334), (426, "#e8908a", "#6a201c", "medulla", 516), (640, "#f2dca8", "#7a5a1f", "spinal cord", 754)):
        c.solid(rounded(at - 16, 843, at + 16, 871, 6), tone, depth=5, width=2.4, edge=edge)
        c.text(tx, 857, name, 25)
    for k in range(3):
        c.line([(900 + 24 * k, 857), (914 + 24 * k, 857)], 5, "#c0202a")
    c.text(1002, 857, "cut", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
