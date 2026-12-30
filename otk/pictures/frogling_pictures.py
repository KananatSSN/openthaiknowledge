"""How hormones reach a cell, a steroid-making cell, pituitary targets, the gut and tadpoles.

Drawn with the illustration kit from ``otk.sets._support.frogling_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.frogling_diagrams import TADPOLES

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q96: how messengers reach a cell -------------------------------------------------------------
def make_how_hormones_enter(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f4f8fb")
    for part, (px, py) in zip(spec.parts, corners):
        left, right, top = px + 74, px + 562, py + 160
        mid = px + 300
        c.solid([(left, top + 20), (right, top + 20), (right, py + 376), (left, py + 376)], "#fbf4e2", depth=0, width=1.6, edge="#d8c8a0")
        gap = {"steroid": 0, "peptide": 35, "carried": 43, "gate": 43}[part]
        for k in range(28):
            x = left + 9 + 17.4 * k
            if abs(x - mid) < gap:
                continue
            for s, y in ((1, top - 18), (-1, top + 38)):
                c.line([(x - 3, y), (x - 3, y + 23 * s)], 2, "#c8a04a")
                c.line([(x + 3, y), (x + 3, y + 23 * s)], 2, "#c8a04a")
                c.solid(ellipse(x, y, 7.4, 7.4), "#f0c86a", depth=2, width=1.6, edge="#8a6410")
        c.solid(ellipse(px + 462, py + 330, 88, 52), "#e0d4f0", depth=8, width=3, edge="#5a3a8a")
        dna = [(px + 404 + 116 * k / 40, py + 336 + 11 * math.sin(k * 0.6)) for k in range(41)]
        c.line(dna, 5, "#5a3a8a")
        if part == "steroid":
            tone = "#d9782a"

            def ring(x, y, k=1.0):
                for a, b in ((-23, 7), (-7, -2), (9, 7)):
                    c.solid([(x + k * (a + 10 * math.cos(math.radians(60 * j + 30))), y + k * (b + 10 * math.sin(math.radians(60 * j + 30)))) for j in range(6)], tone, depth=3, width=2, edge=_dark(tone))
                c.solid([(x + k * (24 + 9 * math.cos(math.radians(72 * j - 90))), y + k * (-1 + 9 * math.sin(math.radians(72 * j - 90)))) for j in range(5)], tone, depth=3, width=2, edge=_dark(tone))
            for a, b in ((180, 76), (300, 56), (420, 84)):
                ring(px + a, py + b)
            c.arrow([(mid, py + 82), (mid, py + 236)], 7, INK, 24)
            c.solid(smooth([(mid - 46, py + 258), (mid - 22, py + 252), (mid - 18, py + 276), (mid + 18, py + 276), (mid + 22, py + 252), (mid + 46, py + 258), (mid + 40, py + 312), (mid - 40, py + 312)], True, 7), "#4aa88a", depth=9, shadow=2, width=3, edge="#164a3a")
            ring(mid - 1, py + 262, 0.74)
            c.arrow([(mid + 48, py + 300), (px + 392, py + 316)], 6, INK, 21)
        elif part == "peptide":
            for a, b in ((168, 74), (442, 70)):
                for j in range(6):
                    c.solid(ellipse(px + a - 38 + 15 * j, py + b + (8 if j % 2 else -6), 10, 10), "#3f7fd0", depth=4, width=2, edge="#1a3a6a")
            c.solid(smooth([(mid - 45, py + 88), (mid - 24, py + 94), (mid - 16, py + 122), (mid + 16, py + 122), (mid + 24, py + 94), (mid + 45, py + 88), (mid + 26, py + 146), (mid + 20, py + 226), (mid - 20, py + 226), (mid - 26, py + 146)], True, 7), "#4aa88a", depth=10, shadow=2, width=3, edge="#164a3a")
            for j in range(5):
                t = math.tau * j / 5
                c.solid(ellipse(mid + 10 * math.cos(t), py + 100 + 9 * math.sin(t), 9, 9), "#3f7fd0", depth=3, width=1.8, edge="#1a3a6a")
            for a, b in ((mid - 60, 256), (mid - 26, 276), (mid + 12, 262), (mid - 58, 302), (mid - 14, 316), (mid + 32, 296)):
                c.solid([(a, py + b - 10), (a + 10, py + b), (a, py + b + 10), (a - 10, py + b)], "#f0d23a", depth=3, width=2, edge="#7a6408")
            c.arrow([(mid + 52, py + 292), (px + 386, py + 310)], 6, INK, 21)
        elif part == "carried":
            blob = lambda a, b: c.solid(ellipse(a, b, 13, 13), "#c04a9a", depth=5, shadow=1, width=2.4, edge="#5a1444")
            for a, b in ((184, 72), (246, 92), (300, 66), (366, 88), (430, 66)):
                blob(px + a, py + b)
            for s in (-1, 1):
                c.solid(smooth([(mid + 13 * s, py + 122), (mid + 40 * s, py + 122), (mid + 43 * s, py + 170), (mid + 40 * s, py + 220), (mid + 24 * s, py + 222), (mid + 19 * s, py + 172)], True), "#8a94d0", depth=8, shadow=2, width=3, edge="#2f3a7a")
            blob(mid, py + 150)
            c.arrow([(mid, py + 176), (mid, py + 258)], 6, INK, 21)
            for a, b in ((-22, 288), (18, 296)):
                blob(mid + a, py + b)
            c.arrow([(mid + 44, py + 300), (px + 388, py + 314)], 6, INK, 21)
        else:
            for a, b in ((mid - 42, 98), (mid + 42, 98), (px + 164, 70), (px + 460, 74)):
                c.solid([(a, py + b - 14), (a + 13, py + b + 9), (a - 13, py + b + 9)], "#5a9a3a", depth=4, width=2.2, edge="#1f4a14")
            for s in (-1, 1):
                c.solid(smooth([(mid + 15 * s, py + 114), (mid + 30 * s, py + 122), (mid + 43 * s, py + 114), (mid + 43 * s, py + 222), (mid + 15 * s, py + 222)], True, 7), "#e0906a", depth=8, shadow=2, width=3, edge="#6a2f14")
            for a, b in ((0, 66), (4, 102), (-3, 138), (3, 174), (-2, 206), (-34, 292), (30, 286), (0, 306), (-70, 270), (60, 262)):
                c.solid(ellipse(mid + a, py + b, 8, 8), "#d9484a", depth=3, width=1.8, edge="#5a1218")
            c.arrow([(mid, py + 224), (mid, py + 270)], 6, INK, 20)
    c.text(166, 857, "above: blood", 25)
    c.text(476, 857, "below: inside the cell", 25)
    c.solid(ellipse(714, 857, 28, 15), "#e0d4f0", depth=4, width=2.6, edge="#5a3a8a")
    c.text(808, 857, "nucleus", 25)
    c.solid(ellipse(932, 857, 8, 8), "#d9484a", depth=3, width=1.8, edge="#5a1218")
    c.text(970, 857, "ion", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q97: a cell that makes steroids -----------------------------------------------------------------------
def make_steroid_making_cell(spec) -> Path:
    c = Canvas(1200, 800)
    c.solid(smooth([(220, 400), (250, 190), (420, 84), (640, 62), (860, 110), (990, 260), (1000, 440), (920, 640), (740, 736), (500, 742), (310, 660)], True), "#f8ecd4", depth=28, shadow=8, width=4.4, edge="#8a6a2a")
    c.solid(ellipse(440, 340, 122, 114), "#c8b0e4", depth=24, shadow=2, width=4, edge="#4a2a7a")
    c.solid(ellipse(420, 356, 37, 35), "#7a4ab0", depth=9, width=2.6, edge="#3a1a6a")
    for k in range(9):
        t = math.tau * k / 9
        c.solid(ellipse(440 + 117 * math.cos(t), 340 + 109 * math.sin(t), 7, 7), "#f8ecd4", depth=0, width=2, edge="#4a2a7a")
    for r in (146, 172, 198):
        arc = [(440 + r * math.cos(math.radians(a)), 340 + r * 0.95 * math.sin(math.radians(a))) for a in range(74, 163, 4)]
        c.line(arc, 15, "#2f5a8a")
        c.line(arc, 9, "#a8cce8")
        for j in range(1, len(arc), 2):
            t = math.atan2(arc[j][1] - 340, arc[j][0] - 440)
            c.solid(ellipse(arc[j][0] + 10 * math.cos(t), arc[j][1] + 10 * math.sin(t), 4.6, 4.6), "#8a2f3a", depth=0, width=1, edge="#4a0f18")
    net = [[(630, 190), (700, 170), (760, 200), (830, 180), (900, 220)], [(620, 260), (690, 240), (760, 270), (840, 250), (930, 290)], [(630, 330), (700, 310), (770, 340), (850, 322), (940, 360)], [(640, 400), (710, 384), (780, 410), (860, 392), (930, 430)],
           [(630, 190), (612, 224), (620, 260), (608, 296), (630, 330), (618, 366), (640, 400)], [(760, 200), (772, 236), (760, 270), (782, 304), (770, 340), (790, 374), (780, 410)], [(900, 220), (890, 256), (930, 290), (916, 326), (940, 360), (920, 396), (930, 430)],
           [(700, 170), (706, 206), (690, 240), (708, 276), (700, 310), (716, 348), (710, 384)], [(830, 180), (850, 216), (840, 250), (860, 288), (850, 322), (868, 358), (860, 392)]]
    for wide, tone in ((19, "#8a4a14"), (12, "#f6b45a")):
        for path in net:
            c.line(smooth(path), wide, tone)
    for x, y, a in ((560, 640, 14), (760, 620, -24), (590, 130, -8)):
        c.solid(place(ellipse(0, 0, 66, 32), x, y, a), "#e0705a", depth=10, shadow=3, width=3.2, edge="#6a1f14")
        c.solid(place(ellipse(0, 0, 55, 23), x, y, a), "#fbd4c0", depth=2, width=2, edge="#6a1f14")
        for k in range(5):
            c.line(place([(-38 + 19 * k, -19 if k % 2 else 19), (-38 + 19 * k, 9 if k % 2 else -9)], x, y, a), 6, "#c0503a")
    for x, y, r in ((840, 520, 33), (900, 580, 24), (686, 500, 28), (660, 700, 19), (850, 640, 20)):
        c.solid(ellipse(x, y, r, r), "#f8da4a", depth=r * 0.5, shadow=2, width=3, edge="#8a6a08")
        c.solid(ellipse(x - r * 0.35, y - r * 0.38, r * 0.2, r * 0.16), "#ffffff", depth=0, width=0.5, edge="#ffffff")
    tips = {"smooth": ((916, 326), (1110, 250)), "rough": ((330, 476), (110, 520)), "power": ((540, 640), (300, 740)), "drop": ((846, 524), (1100, 560))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q98: where the front pituitary's hormones act ----------------------------------------------------------------
def make_front_pituitary_targets(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#faf7fb")
    tones = {"prolactin": "#d9582a", "tsh": "#2f8a6a", "acth": "#2f6ac0", "growth": "#8a5ac0"}
    for part, (px, py) in zip(spec.parts, corners):
        x, y, deep = px + 142, py + 216, "#8a3a34"
        c.solid(smooth([(x - 60, y - 112), (x + 58, y - 112), (x + 32, y - 62), (x + 14, y - 36), (x - 14, y - 36), (x - 34, y - 62)], True, 7), "#f0b8a8", depth=9, width=3, edge=deep)
        c.solid(smooth([(x + 4, y - 26), (x + 40, y - 20), (x + 58, y + 18), (x + 38, y + 58), (x + 6, y + 60)], True), "#e8c8e0", depth=9, shadow=3, width=3, edge="#5a2a6a")
        c.solid(smooth([(x + 6, y - 34), (x - 40, y - 26), (x - 66, y + 14), (x - 48, y + 60), (x - 4, y + 78), (x + 10, y + 30)], True), "#b06ac0", depth=15, shadow=3, width=3.2, edge="#4a1a5a")
        tone = tones[part]
        for k in range(9):
            c.solid(ellipse(px + 224 + 17 * (k % 5), py + 184 + 24 * (k // 5) - 9 * (k % 2), 7, 7), tone, depth=2, width=1.8, edge=_dark(tone))
        c.arrow([(px + 218, py + 246), (px + 316, py + 246)], 8, INK, 26)
        tx, ty = px + 442, py + 204
        if part == "prolactin":                              # a milk gland as lobes on branching ducts
            for a, b in ((-58, -104), (20, -122), (84, -76), (-84, -30), (92, 8)):
                c.line(smooth([(tx + a, ty + b), (tx + a * 0.4, ty + b * 0.3 + 24), (tx, ty + 84), (tx, ty + 150)]), 13, "#8a5a3a")
                c.line(smooth([(tx + a, ty + b), (tx + a * 0.4, ty + b * 0.3 + 24), (tx, ty + 84), (tx, ty + 150)]), 7.4, "#fdf4e6")
            for a, b in ((-58, -104), (20, -122), (84, -76), (-84, -30), (92, 8)):
                for j in range(7):
                    t = math.tau * j / 6
                    q = (0, 0) if j == 6 else (23 * math.cos(t), 23 * math.sin(t))
                    c.solid(ellipse(tx + a + q[0], ty + b + q[1], 14, 14), "#f2a8b0", depth=6, shadow=1, width=2.2, edge="#8a3a4a")
            for b in (164, 180):
                c.solid(ellipse(tx, ty + b - 4, 6, 7), "#fffdf6", depth=2, width=2, edge="#8a7a5a")
        elif part == "tsh":
            c.solid(rounded(tx - 34, ty - 148, tx + 34, ty + 160, 14), "#cfe0ea", depth=12, shadow=3, width=3, edge="#4a6a7a")
            for k in range(8):
                c.line([(tx - 31, ty - 124 + 38 * k), (tx + 31, ty - 124 + 38 * k)], 7, "#8aa8b8")
            for s in (-1, 1):
                c.solid(smooth([(tx + 18 * s, ty + 6), (tx + 46 * s, ty - 78), (tx + 82 * s, ty - 88), (tx + 102 * s, ty - 14), (tx + 78 * s, ty + 64), (tx + 34 * s, ty + 58)], True), "#c8504a", depth=17, shadow=3, width=3.2, edge="#5a1512")
            c.solid(rounded(tx - 40, ty + 4, tx + 40, ty + 44, 14), "#c8504a", depth=9, width=3, edge="#5a1512")
        elif part == "acth":
            c.solid(smooth([(tx + 26, ty - 40), (tx + 78, ty - 14), (tx + 98, ty + 56), (tx + 66, ty + 132), (tx + 2, ty + 148), (tx - 48, ty + 104), (tx - 40, ty + 62), (tx - 10, ty + 50), (tx - 40, ty + 22), (tx - 28, ty - 24)], True), "#a8443a", depth=25, shadow=5, width=3.4, edge="#4a1510")
            for wide, t in ((15, "#6a5a14"), (9, "#f4e29a")):
                c.line(smooth([(tx - 20, ty + 58), (tx - 62, ty + 84), (tx - 78, ty + 152)]), wide, t)
            c.solid(smooth([(tx - 52, ty - 16), (tx - 30, ty - 84), (tx + 12, ty - 122), (tx + 62, ty - 92), (tx + 98, ty - 14), (tx + 44, ty - 48), (tx - 4, ty - 48)], True), "#f2c03a", depth=14, shadow=3, width=3.4, edge="#7a5208")
            c.solid(smooth([(tx - 20, ty - 48), (tx - 2, ty - 76), (tx + 20, ty - 88), (tx + 48, ty - 68), (tx + 62, ty - 48), (tx + 24, ty - 62)], True), "#c0603a", depth=5, width=2.2, edge="#6a2f14")
        else:
            bone = [(-22, -78), (-56, -104), (-62, -144), (-22, -156), (0, -138), (24, -156), (62, -144), (56, -104), (22, -78), (19, 84), (56, 110), (62, 150), (22, 162), (0, 146), (-22, 162), (-62, 150), (-56, 110), (-19, 84)]
            c.solid(smooth([(tx + a, ty + b) for a, b in bone], True), "#f6ecd2", depth=19, shadow=5, width=3.4, edge="#8a6f42")
            for s in (-1, 1):
                c.solid([(tx - 38, ty + 94 * s - 7), (tx + 38, ty + 94 * s - 7), (tx + 38, ty + 94 * s + 7), (tx - 38, ty + 94 * s + 7)], "#8ac0e0", depth=3, width=2.2, edge="#2f6a8a")
            c.arrow([(tx + 92, ty - 50), (tx + 92, ty - 128)], 7, "#8a5ac0", 24)
            c.arrow([(tx + 92, ty + 50), (tx + 92, ty + 128)], 7, "#8a5ac0", 24)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q99: sour food meets the first gut ----------------------------------------------------------------------------
def make_gut_hormone_triggers(spec) -> Path:
    c = Canvas(1200, 800)
    pink, deep = "#f0a898", "#7a2f24"
    c.line(smooth([(640, 40), (632, 110), (650, 170)]), 53, deep)
    c.line(smooth([(640, 40), (632, 110), (650, 170)]), 44, pink)
    c.solid(smooth([(616, 180), (680, 130), (790, 96), (900, 150), (930, 270), (880, 390), (770, 460), (640, 470), (560, 442), (520, 396), (556, 368), (640, 388), (690, 340), (680, 260), (640, 220)], True), pink, depth=30, shadow=7, width=4.4, edge=deep)
    c.solid(smooth([(700, 290), (780, 300), (884, 280), (864, 374), (770, 438), (650, 450), (570, 422), (610, 406), (680, 404), (722, 350)], True), "#e8d84a", depth=6, width=2.6, edge="#7a7008")
    for a, b in ((760, 350), (800, 390), (720, 410), (830, 340), (680, 430), (790, 330)):
        c.solid(ellipse(a, b, 9, 7), "#a5703a", depth=3, width=1.6, edge="#5a3410")
    tube = smooth([(540, 404), (450, 384), (372, 420), (350, 520), (366, 640), (450, 700), (580, 690), (720, 704), (860, 690)])
    c.line(tube, 71, deep)
    c.line(tube, 62, pink)
    c.line(tube, 27, "#fbe4d4")
    for x, y in ((520, 404), (472, 392), (424, 396), (386, 430)):
        c.solid(ellipse(x, y, 8, 7), "#e8d84a", depth=2, width=1.6, edge="#7a7008")
    c.solid(smooth([(410, 520), (450, 486), (560, 512), (690, 516), (820, 500), (950, 474), (988, 500), (930, 556), (790, 584), (620, 588), (490, 600), (420, 576)], True), "#f2cc7a", depth=19, shadow=4, width=3.6, edge="#7a5414")
    for k in range(19):
        c.solid(ellipse(450 + 27 * k, 545 - 0.018 * (k - 4) ** 2 * 10 + 13 * math.sin(k * 1.9), 11, 9), "#e0ac4a", depth=3, width=1.6, edge="#a5762a")
    c.line(smooth([(930, 514), (760, 550), (560, 556), (404, 546)]), 8, "#7a5414")
    c.line(smooth([(930, 514), (760, 550), (560, 556), (404, 546)]), 4.4, "#fdf3d8")
    c.line(smooth([(330, 226), (376, 300), (400, 380), (412, 460), (398, 540)]), 15, "#24602a")
    c.line(smooth([(330, 226), (376, 300), (400, 380), (412, 460), (398, 540)]), 9, "#8ac86a")
    c.solid(smooth([(250, 120), (306, 116), (344, 170), (346, 232), (322, 246), (270, 216), (236, 166)], True), "#5aa84a", depth=17, shadow=5, width=3.8, edge="#1f4a1a")
    tips = {"stomach": ((860, 210), (1090, 150)), "duodenum": ((344, 490), (120, 420)), "pancreas": ((860, 540), (1100, 470)), "gallbladder": ((288, 170), (110, 170))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    c.solid(ellipse(960, 640, 9, 8), "#e8d84a", depth=2, width=1.8, edge="#7a7008")
    c.text(1056, 640, "sour food", 27)
    return c.save(spec.asset_id)


# ---- Q100: tadpoles with and without a thyroid ------------------------------------------------------------------------
def make_tadpoles_and_thyroid(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#eef7f8")
    green, edge = "#7aa84a", "#2f4a14"

    def tadpole(x, y, k):
        fin = smooth([(30, -8), (76, -29), (140, -20), (186, 4), (140, 24), (76, 28), (30, 10)], True)
        c.solid(place(fin, x, y, 0, k), mix(green, "#ffffff", 0.45), depth=5, shadow=1, width=2.4, edge=edge)
        c.line(place(smooth([(30, 0), (90, -1), (176, 4)]), x, y, 0, k), 9 * k, green)
        c.solid(place(smooth([(-62, 2), (-40, -34), (4, -42), (44, -22), (54, 2), (40, 26), (0, 40), (-42, 32)], True), x, y, 0, k), green, depth=15 * k, shadow=3, width=3, edge=edge)
        c.solid(ellipse(x - 36 * k, y - 10 * k, 8 * k, 8 * k), "#f6e05a", depth=2, width=2, edge=edge)
        c.solid(ellipse(x - 37 * k, y - 10 * k, 3.8 * k, 3.8 * k), INK, depth=0, width=0.8)

    def frog(x, y, k):
        for leg in ([(34, 20), (82, -16), (62, 38), (104, 48)], [(-24, 26), (-38, 50), (-58, 54)]):
            for wide, tone in ((23, edge), (17, green)):
                c.line(place(smooth(leg), x, y, 0, k), wide * k, tone)
        for a in (-9, 0, 9):
            c.line(place([(98, 47), (124, 47 + a)], x, y, 0, k), 5 * k, edge)
            c.line(place([(-56, 53), (-76, 55 + a * 0.6)], x, y, 0, k), 4.4 * k, edge)
        c.solid(place(smooth([(-86, 0), (-66, -36), (-28, -50), (24, -32), (62, 8), (52, 40), (0, 44), (-52, 32)], True), x, y, 0, k), green, depth=19 * k, shadow=4, width=3.2, edge=edge)
        c.line(place(smooth([(-84, 4), (-60, 13), (-36, 6)]), x, y, 0, k), 3.4 * k, edge)
        for a, b, r in ((4, -18, 8), (26, 2, 7), (-10, 2, 6)):
            c.solid(place(ellipse(a, b, r, r * 0.8), x, y, 0, k), mix(green, "#1c2430", 0.35), depth=1, width=1, edge=edge)
        c.solid(place(ellipse(-48, -42, 16, 16), x, y, 0, k), "#f6e05a", depth=5 * k, width=2.6, edge=edge)
        c.solid(place(ellipse(-50, -42, 6, 8), x, y, 0, k), INK, depth=0, width=0.8)

    def thyroid(x, y, cut):
        for s in (-1, 1):
            c.solid(smooth([(x + 3 * s, y + 4), (x + 14 * s, y - 22), (x + 28 * s, y - 14), (x + 26 * s, y + 16), (x + 10 * s, y + 18)], True), "#c8504a", depth=6, shadow=1, width=2.4, edge="#5a1512")
        if cut:
            for s in (-1, 1):
                c.line([(x - 24, y - 20 * s), (x + 24, y + 20 * s)], 6, INK)

    def bottle(x, y):
        c.solid([(x - 11, y - 34), (x + 11, y - 34), (x + 11, y - 18), (x + 24, y - 4), (x + 24, y + 32), (x - 24, y + 32), (x - 24, y - 4), (x - 11, y - 18)], "#e4f0fa", depth=4, shadow=1, width=2.6, edge="#3a5a7a")
        c.solid([(x - 22, y + 4), (x + 22, y + 4), (x + 22, y + 30), (x - 22, y + 30)], "#8a5ac0", depth=4, width=1.6, edge="#3a1f6a")
        c.solid(rounded(x - 14, y - 42, x + 14, y - 32, 4), "#5a6672", depth=2, width=2, edge="#1f2a34")
    for part, (px, py) in zip(spec.parts, corners):
        own, added, end = TADPOLES[part]
        tadpole(px + 204, py + 100, 0.66)
        thyroid(px + 398, py + 100, not own)
        if added:
            bottle(px + 494, py + 102)
        c.arrow([(px + 318, py + 142), (px + 318, py + 198)], 8, INK, 25)
        if "tadpole" in end:
            tadpole(px + 238, py + 288, 1.42)
        else:
            frog(px + 308, py + 286, 0.56 if "tiny" in end else 1.22)
    thyroid(120, 849, False)
    c.text(214, 849, "thyroid", 25)
    thyroid(368, 849, True)
    c.text(514, 849, "thyroid cut out", 25)
    c.solid(rounded(690, 834, 726, 864, 6), "#8a5ac0", depth=4, width=2, edge="#3a1f6a")
    c.text(902, 849, "thyroxine in the water", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
