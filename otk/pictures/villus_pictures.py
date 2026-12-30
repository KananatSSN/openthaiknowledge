"""Gut tubes, milk at a villus, food cutters, lungs in a jar, two germ meetings and vessel curves.

Drawn with the illustration kit from ``otk.sets._support.villus_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.villus_diagrams import CURVES, JARS, MEETINGS

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _hexagon(x, y, r, turn=30.0):
    return [(x + r * math.cos(math.radians(60 * j + turn)), y + r * math.sin(math.radians(60 * j + turn))) for j in range(6)]


# ---- Q15: four tubes of the gut, opened lengthwise ----------------------------------------------
def make_work_of_four_tubes(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbf8f6")
    wall, edge = "#e0887a", "#6a2a22"
    for part, (px, py) in zip(spec.parts, corners):
        if part == "gullet":
            pts_l = [(px + 208, py + 34), (px + 214, py + 96), (px + 172, py + 190), (px + 222, py + 290), (px + 222, py + 372)]
            pts_r = [(px + 428, py + 372), (px + 428, py + 290), (px + 470, py + 190), (px + 424, py + 96), (px + 430, py + 34)]
            c.solid(smooth(pts_l) + smooth(pts_r), wall, depth=16, shadow=4, width=3.6, edge=edge)
            in_l = [(a + 47, b) for a, b in pts_l]
            in_r = [(a - 47, b) for a, b in pts_r]
            in_l[1] = (px + 296, py + 92)
            in_r[3] = (px + 344, py + 92)
            in_l[3] = (px + 290, py + 292)
            in_r[1] = (px + 350, py + 292)
            c.solid(smooth(in_l) + smooth(in_r), "#fbeae4", depth=4, width=2.6, edge=edge)
            c.solid(smooth([(px + 320, py + 132), (px + 380, py + 160), (px + 386, py + 212), (px + 320, py + 252), (px + 254, py + 212), (px + 260, py + 160)], True), "#c89a5a", depth=13, shadow=2, width=2.8, edge="#5a3f14")
            c.arrow([(px + 506, py + 130), (px + 506, py + 290)], 8, INK, 27)
        elif part == "rumen":
            c.solid(smooth([(px + 98, py + 210), (px + 124, py + 100), (px + 224, py + 56), (px + 330, py + 66), (px + 440, py + 58), (px + 530, py + 130), (px + 546, py + 236), (px + 484, py + 336), (px + 340, py + 356), (px + 180, py + 346)], True), wall, depth=18, shadow=5, width=3.6, edge=edge)
            c.solid(smooth([(px + 134, py + 210), (px + 156, py + 122), (px + 236, py + 88), (px + 330, py + 98), (px + 430, py + 90), (px + 502, py + 146), (px + 512, py + 232), (px + 462, py + 308), (px + 336, py + 324), (px + 194, py + 316)], True), "#eef0cc", depth=5, width=2.6, edge=edge)
            for k in range(23):
                a, b = 168 + 316 * (k * 0.618 % 1), 196 + 100 * (k * 0.7549 % 1)
                c.line(smooth(place([(-31, 5), (0, -6), (31, 4)], px + a, py + b, -40 + 83 * (k * 0.383 % 1))), 6, "#4a8a2a")
            for k in range(16):
                a, b = 172 + 306 * (k * 0.7549 % 1), 200 + 92 * (k * 0.5698 % 1)
                c.solid(place(rounded(-13, -7, 13, 7, 7), px + a, py + b, 25 * k), "#e8883a", depth=4, shadow=1, width=2, edge="#6a2f08")
            for k, (a, b) in enumerate(((212, 128), (264, 152), (316, 128), (372, 156), (420, 126), (470, 164))):
                c.solid(ellipse(px + a, py + b, 14, 14), "#ffffff", depth=3, width=2.2, edge="#7a8a9a")
        elif part == "small":
            c.solid(rounded(px + 84, py + 40, px + 552, py + 372, 20), "#fbeee4", depth=4, shadow=4, width=2.8, edge=edge)
            c.solid(rounded(px + 86, py + 296, px + 550, py + 370, 18), wall, depth=10, width=2.6, edge=edge)
            for k in range(5):
                x = px + 134 + 91 * k
                c.solid(smooth([(x - 36, py + 322), (x - 32, py + 214), (x - 23, py + 146), (x, py + 128), (x + 23, py + 146), (x + 32, py + 214), (x + 36, py + 322)]), "#f0a898", depth=11, shadow=2, width=2.8, edge=edge)
                c.line(smooth([(x - 14, py + 344), (x - 15, py + 214), (x, py + 160), (x + 15, py + 214), (x + 14, py + 344)]), 7, "#c0302a")
                c.line([(x, py + 344), (x, py + 214)], 8, "#f0c83a")
            for k in range(15):
                a, b = 116 + 400 * (k * 0.618 % 1), 66 + 45 * (k * 0.7549 % 1)
                if k % 2:
                    c.solid(_hexagon(px + a, py + b, 10), "#5aa0e0", depth=3, width=1.8, edge="#1f4a74")
                else:
                    c.solid(ellipse(px + a, py + b, 9, 9), "#f0c83a", depth=3, width=1.8, edge="#7a5a10")
            for k in range(4):
                c.arrow([(px + 180 + 91 * k, py + 150), (px + 160 + 91 * k, py + 184)], 4.4, INK, 17)
        else:
            top = [(px + 84 + 58.5 * k, py + (54 if k % 2 else 92)) for k in range(9)]
            low = [(px + 84 + 58.5 * k, py + (350 if k % 2 else 312)) for k in range(8, -1, -1)]
            c.solid(smooth(top) + smooth(low), wall, depth=16, shadow=4, width=3.6, edge=edge)
            c.solid(smooth([(a, b + 34) for a, b in top]) + smooth([(a, b - 34) for a, b in low]), "#fbeae4", depth=4, width=2.6, edge=edge)
            for a, r in ((150, 39), (246, 44), (344, 36), (440, 42)):
                c.solid(blob(px + a, py + 202, r + 10, r, 0.18, a), "#8a5a34", depth=12, shadow=2, width=2.6, edge="#3f2410")
            for a in (142, 259, 376, 493):
                for s in (-1, 1):
                    y = py + 202 + 66 * s
                    c.arrow([(px + a, y), (px + a, y + 72 * s)], 5.4, "#2f7fc0", 20)
    c.solid(place(rounded(-13, -7, 13, 7, 7), 70, 857, 0), "#e8883a", depth=4, width=2, edge="#6a2f08")
    c.text(148, 857, "microbe", 25)
    c.solid(ellipse(250, 857, 13, 13), "#ffffff", depth=3, width=2.2, edge="#7a8a9a")
    c.text(298, 857, "gas", 25)
    c.solid(_hexagon(382, 857, 11), "#5aa0e0", depth=3, width=1.8, edge="#1f4a74")
    c.solid(ellipse(408, 857, 10, 10), "#f0c83a", depth=3, width=1.8, edge="#7a5a10")
    c.text(528, 857, "digested food", 25)
    c.arrow([(666, 857), (712, 857)], 5.4, "#2f7fc0", 20)
    c.text(764, 857, "water", 25)
    c.solid(ellipse(868, 857, 19, 14), "#c89a5a", depth=5, width=2.2, edge="#5a3f14")
    c.text(978, 857, "food lump", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q16: milk at the wall of the small intestine --------------------------------------------------------
def make_milk_at_the_villus(spec) -> Path:
    c = Canvas(1200, 830)
    c.solid(rounded(50, 40, 1150, 760, 24), "#fdf4e6", depth=6, shadow=4, width=2, edge="#d8c4a0")
    c.solid(rounded(52, 640, 1148, 758, 22), "#e89a8a", depth=10, width=2.6, edge="#6a2a22")
    # the villus, a finger of cells round a red vessel and a yellow one
    out = smooth([(410, 660), (400, 470), (420, 290), (500, 186), (600, 156), (700, 186), (780, 290), (800, 470), (790, 660)])
    c.solid(out, "#f4b8a4", depth=16, shadow=4, width=3.4, edge="#6a2a22")
    c.solid(smooth([(466, 660), (458, 470), (474, 324), (530, 240), (600, 218), (670, 240), (726, 324), (742, 470), (734, 660)]), "#fbe0d4", depth=5, width=2.4, edge="#a05a4a")
    ring = out[4:-4]
    step = max(1, len(ring) // 25)
    for k in range(0, len(ring) - step, step):
        x, y = ring[k]
        ax, ay = ring[k + 1]
        size = math.hypot(ax - x, ay - y) or 1
        u, v = (ay - y) / size, -(ax - x) / size
        for t in range(3):
            q = ring[min(k + t * step // 3, len(ring) - 1)]
            c.line([q, (q[0] + 13 * u, q[1] + 13 * v)], 4, "#6a2a22")
        c.solid(ellipse(x - 29 * u, y - 29 * v, 9, 9), "#9a5ac0", depth=3, width=1.8, edge="#3a1a5a")
    c.line(smooth([(512, 700), (508, 480), (522, 350), (562, 286), (600, 272), (638, 286), (678, 350), (692, 480), (688, 700)]), 25, "#6a1518")
    c.line(smooth([(512, 700), (508, 480), (522, 350), (562, 286), (600, 272), (638, 286), (678, 350), (692, 480), (688, 700)]), 18, "#e0524a")
    c.solid(smooth([(576, 730), (574, 480), (582, 380), (600, 354), (618, 380), (626, 480), (624, 730)]), "#f6dc6a", depth=9, shadow=1, width=3, edge="#7a5a10")

    def sugar(x, y, kind, r=15):
        c.solid(_hexagon(x, y, r), "#5aa0e0" if kind else "#e07ab0", depth=4, shadow=1, width=2.4, edge="#1f4a74" if kind else "#6a1f48")
    for x, y in ((150, 130), (228, 196), (140, 262), (250, 306)):
        c.line([(x - 10, y), (x + 34, y)], 5, INK)
        sugar(x, y, 1)
        sugar(x + 31, y, 0)
    c.arrow([(292, 330), (366, 372)], 6, INK, 21)
    for x, y, kind in ((360, 420, 1), (376, 462, 0), (438, 408, 0), (432, 450, 1), (482, 396, 1), (512, 430, 0), (510, 486, 1), (514, 540, 0), (686, 440, 1), (690, 520, 0)):
        sugar(x, y, kind, 11)
    # fat droplets with a coat of bile
    for x, y, r in ((1010, 160, 45), (908, 236, 34), (1040, 296, 37), (926, 346, 29)):
        for j in range(12):
            a = math.tau * j / 12
            c.line([(x + r * math.cos(a), y + r * math.sin(a)), (x + (r + 11) * math.cos(a), y + (r + 11) * math.sin(a))], 4, "#3f8a3a")
            c.solid(ellipse(x + (r + 14) * math.cos(a), y + (r + 14) * math.sin(a), 6, 6), "#7ac05a", depth=2, width=1.6, edge="#1f4a1a")
        c.solid(ellipse(x, y, r, r), "#f6dc6a", depth=11, shadow=2, width=3, edge="#7a5a10")
    c.arrow([(880, 372), (816, 408)], 6, INK, 21)
    for x, y in ((766, 420), (654, 430), (600, 434), (600, 500), (600, 566), (600, 632)):
        c.solid(ellipse(x, y, 13, 13), "#fbeaa0", depth=4, shadow=1, width=2.4, edge="#8a4a10")
    c.line([(98, 796), (142, 796)], 5, INK)
    sugar(108, 796, 1)
    sugar(139, 796, 0)
    c.text(216, 796, "lactose", 25)
    sugar(330, 796, 1, 13)
    c.text(404, 796, "glucose", 25)
    sugar(510, 796, 0, 13)
    c.text(596, 796, "galactose", 25)
    c.solid(ellipse(728, 796, 14, 14), "#f6dc6a", depth=4, width=2.4, edge="#7a5a10")
    c.text(768, 796, "fat", 25)
    c.solid(ellipse(866, 796, 8, 8), "#7ac05a", depth=2, width=1.8, edge="#1f4a1a")
    c.text(910, 796, "bile", 25)
    tips = {"brush": ((398, 520), (200, 560)), "capillary": ((688, 580), (1000, 560)), "lacteal": ((588, 690), (300, 700)), "droplet": ((1006, 166), (840, 110))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q17: what cuts each food ---------------------------------------------------------------------------------
def make_cutters_of_food(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8faf8")

    def cutter(x, y, turn=0.0, tone="#8a7ad0", k=1.0):
        shape = [(26, -14), (44, -46), (10, -62), (-34, -50), (-56, -10), (-48, 36), (-10, 58), (30, 48), (44, 24), (14, 6)]
        c.solid(place(smooth(shape, True, 5), x, y, turn, k), tone, depth=14 * k, shadow=4, width=3.2, edge=_dark(tone))
    for part, (px, py) in zip(spec.parts, corners):
        if part in ("starch", "grass"):
            tone, edge = ("#5aa0e0", "#1f4a74") if part == "starch" else ("#7ac05a", "#1f4a1a")
            for row, y in enumerate((104, 302) if part == "starch" else (84, 134, 184)):
                xs = [px + 104 + 41 * k for k in range(6 if part == "grass" else 5)]
                bend = 27 if part == "starch" else 0
                for k, x in enumerate(xs):
                    yy = py + y + bend * math.sin(k * 1.5)
                    if k:
                        c.line([(xs[k - 1], py + y + bend * math.sin((k - 1) * 1.5)), (x, yy)], 6, edge)
                for k, x in enumerate(xs):
                    c.solid(_hexagon(x, py + y + bend * math.sin(k * 1.5), 19), tone, depth=6, shadow=1, width=2.4, edge=edge)
            if part == "starch":
                cutter(px + 354, py + 206)
            else:
                c.solid(place(rounded(-104, -47, 104, 47, 47), px + 208, py + 302, 0), "#e8a03a", depth=15, shadow=4, width=3.4, edge="#6a3a08")
                c.line(smooth([(px + 150, py + 306), (px + 180, py + 288), (px + 214, py + 316), (px + 250, py + 292)]), 7, "#8a4a14")
                c.line(smooth([(px + 104, py + 302), (px + 92, py + 286), (px + 84, py + 312), (px + 76, py + 296)]), 4, "#6a3a08")
                c.arrow([(px + 300, py + 262), (px + 334, py + 236)], 6, INK, 21)
                cutter(px + 382, py + 190, 0, "#e8a03a", 0.86)
            for x, y in ((468, 90), (520, 140), (464, 186), (526, 226), (474, 280), (528, 322)):
                c.solid(_hexagon(px + x, py + y, 18), tone, depth=6, shadow=1, width=2.4, edge=edge)
        elif part == "protein":
            tones = ("#d9584a", "#f0a83a", "#5ab04a", "#4a8ad8", "#a86ad0", "#e07ab0")
            pts = [(px + 98 + 24 * k, py + 206 + 104 * math.sin(k * 0.62)) for k in range(10)]
            for a, b in zip(pts, pts[1:]):
                c.line([a, b], 6, INK)
            for k, (x, y) in enumerate(pts):
                c.solid(ellipse(x, y, 17, 17), tones[k * 5 % 6], depth=6, shadow=1, width=2.4, edge=_dark(tones[k * 5 % 6]))
            cutter(px + 376, py + 206, 0, "#5ab0a0")
            for k, (x, y) in enumerate(((470, 86), (524, 126), (478, 174), (532, 212), (480, 256), (526, 304), (474, 340))):
                c.solid(ellipse(px + x, py + y, 17, 17), tones[k % 6], depth=6, shadow=1, width=2.4, edge=_dark(tones[k % 6]))
        else:
            c.solid(ellipse(px + 194, py + 206, 100, 100), "#f6dc6a", depth=26, shadow=5, width=3.4, edge="#7a5a10")
            for j in range(9):
                a = math.radians(-64 + 16 * j)
                x, y = px + 194 + 125 * math.cos(a), py + 206 + 125 * math.sin(a)
                c.solid(ellipse(x, y, 9, 9), "#7ac05a", depth=3, width=2, edge="#1f4a1a")
            c.arrow([(px + 336, py + 206), (px + 386, py + 206)], 8, INK, 26)
            for x, y, r in ((452, 84, 31), (524, 130, 26), (444, 172, 28), (520, 216, 33), (446, 262, 32), (522, 306, 28), (454, 338, 20)):
                for j in range(9):
                    a = math.tau * j / 9
                    c.solid(ellipse(px + x + (r + 5) * math.cos(a), py + y + (r + 5) * math.sin(a), 4.6, 4.6), "#7ac05a", depth=1, width=1.4, edge="#1f4a1a")
                c.solid(ellipse(px + x, py + y, r, r), "#f6dc6a", depth=9, shadow=1, width=2.6, edge="#7a5a10")
    x = 34
    for kind, name, wide in (("e", "enzyme", 100), ("s", "starch", 88), ("c", "cellulose", 126), ("a", "amino acids", 156), ("f", "fat", 40), ("b", "bile", 52), ("m", "microbe", 104)):
        if kind == "e":
            cutter(x + 12, 857, 0, "#8a7ad0", 0.3)
        elif kind in "sc":
            c.solid(_hexagon(x + 12, 857, 14), "#5aa0e0" if kind == "s" else "#7ac05a", depth=4, width=2.2, edge="#1f4a74" if kind == "s" else "#1f4a1a")
        elif kind == "a":
            c.solid(ellipse(x + 12, 857, 13, 13), "#d9584a", depth=4, width=2.2, edge=_dark("#d9584a"))
        elif kind == "f":
            c.solid(ellipse(x + 12, 857, 14, 14), "#f6dc6a", depth=4, width=2.2, edge="#7a5a10")
        elif kind == "b":
            c.solid(ellipse(x + 12, 857, 8, 8), "#7ac05a", depth=2, width=1.8, edge="#1f4a1a")
        else:
            c.solid(rounded(x - 8, 846, x + 30, 868, 11), "#e8a03a", depth=4, width=2.2, edge="#6a3a08")
            x += 12
        c.text(x + 38 + wide / 2, 857, name, 24)
        x += wide + 72
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q18: balloons in a jar stand for lungs ---------------------------------------------------------------------------
def make_balloon_jar_lungs(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7f9fb")
    for part, (px, py) in zip(spec.parts, corners):
        sheet, hole = JARS[part]
        cx = px + 318
        c.solid(smooth([(cx - 150, py + 292), (cx - 154, py + 170), (cx - 118, py + 102), (cx - 26, py + 78), (cx + 26, py + 78), (cx + 118, py + 102), (cx + 154, py + 170), (cx + 150, py + 292)]), "#e4f1f8", depth=16, shadow=4, width=4, edge="#4a7084")
        dip = -52 * sheet
        c.solid(smooth([(cx - 152, py + 286), (cx - 70, py + 288 + dip * 0.8), (cx, py + 290 + dip), (cx + 70, py + 288 + dip * 0.8), (cx + 152, py + 286)]) + smooth([(cx + 152, py + 300), (cx + 70, py + 304 + dip * 0.8), (cx, py + 306 + dip), (cx - 70, py + 304 + dip * 0.8), (cx - 152, py + 300)]), "#d9584a", depth=5, shadow=2, width=2.8, edge="#5a1512")
        if sheet:
            tip = py + 298 + dip
            if sheet < 0:
                c.solid(ellipse(cx, tip + 14, 14, 12), "#a83a30", depth=4, width=2.4, edge="#5a1512")
                c.arrow([(cx + 46, py + 326), (cx + 46, py + 378)], 7, INK, 23)
            else:
                c.arrow([(cx, py + 364), (cx, tip + 22)], 7, INK, 23)
        for path in ([(cx, py + 40), (cx, py + 132)], [(cx, py + 132), (cx - 56, py + 172)], [(cx, py + 132), (cx + 56, py + 172)]):
            c.line(path, 23, "#5a6a74")
        for path in ([(cx, py + 38), (cx, py + 132)], [(cx, py + 132), (cx - 56, py + 172)], [(cx, py + 132), (cx + 56, py + 172)]):
            c.line(path, 15, "#f4f8fa")
        c.solid(rounded(cx - 28, py + 66, cx + 28, py + 92, 6), "#8a5a34", depth=7, shadow=1, width=2.8, edge="#3f2410")
        c.line([(cx - 8, py + 40), (cx - 8, py + 128)], 2.4, "#5a6a74")
        c.line([(cx + 8, py + 40), (cx + 8, py + 128)], 2.4, "#5a6a74")
        size = 1.34 if part == "pulled" else 0.98 if part == "rest" else 0.62
        for s in (-1, 1):
            c.solid(place(smooth([(-9, -8), (-31, 20), (-36, 50), (0, 80), (36, 50), (31, 20), (9, -8)], True), cx + 60 * s, py + 172, -8 * s, size if size > 0.7 else 0.62), "#f0a0b0", depth=13 * size, shadow=2, width=3, edge="#7a2438")
        if part == "pulled":
            c.arrow([(cx - 52, py + 24), (cx - 18, py + 50)], 6, "#2f6fd0", 21)
        elif part == "pushed":
            c.arrow([(cx - 18, py + 50), (cx - 56, py + 24)], 6, "#2f6fd0", 21)
        elif hole:
            c.solid(ellipse(cx + 148, py + 206, 17, 21), "#ffffff", depth=0, width=0.6, edge="#ffffff")
            c.line([(cx + 153, py + 184), (cx + 142, py + 192), (cx + 156, py + 198)], 3, "#4a7084")
            c.line([(cx + 153, py + 228), (cx + 142, py + 220), (cx + 156, py + 214)], 3, "#4a7084")
            c.arrow([(cx + 224, py + 206), (cx + 126, py + 206)], 6, "#2f6fd0", 21)
    c.arrow([(90, 857), (140, 857)], 6, "#2f6fd0", 21)
    c.text(172, 857, "air", 25)
    c.arrow([(270, 857), (320, 857)], 7, INK, 22)
    c.text(362, 857, "hand", 25)
    c.solid(place(smooth([(-9, -8), (-31, 20), (-36, 50), (0, 80), (36, 50), (31, 20), (9, -8)], True), 474, 844, 0, 0.4), "#f0a0b0", depth=5, width=2.4, edge="#7a2438")
    c.text(566, 857, "balloon", 25)
    c.solid(rounded(680, 849, 736, 865, 6), "#d9584a", depth=4, width=2.4, edge="#5a1512")
    c.text(846, 857, "rubber sheet", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q19: two meetings with the same germ -------------------------------------------------------------------------------
def make_two_meetings_with_a_germ(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fafafc")

    def germ(x, y, r=14):
        for j in range(10):
            a = math.tau * j / 10
            c.line([(x + r * math.cos(a), y + r * math.sin(a)), (x + (r + 7) * math.cos(a), y + (r + 7) * math.sin(a))], 3.4, "#2f6a2a")
        c.solid(ellipse(x, y, r, r), "#6ab85a", depth=5, shadow=1, width=2.4, edge="#2f6a2a")
    for part, (px, py) in zip(spec.parts, corners):
        first, second, wait = MEETINGS[part]
        left, right, base, top = px + 104, px + 552, py + 300, py + 50
        c.solid([(left, top), (right, top), (right, base), (left, base)], "#ffffff", depth=0, width=1, edge="#dde2ea")
        curve = []
        for t in range(0, 449):
            level = 0.0
            for start, high, lag in ((40, first, wait), (246, second, (2 if second > first else wait))):
                if lag is None:
                    continue
                d = t - start - 11 * lag
                if d > 0:
                    rise = 25.0 if lag else 14.0
                    level += high * (d / rise) ** 2 * math.exp(2 * (1 - d / rise)) if d < rise else high * math.exp(-((d - rise) / 60) ** 2)
            curve.append((left + t, base - 4 - 25 * min(level, 9.4)))
        c.line(curve, 6, "#c0303a")
        c.arrow([(left, base), (left, top - 16)], 4, INK, 16)
        c.arrow([(left, base), (right + 8, base)], 4, INK, 16)
        for x in (40, 246):
            germ(left + x, py + 340)
            c.arrow([(left + x, py + 314), (left + x, py + 303)], 4, "#2f6a2a", 12)
        c.text(right - 22, py + 340, "time", 23)
    c.line([(110, 857), (160, 857)], 6, "#c0303a")
    c.text(354, 857, "size of the body's answer", 25)
    germ(620, 857, 11)
    c.text(828, 857, "the same germ comes in", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q20: four things measured from the aorta to the great veins -------------------------------------------------------------
def make_curves_along_the_vessels(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fafbfc")
    reds = ("#d9343a", "#d9443f", "#c85060", "#a05a90", "#6f62b0", "#4a6ac0", "#3f62c8")
    wide = (25, 18, 10, 5, 10, 18, 25)
    for part, (px, py) in zip(spec.parts, corners):
        values = CURVES[part]
        left, right, base, top = px + 104, px + 552, py + 282, py + 52
        c.solid([(left, top), (right, top), (right, base), (left, base)], "#ffffff", depth=0, width=1, edge="#dde2ea")
        for k in range(1, 7):
            x = left + 64 * k
            c.line([(x, top), (x, base)], 1.4, "#e2e6ee")
        pts = [(left + 32 + 64 * k, base - 8 - 2.06 * v) for k, v in enumerate(values)]
        c.line(pts, 6, "#8a3fa0")
        for x, y in pts:
            c.solid(ellipse(x, y, 7, 7), "#ffffff", depth=1, width=3, edge="#8a3fa0")
        c.arrow([(left, base), (left, top - 18)], 4, INK, 16)
        c.line([(left, base), (right, base)], 4, INK)
        for k in range(7):
            x, y = left + 64 * k, py + 330
            if k == 3:
                for j in range(5):
                    c.line(smooth([(x + 2, y + 9 * (j - 2) * 0.4), (x + 32, y + 13 * (j - 2)), (x + 62, y + 9 * (j - 2) * 0.4)]), 5, reds[k])
            elif k in (2, 4):
                near, far = (x + 2, x + 66) if k == 2 else (x + 62, x - 2)
                for j in (-1, 0, 1):
                    c.line(smooth([(near, y), ((near + far) / 2, y + 9 * j), (far, y + 17 * j)]), 9, reds[k])
            else:
                c.solid(rounded(x + 1, y - wide[k], x + 63, y + wide[k], 5), reds[k], depth=8, shadow=1, width=2.6, edge=_dark(reds[k]))
    c.solid(rounded(90, 842, 146, 872, 5), reds[0], depth=6, width=2.4, edge=_dark(reds[0]))
    c.text(218, 857, "arteries", 25)
    for j in range(5):
        c.line(smooth([(364, 857 + 3 * (j - 2)), (394, 857 + 7 * (j - 2)), (424, 857 + 3 * (j - 2))]), 4, reds[3])
    c.text(510, 857, "capillaries", 25)
    c.solid(rounded(660, 842, 716, 872, 5), reds[6], depth=6, width=2.4, edge=_dark(reds[6]))
    c.text(764, 857, "veins", 25)
    c.line([(880, 857), (930, 857)], 6, "#8a3fa0")
    c.text(1028, 857, "measured", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
