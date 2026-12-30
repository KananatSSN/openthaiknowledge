"""Bird and human breathing, an unborn child, body fluids, Rh blood and the stomach lining.

Drawn with the illustration kit from ``otk.sets._support.plasma_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.plasma_diagrams import FLUIDS, LININGS, RHESUS

from .illustration import Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

ARROW = "#3a4a60"


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q94: bird and human ---------------------------------------------------------------------------------------
def make_bird_and_human_breathing(spec) -> Path:
    c = Canvas(1200, 880)
    c.solid(rounded(30, 30, 1170, 850, 24), "#f3f8fb", depth=0, width=2.4, edge="#c4ccd8")
    # bird, facing left
    skin, edge = "#e4ecf4", "#4a5e74"
    c.solid([(560, 420), (668, 470), (660, 520), (548, 500)], "#c4d2e0", depth=8, shadow=3, width=3, edge=edge)
    for a in (330, 392):
        c.line([(a, 610), (a - 6, 716), (a - 36, 736)], 9, "#d88a30")
        c.line([(a - 6, 716), (a + 16, 738)], 9, "#d88a30")
    c.solid(smooth([(110, 232), (150, 176), (214, 178), (248, 228), (258, 318), (330, 372), (460, 372), (566, 424), (560, 500), (470, 590), (350, 628), (238, 586), (190, 486), (178, 360), (164, 286)], True), skin, depth=16, shadow=5, width=3.4, edge=edge)
    c.solid([(118, 218), (58, 244), (122, 256)], "#f0a030", depth=5, shadow=1, width=2.8, edge="#7a4a08")
    c.solid(ellipse(168, 218, 10, 10), "#101820", depth=2, width=1.6, edge="#101820")
    sac, sedge = "#a8dcf0", "#3a86a8"
    c.line(smooth([(128, 262), (190, 290), (222, 380), (288, 444)]), 21, "#5a7a90")
    c.line(smooth([(128, 262), (190, 290), (222, 380), (288, 444)]), 13, "#e8f4fa")
    for x, y, rx, ry in ((238, 430, 27, 38), (258, 520, 42, 38), (458, 446, 52, 35), (478, 522, 58, 42), (386, 570, 62, 34)):
        c.solid(ellipse(x, y, rx, ry), sac, depth=11, shadow=1, width=2.8, edge=sedge)
    c.solid(smooth([(288, 424), (346, 408), (408, 428), (418, 482), (370, 512), (302, 498)], True), "#ec8a90", depth=10, shadow=2, width=3, edge="#7a1c28")
    for j in range(5):
        c.line(smooth([(302, 440 + 13 * j), (350, 428 + 14 * j), (404, 442 + 12 * j)]), 3.4, "#b03a48")
    # human chest
    c.solid(smooth([(838, 120), (838, 196), (736, 236), (700, 330), (706, 640), (1104, 640), (1110, 330), (1074, 236), (972, 196), (972, 120)], False), "#f6d8c4", depth=12, shadow=4, width=3.2, edge="#8a5a3c")
    c.line([(905, 130), (905, 330)], 32, "#5a7a90")
    c.line([(905, 130), (905, 330)], 23, "#e8f4fa")
    for y in range(150, 326, 17):
        c.line([(894, y), (916, y)], 4, "#8aaabc")
    for s in (-1, 1):
        lung = smooth([(905 + s * 38, 290), (905 + s * 84, 258), (905 + s * 146, 320), (905 + s * 172, 460), (905 + s * 160, 592), (905 + s * 84, 570), (905 + s * 44, 500)], True)
        c.solid(lung, "#f4a8a8", depth=14, shadow=2, width=3, edge="#7a1c28")
        for wide, tone in ((14, "#5a7a90"), (8, "#e8f4fa")):
            c.line(smooth([(905, 322), (905 + s * 50, 366), (905 + s * 92, 426)]), wide, tone)
            for a, b, d, e in ((66, 384, 116, 354), (92, 426, 130, 470), (92, 426, 84, 510)):
                c.line([(905 + s * a, b), (905 + s * d, e)], wide * 0.7, tone)
        for a, b in ((122, 344), (136, 482), (84, 524)):
            for d, e in ((0, -12), (12, 2), (-10, 6), (4, 14)):
                c.solid(ellipse(905 + s * a + d, b + e, 9.5, 9.5), "#fbd4d8", depth=4, width=2, edge="#a83a4a")
    tips = {"bird_sac": ((490, 530), (610, 640)), "bird_lung": ((352, 446), (420, 300)), "windpipe": ((905, 180), (1052, 130)), "alveolus": ((1046, 492), (1130, 560))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    c.text(330, 800, "bird", 30)
    c.text(905, 800, "human", 30)
    return c.save(spec.asset_id)


# ---- Q96: unborn child ----------------------------------------------------------------------------------------------
def make_unborn_child_and_its_organs(spec) -> Path:
    c = Canvas(1200, 920)
    c.solid(rounded(30, 30, 1170, 890, 24), "#fdf4f2", depth=0, width=2.4, edge="#dcc8c4")
    c.solid(ellipse(570, 460, 410, 396), "#f6c4c0", depth=12, shadow=4, width=3.4, edge="#a85a58")
    c.solid(ellipse(570, 460, 376, 362), "#d8ecf6", depth=6, width=2.4, edge="#8ab0c8")
    skin, edge = "#f8d4be", "#9a5e44"
    cord = smooth([(640, 520), (760, 560), (806, 470), (850, 400), (930, 380)])
    c.line(cord, 27, "#7a4a6a")
    c.line(cord, 20, "#e4bcd0")
    c.line(cord, 5, "#c04a5a")
    # far leg, body with bent back, head
    c.solid(smooth([(560, 640), (680, 566), (762, 590), (756, 648), (690, 660), (620, 740), (650, 790), (590, 806), (520, 760)], True), mix(skin, "#a86a50", 0.18), depth=10, shadow=2, width=3, edge=edge)
    c.solid(smooth([(470, 330), (396, 400), (356, 520), (386, 650), (480, 740), (590, 736), (650, 660), (650, 560), (630, 440), (580, 360)], True), skin, depth=18, shadow=4, width=3.4, edge=edge)
    c.solid(smooth([(540, 690), (650, 610), (742, 632), (738, 694), (670, 706), (606, 772), (632, 826), (566, 836), (500, 776)], True), skin, depth=11, shadow=2, width=3, edge=edge)
    c.solid(smooth([(440, 280), (470, 170), (590, 128), (706, 178), (736, 266), (752, 300), (728, 322), (722, 362), (660, 392), (560, 392), (470, 370)], True), skin, depth=20, shadow=4, width=3.4, edge=edge)
    c.line(smooth([(664, 268), (684, 278), (702, 270)]), 4, edge)
    c.line(smooth([(700, 346), (712, 350), (722, 346)]), 4, edge)
    c.solid(smooth([(556, 262), (584, 250), (600, 274), (586, 306), (564, 300)], True), mix(skin, "#a86a50", 0.14), depth=5, width=2.6, edge=edge)
    # organs seen through the skin; the child faces right, so its front is on the right
    c.solid(smooth([(520, 474), (580, 456), (630, 476), (636, 530), (590, 546), (530, 520)], True), "#a84a3a", depth=11, shadow=2, width=3, edge="#4a140c")
    c.solid(smooth([(434, 506), (462, 494), (482, 520), (470, 556), (442, 552)], True), "#7a3a78", depth=8, shadow=2, width=3, edge="#30102e")
    c.solid(smooth([(446, 590), (478, 580), (494, 608), (478, 626), (486, 650), (456, 660), (436, 628)], True), "#d8705a", depth=8, shadow=2, width=3, edge="#5a1c10")
    # near arm, clear of the organs
    c.solid(smooth([(470, 404), (560, 416), (650, 400), (694, 380), (712, 410), (660, 440), (560, 454), (474, 446)], True), skin, depth=9, shadow=2, width=3, edge=edge)
    # thigh bone with red marrow
    bone = smooth([(556, 716), (574, 702), (650, 648), (666, 630), (686, 640), (684, 662), (664, 668), (592, 722), (584, 742), (562, 738)], True)
    c.solid(bone, "#fdf8ea", depth=5, shadow=1, width=2.8, edge="#8a7a58")
    c.line([(588, 710), (654, 662)], 10, "#c8303c")
    tips = {"liver": ((590, 500), (1070, 560)), "spleen": ((456, 526), (110, 440)), "marrow": ((622, 685), (1010, 760)), "kidney": ((462, 622), (120, 660))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q97: body fluids -----------------------------------------------------------------------------------------------------
def make_four_fluids_of_the_body(spec) -> Path:
    c = Canvas(1200, 890)
    corners = _panels(c, "#f6f8fb")
    spots = [(-84, -84), (-20, -112), (52, -96), (104, -46), (-118, -24), (-50, -38), (16, -50), (72, 4), (-88, 40), (-22, 22), (118, 40), (30, 62), (-52, 92), (76, 92), (10, 118)]
    small = [(-54, -78), (14, -84), (84, -72), (-90, -56), (-14, -72), (48, -44), (112, -8), (-124, 12), (-76, 4), (-14, -10), (36, 6), (92, 34), (-112, 72), (-52, 54), (6, 58), (62, 58), (-18, 92), (40, 100), (100, 74), (-80, 96)]
    for part, (px, py) in zip(spec.parts, corners):
        protein, red = FLUIDS[part]
        juice = "#e86a68" if red else "#f8ecb0" if protein > 50 else "#fbf6da" if protein else "#f4f4dc"
        x = px + 112
        c.solid(smooth([(x - 34, py + 74), (x + 34, py + 74), (x + 34, py + 292), (x, py + 336), (x - 34, py + 292)], True), "#eef6fa", depth=7, shadow=3, width=3.2, edge="#5a7a90")
        c.solid(smooth([(x - 29, py + 140), (x + 29, py + 140), (x + 29, py + 290), (x, py + 328), (x - 29, py + 290)], True), juice, depth=7, width=2, edge=_dark(juice))
        c.solid(rounded(x - 43, py + 58, x + 43, py + 80, 8), "#dfeaf2", depth=4, width=3, edge="#5a7a90")
        u, v = px + 384, py + 196
        c.line([(x + 32, py + 214), (u - 156, v)], 3.4, "#7a8694")
        c.solid(ellipse(u, v, 164, 164), mix(juice, "#ffffff", 0.45), depth=6, shadow=4, width=4, edge="#5a7a90")
        if red:
            for a, b, t in ((-76, -62, 20), (46, -86, -30), (96, 26, 50), (-88, 56, -20), (18, 90, 10), (2, -4, 35)):
                c.solid(place(ellipse(0, 0, 41, 33), u + a, v + b, t), "#d8303c", depth=11, shadow=2, width=2.6, edge="#5a0814")
                c.solid(place(ellipse(0, 0, 18, 13), u + a, v + b, t), "#b81c2c", depth=2, width=1, edge="#a01424")
        room = [(a, b) for a, b in spots if not red or all(math.hypot(a - d, b - e) > 47 for d, e in ((-76, -62), (46, -86), (96, 26), (-88, 56), (18, 90), (2, -4)))]
        if red:
            room = [(-30, -118), (106, -64), (-134, 0), (-42, 34), (60, 58), (-46, 116), (52, -26), (84, 112), (-22, -66), (134, -20)]
        for a, b in room[: 15 if protein > 50 else 6 if protein else 0]:
            c.solid(blob(u + a, v + b, 15, 12, 0.16, a), "#8a5ac0", depth=5, shadow=1, width=2, edge="#38186a")
        for j, (a, b) in enumerate(small):
            if red and j % 2:
                continue
            c.solid(ellipse(u + a, v + b, 4.6, 4.6), "#3a9a6a" if j % 3 == 0 else "#e8902a", depth=1, width=1.2, edge="#4a3a10")
    for a, tone, word, off in ((116, "#8a5ac0", "protein", 72), (398, "#3a9a6a", "urea", 54), (640, "#e8902a", "salts", 54), (872, "#d8303c", "red blood cell", 118)):
        c.solid(ellipse(a, 857, 13, 13), tone, depth=4, width=2, edge=_dark(tone))
        c.text(a + off, 857, word, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q98: Rh ------------------------------------------------------------------------------------------------------------------
def _cell(c, x, y, positive, r=31, broken=False):
    if positive:
        for j in range(8):
            t = math.radians(45 * j + 22)
            c.line([(x + r * 0.8 * math.cos(t), y + r * 0.8 * math.sin(t)), (x + (r + 8) * math.cos(t), y + (r + 8) * math.sin(t))], 5, "#1c5a9a")
            c.solid(ellipse(x + (r + 9) * math.cos(t), y + (r + 9) * math.sin(t), 5.4, 5.4), "#4a9ae0", depth=2, width=1.6, edge="#1c5a9a")
    c.solid(ellipse(x, y, r, r), "#d8404a", depth=10, shadow=1, width=2.6, edge="#5a0814")
    c.solid(ellipse(x, y, r * 0.44, r * 0.44), "#b82434", depth=2, width=1, edge="#a01424")
    if broken:
        c.line([(x - r * 0.3, y - r), (x + r * 0.1, y - r * 0.4), (x - r * 0.2, y), (x + r * 0.25, y + r * 0.4), (x, y + r)], 5, "#fdf4f0")


def _body(c, x, y, turn=0.0, k=1.0):
    """A Y-shaped antibody with its arms towards the turn."""
    for wide, tone in ((11, "#6a4a00"), (6, "#f4c430")):
        c.line(place([(0, 22), (0, 0), (-14, -16)], x, y, turn, k), wide * k, tone)
        c.line(place([(0, 0), (14, -16)], x, y, turn, k), wide * k, tone)


def make_mother_and_unborn_child_blood(spec) -> Path:
    c = Canvas(1200, 890)
    corners = _panels(c, "#fcf7f5")
    for part, (px, py) in zip(spec.parts, corners):
        mother, child, number, hurt = RHESUS[part]
        c.solid(rounded(px + 22, py + 82, px + 268, py + 330, 26), "#fbdcd8", depth=5, width=2.8, edge="#b87a78")
        c.solid(rounded(px + 318, py + 82, px + 564, py + 330, 26), "#fbe8d0", depth=5, width=2.8, edge="#b8945a")
        c.solid(rounded(px + 276, py + 74, px + 310, py + 338, 12), "#c88aa8", depth=7, width=2.8, edge="#6a2c4a")
        c.text(px + 176, py + 48, "mother", 25)
        c.text(px + 441, py + 48, "child " + str(number), 25)
        for a, b in ((80, 148), (180, 134), (96, 256), (204, 244)):
            _cell(c, px + a, py + b, mother == "+")
        for j, (a, b) in enumerate(((378, 148), (478, 134), (400, 256), (504, 244))):
            _cell(c, px + a, py + b, child == "+", broken=hurt and j in (1, 2))
        if hurt:
            for a, b, t in ((140, 196, 0), (62, 206, 90), (236, 180, 90), (150, 300, 60)):
                _body(c, px + a, py + b, t)
            for a, b, t in ((344, 194, 60), (430, 196, 60), (452, 292, 270), (536, 186, 180), (350, 300, 40)):
                _body(c, px + a, py + b, t)
            c.arrow([(px + 254, py + 204), (px + 340, py + 226)], 6, "#8a6400", 21)
        c.text(px + 145, py + 358, "Rh" + mother.replace("-", "\u2212"), 27)
        c.text(px + 441, py + 358, "Rh" + child.replace("-", "\u2212"), 27)
    c.line([(276, 852), (296, 852)], 5, "#1c5a9a")
    c.solid(ellipse(302, 852, 9, 9), "#4a9ae0", depth=3, width=2, edge="#1c5a9a")
    c.text(396, 852, "Rh protein", 25)
    _body(c, 660, 850, 0, 0.9)
    c.text(752, 852, "antibody", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q100: stomach lining ----------------------------------------------------------------------------------------------------------
def make_stomach_lining_in_four_people(spec) -> Path:
    c = Canvas(1200, 890)
    corners = _panels(c, "#fdf6dc")
    dots = [(60, 86), (128, 60), (196, 92), (262, 52), (326, 88), (394, 56), (462, 92), (530, 62), (94, 124), (162, 128), (230, 122), (296, 126), (362, 124), (430, 128), (498, 126), (550, 112), (100, 40), (330, 40), (470, 38), (190, 44)]
    for part, (px, py) in zip(spec.parts, corners):
        mucus, acid, _ = LININGS[part]
        n = {"usual": 9, "more": 20, "less": 3}[acid]
        top = py + (168 if mucus == "thick" else 214)
        wave = [(px + 2 + 572 * k / 40, top + 5 * math.sin(k * 0.9)) for k in range(41)]
        c.solid([*wave, (px + 574, py + 240), (px + 2, py + 240)], "#a8dcc0", depth=5, width=2.6, edge="#4a9a70")
        c.solid(rounded(px + 2, py + 226, px + 574, py + 382, 16), "#f0a8a0", depth=3, width=2.4, edge="#a04a48")
        for k in range(12):
            a = px + 30 + 47 * k
            if k % 4 == 2:
                c.solid(smooth([(a - 15, py + 224), (a + 15, py + 224), (a + 10, py + 296), (a + 9, py + 356), (a - 9, py + 356), (a - 10, py + 296)], True), "#fdf0d0", depth=3, width=2.4, edge="#a04a48")
                for s in (-1, 1):
                    for b in (286, 322, 356):
                        c.solid(ellipse(a + s * 25, py + b, 14, 14), "#e87a50" if b != 322 else "#7aa0d8", depth=5, width=2, edge="#5a2418")
                continue
            c.solid(rounded(a - 21, py + 220, a + 21, py + 266, 9), "#fbd0c8", depth=6, width=2.4, edge="#a04a48")
            c.solid(ellipse(a, py + 252, 7, 7), "#9a5ab0", depth=2, width=1.4, edge="#4a1c5a")
            for d in (-10, 0, 10):
                if mucus == "thick" or d == 0:
                    c.solid(ellipse(a + d, py + 234, 4.6, 4.6), "#5ac08a", depth=1, width=1.4, edge="#2a7a50")
        for k in range(n):
            a, b = dots[k if acid != "less" else 3 * k + 1]
            c.solid(ellipse(px + a + 10, py + b, 15, 15), "#f4d030", depth=5, shadow=1, width=2.2, edge="#8a6a08")
            c.text(px + a + 10, py + b, "H\u207a", 17)
    for a, tone, word, off in ((236, "#f4d030", "acid", 58), (470, "#a8dcc0", "mucus", 72), (730, "#5ac08a", "mucus store in cells", 172)):
        c.solid(ellipse(a, 857, 13, 13), tone, depth=4, width=2, edge=_dark(tone))
        c.text(a + off, 857, word, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
