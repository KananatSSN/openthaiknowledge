"""Glands of the head and neck, waiting receptors, blood sugar, and a tadpole's many answers.

Drawn with the illustration kit from ``otk.sets._support.messenger_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.messenger_diagrams import EVENINGS

from .illustration import INK, Canvas, ellipse, place, rounded, smooth
from .process_pictures import _letters, _panels


# ---- Q93: glands in the head and neck -----------------------------------------------------------------
def make_four_messenger_glands(spec) -> Path:
    c = Canvas(1200, 860)
    head = smooth([(560, 828), (560, 700), (500, 640), (390, 636), (316, 610), (300, 560), (312, 520), (286, 498), (300, 470), (254, 440), (268, 410), (312, 370), (306, 300), (330, 190), (430, 90), (580, 50), (730, 72), (848, 170), (880, 300), (850, 430), (800, 520), (790, 640), (820, 740), (880, 828)])
    c.solid(head, "#f4e0cc", depth=20, shadow=5, width=3.6, edge="#7a5a44")
    c.solid(smooth([(356, 312), (376, 210), (470, 118), (600, 84), (730, 112), (820, 200), (836, 304), (800, 370), (700, 392), (600, 384), (500, 392), (400, 380)], True), "#f0b8b0", depth=22, shadow=2, width=3.4, edge="#8a4a44")
    for pts in ([(400, 330), (450, 280), (430, 220), (490, 190)], [(500, 350), (540, 290), (510, 230), (570, 170), (550, 120)], [(620, 110), (640, 170), (600, 220)], [(700, 130), (690, 190), (740, 230), (720, 280)], [(780, 200), (770, 260), (806, 310)]):
        c.line(smooth(pts), 4, "#b8706a")
    c.solid(smooth([(560, 300), (610, 262), (680, 268), (716, 308), (700, 340), (640, 330), (580, 340)], True), "#f8dcd4", depth=7, width=2.6, edge="#8a4a44")
    c.solid(smooth([(730, 380), (790, 366), (832, 392), (820, 450), (764, 462), (722, 428)], True), "#e09a90", depth=11, width=3, edge="#8a4a44")
    for k in range(4):
        c.line(smooth([(740, 396 + 15 * k), (776, 386 + 15 * k), (816, 398 + 14 * k)]), 2.6, "#8a4a44")
    c.solid([*smooth([(630, 336), (690, 344), (720, 420), (716, 560), (724, 828)]), *smooth([(660, 828), (654, 600), (650, 470), (620, 400)])], "#f0c8c0", depth=9, width=3, edge="#8a4a44")
    c.solid(ellipse(714, 326, 13, 9), "#7a4ac0", depth=4, shadow=1, width=2.4, edge="#321460")
    c.line([(576, 338), (566, 392)], 9, "#8a4a44")
    c.line([(576, 338), (566, 392)], 5, "#f8dcd4")
    c.solid(ellipse(552, 408, 17, 15), "#e8803a", depth=5, shadow=1, width=2.4, edge="#6a2f08")
    c.solid(ellipse(579, 408, 12, 14), "#3f9a8a", depth=4, shadow=1, width=2.4, edge="#0f4a40")
    # windpipe and thyroid
    c.solid([(588, 640), (628, 640), (632, 828), (588, 828)], "#e4ecf4", depth=6, width=2.6, edge="#5a7084")
    for k in range(7):
        c.line([(592, 662 + 24 * k), (627, 662 + 24 * k)], 5, "#9ab0c4")
    c.solid(smooth([(566, 690), (590, 668), (606, 700), (608, 748), (590, 782), (564, 760), (556, 722)], True), "#b0304a", depth=11, shadow=2, width=3, edge="#4a0c1a")
    # a closer look at the pituitary
    c.line([(546, 393), (196, 562)], 2.4, "#7a8694")
    c.line([(570, 424), (240, 771)], 2.4, "#7a8694")
    c.solid(ellipse(150, 682, 126, 126), "#fdf8f2", depth=5, shadow=4, width=3, edge="#7a8694")
    c.solid(rounded(152, 566, 178, 640, 8), "#f8dcd4", depth=5, width=2.6, edge="#8a4a44")
    c.solid(smooth([(140, 634), (160, 690), (146, 752), (96, 758), (52, 712), (66, 650), (106, 626)], True), "#e8803a", depth=15, shadow=2, width=3, edge="#6a2f08")
    c.solid(smooth([(158, 634), (206, 640), (234, 690), (212, 744), (164, 748), (172, 690)], True), "#3f9a8a", depth=13, shadow=2, width=3, edge="#0f4a40")
    c.text(1030, 400, "back of the head", 24)
    c.text(120, 420, "face", 24)
    tips = {"pineal": ((716, 326), (980, 220)), "front": ((100, 700), (60, 540)), "back": ((208, 700), (330, 780)), "thyroid": ((582, 730), (450, 770))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q94: where receptors wait ----------------------------------------------------------------------------------
def make_where_the_receptor_waits(spec) -> Path:
    c = Canvas(1200, 860)
    c.solid(ellipse(600, 430, 440, 340), "#dcecf6", depth=22, shadow=6, width=9, edge="#4a7a9a")
    c.solid(ellipse(600, 430, 430, 330), "#eaf5fb", depth=0, width=2, edge="#7aa8c4")
    c.solid(ellipse(730, 500, 190, 150), "#f4e8f8", depth=13, shadow=2, width=4, edge="#6a4a8a")
    for s, tone in ((0, "#4a72d0"), (math.pi, "#d9604a")):
        pts = [(580 + 5 * t, 548 + 19 * math.sin(t / 5.5 + s)) for t in range(0, 61)]
        c.line(pts, 8, "#26304a")
        c.line(pts, 4.6, tone)

    def cup(x, y, turn, tone, edge, k=1.0):
        c.solid(place([(k * a, k * b) for a, b in [(-32, -22), (-15, -22), (-15, 0), (15, 0), (15, -22), (32, -22), (32, 26), (-32, 26)]], x, y, turn), tone, depth=7, shadow=1, width=2.8, edge=edge)
    # on the surface: a chain of small beads, passing the word on
    c.solid(place(rounded(-13, -8, 13, 66, 9), 330, 176, -40), "#4aa88a", depth=5, width=2.6, edge="#0f4a3a")
    cup(316, 160, -40, "#4aa88a", "#0f4a3a")
    for k in range(5):
        c.solid(ellipse(268 + 15 * (k % 3) - 8 * (k // 3), 104 + 13 * (k // 3) + 8 * (k % 2), 10, 10), "#f4c84a", depth=3, width=1.8, edge="#7a5208")
    for a, b in (((394, 246), (426, 286)), ((446, 306), (480, 346))):
        c.arrow([a, b], 6, "#0f4a3a", 20)
    c.solid(ellipse(436, 296, 9, 9), "#4aa88a", depth=3, width=1.8, edge="#0f4a3a")
    # in the fluid
    cup(360, 520, 0, "#e8803a", "#6a2f08")
    c.solid(ellipse(360, 506, 14, 14), "#a83a7a", depth=4, width=2, edge="#4a0f34")
    c.arrow([(108, 470), (300, 500)], 5, "#a83a7a", 20)
    c.solid(ellipse(92, 466, 14, 14), "#a83a7a", depth=4, width=2, edge="#4a0f34")
    # on the DNA
    cup(730, 502, 0, "#6a5ac8", "#241a5a")
    c.solid(place([(-13, -9), (13, -9), (13, 9), (-13, 9)], 730, 486, 0), "#3f8a3a", depth=4, width=2, edge="#12400f")
    c.arrow(smooth([(1108, 660), (980, 620), (850, 540), (762, 492)]), 5, "#3f8a3a", 20)
    c.solid(place([(-13, -9), (13, -9), (13, 9), (-13, 9)], 1124, 666, 0), "#3f8a3a", depth=4, width=2, edge="#12400f")
    # a gate in the membrane
    for s in (-1, 1):
        c.solid(place(rounded(-14, -45, 14, 45, 11), 872 + 23 * s, 168 + 18 * s, 38), "#d9505a", depth=8, shadow=1, width=2.8, edge="#5a0f18")
    c.solid(ellipse(922, 140, 11, 11), "#f4f4f4", depth=3, width=2, edge="#4a5260")
    for x, y in ((916, 92), (944, 112), (892, 74), (850, 206), (828, 236), (800, 262)):
        c.solid(ellipse(x, y, 8, 8), "#4a90e0", depth=3, width=1.6, edge="#1a3f7a")
    c.arrow([(896, 138), (838, 220)], 4.6, "#1a3f7a", 17)
    for x, y, name in ((92, 60, "polypeptide"), (96, 520, "cortisol"), (1106, 712, "thyroxine"), (1068, 74, "nerve messenger")):
        c.text(x + (20 if name == "polypeptide" else 0), y, name, 23)
    c.line([(934, 134), (984, 88)], 2.2, INK)
    tips = {"surface": ((316, 184), (196, 236)), "fluid": ((360, 536), (300, 640)), "nucleus": ((752, 520), (850, 620)), "gate": ((900, 192), (1010, 240))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q96: blood sugar through the night ---------------------------------------------------------------------------
def make_sugar_through_the_night(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fafafb")
    for part, (px, py) in zip(spec.parts, corners):
        x0, y0, unit = px + 118, py + 306, 0.76
        c.solid([(x0, y0 - 140 * unit), (x0 + 436, y0 - 140 * unit), (x0 + 436, y0 - 70 * unit), (x0, y0 - 70 * unit)], "#dff0d8", depth=0, width=0.8, edge="#dff0d8")
        for v in (100, 200, 300):
            c.line([(x0, y0 - v * unit), (x0 + 430, y0 - v * unit)], 1.6, "#d4dae2")
            c.text(x0 - 26, y0 - v * unit, str(v), 19)
        pts = [(x0 + 24 + 65 * k, y0 - v * unit) for k, v in enumerate(EVENINGS[part])]
        c.line(pts, 5, "#c0392b")
        for k, (x, y) in enumerate(pts):
            c.solid(ellipse(x, y, 8, 8), "#f08a7a", depth=2, width=2.2, edge="#5a100c")
            c.text(x, y0 + 21, ("18", "20", "22", "24", "02", "04", "06")[k], 19)
        c.arrow([(x0, y0), (x0, py + 44)], 4, INK, 17)
        c.line([(x0, y0), (x0 + 440, y0)], 4, INK)
        c.text(px + 262, py + 40, "blood sugar (mg/dL)", 20)
        c.text(x0 + 218, y0 + 48, "clock time", 20)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q97: sugar after a meal --------------------------------------------------------------------------------------------
def make_sugar_after_a_meal(spec) -> Path:
    c = Canvas(1200, 800)
    c.solid(rounded(24, 24, 1176, 776, 22), "#f8f8fb", depth=0, width=2.4, edge="#c8ccd8")
    c.solid(rounded(80, 346, 1120, 446, 48), "#e0605a", depth=13, shadow=4, width=3.6, edge="#6a1410")
    c.solid(rounded(94, 360, 1106, 432, 34), "#fbd8d4", depth=4, width=2, edge="#8a2f2a")

    def sugar(x, y, k=1.0):
        c.solid([(x + 11 * k * math.cos(math.radians(60 * j)), y + 11 * k * math.sin(math.radians(60 * j))) for j in range(6)], "#ffffff", depth=2, width=2, edge="#3a4048")

    def key(x, y):
        c.solid(ellipse(x, y, 8, 8), "#4a72d0", depth=2, width=1.8, edge="#12285a")
        c.line([(x + 8, y), (x + 23, y), (x + 23, y + 7)], 4, "#12285a")
    # gut
    path = smooth([(110, 130), (190, 96), (300, 116), (310, 166), (220, 178), (140, 194), (140, 240), (230, 252), (320, 240)])
    c.line(path, 45, "#7a3a24")
    c.line(path, 38, "#eca888")
    c.line(path, 15, "#fbe8d8")
    for t in range(6, len(path), max(1, len(path) // 9)):
        sugar(*path[t], 0.72)
    for x in (180, 246):
        c.arrow([(x, 282), (x, 352)], 6, INK, 21)
    # pancreas
    c.solid(smooth([(520, 150), (560, 116), (640, 122), (740, 140), (830, 124), (850, 146), (770, 186), (680, 192), (600, 200), (540, 196)], True), "#f4c87a", depth=15, shadow=4, width=3.2, edge="#7a4f14")
    for x, y in ((590, 156), (650, 162), (706, 160), (766, 154)):
        c.solid(ellipse(x, y, 15, 12), "#7a9ae4", depth=4, width=2, edge="#1a306a")
    c.arrow([(668, 214), (668, 350)], 6, "#12285a", 22)
    key(690, 250)
    key(690, 292)
    for x in (150, 214, 282, 350, 418):
        sugar(x, 386 + 17 * math.sin(x))
    for x in (486, 590, 710, 860, 960):
        sugar(x, 392 + 15 * math.sin(x))
    for x in (520, 636, 752, 816, 914, 1010):
        key(x, 404 + 13 * math.cos(x))
    # muscle
    c.solid(smooth([(90, 610), (180, 560), (330, 540), (480, 562), (560, 610), (480, 664), (330, 688), (180, 664)], True), "#d9504a", depth=23, shadow=4, width=3.6, edge="#5a0f0c")
    for k in range(5):
        c.line(smooth([(150, 612 + (k - 2) * 11), (330, 612 + (k - 2) * 25), (500, 612 + (k - 2) * 11)]), 2.6, "#8a201c")
    for x in (270, 390):
        c.arrow([(x, 440), (x, 556)], 6, INK, 22)
        sugar(x + 25, 496)
    for x, y in ((230, 602), (330, 584), (420, 612), (300, 640)):
        sugar(x, y)
    # liver
    c.solid(smooth([(690, 640), (700, 560), (800, 520), (940, 520), (1060, 546), (1100, 582), (1000, 612), (900, 680), (780, 716), (710, 700)], True), "#a8483a", depth=25, shadow=4, width=3.6, edge="#4a120c")
    for x in (850, 960):
        c.arrow([(x, 440), (x, 536)], 6, INK, 22)
        sugar(x + 25, 490)
    c.line([(772, 632), (930, 576)], 4, "#fbe8c8")
    for a, b in (((818, 616), (838, 664)), ((872, 596), (892, 640)), ((800, 622), (790, 586))):
        c.line([a, b], 4, "#fbe8c8")
    for t in range(8):
        sugar(772 + 22.6 * t, 632 - 8 * t, 0.9)
    for x, y in ((828, 640), (838, 664), (882, 618), (892, 640), (794, 602), (790, 582)):
        sugar(x, y, 0.9)
    c.text(1050, 322, "blood", 26, "#8a1f1a")
    key(936, 90)
    c.text(1020, 92, "insulin", 25)
    sugar(944, 138)
    c.text(1020, 138, "sugar", 25)
    tips = {"gut": ((306, 140), (400, 90)), "pancreas": ((820, 142), (880, 210)), "muscle": ((500, 620), (610, 540)), "liver": ((980, 590), (1100, 690))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q99: one hormone, many answers ------------------------------------------------------------------------------------------
def make_thyroxine_in_one_tadpole(spec) -> Path:
    c = Canvas(1200, 800)
    c.solid(rounded(24, 24, 1176, 776, 22), "#e4f3fa", depth=0, width=2.4, edge="#a8c8d8")
    edge = "#3f4a24"
    c.solid(smooth([(560, 330), (660, 250), (820, 240), (980, 300), (1120, 400), (980, 456), (820, 480), (660, 470), (560, 430)], True), "#c8d8a0", depth=9, shadow=4, width=3, edge=edge)
    c.solid(smooth([(110, 380), (150, 270), (270, 206), (420, 210), (540, 270), (640, 330), (860, 356), (1050, 396), (860, 416), (660, 430), (560, 490), (420, 548), (260, 540), (150, 480)], True), "#a8b86a", depth=27, shadow=5, width=3.8, edge=edge)
    for k in range(10):
        x = 630 + 40 * k
        half = 33 - 2.6 * k
        yy = 380 + 1.8 * k
        c.line([(x, yy - half), (x + 13, yy), (x, yy + half)], 3, "#6a7a34")
    c.solid(smooth([(196, 380), (230, 290), (330, 256), (440, 280), (520, 350), (510, 430), (420, 500), (290, 500), (214, 450)], True), "#f8f4e0", depth=7, width=2.8, edge=edge)
    c.solid(ellipse(196, 292, 31, 31), "#f4e8a0", depth=8, shadow=1, width=3, edge=edge)
    c.solid(ellipse(190, 292, 17, 17), "#1a1f1a", depth=3, width=2, edge="#0c100c")
    c.line(smooth([(116, 404), (150, 414), (190, 404)]), 4, edge)
    # gut coil and lung
    coil = [(376 + (74 - 5.0 * t) * math.cos(t * 0.72), 414 + (62 - 4.2 * t) * math.sin(t * 0.72)) for t in range(14)]
    c.line(smooth(coil), 23, "#7a3a24")
    c.line(smooth(coil), 16, "#eca888")
    c.solid(smooth([(286, 318), (330, 284), (410, 290), (450, 320), (400, 340), (326, 344)], True), "#f0a0b4", depth=9, width=2.8, edge="#7a1f3a")
    for x, y in ((330, 314), (362, 306), (396, 314), (420, 318)):
        c.solid(ellipse(x, y, 9, 7), "#fbd8e0", depth=2, width=1.5, edge="#7a1f3a")
    # thyroid and its messenger
    c.solid(ellipse(232, 436, 19, 14), "#b0304a", depth=5, shadow=1, width=2.6, edge="#4a0c1a")

    def bead(x, y):
        c.solid(place([(-9, -9), (9, -9), (9, 9), (-9, 9)], x, y, 45), "#7a4ac0", depth=3, width=1.8, edge="#2a1050")
    for x, y in ((266, 454), (276, 372), (470, 330), (490, 452), (600, 386), (724, 378), (846, 384), (540, 470), (300, 480), (466, 372)):
        bead(x, y)
    # hind leg
    leg = smooth([(566, 470), (616, 540), (560, 596), (620, 646)])
    c.line(leg, 37, edge)
    c.line(leg, 30, "#a8b86a")
    c.line(leg, 9, "#fbf6e4")
    for a in (-30, 0, 30):
        toe = place([(0, 0), (58, 0)], 618, 646, 26 + a)
        c.line(toe, 13, edge)
        c.line(toe, 8, "#a8b86a")
    # dying tail cells
    for x, y in ((900, 384), (944, 392), (986, 398)):
        c.solid(ellipse(x, y, 15, 12), "#e8e0c0", depth=2, width=2, edge="#8a7a4a")
        for q in range(3):
            c.solid(ellipse(x - 6 + 6 * q, y + (3 if q % 2 else -3), 3, 3), "#8a3a2a", depth=0, width=0.8, edge="#8a3a2a")
    c.solid(ellipse(232, 700, 19, 14), "#b0304a", depth=5, width=2.6, edge="#4a0c1a")
    c.text(318, 700, "thyroid", 25)
    bead(780, 700)
    c.text(868, 700, "thyroxine", 25)
    tips = {"tail": ((944, 392), (1040, 560)), "leg": ((590, 520), (740, 590)), "gut": ((376, 470), (340, 620)), "lung": ((366, 292), (440, 120))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)
