"""Oxalate on its way to a stone, organs of balance, signs after a pill, an eye and four tongues.

Drawn with the illustration kit from ``otk.sets._support.oxalate_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.oxalate_diagrams import TONGUES

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _crystal(c, x, y, size, turn):
    c.solid(place([(-size, 0), (0, -size * 0.55), (size, 0), (0, size * 0.55)], x, y, turn), "#f8f4e4", depth=size * 0.3, width=2, edge="#7a6a34")


# ---- Q31: oxalate, from leaf to stone ------------------------------------------------------------------
def make_oxalate_from_leaf_to_stone(spec) -> Path:
    c = Canvas(1200, 900)
    c.solid(rounded(30, 30, 1170, 870, 24), "#f8f6f0", depth=0, width=2.4, edge="#d8ccb8")
    # a leaf with needle crystals in one cell
    c.solid(smooth([(196, 72), (276, 110), (314, 190), (296, 280), (236, 336), (196, 352), (156, 336), (96, 280), (78, 190), (116, 110)], True), "#5aa03a", depth=16, shadow=4, width=3.4, edge="#1c4a10")
    c.line([(196, 90), (196, 398)], 9, "#c8e4a8")
    for y, r in ((150, 82), (210, 94), (270, 74)):
        for s in (-1, 1):
            c.line(smooth([(196, y + 26), (196 + s * r * 0.5, y + 4), (196 + s * r, y - 22)]), 4.4, "#c8e4a8")
    c.line([(250, 230), (392, 126)], 2.4, "#7a8694")
    c.line([(250, 250), (392, 306)], 2.4, "#7a8694")
    c.solid(ellipse(448, 216, 108, 108), "#e4f2d0", depth=5, shadow=4, width=5, edge="#4a7a2a")
    for k in range(9):
        x = 448 + 13 * (k - 4)
        c.solid([(x - 3.4, 170 + abs(k - 4) * 4), (x, 150 + abs(k - 4) * 6), (x + 3.4, 170 + abs(k - 4) * 4), (x + 3.4, 262 - abs(k - 4) * 4), (x, 282 - abs(k - 4) * 6), (x - 3.4, 262 - abs(k - 4) * 4)], "#f8f4e4", depth=2, width=1.8, edge="#7a6a34")
    # gut loop, blood, kidney, ureter
    c.arrow(smooth([(196, 416), (190, 480), (206, 540)]), 9, "#5a6474", 28)
    gut = smooth([(110, 590), (210, 566), (330, 590), (350, 650), (280, 680), (160, 672), (112, 720), (170, 778), (300, 772), (392, 760)])
    c.line(gut, 70, "#8a4a3a")
    c.line(gut, 62, "#f0a890")
    c.line(gut, 34, "#fbe4d4")
    for a, b, t in ((168, 580, 10), (250, 578, 70), (322, 610, 30), (226, 676, 60)):
        _crystal(c, a, b, 11, t)
    for a, b in ((142, 716), (182, 772), (270, 774)):
        _crystal(c, a, b, 10, 20)
        c.solid(ellipse(a + 13, b, 8, 8), "#4a8ad0", depth=3, width=1.8, edge="#1c3560")
    vessel = smooth([(400, 610), (500, 560), (600, 470), (700, 372), (796, 330)])
    c.line(vessel, 30, "#7a141c")
    c.line(vessel, 23, "#e0606a")
    c.arrow([(520, 545), (606, 464)], 6, "#ffffff", 22)
    c.solid(smooth([(850, 110), (946, 140), (1000, 250), (980, 390), (890, 466), (806, 440), (782, 372), (820, 312), (806, 262), (770, 214), (788, 140)], True), "#b8483c", depth=24, shadow=5, width=3.8, edge="#4a1410")
    c.solid(smooth([(820, 180), (876, 160), (940, 220), (944, 330), (888, 412), (832, 402), (846, 340), (820, 290), (838, 240)], True), "#f8d8b0", depth=8, width=2.6, edge="#8a4a2a")
    for a, b in ((900, 200), (926, 262), (922, 330), (886, 386)):
        c.solid(place(smooth([(0, -26), (34, 0), (0, 26), (-22, 0)], True), a, b, math.degrees(math.atan2(b - 290, a - 836))), "#d87a5a", depth=6, width=2.2, edge="#6a2a14")
    for a, b, r, t in ((852, 220, 9, 10), (870, 262, 11, 40), (862, 304, 9, 70), (880, 344, 12, 20), (856, 376, 10, 0)):
        _crystal(c, a, b, r, t)
    pipe = smooth([(836, 392), (780, 430), (760, 520), (764, 640), (740, 770)])
    c.line(pipe, 34, "#8a6a14")
    c.line(pipe, 26, "#f8e08a")
    stone = [(764 + r * math.cos(math.radians(t)), 604 + r * math.sin(math.radians(t))) for t, r in zip(range(0, 360, 24), (27, 21, 29, 22, 28, 20, 27, 23, 30, 21, 28, 22, 27, 20, 25))]
    c.solid(stone, "#c8a878", depth=10, width=3, edge="#4a3010")
    c.solid(smooth([(694, 772), (740, 756), (786, 772), (800, 818), (740, 842), (680, 818)], True), "#f8e08a", depth=11, width=3, edge="#8a6a14")
    _crystal(c, 938, 640, 14, 20)
    c.text(1040, 640, "oxalate", 25)
    c.solid(ellipse(938, 692, 11, 11), "#4a8ad0", depth=4, width=2, edge="#1c3560")
    c.text(1040, 692, "calcium", 25)
    tips = {"leaf": ((420, 236), (560, 330)), "gut": ((132, 640 - 48), (80, 500)), "kidney": ((880, 344), (1080, 440)), "ureter": ((764, 604), (900, 554))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q32: keepers of the balance ---------------------------------------------------------------------------
def make_four_keepers_of_water_and_salt(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef6f8")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "flame":
            c.solid(smooth([(px + 90, py + 70), (px + 60, py + 84), (px + 78, py + 104), (px + 66, py + 170), (px + 78, py + 280), (px + 122, py + 364), (px + 166, py + 280), (px + 178, py + 170), (px + 166, py + 104), (px + 184, py + 84), (px + 154, py + 70), (px + 122, py + 56)], True), "#b89a78", depth=11, shadow=3, width=3, edge="#5a3c1c")
            for s in (-1, 1):
                c.solid(ellipse(px + 122 + s * 17, py + 92, 7, 8), "#ffffff", depth=0, width=2, edge="#2a1a10")
                c.shape(ellipse(px + 122 + s * 14, py + 93, 4, 5), "#2a1a10", depth=0)
                c.line(smooth([(px + 122 + s * 32, py + 128), (px + 122 + s * 40, py + 210), (px + 122 + s * 16, py + 318)]), 4, "#3a7ab0")
                for b in (150, 200, 250):
                    c.line([(px + 122 + s * 36, py + b), (px + 122 + s * 24, py + b + 12)], 3, "#3a7ab0")
            c.line([(px + 164, py + 150), (px + 272, py + 60)], 2.4, "#7a8694")
            c.line([(px + 164, py + 170), (px + 272, py + 352)], 2.4, "#7a8694")
            c.solid(rounded(px + 272, py + 34, px + 552, py + 370, 18), "#ffffff", depth=3, shadow=3, width=2.8, edge="#7a8694")
            c.solid(smooth([(px + 340, py + 80), (px + 412, py + 52), (px + 484, py + 80), (px + 492, py + 140), (px + 446, py + 190), (px + 446, py + 354), (px + 378, py + 354), (px + 378, py + 190), (px + 332, py + 140)], True), "#9ac8e4", depth=9, width=3, edge="#2a5a7a")
            c.solid([(px + 392, py + 172), (px + 432, py + 172), (px + 432, py + 351), (px + 392, py + 351)], "#eef8fd", depth=2, width=2, edge="#2a5a7a")
            c.solid(ellipse(px + 412, py + 108, 25, 21), "#7a6ab0", depth=6, width=2.2, edge="#32285a")
            for k in range(7):
                a = px + 398 + 4.6 * k
                c.line(smooth([(a, py + 142), (a + 5, py + 190), (a - 4, py + 236), (px + 412 + 2 * (k - 3), py + 284)]), 2.8, "#c0503a")
        elif part == "coil":
            for k in range(4):
                c.solid(rounded(px + 34 + 129 * k, py + 62, px + 160 + 129 * k, py + 336, 20), "#e0a098", depth=9, shadow=2, width=3, edge="#6a2a24")
                c.solid(rounded(px + 44 + 129 * k, py + 88, px + 150 + 129 * k, py + 310, 12), "#dceef8", depth=3, width=2, edge="#8a4a44")
            c.solid(rounded(px + 34, py + 176, px + 547, py + 208, 8), "#d8b078", depth=6, width=2.6, edge="#6a4a1c")
            path = smooth([(px + 250, py + 254), (px + 306, py + 250), (px + 352, py + 238), (px + 390, py + 252), (px + 356, py + 270), (px + 324, py + 262), (px + 330, py + 290), (px + 372, py + 292), (px + 402, py + 274), (px + 406, py + 312), (px + 398, py + 350)])
            c.line(path, 19, "#1c5a7a")
            c.line(path, 12, "#6ab8dc")
            c.solid(smooth([(px + 222, py + 234), (px + 254, py + 246), (px + 254, py + 264), (px + 222, py + 276), (px + 236, py + 255)], True), "#6ab8dc", depth=4, width=2.8, edge="#1c5a7a")
            c.arrow([(px + 398, py + 352), (px + 396, py + 382)], 5, "#1c5a7a", 17)
        elif part == "threads":
            gut = smooth([(px + 58, py + 148), (px + 130, py + 138), (px + 230, py + 160), (px + 330, py + 160), (px + 430, py + 146), (px + 520, py + 156)])
            c.line(gut, 66, "#6a4a1c")
            c.line(gut, 58, "#e4bc7c")
            c.line(gut, 26, "#f8e8c8")
            for k, (a, b, far) in enumerate(((284, 196, 126), (300, 198, 150), (318, 198, 116), (334, 196, 142), (350, 194, 112))):
                s = (-1, -0.5, 0.1, 0.6, 1.1)[k]
                path = smooth([(px + a, py + b), (px + a + s * 60, py + b + far * 0.35), (px + a + s * 60 - 20, py + b + far * 0.62), (px + a + s * 112, py + b + far)])
                c.line(path, 14, "#7a6a10")
                c.line(path, 8, "#f0d850")
            for k, (a, b, far) in enumerate(((292, 126, 66), (318, 126, 82), (344, 124, 62))):
                s = (-1, 0.1, 1)[k]
                path = smooth([(px + a, py + b), (px + a + s * 40, py + b - far * 0.5), (px + a + s * 84, py + b - far)])
                c.line(path, 14, "#7a6a10")
                c.line(path, 8, "#f0d850")
            c.arrow([(px + 440, py + 148), (px + 512, py + 155)], 6, "#6a4a1c", 20)
        else:
            c.solid(smooth([(px + 44, py + 176), (px + 110, py + 118), (px + 220, py + 104), (px + 320, py + 140), (px + 392, py + 170), (px + 446, py + 120), (px + 436, py + 178), (px + 450, py + 240), (px + 392, py + 192), (px + 320, py + 214), (px + 220, py + 240), (px + 110, py + 228)], True), "#8ab4d0", depth=15, shadow=4, width=3.2, edge="#2a4a64")
            c.solid(ellipse(px + 92, py + 158, 9, 9), "#ffffff", depth=0, width=2.4, edge="#1c2430")
            c.shape(ellipse(px + 92, py + 158, 5, 5), "#1c2430", depth=0)
            c.solid(smooth([(px + 132, py + 130), (px + 168, py + 150), (px + 172, py + 196), (px + 140, py + 222), (px + 122, py + 176)], True), "#c0303c", depth=5, width=2.6, edge="#5a0f14")
            for k in range(5):
                c.line(smooth([(px + 134 + 7 * k, py + 140 + 4 * k), (px + 130 + 8 * k, py + 176), (px + 142 + 6 * k, py + 212 - 4 * k)]), 2.4, "#f8b0b0")
            for k, (x1, y1) in enumerate(((196, 286), (152, 310), (108, 286))):
                c.arrow([(px + 170 - 22 * k, py + 234), (px + x1, py + y1)], 7, "#7a4aa0", 23)
            for a, b in ((92, 320), (146, 338), (206, 322)):
                c.solid(place([(-10, -10), (10, -10), (10, 10), (-10, 10)], px + a, py + b, 20), "#ffffff", depth=3, width=2.4, edge="#7a4aa0")
            c.text(px + 256, py + 328, "salt", 24, "#5a2a80")
            c.arrow([(px + 14, py + 262), (px + 58, py + 206)], 7, "#2f7ab8", 23)
            c.text(px + 400, py + 328, "sea water", 24, "#2a5a7a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q36: signs after a pill -----------------------------------------------------------------------------------
def make_four_signs_after_a_pill(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        c.text(px + 170, py + 46, "before", 24)
        c.text(px + 428, py + 46, "after", 24)
        c.arrow([(px + 278, py + 214), (px + 322, py + 214)], 9, INK, 26)
        for k, x in enumerate((px + 156, px + 440)):
            y = py + 214
            if part == "pupil":
                c.solid(smooth([(x - 104, y), (x - 50, y - 54), (x, y - 66), (x + 50, y - 54), (x + 104, y), (x + 50, y + 50), (x, y + 60), (x - 50, y + 50)], True), "#ffffff", depth=6, shadow=2, width=4, edge="#6a4a38")
                c.solid(ellipse(x, y - 2, 54, 54), "#8a5a30", depth=9, width=3, edge="#3a2010")
                for j in range(20):
                    t = math.radians(18 * j)
                    c.line([(x + 34 * math.cos(t), y - 2 + 34 * math.sin(t)), (x + 50 * math.cos(t), y - 2 + 50 * math.sin(t))], 2, "#c8945a")
                r = 13 if k else 31
                c.shape(ellipse(x, y - 2, r, r), "#14181e", depth=0)
                c.shape(ellipse(x + 16, y - 20, 7, 7), "#ffffff", depth=0)
            elif part == "sweat":
                c.solid(rounded(x - 108, y - 44, x + 108, y + 136, 10), "#f6cfae", depth=7, width=3, edge="#9a6a4a")
                c.line([(x - 106, y - 8), (x + 106, y - 8)], 4, "#d89a74")
                path = smooth([(x, y - 44), (x - 6, y + 10), (x + 6, y + 50), (x - 20, y + 74), (x + 22, y + 82), (x - 22, y + 96), (x + 20, y + 106), (x - 10, y + 118)])
                c.line(path, 17, "#2a6a8a")
                c.line(path, 11, "#a8dcf0")
                drops = ((0, -62, 14),) if not k else ((0, -64, 24), (-60, -62, 20), (62, -62, 20), (-30, -108, 13), (36, -112, 13))
                for a, b, r in drops:
                    c.solid(smooth([(x + a, y + b - r * 1.4), (x + a + r * 0.9, y + b + r * 0.2), (x + a, y + b + r), (x + a - r * 0.9, y + b + r * 0.2)], True), "#7ac4ec", depth=6, width=2.4, edge="#1c5a7a")
            elif part == "heart":
                c.solid(rounded(x - 116, y - 86, x + 116, y + 86, 12), "#14342a", depth=4, shadow=3, width=3.4, edge="#0a1a14")
                for j in range(1, 6):
                    c.line([(x - 116 + 38.6 * j, y - 82), (x - 116 + 38.6 * j, y + 82)], 1.4, "#2a5a48")
                beats = 5 if k else 2
                line = [(x - 110, y + 20)]
                for j in range(beats):
                    a = x - 110 + 220 * (j + 0.5) / beats
                    line += [(a - 15, y + 20), (a - 8, y + 32), (a, y - 60), (a + 8, y + 46), (a + 15, y + 20)]
                c.line([*line, (x + 110, y + 20)], 4.4, "#7af0a8")
            else:
                c.solid(ellipse(x, y, 94, 94), "#ffffff", depth=6, shadow=4, width=5, edge="#4a5a70")
                for j in range(13):
                    t = math.radians(150 + 20 * j)
                    far = 62 if j % 3 else 54
                    c.line([(x + far * math.cos(t), y + far * math.sin(t)), (x + 80 * math.cos(t), y + 80 * math.sin(t))], 4 if j % 3 == 0 else 2.4, "#c0202c" if j > 7 else INK)
                t = math.radians(350 if k else 258)
                c.arrow([(x, y), (x + 70 * math.cos(t), y + 70 * math.sin(t))], 7, INK, 24)
                c.solid(ellipse(x, y, 11, 11), "#4a5a70", depth=4, width=2, edge=INK)
                c.text(x, y + 56, "165" if k else "118", 27)
                c.text(x, y + 122, "mmHg", 22)
        if part == "heart":
            c.text(px + 298, py + 346, "heart trace", 23)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q38: the eye --------------------------------------------------------------------------------------------------
def make_where_the_nerve_leaves_the_eye(spec) -> Path:
    c = Canvas(1200, 860)
    c.solid(rounded(30, 30, 1170, 830, 24), "#f6f8fb", depth=0, width=2.4, edge="#c4ccd8")
    x, y, r = 560, 430, 300
    # optic nerve first, so the ball sits on top of it
    c.line(smooth([(x + 250, y + 120), (x + 370, y + 176), (x + 520, y + 210)]), 98, "#8a6a14")
    c.line(smooth([(x + 250, y + 120), (x + 370, y + 176), (x + 520, y + 210)]), 88, "#f4dc80")
    c.solid(smooth([(x - 268, y - 134), (x - 344, y - 70), (x - 366, y), (x - 344, y + 70), (x - 268, y + 134)], True), "#dcf0fa", depth=10, shadow=3, width=4, edge="#5a8aa4")
    c.solid(ellipse(x, y, r, r), "#fbfaf4", depth=12, shadow=6, width=4, edge="#8a8470")
    c.solid(ellipse(x, y, r - 25, r - 25), "#7a3a34", depth=2, width=2, edge="#4a1c18")
    c.solid(ellipse(x, y, r - 39, r - 39), "#f0b050", depth=2, width=2, edge="#8a5a10")
    c.solid(ellipse(x, y, r - 59, r - 59), "#eaf4fb", depth=16, width=2, edge="#8ab0c8")
    # cut away the front: clear chamber, iris and lens
    c.solid(smooth([(x - 252, y - 158), (x - 216, y - 136), (x - 204, y), (x - 216, y + 136), (x - 252, y + 158), (x - 296, y + 72), (x - 306, y), (x - 296, y - 72)], True), "#dcf0fa", depth=2, width=2, edge="#8ab0c8")
    for s in (-1, 1):
        c.solid(smooth([(x - 254, y + s * 158), (x - 236, y + s * 146), (x - 240, y + s * 52), (x - 256, y + s * 50), (x - 268, y + s * 130)], True), "#5a8a4a", depth=6, width=2.8, edge="#24421c")
        c.solid(smooth([(x - 250, y + s * 176), (x - 188, y + s * 176), (x - 176, y + s * 130), (x - 214, y + s * 128)], True), "#a84a40", depth=6, width=2.6, edge="#4a1810")
    c.solid(ellipse(x - 196, y, 44, 102), "#c4e4f6", depth=16, shadow=2, width=3.4, edge="#4a84a4")
    # pit of sharpest sight and the exit of the nerve
    t = math.radians(6)
    a, b = x + 252 * math.cos(t), y - 252 * math.sin(t)
    c.solid(ellipse(a - 6, b, 15, 26), "#eaf4fb", depth=2, width=2.6, edge="#8a5a10")
    gate = [(x + (r - q) * math.cos(math.radians(u)), y + (r - q) * math.sin(math.radians(u))) for q, u in ((-14, 17), (66, 19), (66, 33), (-14, 35))]
    c.solid(gate, "#f4dc80", depth=2, width=2, edge="#8a6a14")
    for k in range(5):
        u = math.radians(20 + 3 * k)
        c.line(smooth([(x + 226 * math.cos(u), y + 226 * math.sin(u)), (x + 330, y + 146 + 9 * (k - 2)), (x + 500, y + 204 + 14 * (k - 2))]), 3, "#a8841c")
    c.arrow([(76, y), (178, y)], 8, "#e8a020", 27)
    c.text(112, y - 38, "light", 25)
    u = math.radians(26)
    v = math.radians(-58)
    tips = {"exit": ((x + 250 * math.cos(u), y + 250 * math.sin(u)), (x + 130, y + 40)), "sharp": ((a - 4, b), (1000, 330)), "coat": ((x + 288 * math.cos(math.radians(74)), y + 288 * math.sin(math.radians(74))), (800, 780)), "screen": ((x + 251 * math.cos(v), y + 251 * math.sin(v)), (900, 130))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q40: tongues ------------------------------------------------------------------------------------------------------
def make_four_tongue_maps(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbf4f4")
    tones = {"sweet": "#e8506a", "salty": "#4a86d0", "sour": "#e8c030", "bitter": "#5a9a4a", "umami": "#8a5ab0"}
    for part, (px, py) in zip(spec.parts, corners):
        front, back, zones = TONGUES[part]
        x = px + 300
        shape = smooth([(x - 118, py + 34), (x - 134, py + 110), (x - 128, py + 200), (x - 96, py + 300), (x - 40, py + 362), (x, py + 372), (x + 40, py + 362), (x + 96, py + 300), (x + 128, py + 200), (x + 134, py + 110), (x + 118, py + 34), (x, py + 24)], True)
        c.solid(shape, "#f0a8a4", depth=17, shadow=5, width=3.6, edge="#8a3a3c")
        c.line(smooth([(x, py + 116), (x + 2, py + 220), (x, py + 336)]), 4, "#c87a78")
        c.line(smooth([(x - 116, py + 84), (x - 50, py + 104), (x, py + 116), (x + 50, py + 104), (x + 116, py + 84)]), 4, "#c87a78")
        spots = []
        for row in range(13):
            yy = py + 52 + 25 * row
            half = 104 if yy < py + 220 else 104 * math.sqrt(max(0.0, 1 - ((yy - py - 220) / 146) ** 2))
            n = max(1, int(half * 2 // 27))
            for k in range(n + 1):
                xx = x - half + 2 * half * k / n + (0 if row % 2 else 5)
                spots.append((xx, yy))
        names = list(tones)
        for k, (a, b) in enumerate(spots):
            is_back = b < py + 108
            if (is_back and not back) or (not is_back and not front):
                c.solid(ellipse(a, b, 6, 6), "#e0c4c0", depth=1, width=1.4, edge="#b09490")
                continue
            if zones:
                if is_back:
                    name = "bitter"
                elif b > py + 306:
                    name = "sweet"
                elif abs(a - x) > 70 or b > py + 262 and abs(a - x) > 44:
                    name = "sour" if b < py + 212 else "salty"
                else:
                    c.solid(ellipse(a, b, 4, 4), "#f8c8c4", depth=1, width=1.2, edge="#c87a78")
                    continue
            else:
                name = names[(k * 2 + k // 7) % 5]
            c.solid(ellipse(a, b, 8.4, 8.4), tones[name], depth=3, width=1.8, edge=_dark(tones[name]))
        c.text(px + 98, py + 104 + 18, "back", 22)
        c.text(px + 98, py + 330, "tip", 22)
    for k, (name, tone) in enumerate(tones.items()):
        a = 92 + 186 * k
        c.solid(ellipse(a, 857, 12, 12), tone, depth=4, width=2, edge=_dark(tone))
        c.text(a + 66, 857, name, 24)
    c.solid(ellipse(1022, 857, 9, 9), "#e0c4c0", depth=2, width=1.8, edge="#b09490")
    c.text(1096, 857, "no taste", 23)
    _letters(c, corners)
    return c.save(spec.asset_id)
