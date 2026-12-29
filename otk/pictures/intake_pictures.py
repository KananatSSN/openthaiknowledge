"""Stomach walls, an insect's gut, organs that make enzymes, blood gases and oxygen in a lung.

Drawn with the illustration kit from ``otk.sets._support.intake_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, place, rounded, smooth
from .process_pictures import _letters, _panels

NUCLEUS, NUCLEUS_EDGE = "#7a4fa0", "#4a2a70"


# ---- Q15: stomach walls -----------------------------------------------------
def make_stomach_walls(spec) -> Path:
    from otk.sets._support.intake_diagrams import WALLS
    c = Canvas(1200, 885)
    corners = _panels(c, "#fdf6e6")
    for part, (px, py) in zip(spec.parts, corners):
        thick, germs, acid = WALLS[part]
        depth = 58 if thick else 20
        c.solid(rounded(px + 58, py + 338, px + 566, py + 376, 6), "#c96a60", depth=9, width=2.4, edge="#7a2a24")
        for k in range(10):                                # lining, broken where the mucus is thin
            x = px + 60 + 50.6 * k
            hurt = not thick and k in (4, 5)
            top = py + (300 if hurt else 232)
            c.solid([(x, py + 338), (x, top + 5), (x + 7, top), (x + 42, top), (x + 49, top + 5), (x + 49, py + 338)], "#e0584a" if hurt else "#f3b8b0", depth=10, width=2.4, edge="#8a3a34")
            if not hurt:
                c.solid(ellipse(x + 25, py + 306, 11, 12), NUCLEUS, depth=5, width=1.6, edge=NUCLEUS_EDGE)
                y = top - depth
                c.solid(rounded(x, y, x + 50, top + 1, 5), "#a9d6e8", depth=4, width=1.2, edge="#6fa9c0")
        for x in (px + 135.6, px + 489.8):                 # acid-making cells
            c.arrow([(x, py + 284), (x, py + (150 if acid else 196))], 6, "#b8241c" if acid else "#8a94a0", 18)
            if not acid:
                c.line([(x - 17, py + 222), (x + 17, py + 258)], 8, "#b8241c")
                c.line([(x + 17, py + 222), (x - 17, py + 258)], 8, "#b8241c")
        for k in range(17 if acid else 3):
            x, y = px + 92 + 440 * ((k * 0.618 + 0.05) % 1), py + 44 + 104 * ((k * k * 0.371) % 1)
            c.solid(ellipse(x, y, 13, 13), "#ffffff", depth=5, width=2, edge="#b8241c")
            c.text(x, y, "+", 24, "#b8241c")
        if part == "painkiller":                           # tablets
            for x, y, t in ((px + 250, py + 206, -14), (px + 392, py + 190, 20)):
                c.solid(place(rounded(-30, -14, 30, 14, 13), x, y, t), "#ffffff", depth=9, shadow=3, width=2.4)
                c.solid(place([(0, -14), (17, -14), (27, -8), (30, 0), (27, 8), (17, 14), (0, 14)], x, y, t), "#e8a03a", depth=6, width=2.2)
        if germs:
            for x, y, t in ((px + 262, py + 262, 24), (px + 306, py + 284, -30), (px + 352, py + 258, 12), (px + 208, py + 212, -14), (px + 420, py + 206, 18), (px + 320, py + 224, 60)):
                for s in (-6, 0, 6):
                    c.line(place(smooth([(17, s * 0.4), (28, s + 4), (38, s - 3), (47, s + 3)]), x, y, t), 2.2, "#2f5a2a")
                c.line(place(smooth([(-22, 5), (-9, -6), (5, 6), (18, -4)]), x, y, t), 14, "#2f5a2a")
                c.line(place(smooth([(-22, 5), (-9, -6), (5, 6), (18, -4)]), x, y, t), 9, "#8fc36a")
    c.solid(ellipse(330, 857, 13, 13), "#ffffff", depth=5, width=2, edge="#b8241c")
    c.text(330, 857, "+", 24, "#b8241c")
    c.text(396, 857, "acid", 27)
    c.solid(rounded(560, 844, 608, 870, 6), "#a9d6e8", depth=5, width=2, edge="#6fa9c0")
    c.text(666, 857, "mucus", 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q16: an insect's gut ---------------------------------------------------
def make_insect_gut(spec) -> Path:
    c = Canvas(1240, 760)
    c.solid(rounded(12, 12, 1228, 748, 30), "#f3f8ec", depth=0, width=2.2, edge="#c3ced9")
    body, edge = "#c9dc9a", "#4a6a20"
    for x, reach in ((340, -70), (420, -20), (520, 60)):   # legs
        c.line([(x, 480), (x + reach, 590), (x + reach * 1.5, 664)], 16, edge)
        c.line([(x, 480), (x + reach, 590), (x + reach * 1.5, 664)], 10, "#a5bf6a")
    c.line([(620, 470), (760, 236), (850, 640)], 24, edge)
    c.line([(620, 470), (760, 236), (850, 640)], 17, "#a5bf6a")
    for dy in (0, 26):
        c.line(smooth([(168, 262), (110, 190 - dy), (70, 90 - dy + 30)]), 6, edge)
    c.solid(smooth([(300, 262), (520, 212), (900, 236), (1150, 330), (1180, 400), (1130, 468), (880, 524), (520, 530), (300, 500)], True), body, depth=54, shadow=6, width=3.6, edge=edge)
    c.solid(smooth([(300, 254), (190, 238), (118, 296), (116, 440), (166, 512), (300, 506)], True), body, depth=36, shadow=4, width=3.6, edge=edge)
    c.solid(ellipse(178, 318, 31, 40), "#6a3a24", depth=14, width=3)
    for x in (600, 690, 780, 870, 960, 1050):
        c.line(smooth([(x, 246 + (x - 600) * 0.12), (x + 13, 380), (x, 512 - (x - 600) * 0.07)]), 2.4, "#a5bf6a")
    # gut from the mouth backwards
    c.line(smooth([(158, 494), (178, 430), (250, 386), (330, 380)]), 32, "#8a4a24")
    c.tube(smooth([(158, 494), (178, 430), (250, 386), (330, 380)]), 25, "#f0b48a", depth=8)
    c.solid(smooth([(318, 366), (380, 312), (470, 308), (528, 356), (528, 404), (470, 446), (380, 444), (318, 396)], True), "#f0b48a", depth=36, shadow=3, width=3.2, edge="#8a4a24")
    c.line(smooth([(760, 380), (870, 384), (960, 420), (1050, 380), (1164, 396)]), 50, "#8a4a24")
    c.tube(smooth([(760, 380), (870, 384), (960, 420), (1050, 380), (1164, 396)]), 43, "#d9a070", depth=15)
    c.solid(smooth([(610, 350), (680, 338), (770, 344), (820, 362), (820, 400), (770, 418), (680, 424), (610, 410)], True), "#f5d08a", depth=30, width=3.2, edge="#8a6424")
    for s in (-1, 1):                                      # pouches at the front of the midgut
        for dx, t in ((0, 34), (26, 8), (52, -18)):
            c.solid(place(smooth([(-10, 0), (-13, 34), (0, 58), (13, 34), (10, 0)], True), 622 + dx, 380 + s * 32, t if s > 0 else 180 - t), "#f5d08a", depth=8, width=2.6, edge="#8a6424")
    c.solid(smooth([(524, 356), (560, 340), (600, 348), (614, 380), (600, 412), (560, 420), (524, 404)], True), "#b5563a", depth=22, shadow=2, width=3.4, edge="#5a1f10")
    for k in range(4):
        c.solid([(538 + 19 * k, 362), (546 + 19 * k, 386), (554 + 19 * k, 362)], "#f7e3d0", depth=0, width=1.8, edge="#5a1f10")
    for k in range(9):                                     # thin blind tubules
        s = 1 if k % 2 else -1
        x = 822 + 3.5 * k
        c.line(smooth([(x, 380 + s * 18), (x + 14 + 9 * k, 380 + s * (62 + 6 * (k % 3))), (x - 16 + 17 * k, 380 + s * (98 + 5 * (k % 4))), (x + 32 + 18 * k, 380 + s * 82)]), 5.6, "#8a7a14")
        c.line(smooth([(x, 380 + s * 18), (x + 14 + 9 * k, 380 + s * (62 + 6 * (k % 3))), (x - 16 + 17 * k, 380 + s * (98 + 5 * (k % 4))), (x + 32 + 18 * k, 380 + s * 82)]), 2.8, "#f0dc5a")
    places = {"crop": ((424, 372), (420, 132)), "proventriculus": ((566, 404), (560, 688)), "midgut": ((726, 380), (640, 110)), "tubules": ((866, 296), (930, 126))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q17: organs that make enzymes ------------------------------------------
def make_enzyme_organs(spec) -> Path:
    c = Canvas(1200, 1120)
    c.solid(rounded(12, 12, 1188, 1108, 30), "#eef4f8", depth=0, width=2.2, edge="#c3ced9")
    skin, edge = "#f6dcc8", "#a5745a"
    c.solid([*smooth([(300, 1096), (286, 900), (290, 700), (330, 520), (520, 450), (510, 370), (450, 300), (420, 160), (480, 62), (620, 34), (740, 110), (756, 200), (810, 262), (770, 290), (764, 350), (700, 384), (690, 440), (880, 520), (930, 700), (934, 900), (920, 1096)])], skin, depth=0, shadow=5, width=3.4, edge=edge)
    c.solid(smooth([(640, 296), (720, 286), (770, 296), (720, 312), (640, 316)], True), "#b8443a", depth=5, width=2.4)
    c.solid(ellipse(698, 196, 17, 10), "#ffffff", depth=0, width=2.6)
    c.solid(ellipse(704, 196, 7, 8), "#3a2a1c", depth=0, width=1)
    gullet = smooth([(650, 306), (616, 350), (606, 440), (610, 560), (640, 610)])
    c.line(gullet, 29, "#8a4a3a")
    c.tube(gullet, 22, "#f0b0a0", depth=8)
    for x, y, rx, ry, t in ((566, 262, 36, 48, 14), (664, 348, 40, 19, 8)):
        c.solid(place(ellipse(0, 0, rx, ry), x, y, t), "#f2cf6a", depth=16, shadow=3, width=3, edge="#8a6414")
        for k in range(6):
            c.solid(ellipse(x + rx * 0.5 * math.cos(k * 1.05), y + ry * 0.5 * math.sin(k * 1.05), rx * 0.2, rx * 0.2), "#f7e09a", depth=3, width=1.4, edge="#a5842a")
    c.line(smooth([(584, 288), (616, 300), (640, 304)]), 5, "#8a6414")
    # intestine first, organs over it
    colon = smooth([(406, 1000), (396, 900), (404, 822), (510, 806), (640, 822), (770, 800), (792, 900), (780, 1000), (690, 1044), (620, 1062)])
    c.line(colon, 62, "#8a5a4a")
    c.tube(colon, 54, "#e3b09a", depth=19)
    coil = smooth([(550, 760), (480, 860), (600, 852), (720, 866), (700, 910), (580, 902), (474, 916), (490, 958), (610, 950), (710, 962), (680, 1004), (580, 1000), (480, 1002)])
    c.line(coil, 41, "#8a4a3a")
    c.tube(coil, 34, "#f3b8a8", depth=12)
    c.line(smooth([(532, 690), (498, 716), (510, 768), (560, 780)]), 39, "#8a4a3a")
    c.tube(smooth([(532, 690), (498, 716), (510, 768), (560, 780)]), 32, "#f3b8a8", depth=11)
    c.solid(smooth([(516, 742), (600, 716), (700, 712), (796, 676), (808, 696), (720, 752), (620, 768), (530, 776)], True), "#f0cf8a", depth=20, shadow=3, width=3, edge="#8a6424")
    for k in range(9):
        c.solid(ellipse(556 + 27 * k, 748 - 6 * k + (7 if k % 2 else -5), 11, 10), "#f7e0ae", depth=4, width=1.4, edge="#a5842a")
    c.solid(smooth([(636, 590), (720, 552), (804, 572), (822, 640), (770, 700), (660, 716), (550, 706), (526, 680), (600, 668), (636, 640)], True), "#eb9a8c", depth=42, shadow=5, width=3.4, edge="#8a3a30")
    c.solid(smooth([(352, 590), (460, 548), (580, 552), (636, 578), (600, 626), (510, 668), (410, 700), (358, 680)], True), "#a5503a", depth=38, shadow=5, width=3.4, edge="#4f1a12")
    c.solid(smooth([(476, 652), (504, 660), (508, 706), (482, 716), (466, 690)], True), "#6fae5a", depth=12, width=2.6, edge="#2f5a24")
    places = {"salivary": ((566, 262), (270, 210)), "stomach": ((730, 630), (1010, 560)), "pancreas": ((720, 734), (1010, 760)), "liver": ((450, 610), (190, 580))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q18: gases of the blood ------------------------------------------------
def make_blood_gas_dials(spec) -> Path:
    from otk.sets._support.intake_diagrams import GASES
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        for col, (value, low, high, words, normal, colour) in enumerate(((GASES[part][0], 10, 70, "CO₂", (35, 45), "#d9822a"), (GASES[part][1], 30, 120, "O₂", (80, 100), "#3f7fc0"))):
            cx, cy, r = px + 182 + 254 * col, py + 208, 108

            def at(v, q, cx=cx, cy=cy, low=low, high=high):
                a = math.radians(150 + 240 * (v - low) / (high - low))
                return cx + q * math.cos(a), cy + q * math.sin(a)
            c.solid(ellipse(cx, cy, r + 13, r + 13), "#5a6875", depth=12, shadow=5, width=3)
            c.solid(ellipse(cx, cy, r, r), "#ffffff", depth=0, width=2.4)
            arc = [at(low + (high - low) * k / 60, 88) for k in range(61)]
            c.line(arc, 13, "#e0e6eb")
            c.line([at(normal[0] + (normal[1] - normal[0]) * k / 12, 88) for k in range(13)], 13, "#7fc06a")
            step = 10 if col == 0 else 15
            for v in range(low, high + 1, step):
                c.line([at(v, 80), at(v, 97)], 3, INK)
                if (v - low) % (2 * step) == 0:
                    c.text(*at(v, 63), str(v), 20)
            tip, a, b = at(value, 46), at(value, 0), at(value, -18)
            c.line([b, a, tip], 8, colour)
            c.solid(ellipse(*at(value, 88), 9, 9), colour, depth=4, width=2)
            c.solid(ellipse(cx, cy, 13, 13), "#39424e", depth=6, width=2)
            c.solid(rounded(cx - 44, cy + 50, cx + 44, cy + 88, 8), "#eef2f5", depth=0, width=1.8, edge="#7d8b99")
            c.text(cx, cy + 69, str(value), 30, colour)
            c.text(cx, py + 50, words, 34, colour)
            c.text(cx, py + 352, "mmHg", 23, "#4a5a69")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q20: oxygen in a lung --------------------------------------------------
def make_lung_oxygen(spec) -> Path:
    c = Canvas(1200, 860)
    c.solid(rounded(12, 12, 1188, 848, 30), "#eef6fb", depth=0, width=2.2, edge="#c3ced9")
    wall, edge = "#f3b8b0", "#8a3a44"
    # airway opening into one round air sac
    c.solid([*smooth([(540, 40), (546, 150), (520, 214), (420, 250), (330, 350), (330, 470), (420, 560), (600, 592), (780, 560), (870, 470), (870, 350), (780, 250), (680, 214), (654, 150), (660, 40)])], wall, depth=0, shadow=5, width=3.4, edge=edge)
    c.solid([*smooth([(562, 40), (566, 160), (536, 232), (436, 268), (354, 358), (354, 462), (434, 540), (600, 568), (766, 540), (846, 462), (846, 358), (764, 268), (664, 232), (634, 160), (638, 40)])], "#fdfdfd", depth=16, width=2.4, edge=edge)
    c.solid([(556, 14), (644, 14), (644, 46), (556, 46)], "#eef6fb", depth=0, width=0.1, edge="#eef6fb")
    c.arrow([(600, 74), (600, 214)], 10, "#3f7fc0", 30)
    vessel = smooth([(84, 500), (190, 520), (300, 590), (430, 652), (600, 674), (770, 652), (900, 590), (1010, 520), (1116, 500)])
    c.line(vessel, 104, "#5a1f1c")
    n = len(vessel)
    for i in range(n - 1):                                 # dark blood brightens on the way
        t = min(1, max(0, (i / (n - 1) - 0.28) / 0.4))
        shade = tuple(round(a + (b - a) * t) for a, b in zip((122, 60, 104), (226, 74, 60)))
        c.line([vessel[i], vessel[min(n - 1, i + 2)]], 94, "#%02x%02x%02x" % shade)
    for i in range(3, n - 2, max(1, n // 13)):
        t = min(1, max(0, (i / (n - 1) - 0.28) / 0.4))
        shade = tuple(round(a + (b - a) * t) for a, b in zip((86, 36, 78), (184, 40, 32)))
        x, y = vessel[i]
        c.solid(ellipse(x, y + (13 if i % 2 else -11), 29, 21), "#%02x%02x%02x" % shade, depth=9, width=2.2, edge="#4f1a18")
    for x, y in ((470, 520), (550, 540), (650, 540), (730, 520)):
        c.arrow([(x, y), (x + (x - 600) * 0.12, y + 116)], 7, "#3f7fc0", 22)
    for k in range(15):
        x, y = 410 + 380 * ((k * 0.618 + 0.1) % 1), 320 + 170 * ((k * k * 0.371) % 1)
        for dx in (-6, 6):
            c.solid(ellipse(x + dx, y, 8, 8), "#5fa8e0", depth=3, width=1.6)
    c.arrow([(80, 590), (190, 612)], 8, INK, 26)
    c.arrow([(1010, 612), (1120, 590)], 8, INK, 26)
    c.text(168, 664, "from the heart", 27)
    c.text(1030, 664, "to the heart", 27)
    places = {"outside": ((600, 34), (800, 78)), "alveolus": ((650, 400), (980, 300)), "arriving": ((170, 516), (170, 390)), "leaving": ((1030, 516), (1090, 390))}
    c.solid(ellipse(600, 34, 7, 7), INK, depth=0, width=1)
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    for dx in (-6, 6):
        c.solid(ellipse(90 + dx, 790, 9, 9), "#5fa8e0", depth=3, width=1.6)
    c.text(166, 790, "oxygen", 26)
    return c.save(spec.asset_id)
