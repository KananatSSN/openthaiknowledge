"""Animals that breathe in different ways, swallowing, a bird's air path, air sacs and fish blood.

Drawn with the illustration kit from ``otk.sets._support.airway_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

RED, BLUE = "#d9483f", "#3f6fc0"


# ---- Q56: breathing animals -------------------------------------------------
def make_breathing_animals(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef6f4")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 206
        if part == "frog":
            for s in (-1, 1):                              # hind and front legs
                c.solid(smooth([(cx - 60, cy + 40), (cx - 150, cy + 14), (cx - 170, cy + 80), (cx - 96, cy + 116), (cx - 150, cy + 136), (cx - 40, cy + 140), (cx - 30, cy + 96)], True) if s < 0 else
                        smooth([(cx + 66, cy + 60), (cx + 96, cy + 96), (cx + 84, cy + 134), (cx + 140, cy + 140), (cx + 54, cy + 142), (cx + 40, cy + 90)], True), "#5f9a3a", depth=18, shadow=4, width=3, edge="#2f5a1e")
            c.solid(smooth([(cx - 120, cy + 70), (cx - 96, cy - 4), (cx - 20, cy - 60), (cx + 60, cy - 88), (cx + 140, cy - 66), (cx + 172, cy - 20), (cx + 120, cy + 26), (cx + 70, cy + 92), (cx - 30, cy + 116)], True), "#7fbf52", depth=36, shadow=5, width=3.2, edge="#2f5a1e")
            c.solid(ellipse(cx + 88, cy - 82, 24, 23), "#a9d47a", depth=10, width=2.8, edge="#2f5a1e")
            c.solid(ellipse(cx + 92, cy - 84, 11, 12), "#1c1c1c", depth=0, width=1)
            c.line(smooth([(cx + 170, cy - 20), (cx + 120, cy - 6), (cx + 84, cy - 14)]), 3.4, "#2f5a1e")
            c.tube(smooth([(cx + 110, cy - 18), (cx + 64, cy + 2), (cx + 40, cy + 14)]), 8, "#f3c0c0", depth=3)
            for dy in (0, 30):
                c.solid(place(ellipse(0, 0, 44, 20), cx + 2, cy + 14 + dy, -12), "#ef9aa0", depth=12, shadow=2, width=2.6, edge="#8a3a40")
                for dx in (-18, 0, 18):
                    c.solid(place(ellipse(dx, 0, 7, 10), cx + 2, cy + 14 + dy, -12), "#f7c6c8", depth=0, width=1.4, edge="#c06a70")
        elif part == "tadpole":
            c.solid(rounded(px + 8, py + 8, px + 568, py + 382, 22), "#cfe8f5", depth=0, width=1.6, edge="#9ac2d8")
            c.solid(smooth([(cx - 10, cy - 40), (cx - 90, cy - 62), (cx - 190, cy - 26), (cx - 220, cy + 4), (cx - 190, cy + 34), (cx - 90, cy + 58), (cx - 10, cy + 40)], True), "#a9b98a", depth=10, shadow=3, width=2.6, edge="#4a5a30")
            c.solid(smooth([(cx + 10, cy - 34), (cx - 100, cy - 18), (cx - 200, cy + 4), (cx - 100, cy + 22), (cx + 10, cy + 34)], True), "#7a8a4f", depth=12, width=2.4, edge="#4a5a30")
            c.solid(ellipse(cx + 70, cy, 96, 66), "#7a8a4f", depth=34, shadow=5, width=3.2, edge="#4a5a30")
            c.solid(ellipse(cx + 118, cy - 26, 13, 13), "#1c1c1c", depth=0, width=2, edge="#dfe6c4")
            for turn, far in ((66, 92), (104, 104), (142, 96)):         # feathery gills
                x, y = cx + 46, cy + 16
                for k in range(8):
                    at = 22 + (far - 24) * k / 7
                    for t in (-1, 1):
                        c.line(place([(at, 0), (at + 9, t * (15 - k))], x, y, turn), 3.4, "#c0302a")
                c.line(place([(0, 0), (far, 0)], x, y, turn), 7, "#6a1414")
                c.line(place([(0, 0), (far, 0)], x, y, turn), 3.6, RED)
            c.solid(smooth([(cx + 22, cy - 12), (cx + 48, cy - 16), (cx + 74, cy + 2), (cx + 62, cy + 26), (cx + 28, cy + 24)], True), "#8f9f62", depth=8, width=2.4, edge="#4a5a30")
        elif part == "grasshopper":
            c.solid(smooth([(cx - 200, cy + 10), (cx - 120, cy - 28), (cx + 30, cy - 34), (cx + 60, cy + 6), (cx + 30, cy + 44), (cx - 120, cy + 40)], True), "#b9d47a", depth=22, shadow=4, width=3, edge="#4a6a20")
            for k in range(7):
                x = cx - 150 + 28 * k
                c.line(smooth([(x, cy - 24), (x + 6, cy + 6), (x, cy + 38)]), 2.4, "#7a9a40")
            main = smooth([(cx - 176, cy + 10), (cx - 60, cy + 8), (cx + 60, cy + 4), (cx + 130, cy - 10)])
            c.line(main, 9, "#2f6f94")
            c.line(main, 5.4, "#dff1fb")
            for k in range(8):                             # tubes from the holes in the side
                x = cx - 160 + 28 * k
                for end in ((x - 8, cy - 18), (x + 10, cy - 20)):
                    c.line([(x, cy + 8), end], 3.4, "#2f6f94")
                c.line([(x, cy + 8), (x + 2, cy + 32)], 6.6, "#2f6f94")
                c.line([(x, cy + 8), (x + 2, cy + 32)], 3.4, "#dff1fb")
                c.solid(ellipse(x + 2, cy + 33, 6, 6), "#17364a", depth=0, width=1.6)
            c.solid(smooth([(cx + 44, cy - 40), (cx + 104, cy - 48), (cx + 116, cy + 8), (cx + 92, cy + 44), (cx + 44, cy + 36)], True), "#8fb84a", depth=18, width=3, edge="#4a6a20")
            c.solid(smooth([(cx + 108, cy - 46), (cx + 154, cy - 50), (cx + 172, cy - 10), (cx + 152, cy + 38), (cx + 118, cy + 34)], True), "#a5c85a", depth=18, shadow=3, width=3, edge="#4a6a20")
            c.solid(ellipse(cx + 146, cy - 24, 13, 17), "#5a2f1a", depth=6, width=2)
            for dy in (0, 16):
                c.line(smooth([(cx + 152, cy - 48), (cx + 178, cy - 92 - dy), (cx + 214, cy - 114 - dy)]), 4, "#4a6a20")
            for a, b, e in (((cx + 20, cy + 40), (cx - 66, cy - 92), (cx - 112, cy + 130)),):
                c.line([a, b], 24, "#4a6a20")
                c.tube([a, b], 18, "#a5c85a", depth=7)
                c.line([b, e], 9, "#4a6a20")
                c.line([e, (e[0] + 34, e[1] + 6)], 7, "#4a6a20")
            for x in (56, 98):
                c.line([(cx + x, cy + 40), (cx + x + 22, cy + 84), (cx + x + 6, cy + 134), (cx + x + 26, cy + 138)], 7, "#4a6a20")
        else:                                              # worm in soil, vessels just under the skin
            c.solid(rounded(px + 8, py + 100, px + 568, py + 382, 22), "#b98a5a", depth=0, width=1.6, edge="#8a6034")
            body = smooth([(cx - 210, cy + 96), (cx - 120, cy + 106), (cx - 50, cy + 30), (cx + 50, cy - 14), (cx + 130, cy + 40), (cx + 214, cy + 14)])
            c.line(body, 62, "#7a3a34")
            c.tube(body, 55, "#e0a094", depth=22)
            for k in range(5, len(body) - 4, max(1, len(body) // 34)):
                (ax, ay), (bx, by) = body[k - 1], body[k + 1]
                d = math.hypot(bx - ax, by - ay) or 1
                nx, ny = -(by - ay) / d, (bx - ax) / d
                x, y = body[k]
                c.line([(x - 26 * nx, y - 26 * ny), (x + 26 * nx, y + 26 * ny)], 2, "#b56a5e")
                if (k // max(1, len(body) // 34)) % 3 == 0:
                    c.line([(x - 22 * nx, y - 22 * ny), (x + 22 * nx, y + 22 * ny)], 4, RED)
            for s in (-1, 1):
                c.line([(x, y + s * 15) for x, y in body[4:-4]], 4.4, RED)
            for x, y, tx, ty in ((cx - 60, cy - 60, cx - 40, cy - 14), (cx + 130, cy - 46, cx + 120, cy - 2)):
                c.arrow([(x, y), (tx, ty)], 7, "#2f8fc0", 22)
                c.text(x - 6, y - 24, "O₂", 28, "#1f5f84")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q57: swallowing --------------------------------------------------------
def make_swallowing_path(spec) -> Path:
    c = Canvas(1200, 960)
    c.solid(rounded(12, 12, 1188, 948, 30), "#f4f8fb", depth=0, width=2.2, edge="#c3ced9")
    skin = "#f3d3b8"
    c.solid(smooth([(560, 60), (430, 74), (366, 160), (360, 214), (322, 268), (356, 286), (352, 312), (368, 328), (360, 348), (380, 392), (470, 402), (486, 470), (400, 520), (330, 560), (300, 640), (294, 880)])
            + smooth([(860, 880), (850, 640), (820, 560), (740, 510), (706, 440), (740, 300), (744, 180), (670, 82), (560, 60)]), skin, depth=40, shadow=6, width=3.4, edge="#8a5a3a")
    c.solid(smooth([(372, 316), (430, 300), (520, 300), (584, 330), (560, 356), (470, 346), (376, 334)], True), "#8a2f34", depth=10, width=2.6, edge="#5a1a1e")
    c.solid(smooth([(392, 340), (440, 318), (520, 326), (560, 352), (500, 366), (420, 356)], True), "#e07f86", depth=10, width=2.4, edge="#8a3a40")
    gullet = smooth([(574, 340), (606, 390), (612, 470), (610, 560), (612, 650)])
    c.line(gullet, 48, "#7a3a2c")
    c.tube(gullet, 41, "#e8a48f", depth=14)
    c.line(gullet, 19, "#7a2f2c")
    c.solid(ellipse(611, 520, 17, 25), "#d9a83a", depth=10, width=2.4)              # a bolus with muscle tight above it
    for s in (-1, 1):
        c.solid(smooth([(611 + s * 23, 440), (611 + s * 5, 462), (611 + s * 5, 480), (611 + s * 23, 494)], True), "#c9685a", depth=6, width=2)
        c.arrow([(611 + s * 72, 466), (611 + s * 32, 466)], 7, INK, 20)
    c.arrow([(674, 520), (674, 590)], 7, INK, 22)
    c.solid(smooth([(596, 672), (640, 640), (716, 650), (756, 716), (730, 800), (640, 852), (520, 856), (460, 828), (464, 796), (540, 790), (598, 750)], True), "#dc7f6d", depth=44, shadow=5, width=3.4, edge="#7a3a2c")
    c.line(smooth([(630, 700), (680, 730), (668, 790), (590, 820)]), 3, "#a54f42")
    c.line(smooth([(660, 692), (708, 730), (694, 796), (610, 836)]), 3, "#a54f42")
    for s in (-1, 1):
        c.solid(ellipse(611 + s * 25, 660, 15, 13), "#8a2f34", depth=8, shadow=2, width=2.6, edge="#4a1418")
    gland = [(0, 0), (20, -13), (38, 2), (24, 19), (4, 20), (-14, 10)]
    for dx, dy in gland:
        c.solid(ellipse(642 + dx, 288 + dy, 17, 16), "#f0c04a", depth=9, width=2.2, edge="#8a6414")
    line = smooth([(626, 288), (570, 282), (520, 304)])
    c.line(line, 8, "#8a6414")
    c.line(line, 4.4, "#f7dc8a")
    for dx, dy in ((0, 0), (18, 6), (-14, 6), (4, 14)):
        c.solid(ellipse(486 + dx, 382 + dy, 13, 11), "#f0c04a", depth=7, width=2, edge="#8a6414")
    places = {"saliva_gland": ((656, 290), (900, 200)), "gullet": ((622, 566), (930, 480)), "sphincter": ((638, 660), (930, 640)), "stomach": ((560, 822), (210, 760))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q58: air through a bird ------------------------------------------------
def make_bird_air_path(spec) -> Path:
    c = Canvas(1240, 820)
    c.solid(rounded(12, 12, 1228, 808, 30), "#eaf5fb", depth=0, width=2.2, edge="#c3ced9")
    c.solid(smooth([(210, 200), (250, 130), (330, 116), (386, 160), (396, 250), (440, 330), (560, 330), (760, 340), (930, 420), (1130, 470), (1180, 520), (1060, 560), (900, 640), (700, 706), (500, 690), (376, 600), (320, 460), (300, 330), (250, 270)], True),
            "#e3d5c4", depth=50, shadow=7, width=3.6, edge="#6a5a48")
    c.solid([(214, 196), (120, 226), (216, 244)], "#f0a030", depth=9, width=3, edge="#8a5a10")
    c.solid(ellipse(286, 180, 13, 13), "#1c1c1c", depth=0, width=2.6, edge="#ffffff")
    for x in (600, 690):
        c.line([(x, 700), (x + 6, 782)], 9, "#b5782a")
        c.line([(x - 34, 786), (x + 6, 782), (x + 40, 788)], 7, "#b5782a")
    pipe = smooth([(232, 232), (300, 250), (346, 330), (380, 430), (450, 478)])
    c.line(pipe, 30, "#4f7596")
    c.tube(pipe, 23, "#cfe6f5", depth=8)
    for k in range(4, len(pipe) - 3, 4):
        (ax, ay), (bx, by) = pipe[k - 1], pipe[k + 1]
        d = math.hypot(bx - ax, by - ay) or 1
        c.line([(pipe[k][0] + 11 * (by - ay) / d, pipe[k][1] - 11 * (bx - ax) / d), (pipe[k][0] - 11 * (by - ay) / d, pipe[k][1] + 11 * (bx - ax) / d)], 2.6, "#7fa0ba")
    sac = "#a9d6ee"
    c.solid(smooth([(436, 430), (520, 372), (570, 400), (556, 440), (500, 456)], True), sac, depth=22, shadow=3, width=3, edge="#4f7596")
    c.solid(smooth([(410, 520), (470, 500), (560, 560), (572, 640), (500, 654), (424, 596)], True), sac, depth=26, shadow=3, width=3, edge="#4f7596")
    c.solid(smooth([(800, 440), (900, 440), (1000, 480), (980, 530), (880, 540), (800, 500)], True), sac, depth=26, shadow=3, width=3, edge="#4f7596")
    c.solid(smooth([(760, 540), (850, 548), (890, 580), (800, 640), (690, 660), (650, 610), (690, 560)], True), sac, depth=26, shadow=3, width=3, edge="#4f7596")
    c.solid(rounded(560, 440, 800, 556, 26), "#ef9aa0", depth=18, shadow=4, width=3.2, edge="#8a3a40")
    for k in range(5):
        y = 460 + 19 * k
        c.line([(576, y), (784, y)], 9, "#c0565e")
        c.line([(576, y), (784, y)], 5, "#fbe3e4")
    past = smooth([(456, 480), (520, 486), (560, 574), (680, 586), (720, 590)])
    c.arrow(past, 8, "#2f6fb0", 26)
    c.arrow(smooth([(840, 584), (842, 548), (806, 508)]), 8, "#2f6fb0", 24)
    c.arrow([(766, 498), (604, 498)], 8, "#2f6fb0", 26)
    c.arrow(smooth([(566, 470), (548, 440), (520, 414)]), 8, "#8a5a9a", 24)
    c.arrow([(100, 300), (176, 262)], 8, "#2f6fb0", 24)
    places = {"windpipe": ((352, 344), (180, 430)), "back_sacs": ((920, 492), (1050, 330)), "lung": ((690, 460), (720, 220)), "front_sacs": ((484, 610), (280, 700))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q59: air sacs ----------------------------------------------------------
def make_air_sac_states(spec) -> Path:
    from otk.sets._support.airway_diagrams import AIR_SACS
    c = Canvas(1200, 885)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        oxygen, wall, folds = AIR_SACS[part]
        cx, cy = px + 306, py + 150
        mouth = [(cx - 34, py + 12), (cx - 34, py + 50)]
        outer, inner = smooth(_sac(cx, cy + 16, wall, folds), True), smooth(_sac(cx, cy + 16, 0, folds), True)
        c.solid(outer, "#f0b0a5", depth=0, shadow=4, width=2.8, edge="#8a3a40")
        c.solid(rounded(mouth[0][0] - wall * 0.5, py + 12, cx + 34 + wall * 0.5, py + 84, 6), "#f0b0a5", depth=0, width=2.8, edge="#8a3a40")
        c.solid(inner, "#eef7fc", depth=0, width=2.2, edge="#8a3a40")
        c.shape(rounded(cx - 33, py + 10, cx + 33, py + 90, 2), "#eef7fc", depth=0)
        for k in range(oxygen):                            # oxygen in the air
            a = 2.399 * k + 0.8
            r = math.sqrt((k + 0.5) / 12)
            c.solid(ellipse(cx + 116 * r * math.cos(a), cy + 20 + 60 * r * math.sin(a), 9, 9), "#2f8fc0", depth=5, width=1.6)
        y = cy + 16 + 104 + wall + 33
        vessel = smooth([(px + 62, y - 14), (cx - 130, y), (cx, y + 8), (cx + 130, y), (px + 540, y - 14)])
        c.line(vessel, 52, "#8a2a28")
        c.tube(vessel, 45, "#e58a80", depth=14)
        carry = {"healthy": 7, "high_place": 2, "thick_wall": 3, "few_folds": 3}[part]
        for k in range(7):
            x = px + 93 + 71 * k
            yy = y + 8 - 26 * ((x - cx) / 250) ** 2
            c.solid(ellipse(x, yy, 20, 14), "#b8322c", depth=7, width=1.8)
            if (k * 3) % 7 < carry:
                c.solid(ellipse(x, yy, 7, 7), "#2f8fc0", depth=4, width=1.4)
        for dx in (-60, 0, 60):
            c.arrow([(cx + dx, cy + 78), (cx + dx, cy + 116 + wall)], 5, "#2f8fc0", 16)
    c.solid(ellipse(548, 857, 12, 12), "#2f8fc0", depth=6, width=1.8)
    c.text(586, 857, "O₂", 28)
    _letters(c, corners)
    return c.save(spec.asset_id)


def _sac(cx: float, cy: float, extra: float, folds: int) -> list:
    """Outline of an air sac; more folds give more surface."""
    pts = []
    for k in range(96):
        a = 2 * math.pi * k / 96
        bump = 0.0 if folds < 2 else 15 * abs(math.sin(folds * a / 2)) - 9
        pts.append((cx + (158 + extra + bump) * math.cos(a), cy + (92 + extra + bump) * math.sin(a)))
    return pts


# ---- Q60: blood through a fish ----------------------------------------------
def make_fish_blood_path(spec) -> Path:
    c = Canvas(1240, 760)
    c.solid(rounded(12, 12, 1228, 748, 30), "#dff0f8", depth=0, width=2.2, edge="#c3ced9")
    c.solid(smooth([(1010, 380), (1090, 280), (1180, 220), (1150, 380), (1180, 540), (1090, 480)], True), "#8fb0c4", depth=18, shadow=4, width=3.2, edge="#3f5f74")
    c.solid(smooth([(520, 190), (640, 90), (800, 110), (840, 210)], True), "#8fb0c4", depth=14, shadow=3, width=3, edge="#3f5f74")
    c.solid(smooth([(70, 390), (180, 270), (360, 190), (600, 176), (840, 240), (1040, 350), (1040, 410), (840, 520), (600, 588), (360, 576), (180, 510)], True), "#c9dde8", depth=56, shadow=7, width=3.6, edge="#3f5f74")
    c.solid(ellipse(190, 344, 22, 22), "#ffffff", depth=0, width=3)
    c.solid(ellipse(192, 344, 11, 11), "#1c1c1c", depth=0, width=1)
    c.line(smooth([(74, 400), (120, 414), (160, 408)]), 4, "#3f5f74")

    def pipe(points, colour, wide):
        c.line(points, wide + 6, mix(colour, "#1c2430", 0.6))
        c.tube(points, wide, colour, depth=wide * 0.4)
    pipe(smooth([(860, 300), (930, 370), (880, 460), (700, 520), (520, 530), (446, 520)]), BLUE, 17)
    pipe(smooth([(330, 510), (296, 494), (282, 464)]), BLUE, 24)
    pipe(smooth([(290, 280), (340, 256), (500, 250), (700, 256), (840, 290)]), RED, 20)
    for k in range(4):                                     # gill arches: blue below, red above
        x = 262 + 34 * k
        arch = smooth([(x - 4, 470), (x + 14, 420), (x + 16, 340), (x + 2, 282)])
        c.line(arch, 17, "#5a1a2a")
        n = len(arch)
        for j in range(n - 1):
            c.line(arch[j:j + 2], 11, mix(RED, BLUE, 1 - j / (n - 1)))
    pipe([(258, 474), (370, 474)], BLUE, 12)
    pipe([(258, 280), (372, 280)], RED, 12)
    for k in range(5):                                     # body capillaries
        y = 312 + 32 * k
        net = smooth([(760, 280), (800 + 6 * k, y), (870, 330 + 14 * k), (900, 400)])
        n = len(net)
        for j in range(n - 1):
            c.line(net[j:j + 2], 5, mix(BLUE, RED, 1 - j / (n - 1)))
    c.solid(smooth([(330, 522), (368, 492), (412, 494), (450, 520), (416, 560), (364, 560)], True), "#b8322c", depth=22, shadow=4, width=3.2, edge="#5a1414")
    c.line(smooth([(396, 494), (404, 526), (396, 560)]), 3.4, "#5a1414")
    c.arrow([(560, 214), (660, 216)], 7, INK, 24)
    c.arrow([(680, 560), (580, 568)], 7, INK, 24)
    c.arrow([(214, 500), (222, 430)], 7, INK, 24)
    places = {"heart": ((388, 540), (400, 680)), "to_gills": ((302, 500), (170, 640)), "from_gills": ((480, 251), (420, 90)), "body_vein": ((640, 526), (700, 680))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)
