"""The human gut, a cow's stomach, digestion steps, ways of breathing and vessels at the heart.

Drawn with the illustration kit from ``otk.sets._support.canal_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _pipe(c: Canvas, points, wide: float, tone: str) -> None:
    c.line(points, wide + 7, _dark(tone))
    c.line(points, wide, tone)
    c.line([(x - wide * 0.16, y - wide * 0.18) for x, y in points], wide * 0.22, mix(tone, "#ffffff", 0.4))


# ---- Q14: the gut, numbered ---------------------------------------------------------------
def make_numbered_gut(spec) -> Path:
    c = Canvas(1200, 980)
    body = smooth([(486, 60), (478, 128), (430, 166), (350, 196), (322, 300), (346, 480), (350, 640), (326, 800), (338, 934), (862, 934), (874, 800), (850, 640), (854, 480), (878, 300), (850, 196), (770, 166), (722, 128), (714, 60)])
    c.solid(body, "#fbe9dc", depth=0, width=3, edge="#d9b49a")
    _pipe(c, smooth([(600, 64), (600, 170), (604, 262), (630, 332)]), 30, "#e59a8a")
    big = smooth([(470, 850), (446, 790), (440, 690), (444, 590), (470, 546), (540, 560), (604, 574), (672, 556), (738, 542), (762, 590), (766, 700), (752, 800), (700, 846), (626, 850), (606, 880), (604, 918)])
    c.line(big, 63, "#7a3f2a")
    c.line(big, 56, "#d98a6a")
    for k in range(6, len(big) - 14, 9):
        (x0, y0), (x1, y1) = big[k - 1], big[k + 1]
        size = math.hypot(x1 - x0, y1 - y0) or 1
        nx, ny = -(y1 - y0) / size, (x1 - x0) / size
        c.line([(big[k][0] - 27 * nx, big[k][1] - 27 * ny), (big[k][0] - 9 * nx, big[k][1] - 9 * ny)], 4, "#a55a3a")
        c.line([(big[k][0] + 9 * nx, big[k][1] + 9 * ny), (big[k][0] + 27 * nx, big[k][1] + 27 * ny)], 4, "#a55a3a")
    coil = [(562, 470), (540, 510)]
    for row in range(5):
        y = 636 + 42 * row
        coil += [(512, y), (560, y - 6), (640, y + 6), (694, y)] if row % 2 == 0 else [(698, y), (640, y + 6), (560, y - 6), (508, y)]
    coil += [(496, 836)]
    _pipe(c, smooth(coil), 27, "#f0b09a")
    c.solid(smooth([(626, 318), (664, 300), (728, 322), (752, 392), (724, 462), (652, 494), (590, 484), (556, 470), (560, 440), (600, 446), (644, 428), (650, 380)], True), "#e07a6a", depth=24, shadow=4, width=3.4, edge="#7a2a20")
    for k in range(3):
        c.line(smooth([(676 + 18 * k, 340 + 8 * k), (690 + 14 * k, 392), (660 + 14 * k, 446)]), 3.6, "#b04a40")
    c.solid(smooth([(376, 338), (440, 306), (560, 314), (600, 348), (546, 388), (474, 402), (424, 446), (384, 430)], True), "#a5523a", depth=20, shadow=3, width=3.2, edge="#4f1f12")
    tips = {"gullet": ((600, 190), (900, 130)), "stomach": ((708, 392), (980, 330)), "small": ((606, 722), (190, 700)), "large": ((764, 690), (1000, 640))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q15: the four chambers of a cow's stomach ------------------------------------------------
def make_cow_stomach_chambers(spec) -> Path:
    c = Canvas(1200, 800)
    _pipe(c, smooth([(62, 150), (180, 164), (280, 196), (372, 250)]), 46, "#e8a08a")
    _pipe(c, smooth([(612, 640), (700, 706), (820, 716), (940, 690), (1010, 726), (1110, 716)]), 40, "#f0b8a0")
    c.solid(smooth([(330, 250), (430, 150), (620, 92), (850, 110), (1010, 210), (1060, 360), (1004, 500), (850, 566), (700, 540), (560, 520), (430, 470), (350, 380)], True), "#d98a6a", depth=44, shadow=6, width=4, edge="#6a2f1a")
    c.line(smooth([(470, 300), (620, 330), (800, 322), (1004, 296)]), 7, "#a5563a")
    for k in range(40):
        t = k * 2.4
        r = 0.18 + 0.72 * ((k * 7) % 40) / 40
        x, y = 740 + 268 * r * math.cos(t), 330 + 188 * r * math.sin(t)
        if abs(y - 318) > 16:
            c.line([(x, y - 9), (x, y + 9)], 6, "#b8684a")
    c.solid(smooth([(250, 330), (290, 246), (372, 226), (430, 282), (428, 376), (372, 446), (294, 430)], True), "#e8b06a", depth=26, shadow=4, width=3.6, edge="#6a4410")
    for row in range(6):
        for col in range(5):
            x, y = 288 + 29 * col + (14.5 if row % 2 else 0), 276 + 25 * row
            if ((x - 342) / 78) ** 2 + ((y - 336) / 92) ** 2 < 0.86:
                c.outline([(x + 15 * math.cos(math.radians(60 * j + 30)), y + 15 * math.sin(math.radians(60 * j + 30))) for j in range(6)], 3.4, "#a5701f")
    c.solid(ellipse(462, 516, 92, 84), "#c8a0c0", depth=26, shadow=4, width=3.6, edge="#5a2a50")
    for k in range(9):
        x = 400 + 15.5 * k
        h = 68 * math.sqrt(max(0, 1 - ((x - 462) / 84) ** 2))
        c.line(smooth([(x, 516 - h), (x + 7, 516), (x, 516 + h)]), 4.4, "#8a4f80")
    c.solid(smooth([(512, 588), (560, 552), (690, 580), (748, 626), (736, 672), (650, 690), (560, 664), (506, 628)], True), "#e07a6a", depth=24, shadow=4, width=3.6, edge="#7a2a20")
    for k in range(4):
        c.line(smooth([(546 + 8 * k, 592 + 17 * k), (620, 604 + 17 * k), (712 - 6 * k, 626 + 12 * k)]), 4, "#b04a40")
    tips = {"rumen": ((770, 250), (1110, 110)), "reticulum": ((330, 336), (92, 420)), "omasum": ((448, 520), (180, 620)), "abomasum": ((640, 640), (420, 726))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q17: digestion, one step at a time -----------------------------------------------------------
def _hexagon(c: Canvas, x: float, y: float, r: float, tone: str = "#f2c24a") -> None:
    c.solid([(x + r * math.cos(math.radians(60 * j)), y + r * math.sin(math.radians(60 * j))) for j in range(6)], tone, depth=r * 0.4, shadow=1, width=2.6, edge="#7a5a10")


def _row(c: Canvas, x: float, y: float, n: int, r: float) -> None:
    c.line([(x, y), (x + 2.3 * r * (n - 1), y)], 7, "#7a5a10")
    for k in range(n):
        _hexagon(c, x + 2.3 * r * k, y, r)


def make_digesting_steps(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfaf6")
    beads = ("#d9484a", "#3f7fd0", "#4aa06a", "#e0862a", "#8a5ac0", "#2aa0a8")
    for part, (px, py) in zip(spec.parts, corners):
        c.arrow([(px + 318, py + 176), (px + 318, py + 232)], 9, INK, 28)
        top, low = py + 124, py + 300
        if part == "starch":
            _row(c, px + 106, top, 10, 20)
            for k in range(4):
                _row(c, px + 106 + 124 * k, low, 2, 20)
        elif part == "maltose":
            for k in range(3):
                _row(c, px + 134 + 154 * k, top, 2, 25)
            for k in range(6):
                _hexagon(c, px + 120 + 79 * k, low, 25)
        elif part == "protein":
            chain = [(px + 98 + 40 * k, top + 21 * math.sin(k * 1.25)) for k in range(12)]
            c.line(chain, 7, INK)
            for k, q in enumerate(chain):
                c.solid(ellipse(*q, 20, 20), beads[k * 5 % 6], depth=8, shadow=1, width=2.6, edge=_dark(beads[k * 5 % 6]))
            for j in range(4):
                bit = [(px + 102 + 124 * j + 34 * i, low + (12 if i % 2 else -12)) for i in range(3)]
                c.line(bit, 7, INK)
                for i, q in enumerate(bit):
                    tone = beads[(3 * j + i) * 5 % 6]
                    c.solid(ellipse(*q, 20, 20), tone, depth=8, shadow=1, width=2.6, edge=_dark(tone))
        else:
            tail = lambda x, y, n: [(x + 23 * k, y + (8 if k % 2 else -8)) for k in range(n)]
            c.solid(rounded(px + 144, top - 52, px + 178, top + 52, 12), "#4aa06a", depth=9, shadow=2, width=2.8, edge="#1f5a34")
            for k in range(3):
                y = top - 34 + 34 * k
                c.line(tail(px + 184, y, 14), 10, "#7a5a10")
                c.line(tail(px + 184, y, 14), 5.6, "#f2c24a")
            c.solid(rounded(px + 98, low - 52, px + 132, low + 52, 12), "#4aa06a", depth=9, shadow=2, width=2.8, edge="#1f5a34")
            for k in range(3):
                y = low - 44 + 44 * k
                c.line(tail(px + 218, y, 14), 10, "#7a5a10")
                c.line(tail(px + 218, y, 14), 5.6, "#f2c24a")
                c.solid(ellipse(px + 206, y, 14, 14), "#d9484a", depth=5, width=2.4, edge="#7a1a22")
    _hexagon(c, 200, 857, 16)
    c.text(280, 857, "glucose", 25)
    c.solid(ellipse(440, 857, 15, 15), "#3f7fd0", depth=6, width=2.4, edge="#1f3f6a")
    c.text(546, 857, "amino acid", 25)
    c.solid(rounded(690, 838, 710, 876, 8), "#4aa06a", depth=6, width=2.4, edge="#1f5a34")
    c.text(776, 857, "glycerol", 25)
    zig = [(886 + 14 * k, 857 + (6 if k % 2 else -6)) for k in range(5)]
    c.line(zig, 9, "#7a5a10")
    c.line(zig, 5, "#f2c24a")
    c.text(1022, 857, "fatty acid", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q18: how air gets in ----------------------------------------------------------------------------
AIR = "#2a7fd0"


def make_how_air_gets_in(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f4f9fb")
    lung = "#f08a94"
    for part, (px, py) in zip(spec.parts, corners):
        at = lambda pts, px=px, py=py: [(px + a, py + b) for a, b in pts]
        if part == "frog":
            c.solid(at(smooth([(420, 250), (506, 236), (548, 292), (512, 340), (418, 336), (470, 316), (478, 288)], True)), "#7ab04a", depth=11, shadow=3, width=3, edge="#2f5a1a")
            c.solid(at(smooth([(96, 226), (112, 180), (166, 150), (232, 146), (330, 158), (440, 212), (478, 292), (420, 332), (270, 338), (190, 318), (130, 292)], True)), "#8fc45a", depth=20, shadow=4, width=3.2, edge="#2f5a1a")
            c.solid(at(smooth([(104, 238), (180, 246), (236, 262), (212, 312), (150, 304), (116, 274)], True)), "#e6f0b8", depth=7, width=2.4, edge="#6a8a3a")
            c.line(at(smooth([(98, 230), (160, 236), (222, 236)])), 4.4, "#2f5a1a")
            c.solid(at(ellipse(176, 150, 27, 25)), "#8fc45a", depth=7, width=2.8, edge="#2f5a1a")
            c.solid(at(ellipse(174, 148, 14, 14)), "#f6d24a", depth=3, width=2, edge="#2f5a1a")
            c.solid(at(ellipse(174, 148, 5, 9)), INK, depth=0, width=1)
            c.solid(at(ellipse(352, 252, 66, 40, 14)), lung, depth=13, width=2.8, edge="#8a2a3a")
            c.line(at(smooth([(238, 226), (266, 234), (294, 242)])), 11, "#8a2a3a")
            c.line(at(smooth([(238, 226), (266, 234), (294, 242)])), 6, lung)
            c.solid(at(smooth([(222, 312), (250, 296), (262, 350), (216, 360), (190, 356)], True)), "#8fc45a", depth=6, width=2.8, edge="#2f5a1a")
            c.arrow(at([(164, 346), (164, 290)]), 9, "#d9402a", 27)
            c.arrow(at(smooth([(150, 214), (220, 206), (300, 216)])), 7, AIR, 22)
        elif part == "human":
            c.solid(at(smooth([(276, 24), (276, 70), (206, 96), (164, 140), (170, 250), (176, 372), (460, 372), (466, 250), (472, 140), (430, 96), (360, 70), (360, 24)])), "#fbe0d0", depth=0, width=3, edge="#c89a80")
            c.line(at([(318, 32), (318, 138)]), 23, "#7a8a94")
            c.line(at([(318, 32), (318, 138)]), 16, "#dce6ea")
            for s in (-1, 1):
                c.line(at([(318, 134), (318 + s * 44, 176)]), 17, "#7a8a94")
                c.line(at([(318, 134), (318 + s * 44, 176)]), 11, "#dce6ea")
                c.solid(at(smooth([(318 + s * 26, 160), (318 + s * 54, 112), (318 + s * 96, 122), (318 + s * 124, 200), (318 + s * 126, 276), (318 + s * 70, 268), (318 + s * 28, 258)], True)), lung, depth=17, shadow=2, width=2.8, edge="#8a2a3a")
            c.line(at(smooth([(180, 304), (240, 290), (318, 300), (396, 290), (456, 304)])), 15, "#7a2a20")
            c.line(at(smooth([(180, 304), (240, 290), (318, 300), (396, 290), (456, 304)])), 9.4, "#d9604a")
            for x in (252, 384):
                c.arrow(at([(x, 314), (x, 360)]), 8, "#d9402a", 25)
            c.arrow(at([(318, 20), (318, 96)]), 7, AIR, 21)
        elif part == "bird":
            c.solid(at(smooth([(446, 226), (556, 210), (560, 250), (460, 280)], True)), "#a5b4c4", depth=8, shadow=2, width=2.8, edge="#3f4a5a")
            c.solid(at(smooth([(132, 122), (180, 96), (222, 128), (244, 178), (330, 170), (430, 200), (480, 250), (420, 316), (310, 334), (222, 300), (184, 226), (164, 172)], True)), "#c8d4e0", depth=18, shadow=4, width=3.2, edge="#3f4a5a")
            c.solid(at([(136, 116), (84, 134), (136, 146)]), "#f0a030", depth=5, width=2.6, edge="#7a4a08")
            c.solid(at(ellipse(166, 122, 6.4, 6.4)), INK, depth=0, width=1)
            c.line(at(smooth([(148, 142), (182, 176), (222, 222), (280, 234)])), 13, "#7a8a94")
            c.line(at(smooth([(148, 142), (182, 176), (222, 222), (280, 234)])), 7.6, "#e6eef2")
            for x, y, a, b in ((238, 270, 34, 27), (392, 224, 47, 27), (378, 286, 52, 27)):
                c.solid(at(ellipse(x, y, a, b)), "#bfe0f6", depth=9, width=2.6, edge="#3f7a9a")
            c.solid(at(rounded(272, 212, 350, 262, 15)), lung, depth=11, width=2.8, edge="#8a2a3a")
            for k in range(4):
                c.line(at([(282, 222 + 10 * k), (340, 222 + 10 * k)]), 3, "#b04a5a")
            c.arrow(at(smooth([(404, 318), (330, 316), (300, 282)])), 6, AIR, 19)
            for x in (290, 340):
                c.line(at([(x, 330), (x - 6, 372)]), 6, "#b87a1a")
        else:
            body = "#a8c85a"
            for a, knee, foot in ((228, 214, 190), (276, 290, 300)):
                c.line(at([(a, 262), (knee, 306), (foot, 352)]), 7, "#4a5a1a")
            c.line(at([(330, 256), (424, 128), (462, 352)]), 12, "#4a5a1a")
            c.line(at([(330, 256), (424, 128)]), 7, body)
            c.solid(at(smooth([(172, 214), (250, 180), (400, 196), (520, 232), (556, 256), (510, 276), (380, 288), (240, 286), (174, 262)], True)), body, depth=17, shadow=4, width=3.2, edge="#4a5a1a")
            c.solid(at(smooth([(108, 212), (140, 176), (186, 190), (190, 262), (148, 276), (112, 250)], True)), mix(body, "#ffffff", 0.14), depth=12, width=3, edge="#4a5a1a")
            c.solid(at(ellipse(138, 206, 14, 17)), "#7a2a20", depth=4, width=2, edge="#3a1008")
            for s in (0, 1):
                c.line(at(smooth([(130, 180), (112, 124 + 24 * s), (76, 92 + 40 * s)])), 4, "#4a5a1a")
            c.line(at(smooth([(214, 228), (330, 226), (510, 250)])), 7.4, "#1f5a9a")
            c.line(at(smooth([(214, 228), (330, 226), (510, 250)])), 3.6, "#9fd0f6")
            for k in range(7):
                x = 226 + 44 * k
                y = 227 + max(0, x - 330) * 0.12
                for d in (-26, 26):
                    c.line(at([(x, y), (x - 8, y + d * 0.6), (x + 3, y + d)]), 3.8, "#1f5a9a")
                c.solid(at(ellipse(x + 3, y + 33, 5.6, 5.6)), "#ffffff", depth=0, width=2.6, edge="#1f3f6a")
            for x in (273, 361, 449):
                c.arrow(at([(x, 344), (x, 282)]), 6.4, AIR, 20)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q19: vessels at the heart ----------------------------------------------------------------------------
def make_vessels_at_the_heart(spec) -> Path:
    c = Canvas(1200, 940)
    rich, poor = "#d9404a", "#4a70c4"
    vein = smooth([(742, 176), (860, 214), (880, 330), (800, 408), (694, 436)])
    artery = smooth([(538, 440), (508, 372), (430, 330), (336, 300), (330, 216), (458, 176)])
    aorta = smooth([(650, 440), (676, 356), (760, 344), (936, 420), (960, 600), (900, 762), (752, 802)])
    cava = smooth([(448, 802), (300, 762), (236, 620), (262, 484), (380, 436), (492, 448)])
    for path, tone in ((artery, poor), (vein, rich), (cava, poor), (aorta, rich)):
        c.line(path, 47, _dark(tone))
        c.line(path, 38, tone)
        c.line([(x - 6, y - 7) for x, y in path], 7, mix(tone, "#ffffff", 0.4))
    for s in (-1, 1):
        c.solid([(600 + s * a, b) for a, b in smooth([(20, 118), (54, 54), (112, 62), (156, 150), (158, 262), (82, 262), (24, 236)], True)], "#f3a9b0", depth=26, shadow=4, width=3.4, edge="#8a2a3a")
    c.line([(600, 34), (600, 150)], 22, "#7a8a94")
    c.line([(600, 34), (600, 150)], 15, "#dce6ea")
    for s in (-1, 1):
        for a, b in ((76, 122), (112, 178), (72, 214), (120, 232), (92, 90)):
            c.solid(ellipse(600 + s * a, b, 10, 10), "#fbdadd", depth=3, width=1.8, edge="#c05a6a")
    heart = smooth([(600, 640), (506, 566), (470, 480), (498, 416), (556, 404), (600, 430), (644, 404), (706, 412), (736, 476), (700, 566)], True)
    c.solid(heart, "#c8404a", depth=34, shadow=6, width=4, edge="#5a1018")
    for s, tone in ((-1, poor), (1, rich)):
        c.solid(ellipse(600 + s * 58, 462, 39, 32), tone, depth=8, width=2.8, edge=_dark(tone))
        c.solid(smooth([(600 + s * 20, 516), (600 + s * 90, 512), (600 + s * 72, 562), (600 + s * 24, 598)], True), tone, depth=9, width=2.8, edge=_dark(tone))
    c.solid(rounded(438, 736, 762, 868, 40), "#f6d9c0", depth=14, shadow=4, width=3.4, edge="#a57a54")
    for k in range(7):
        y = 758 + 15 * k
        path = smooth([(456, 802), (520, y), (600, y + (5 if k % 2 else -5)), (680, y), (744, 802)])
        half = len(path) // 2
        c.line(path[:half + 1], 6, poor)
        c.line(path[half:], 6, rich)
    for a, b in (((902, 268), (884, 332)), ((964, 556), (958, 622)), ((240, 654), (234, 588)), ((336, 268), (344, 222))):
        c.arrow([a, b], 7, "#ffffff", 21)
    c.text(1010, 862, "body", 34)
    c.line([(966, 862), (780, 846)], 3, "#8a96a2")
    c.text(600, 292, "lungs", 34)
    tips = {"lung_vein": ((860, 214), (1040, 150)), "aorta": ((936, 420), (1110, 400)), "lung_artery": ((336, 296), (130, 200)), "cava": ((262, 484), (92, 470))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)
