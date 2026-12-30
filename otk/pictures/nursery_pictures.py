"""Sperm at the egg's coat, dyed embryo layers, germ-cell lifetimes, hormones and early stages.

Drawn with the illustration kit from ``otk.sets._support.nursery_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.nursery_diagrams import EGGS, MEN, SWIMMERS

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _doubled(c, x, y, k, tone, turn=0.0):
    """One doubled chromosome: two arms joined in the middle."""
    for s in (-1, 1):
        arm = place([(s * a, b) for a, b in smooth([(11 * k, -32 * k), (4.4 * k, -9 * k), (3.6 * k, 0), (4.4 * k, 9 * k), (11 * k, 32 * k)])], x, y, turn)
        c.line(arm, 11.5 * k, _dark(tone))
        c.line(arm, 7.4 * k, tone)
    c.solid(ellipse(x, y, 6 * k, 6 * k), tone, depth=1, width=1.6, edge=_dark(tone))


def _single(c, x, y, k, tone, turn=0.0):
    arm = place(smooth([(-4 * k, -30 * k), (3 * k, -10 * k), (0, 0), (3 * k, 11 * k), (-4 * k, 30 * k)]), x, y, turn)
    c.line(arm, 11.5 * k, _dark(tone))
    c.line(arm, 7.4 * k, tone)
    c.solid(ellipse(x, y, 5.4 * k, 5.4 * k), tone, depth=1, width=1.6, edge=_dark(tone))


BLUE, PINK = "#4a72d0", "#d94a7a"


# ---- Q64: sperm at the coat --------------------------------------------------------------------------
def make_sperm_meet_the_coat(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7fafc")
    for part, (px, py) in zip(spec.parts, corners):
        cap, power, tail = SWIMMERS[part]

        def edge(r, px=px, py=py):
            return [(px + 760 - r * math.cos(math.radians(t)), py + 206 + r * math.sin(math.radians(t))) for t in range(-90, 91, 3)]

        def band(r, tone, tint, x_right=px + 562, px=px, py=py):
            pts = [p for p in edge(r) if p[0] < x_right and py + 24 < p[1] < py + 388]
            c.solid([*pts, (x_right, pts[-1][1]), (x_right, pts[0][1])], tone, depth=0, width=3, edge=tint)
        band(388, "#f8d8a0", "#b8862a")
        band(318, "#fbeef0", "#a85a6a")
        x, y = px + (432 if part == "whole" else 334 if part != "tailless" else 250), py + 206
        if part == "whole":
            c.solid([(px + 372, y - 21), (px + 442, y - 24), (px + 442, y + 24), (px + 372, y + 21)], "#fdf6e6", depth=0, width=1.6, edge="#d8b870")
        if tail:
            sway = 5 if part == "powerless" else 19
            pts = [(x - 84 - t * 3.0, y + sway * math.sin(t / (60 if part == "powerless" else 7.5)) * min(1, t / 12)) for t in range(0, 56)]
            pts = [p for p in pts if p[0] > px + 76]
            c.line(pts, 6, "#2a4a7a")
        c.solid(rounded(x - 88, y - 11, x - 34, y + 11, 9), "#a8c4e8", depth=4, width=2.4, edge="#2a4a7a")
        if power:
            for k in range(4):
                c.solid(place(ellipse(0, 0, 4.6, 12), x - 80 + 13 * k, y, 14), "#e8703a", depth=2, width=1.5, edge="#6a2408")
        c.solid(smooth([(x - 36, y), (x - 22, y - 25), (x + 14, y - 26), (x + 42, y), (x + 14, y + 26), (x - 22, y + 25)], True), "#a8c4e8", depth=9, shadow=2, width=2.8, edge="#2a4a7a")
        c.solid(ellipse(x - 1, y, 21, 15), "#5a6ab8", depth=5, width=1.8, edge="#26305e")
        if cap and part != "whole":
            c.solid(smooth([(x + 12, y - 27), (x + 34, y - 17), (x + 45, y), (x + 34, y + 17), (x + 12, y + 27), (x + 26, y)], True), "#4aa86a", depth=3, width=2, edge="#164a28")
        if part == "whole":
            for a, b in ((52, -14), (64, 4), (54, 16), (40, -24)):
                c.solid(ellipse(x + a, y + b, 5, 5), "#4aa86a", depth=1, width=1.3, edge="#164a28")
        if power and tail:
            c.arrow([(x - 64, y - 66), (x + 6, y - 66)], 6, INK, 22)
    c.solid(rounded(56, 845, 90, 869, 9), "#4aa86a", depth=4, width=2.2, edge="#164a28")
    c.text(188, 857, "enzyme cap", 25)
    c.solid(place(ellipse(0, 0, 7, 14), 302, 857, 14), "#e8703a", depth=3, width=1.8, edge="#6a2408")
    c.text(426, 857, "mitochondrion", 25)
    c.solid(rounded(566, 845, 604, 869, 4), "#f8d8a0", depth=2, width=2.2, edge="#b8862a")
    c.text(696, 857, "coat of egg", 25)
    c.solid(rounded(816, 845, 854, 869, 4), "#fbeef0", depth=2, width=2.2, edge="#a85a6a")
    c.text(898, 857, "egg", 25)
    c.arrow([(970, 857), (1022, 857)], 6, INK, 21)
    c.text(1104, 857, "swimming", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q65: dyed layers ------------------------------------------------------------------------------------
def make_dyed_layer_tadpoles(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f3f8fa")
    dye, pale, rim = "#7a3ac0", "#f4f1e6", "#5a6048"
    for part, (px, py) in zip(spec.parts, corners):
        # the young embryo, cut open
        ex, ey = px + 150, py + 206
        c.solid(ellipse(ex, ey, 68, 72), dye if part == "outer" else pale, depth=9, shadow=3, width=2.8, edge=rim)
        c.solid(ellipse(ex, ey, 55, 59), dye if part == "middle" else "#e8e0cc", depth=3, width=2, edge=rim)
        c.solid(ellipse(ex, ey + 4, 39, 40), dye if part == "inner" else pale, depth=3, width=2, edge=rim)
        c.solid(ellipse(ex, ey + 6, 23, 23), "#ffffff", depth=3, width=2, edge=rim)
        c.solid(ellipse(ex, ey - 44, 12, 9), dye if part == "rod" else "#e8e0cc", depth=2, width=2, edge=rim)
        c.arrow([(px + 228, ey), (px + 270, ey)], 7, INK, 23)
        # the tadpole, seen from the side
        bx, by = px + 286, py + 200
        body = smooth([(bx, by), (bx + 26, by - 56), (bx + 88, by - 72), (bx + 150, by - 50), (bx + 214, by - 44), (bx + 272, by - 10), (bx + 214, by + 18), (bx + 156, by + 30), (bx + 112, by + 72), (bx + 52, by + 66), (bx + 14, by + 36)], True)
        c.solid(body, dye if part == "outer" else "#dfe8cc", depth=8, shadow=4, width=3, edge=rim)
        inner = smooth([(bx + 12, by), (bx + 34, by - 45), (bx + 88, by - 60), (bx + 150, by - 39), (bx + 212, by - 33), (bx + 256, by - 10), (bx + 212, by + 8), (bx + 150, by + 19), (bx + 107, by + 60), (bx + 55, by + 55), (bx + 23, by + 30)], True)
        c.solid(inner, "#f8faf0", depth=3, width=1.6, edge=rim)
        for k in range(8):
            x = bx + 116 + 16 * k
            c.solid([(x, by - 13 - 11 + k * 0.6), (x + 8, by - 8), (x, by + 8 - k), (x + 12, by + 8 - k), (x + 20, by - 8), (x + 12, by - 24 + k * 0.6)], dye if part == "middle" else "#eadfd0", depth=2, width=1.6, edge=rim)
        cord = smooth([(bx + 40, by - 34), (bx + 90, by - 47), (bx + 150, by - 33), (bx + 236, by - 22)])
        c.line(cord, 12, rim)
        c.line(cord, 7.6, dye if part == "outer" else "#eadfd0")
        rod = smooth([(bx + 66, by - 24), (bx + 110, by - 31), (bx + 160, by - 22), (bx + 238, by - 11)])
        c.line(rod, 10, rim)
        c.line(rod, 6, dye if part == "rod" else "#eadfd0")
        gut = smooth([(bx + 14, by + 6), (bx + 44, by - 4), (bx + 68, by + 10), (bx + 92, by + 34), (bx + 72, by + 46), (bx + 64, by + 32), (bx + 88, by + 14), (bx + 108, by + 38)])
        c.line(gut, 15, rim)
        c.line(gut, 10, dye if part == "inner" else "#eadfd0")
        c.solid(ellipse(bx + 57, by + 30, 13, 10), dye if part == "inner" else "#eadfd0", depth=3, width=1.8, edge=rim)
        c.solid(ellipse(bx + 34, by + 26, 9, 10), dye if part == "middle" else "#eadfd0", depth=3, width=1.8, edge=rim)
        c.solid(ellipse(bx + 32, by - 20, 8, 8), "#26303a", depth=2, width=1.6, edge="#101418")
        c.text(ex, py + 312, "young embryo", 22)
        c.text(bx + 130, py + 312, "tadpole, cut open", 22)
    c.solid(rounded(470, 844, 510, 870, 8), dye, depth=4, width=2.2, edge=_dark(dye))
    c.text(612, 857, "dyed cells", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q66: lifetimes of germ cells ----------------------------------------------------------------------------------
def make_egg_and_sperm_lifetimes(spec) -> Path:
    c = Canvas(1200, 800)
    for y0, y1, tone, edge, name in ((60, 340, "#fdeff3", "#d8a8b8", "female"), (380, 660, "#eef3fd", "#a8b8d8", "male")):
        c.solid(rounded(40, y0, 1160, y1, 20), tone, depth=0, width=2.4, edge=edge)
        c.text(110, y0 + 34, name, 27, _dark(edge))
    for x, label in ((60, "before birth"), (430, "birth"), (760, "age 13"), (1130, "adult")):
        if label in ("birth", "age 13"):
            for t in range(56, 664, 20):
                c.line([(x, t), (x, t + 10)], 3, "#7a8694")
    c.arrow([(50, 704), (1150, 704)], 5, INK, 24)
    for x, label in ((236, "before birth"), (430, "birth"), (596, "childhood"), (760, "age 13"), (960, "grown up")):
        c.text(x, 744, label, 25)

    def cell(x, y, r, tone, edge):
        c.solid(ellipse(x, y, r, r), tone, depth=r * 0.3, shadow=2, width=2.6, edge=edge)
    pinkish, bluish = ("#f8b8c8", "#7a2a44"), ("#b8cef4", "#26407a")
    for x, y in ((176, 170), (222, 150), (262, 184), (206, 214), (252, 236), (166, 238), (300, 222), (306, 166)):
        cell(x, y, 21, *pinkish)
        c.solid(ellipse(x, y, 8, 8), "#c85a7a", depth=2, width=1.4, edge="#7a2a44")

    def resting(x, y, r):
        cell(x, y, r, *pinkish)
        c.solid(ellipse(x, y, r * 0.62, r * 0.62), "#fdf2f5", depth=3, width=1.8, edge="#7a2a44")
        k = r / 78
        for s in (-1, 1):
            _doubled(c, x - 19 * k * 1.0 + s * 9 * k, y, k * 0.84, BLUE if s < 0 else PINK, 0)
            _doubled(c, x + 20 * k + s * 9 * k, y + 3 * k, k * 0.62, BLUE if s < 0 else PINK, 0)
    resting(520, 204, 74)
    c.arrow([(612, 204), (712, 204)], 5, "#a85a72", 22)
    c.text(662, 170, "waits", 23, "#7a2a44")
    resting(846, 204, 60)
    c.arrow([(916, 204), (972, 204)], 5, "#a85a72", 21)
    c.text(966, 138, "monthly", 22, "#7a2a44")
    cell(1040, 204, 46, *pinkish)
    for k in (-1, 1):
        _doubled(c, 1040 + 13 * k, 204, 0.6, PINK if k < 0 else BLUE)
    cell(1101, 184, 14, *pinkish)
    for x, y in ((186, 520), (236, 494), (276, 540), (222, 566), (310, 500)):
        cell(x, y, 21, *bluish)
        c.solid(ellipse(x, y, 8, 8), "#4a6ac0", depth=2, width=1.4, edge="#26407a")
    for x, y in ((500, 494), (556, 494), (500, 552), (556, 552), (612, 523)):
        cell(x, y, 25, *bluish)
        c.solid(ellipse(x, y, 10, 10), "#4a6ac0", depth=2, width=1.4, edge="#26407a")
    c.arrow([(650, 523), (740, 523)], 5, "#4a6aa8", 22)
    cell(846, 523, 60, *bluish)
    c.solid(ellipse(846, 523, 40, 40), "#f2f6fd", depth=3, width=1.8, edge="#26407a")
    for s in (-1, 1):
        _doubled(c, 832 + s * 7, 523, 0.62, BLUE if s < 0 else PINK)
        _doubled(c, 862 + s * 7, 525, 0.46, BLUE if s < 0 else PINK)
    c.arrow([(916, 523), (976, 523)], 5, "#4a6aa8", 21)
    for x, y in ((1010, 466), (1066, 486), (1010, 550), (1066, 570)):
        c.line(smooth([(x, y), (x + 20, y + 9), (x + 38, y - 5), (x + 58, y + 5)]), 4, "#26407a")
        c.solid(ellipse(x, y, 13, 9), "#7a9ae4", depth=4, width=2, edge="#26407a")
    c.text(1050, 622, "every day", 22, "#26407a")
    tips = {"girl_early": ((222, 150), (330, 92)), "girl_birth": ((520, 144), (610, 92)), "boy_birth": ((556, 552), (640, 616)), "man": ((846, 575), (930, 616))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q67: two hormones in four men ----------------------------------------------------------------------------------------
def make_four_men_two_hormones(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fafafa")
    for part, (px, py) in zip(spec.parts, corners):
        base, unit = py + 316, 26
        c.solid([(px + 110, base - 6.4 * unit), (px + 540, base - 6.4 * unit), (px + 540, base - 3.6 * unit), (px + 110, base - 3.6 * unit)], "#dcefd8", depth=0, width=1, edge="#b8d8b0")
        for x, value, tone, name in ((220, MEN[part][0], "#d98a2a", "LH"), (420, MEN[part][1], "#4a72d0", "testosterone")):
            c.solid(rounded(px + x - 52, base - value * unit, px + x + 52, base, 6), tone, depth=11, width=2.8, edge=_dark(tone))
            c.text(px + x, base + 32, name, 24)
        c.arrow([(px + 110, base), (px + 110, py + 40)], 4, INK, 18)
        c.line([(px + 108, base), (px + 548, base)], 4, INK)
        c.text(px + 206, py + 46, "level in blood", 21)
    c.solid(rounded(440, 844, 490, 870, 4), "#dcefd8", depth=0, width=2, edge="#7aa870")
    c.text(596, 857, "usual range", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q68: follicle above, lining below ------------------------------------------------------------------------------------------
def make_follicle_over_lining(spec) -> Path:
    c = Canvas(1200, 800)
    c.solid(rounded(40, 40, 1160, 330, 22), "#fdf4ec", depth=0, width=2.4, edge="#e0c0a0")
    c.text(118, 74, "ovary", 26, "#8a5a2a")

    def follicle(x, y, r, hollow):
        c.solid(ellipse(x, y, r, r), "#f4b88a", depth=r * 0.24, shadow=2, width=2.8, edge="#7a3a10")
        if hollow:
            c.solid(ellipse(x + r * 0.1, y - r * 0.08, r * 0.7, r * 0.66), "#dff0f8", depth=4, width=2, edge="#7a3a10")
            c.solid(ellipse(x - r * 0.36, y + r * 0.3, r * 0.34, r * 0.34), "#f4b88a", depth=4, width=1.8, edge="#7a3a10")
            c.solid(ellipse(x - r * 0.36, y + r * 0.3, r * 0.2, r * 0.2), "#fdf0c0", depth=3, width=1.8, edge="#7a5a10")
        else:
            c.solid(ellipse(x, y, r * 0.5, r * 0.5), "#fdf0c0", depth=3, width=1.8, edge="#7a5a10")
    follicle(130, 200, 23, False)
    follicle(230, 196, 36, False)
    follicle(355, 190, 53, True)
    follicle(505, 186, 72, True)
    for a, b in ((168, 184), (277, 292), (418, 422)):
        c.arrow([(a - 4, 200), (b + 8, 200)], 5, "#8a5a2a", 16)
    # the burst
    c.solid([(650 + 60 * math.cos(math.radians(t)), 194 + 60 * math.sin(math.radians(t))) for t in range(-20, 291, 6)], "#f4b88a", depth=9, shadow=2, width=2.8, edge="#7a3a10")
    c.solid(ellipse(650, 196, 31, 30), "#f8dcc0", depth=4, width=2, edge="#7a3a10")
    c.solid(ellipse(700, 104, 18, 18), "#f4b88a", depth=4, shadow=1, width=2, edge="#7a3a10")
    c.solid(ellipse(700, 104, 11, 11), "#fdf0c0", depth=3, width=1.8, edge="#7a5a10")
    c.arrow([(677, 146), (690, 126)], 5, "#8a5a2a", 14)
    for x, r in ((850, 62), (1000, 54), (1106, 27)):
        c.solid(smooth([(x + r * (1 + 0.07 * math.sin(5 * math.tau * t / 30)) * math.cos(math.tau * t / 30), 194 + r * (1 + 0.07 * math.sin(5 * math.tau * t / 30)) * math.sin(math.tau * t / 30)) for t in range(30)], True), "#f8d84a" if r > 40 else "#efe6cc", depth=r * 0.24, shadow=2, width=2.8, edge="#7a5a10")
    c.arrow([(728, 200), (776, 200)], 5, "#8a5a2a", 18)
    c.arrow([(922, 200), (938, 200)], 5, "#8a5a2a", 14)
    # the lining
    c.solid(rounded(40, 370, 1160, 680, 22), "#fdf1f2", depth=0, width=2.4, edge="#e0b0b8")
    c.text(150, 404, "womb lining", 26, "#8a3a4a")
    tops = [(60, 520), (110, 548), (170, 606), (220, 616), (290, 592), (380, 552), (480, 512), (580, 486), (700, 468), (820, 452), (940, 448), (1040, 450), (1090, 478), (1140, 520)]
    c.solid([(60, 662), *smooth(tops), (1140, 662)], "#f09aa8", depth=9, width=3, edge="#7a1f34")
    for x, top in ((330, 584), (430, 542), (530, 512), (640, 490), (740, 478), (840, 468), (940, 464), (1030, 466)):
        path = smooth([(x, top), (x + 9, top + 26), (x - 7, top + 54), (x + 6, 654)]) if x > 600 else [(x, top), (x, 654)]
        c.line(path, 11, "#7a1f34")
        c.line(path, 6, "#fbdce2")
    for x, y in ((84, 560), (122, 590), (150, 626), (102, 632)):
        c.solid(ellipse(x, y, 8, 10), "#c0243a", depth=2, width=1.6, edge="#5a0a18")
    c.arrow([(50, 716), (1150, 716)], 5, INK, 22)
    for day, x in ((1, 80), (7, 250), (14, 650), (21, 880), (28, 1110)):
        c.text(x, 752, f"day {day}", 25)
    # the four signals
    tips = {"grow": ((330, 152), (270, 92)), "burst": ((668, 138), (610, 84)), "build": ((420, 536), (380, 436)), "hold": ((940, 449), (880, 402))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q69: early stages, cut open ------------------------------------------------------------------------------------------------------
def make_cut_open_early_stages(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f5f9fb")
    tone, edge = "#f4c88a", "#7a4a14"
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 206
        if part in ("zygote", "morula"):
            c.solid(ellipse(cx, cy, 158, 158), "#e2eef6", depth=9, shadow=4, width=3, edge="#6a8aa0")
        if part == "zygote":
            c.solid(ellipse(cx, cy, 132, 132), tone, depth=28, shadow=2, width=3.2, edge=edge)
            c.solid(ellipse(cx - 4, cy, 44, 44), "#d98a5a", depth=9, width=2.6, edge="#6a2f10")
            for a, b in ((-13, -13), (12, 5), (-6, 16)):
                c.solid(ellipse(cx - 4 + a, cy + b, 7, 7), "#8a3f18", depth=1, width=1.2, edge="#5a2408")
        elif part == "morula":
            spots = [(86 * math.cos(math.tau * k / 9), 86 * math.sin(math.tau * k / 9)) for k in range(9)] + [(37 * math.cos(math.tau * k / 4 + 0.5), 37 * math.sin(math.tau * k / 4 + 0.5)) for k in range(4)]
            for a, b in spots:
                c.solid(ellipse(cx + a, cy + b, 37, 37), tone, depth=10, shadow=1, width=2.8, edge=edge)
                c.solid(ellipse(cx + a, cy + b, 10, 10), "#d98a5a", depth=3, width=1.8, edge="#6a2f10")
        elif part == "blastula":
            c.solid(ellipse(cx, cy, 112, 112), "#dff0f8", depth=6, width=2, edge=edge)
            for k in range(22):
                a = math.tau * k / 22
                c.solid(place(rounded(-28, -19, 28, 19, 11), cx + 130 * math.cos(a), cy + 130 * math.sin(a), math.degrees(a)), tone, depth=7, shadow=1, width=2.6, edge=edge)
                c.solid(ellipse(cx + 130 * math.cos(a), cy + 130 * math.sin(a), 8, 8), "#d98a5a", depth=2, width=1.6, edge="#6a2f10")
        else:
            c.solid(ellipse(cx, cy, 138, 138), "#fbeedd", depth=4, width=1.6, edge="#d8b890")
            for k in range(24):
                a = math.radians(90 + 15 + 330 * k / 23)
                c.solid(place(rounded(-22, -17, 22, 17, 10), cx + 134 * math.cos(a), cy + 134 * math.sin(a), math.degrees(a)), "#8ab8e8", depth=6, shadow=1, width=2.4, edge="#1f3f6a")
            c.solid(smooth([(cx - 24, cy + 150), (cx - 34, cy + 70), (cx - 54, cy), (cx - 40, cy - 62), (cx, cy - 82), (cx + 40, cy - 62), (cx + 54, cy), (cx + 34, cy + 70), (cx + 24, cy + 150)]), "#ffffff", depth=0, width=0.8, edge="#ffffff")
            line = smooth([(cx - 34, cy + 124), (cx - 42, cy + 70), (cx - 62, cy), (cx - 46, cy - 68), (cx, cy - 92), (cx + 46, cy - 68), (cx + 62, cy), (cx + 42, cy + 70), (cx + 34, cy + 124)])
            total = [0.0]
            for (x0, y0), (x1, y1) in zip(line, line[1:]):
                total.append(total[-1] + math.hypot(x1 - x0, y1 - y0))
            for k in range(16):
                goal = total[-1] * k / 15
                i = min(range(len(total)), key=lambda j: abs(total[j] - goal))
                i = min(max(i, 1), len(line) - 2)
                lean = math.degrees(math.atan2(line[i + 1][1] - line[i - 1][1], line[i + 1][0] - line[i - 1][0]))
                c.solid(place(rounded(-15, -14, 15, 14, 8), *line[i], lean), "#f4d44a", depth=5, shadow=1, width=2.4, edge="#7a5a08")
            for a, b in ((-92, -30), (-88, 22), (-74, -72), (92, -30), (88, 22), (74, -72)):
                c.solid(ellipse(cx + a, cy + b, 13, 13), "#e8705a", depth=4, shadow=1, width=2.2, edge="#6a1a10")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q70: the egg that waits -------------------------------------------------------------------------------------------------------------
def make_egg_waiting_in_the_tube(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8f8fb")
    for part, (px, py) in zip(spec.parts, corners):
        count, doubled, polar = EGGS[part]
        cx, cy = px + 306, py + 212
        c.solid(ellipse(cx, cy, 168, 164), "#fbe4b0", depth=5, shadow=4, width=2.8, edge="#b8862a")
        c.solid(ellipse(cx, cy + 6, 144, 138), "#fdf3f0", depth=15, width=3, edge="#a85a6a")
        for k in range(polar):
            a = math.radians(-58 + 33 * k)
            x, y = cx + 149 * math.cos(a), cy + 145 * math.sin(a)
            c.solid(ellipse(x, y, 24, 24), "#f8d0d8", depth=5, shadow=1, width=2.4, edge="#a85a6a")
            for s in (-1, 1):
                (_doubled if doubled else _single)(c, x + 8 * s, y, 0.34 if s < 0 else 0.26, PINK if s < 0 else BLUE)
        if part in ("second", "first"):
            x0, x1 = cx - 112, cx + 112
            for b in (-68, -34, 0, 34, 68):
                c.line(smooth([(x0, cy + 8), (cx - 50, cy + 8 + b * 0.8), (cx, cy + 8 + b), (cx + 50, cy + 8 + b * 0.8), (x1, cy + 8)]), 2.2, "#8a94a4")
            for x in (x0, x1):
                c.solid(ellipse(x, cy + 8, 6, 6), "#5a6474", depth=1, width=1.4, edge="#2a323e")
        if part == "second":
            _doubled(c, cx, cy - 38, 1.12, BLUE)
            _doubled(c, cx, cy + 48, 0.84, PINK)
        elif part == "first":
            for s, tone in ((-1, BLUE), (1, PINK)):
                _doubled(c, cx + 21 * s, cy - 38, 1.12, tone)
                _doubled(c, cx + 18 * s, cy + 48, 0.84, tone)
        else:
            rooms = [(cx, BLUE, PINK)] if part == "done" else [(cx - 60, BLUE, BLUE), (cx + 60, PINK, PINK)]
            for x, one, two in rooms:
                c.solid(ellipse(x, cy + 10, 53, 53), "#ffffff", depth=5, width=2.4, edge="#8a94a4")
                _single(c, x - 17, cy + 8, 1.0, one)
                _single(c, x + 18, cy + 12, 0.72, two)
        assert count == (2 if part in ("second", "done") else 4)
    _doubled(c, 170, 857, 0.42, BLUE)
    c.text(352, 857, "doubled chromosome", 25)
    _single(c, 560, 857, 0.42, BLUE)
    c.text(730, 857, "single chromosome", 25)
    c.solid(ellipse(930, 857, 15, 15), "#f8d0d8", depth=4, width=2.2, edge="#a85a6a")
    c.text(1032, 857, "polar body", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
