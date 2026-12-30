"""Water-balance dials, the thyroid line, hormones at work and organs the pituitary speaks to.

Drawn with the illustration kit from ``otk.sets._support.thirst_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.thirst_diagrams import AXES, WATER

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q17: dials of water balance -------------------------------------------------------------------------
def make_four_water_dials(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        salt, adh, urine = WATER[part]
        for k, (value, name) in enumerate(((salt, "salt in blood"), (adh, "ADH in blood"))):
            x, y = px + 156 + 204 * k, py + 172
            c.solid(ellipse(x, y, 92, 92), "#ffffff", depth=5, shadow=4, width=4, edge="#4a5a70")
            for a0, tone in ((150, "#6aa8e8"), (230, "#8ac47a"), (310, "#e8705a")):
                outer = [(x + 80 * math.cos(math.radians(t)), y + 80 * math.sin(math.radians(t))) for t in range(a0 + 2, a0 + 79, 4)]
                inner = [(x + 56 * math.cos(math.radians(t)), y + 56 * math.sin(math.radians(t))) for t in range(a0 + 2, a0 + 79, 4)]
                c.solid([*outer, *reversed(inner)], tone, depth=2, width=1.6, edge=_dark(tone))
            t = math.radians((190, 270, 350)[value])
            c.arrow([(x - 14 * math.cos(t), y - 14 * math.sin(t)), (x + 66 * math.cos(t), y + 66 * math.sin(t))], 7, INK, 24)
            c.solid(ellipse(x, y, 11, 11), "#4a5a70", depth=4, width=2, edge=INK)
            c.text(x, y + 56, ("low", "usual", "high")[value], 24)
            c.text(x, y + 118, name, 22)
        x = px + 520
        level = {0: 30, 2: 200}[urine]
        c.solid([(x - 28, py + 60), (x - 28, py + 278), (x - 14, py + 292), (x + 14, py + 292), (x + 28, py + 278), (x + 28, py + 60)], "#ffffff", depth=3, shadow=3, width=3.4, edge="#7a94a8")
        c.solid([(x - 24, py + 284 - level), (x - 24, py + 276), (x - 12, py + 287), (x + 12, py + 287), (x + 24, py + 276), (x + 24, py + 284 - level)], "#d89a20" if urine == 0 else "#f8e88a", depth=5, width=2, edge="#7a5a10")
        for k in range(4):
            c.line([(x - 27, py + 100 + 48 * k), (x - 12, py + 100 + 48 * k)], 2.4, "#4a5a70")
        c.text(x - 6, py + 322, "urine", 22)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q18: the thyroid line --------------------------------------------------------------------------------------
def make_four_thyroid_axes(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbf8f4")
    tones = {"TRH": "#7a5ac0", "TSH": "#e08030", "T4": "#3a8a8a"}

    def flow(x, y0, y1, name, much):
        for off in {0: (), 1: (0,), 2: (-26, 0, 26)}[much]:
            c.arrow([(x + off, y0), (x + off, y1)], 8, tones[name], 25)
        if not much:
            c.line([(x, y0), (x, y1)], 3, "#b8bec8")
            c.line([(x - 13, (y0 + y1) / 2 - 13), (x + 13, (y0 + y1) / 2 + 13)], 7, "#c0202c")
            c.line([(x + 13, (y0 + y1) / 2 - 13), (x - 13, (y0 + y1) / 2 + 13)], 7, "#c0202c")
        c.text(x + 84, (y0 + y1) / 2, name, 25, tones[name])
    for part, (px, py) in zip(spec.parts, corners):
        trh, tsh, t4, size = AXES[part]
        x = px + 300
        c.solid(smooth([(x - 128, py + 28), (x + 128, py + 28), (x + 118, py + 62), (x + 40, py + 84), (x, py + 92), (x - 40, py + 84), (x - 118, py + 62)], True), "#f4b8b0", depth=9, shadow=2, width=3, edge="#8a4038")
        c.text(x, py + 55, "hypothalamus", 21)
        flow(x, py + 98, py + 142, "TRH", trh)
        c.solid(smooth([(x - 62, py + 156), (x - 20, py + 146), (x + 24, py + 148), (x + 60, py + 160), (x + 62, py + 184), (x + 24, py + 196), (x - 24, py + 196), (x - 62, py + 184)], True), "#f0c050", depth=9, shadow=2, width=3, edge="#7a5a10")
        c.text(x, py + 172, "pituitary", 21)
        flow(x, py + 202, py + 246, "TSH", tsh)
        k = (0.64, 1.0, 1.52)[size]
        y = py + 288
        for s in (-1, 1):
            c.solid(smooth([(x + s * 6 * k, y - 4), (x + s * 26 * k, y - 32 * min(k, 1.15)), (x + s * 46 * k, y - 12), (x + s * 50 * k, y + 16), (x + s * 28 * k, y + 31 * min(k, 1.15)), (x + s * 6 * k, y + 13)], True), "#d0505a", depth=9, shadow=2, width=3, edge="#6a141c")
        c.solid(rounded(x - 17 * k, y - 7, x + 17 * k, y + 15, 7), "#d0505a", depth=5, width=2, edge="#6a141c")
        c.text(px + 128, y, "thyroid", 21)
        flow(x, py + 330, py + 374, "T4", t4)
        if part == "no_iodine":
            c.text(px + 482, y, "no iodine", 23, "#c0202c")
    for k, (word, much) in enumerate((("none", 0), ("usual", 1), ("a lot", 2))):
        x = 270 + 270 * k
        if much:
            for off in (0,) if much == 1 else (-14, 0, 14):
                c.arrow([(x - 32, 857 + off), (x + 32, 857 + off)], 5, "#4a5a70", 15)
        else:
            c.line([(x - 32, 857), (x + 32, 857)], 3, "#b8bec8")
            c.line([(x - 11, 846), (x + 11, 868)], 6, "#c0202c")
            c.line([(x + 11, 846), (x - 11, 868)], 6, "#c0202c")
        c.text(x + 84, 857, word, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q19: hormones at work ----------------------------------------------------------------------------------------
def make_four_hormones_at_work(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        if part == "bone":
            shaft = smooth([(px + 126, py + 158), (px + 172, py + 142), (px + 206, py + 176), (px + 300, py + 188), (px + 396, py + 176), (px + 430, py + 142), (px + 478, py + 158), (px + 474, py + 204), (px + 494, py + 246), (px + 450, py + 276), (px + 398, py + 246), (px + 300, py + 236), (px + 204, py + 246), (px + 152, py + 276), (px + 108, py + 246), (px + 130, py + 204)], True)
            c.solid(shaft, "#fbf2dc", depth=16, shadow=4, width=3.4, edge="#8a7448")
            for a, b in ((190, 200), (250, 216), (316, 206), (380, 218), (430, 196), (154, 226), (450, 236)):
                c.solid(ellipse(px + a, py + b, 14, 14), "#6ab0a0", depth=5, width=2, edge="#1c5a4c")
                c.text(px + a, py + b, "Ca", 14)
            for a in (230, 310, 390):
                c.solid(ellipse(px + a, py + 58, 19, 19), "#6ab0a0", depth=6, width=2.2, edge="#1c5a4c")
                c.text(px + a, py + 58, "Ca", 18)
                c.arrow([(px + a, py + 84), (px + a, py + 166)], 7, INK, 23)
            c.text(px + 474, py + 58, "blood", 23, "#8a1a22")
            c.text(px + 300, py + 338, "bone", 24)
        elif part == "liver":
            c.solid(smooth([(px + 92, py + 160), (px + 190, py + 112), (px + 340, py + 104), (px + 476, py + 124), (px + 540, py + 158), (px + 470, py + 208), (px + 360, py + 236), (px + 250, py + 300), (px + 150, py + 306), (px + 96, py + 250)], True), "#a84838", depth=20, shadow=5, width=3.6, edge="#4a1410")
            hexes = [(150, 220), (178, 206), (206, 220), (234, 206), (262, 220), (290, 206), (318, 188), (346, 174), (374, 188), (402, 174), (206, 250), (178, 264), (290, 176), (262, 162), (318, 158), (430, 160)]
            links = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (2, 10), (10, 11), (5, 12), (12, 13), (12, 14), (9, 15)]
            for a, b in links:
                c.line([(px + hexes[a][0], py + hexes[a][1]), (px + hexes[b][0], py + hexes[b][1])], 4, "#fbe8c0")
            free = [(200, 50), (300, 44), (400, 52)]
            for a, b in hexes + free:
                c.solid([(px + a + 13 * math.cos(math.radians(60 * j)), py + b + 13 * math.sin(math.radians(60 * j))) for j in range(6)], "#ffffff", depth=3, width=2.2, edge="#5a4a2a")
            for a, _ in free:
                c.arrow([(px + a, py + 68), (px + a, py + 130)], 7, INK, 22)
            c.text(px + 484, py + 50, "sugar", 23)
            c.text(px + 300, py + 346, "liver", 24)
        elif part == "milk":
            x, y = px + 262, py + 200
            for k in range(12):
                t = 30 * k
                if 330 <= t or t == 0:
                    continue
                c.solid(place(rounded(-31, -36, 31, 36, 12), x + 122 * math.cos(math.radians(t)), y + 122 * math.sin(math.radians(t)), t), "#f4b0b8", depth=8, shadow=1, width=2.8, edge="#8a3a48")
                c.solid(ellipse(x + 130 * math.cos(math.radians(t)), y + 130 * math.sin(math.radians(t)), 12, 12), "#8a4a8a", depth=4, width=2, edge="#3a1c3a")
            c.solid([(x + 84 * math.cos(math.radians(t)), y + 84 * math.sin(math.radians(t))) for t in range(20, 341, 8)] + [(x + 262, y - 24), (x + 262, y + 24)], "#fffdf4", depth=5, width=2.6, edge="#a08a68")
            for a, b in ((-40, -34), (10, -46), (-52, 14), (-6, 0), (-24, 46), (34, 36), (50, -12), (110, 4), (162, -6), (212, 6)):
                c.solid(ellipse(x + a, y + b, 9, 9), "#f8e8a8", depth=3, width=1.8, edge="#a08430")
            c.arrow([(x + 180, y + 58), (x + 256, y + 58)], 7, INK, 23)
            c.text(px + 480, y - 56, "milk", 24)
        else:
            c.solid(rounded(px + 88, py + 40, px + 552, py + 352, 20), "#26355a", depth=6, shadow=3, width=3, edge="#141d36")
            c.solid(ellipse(px + 176, py + 110, 40, 40), "#f8e8a0", depth=7, width=2, edge="#b89a40")
            c.shape(ellipse(px + 194, py + 100, 35, 35), "#26355a", depth=0)
            for a, b, r in ((300, 80, 5), (376, 124, 4), (450, 74, 6), (516, 122, 4), (262, 140, 4)):
                c.shape(ellipse(px + a, py + b, r, r), "#f8f4d0", depth=0)
            c.solid(rounded(px + 120, py + 288, px + 520, py + 318, 8), "#8a5a34", depth=5, width=2.6, edge="#3a2210")
            c.solid(rounded(px + 132, py + 238, px + 232, py + 290, 22), "#f6f8fb", depth=8, width=2.6, edge="#7a8aa0")
            c.solid(ellipse(px + 204, py + 226, 37, 32), "#f0d2b4", depth=9, width=2.8, edge="#8a5a38")
            c.solid(smooth([(px + 166, py + 232), (px + 170, py + 200), (px + 204, py + 188), (px + 232, py + 198), (px + 214, py + 208), (px + 188, py + 214)], True), "#3a2a22", depth=5, width=2.2, edge="#1a100c")
            c.line(smooth([(px + 212, py + 224), (px + 220, py + 229), (px + 228, py + 224)]), 3.4, "#3a2a22")
            c.solid(smooth([(px + 232, py + 290), (px + 238, py + 238), (px + 300, py + 220), (px + 400, py + 226), (px + 490, py + 238), (px + 512, py + 290)], True), "#5a8ac0", depth=12, width=3, edge="#1c3f6a")
            for a, b, z in ((286, 178, 24), (320, 152, 30), (360, 118, 36)):
                c.text(px + a, py + b, "z", z, "#dce6f8")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q20: organs around the pituitary ----------------------------------------------------------------------------------
def make_organs_around_the_pituitary(spec) -> Path:
    c = Canvas(1200, 900)
    c.solid(rounded(30, 30, 1170, 870, 24), "#fbf7f2", depth=0, width=2.4, edge="#d8ccc0")
    x = 600
    front, back = "#e8943a", "#4aa08a"
    # blood carries each hormone outwards
    for path, tone in (([(566, 336), (430, 400), (300, 300), (262, 262)], front), ([(650, 330), (780, 380), (880, 300), (912, 262)], back),
                       ([(628, 344), (560, 480), (400, 560), (318, 604)], back), ([(660, 344), (690, 480), (800, 570), (872, 616)], back)):
        c.arrow(smooth(path), 11, tone, 32)
    c.solid(smooth([(440, 60), (760, 60), (752, 120), (672, 160), (618, 176), (584, 176), (528, 158), (448, 120)], True), "#f4b8b0", depth=12, shadow=3, width=3.4, edge="#8a4038")
    c.text(x, 96, "hypothalamus", 25)
    c.solid([(590, 168), (586, 236), (640, 236), (622, 168)], "#f4b8b0", depth=5, width=3, edge="#8a4038")
    c.solid(smooth([(592, 226), (548, 224), (512, 264), (520, 324), (566, 352), (600, 336), (606, 280)], True), front, depth=13, shadow=3, width=3.4, edge="#7a3c08")
    c.solid(smooth([(622, 224), (612, 284), (620, 338), (656, 350), (692, 320), (690, 262), (658, 226)], True), back, depth=13, shadow=3, width=3.4, edge="#144a3c")
    for a in (612, 624, 636):
        c.line(smooth([(a, 140), (a - 6 + (a - 612) * 0.6, 200), (a + 14, 262), (a + 26, 300)]), 3, "#f8e070")
        c.solid(ellipse(a, 138, 7, 7), "#f8e070", depth=2, width=1.6, edge="#7a6010")
    c.text(420, 292, "front lobe", 24, "#8a4a10")
    c.text(782, 262, "back lobe", 24, "#1c6a54")
    # thyroid on the windpipe
    c.solid(rounded(172, 110, 232, 330, 14), "#dce8f0", depth=8, shadow=2, width=3, edge="#6a8498")
    for y in range(132, 326, 24):
        c.line([(174, y), (230, y)], 4, "#8aa4b8")
    for s in (-1, 1):
        c.solid(smooth([(202 + s * 10, 226), (202 + s * 34, 164), (202 + s * 60, 186), (202 + s * 66, 246), (202 + s * 38, 284), (202 + s * 10, 258)], True), "#d0505a", depth=11, shadow=2, width=3, edge="#6a141c")
    c.solid(rounded(180, 228, 224, 258, 9), "#d0505a", depth=5, width=2, edge="#6a141c")
    # kidney
    c.solid(smooth([(1000, 110), (1060, 136), (1086, 212), (1064, 296), (1000, 326), (944, 298), (944, 252), (976, 220), (946, 186), (946, 136)], True), "#b8483c", depth=20, shadow=4, width=3.6, edge="#4a1410")
    c.tube(smooth([(968, 226), (930, 250), (918, 320), (924, 372)]), 15, "#f0d89a", depth=5)
    # breast lobules cut open
    for a, b, r in ((150, 610, 46), (120, 700, 44), (188, 768, 46), (242, 678, 42), (268, 596, 38)):
        c.tube(smooth([(a, b), ((a + 330) / 2, (b + 700) / 2 + 8), (344, 700)]), 15, "#f8e0b0", depth=4)
    for a, b, r in ((150, 610, 46), (120, 700, 44), (188, 768, 46), (242, 678, 42), (268, 596, 38)):
        c.solid(blob(a, b, r, r, 0.1, 5), "#f4b0b8", depth=11, shadow=2, width=2.8, edge="#8a3a48")
        c.solid(ellipse(a, b, r * 0.5, r * 0.5), "#fffdf0", depth=5, width=2.4, edge="#8a3a48")
    c.solid(smooth([(338, 676), (374, 682), (392, 700), (374, 718), (338, 724)], True), "#d88a90", depth=8, width=2.8, edge="#7a3a44")
    for k in range(3):
        c.solid(smooth([(416 + 28 * k, 692), (423 + 28 * k, 706), (416 + 28 * k, 714), (409 + 28 * k, 706)], True), "#fffdf0", depth=3, width=2.2, edge="#a08430")
    # womb with a baby
    c.solid(smooth([(980, 520), (1078, 560), (1108, 660), (1064, 760), (1010, 800), (1004, 838), (956, 838), (950, 800), (896, 760), (852, 660), (882, 560)], True), "#d8606a", depth=20, shadow=4, width=3.6, edge="#6a141c")
    c.solid(smooth([(980, 552), (1056, 584), (1078, 660), (1042, 740), (980, 776), (918, 740), (882, 660), (904, 584)], True), "#fbe4dc", depth=8, width=2.8, edge="#8a2a34")
    c.solid(smooth([(930, 620), (980, 584), (1034, 612), (1046, 664), (1010, 706), (960, 690), (930, 660)], True), "#f0c8a8", depth=10, width=2.8, edge="#8a5a38")
    c.solid(ellipse(972, 710, 42, 38), "#f0c8a8", depth=10, width=2.8, edge="#8a5a38")
    c.line(smooth([(1000, 640), (964, 652), (948, 676)]), 13, "#8a5a38")
    c.line(smooth([(1000, 640), (964, 652), (948, 676)]), 9, "#f0c8a8")
    tips = {"thyroid": ((158, 214), (86, 330)), "kidney": ((1040, 220), (1120, 370)), "breast": ((150, 600), (86, 520)), "womb": ((1090, 660), (1126, 796))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)
