"""Ages of a human embryo, a sperm, an egg with its coat, a tadpole and the sacs of a chick.

Drawn with the illustration kit from ``otk.sets._support.zona_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q66: a human embryo at four ages ---------------------------------------------------
def make_human_embryo_ages(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fdf9f6")
    edge = "#7a4a2a"
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 204
        if part != "fetus":
            c.solid(ellipse(cx, cy, 150, 150), "#e6eef6", depth=10, shadow=5, width=3, edge="#8aa4bc")
            c.solid(ellipse(cx, cy, 122, 122), "#fbfdff", depth=0, width=2.2, edge="#8aa4bc")
        if part == "zygote":
            c.solid(ellipse(cx, cy, 112, 112), "#f6d0b0", depth=26, width=3.2, edge=edge)
            for s in (-1, 1):
                c.solid(ellipse(cx + 25 * s, cy - 4, 25, 25), "#fdf0e4", depth=6, width=2.6, edge="#8a5a9a")
                c.solid(ellipse(cx + 25 * s + 5, cy - 6, 8, 8), "#a56ac0", depth=2, width=1.4)
        elif part == "morula":
            for a, b in ((-64, -62), (0, -84), (64, -60), (-88, 2), (88, 4), (-62, 64), (2, 84), (64, 62), (-30, -26), (34, -26), (-34, 32), (32, 34), (2, 2)):
                c.solid(ellipse(cx + a, cy + b, 36, 35), "#f6d0b0", depth=13, shadow=1, width=2.8, edge=edge)
                c.solid(ellipse(cx + a, cy + b, 11, 11), "#a56ac0", depth=3, width=1.8, edge="#4a2a6a")
        elif part == "blastocyst":
            for k in range(22):
                t = math.tau * k / 22
                c.solid(ellipse(cx + 108 * math.cos(t), cy + 108 * math.sin(t), 18, 12, math.degrees(t) + 90), "#f6d0b0", depth=5, width=2.4, edge=edge)
                c.solid(ellipse(cx + 108 * math.cos(t), cy + 108 * math.sin(t), 5, 5), "#a56ac0", depth=1, width=1.2)
            for a, b in ((-60, -62), (-26, -78), (-78, -30), (-38, -44), (-4, -56), (-62, -4), (-30, -16)):
                c.solid(ellipse(cx + a, cy + b, 21, 20), "#f0a83a", depth=8, shadow=1, width=2.4, edge="#7a4a08")
                c.solid(ellipse(cx + a, cy + b, 6, 6), "#7a3a08", depth=1, width=1.2)
        else:
            c.solid(ellipse(cx, cy, 176, 168), "#f0b8b0", depth=9, shadow=5, width=3.2, edge="#8a3a34")
            c.solid(ellipse(cx, cy, 158, 150), "#dcecf6", depth=7, width=2.4, edge="#7aa0b8")
            tone, line = "#f6cdb0", "#8a5a3a"
            cord = smooth([(cx + 6, cy + 50), (cx + 64, cy + 76), (cx + 104, cy + 40), (cx + 142, cy + 62)])
            c.line(cord, 15, "#7a3a5a")
            c.line(cord, 9, "#e8b0c0")
            c.solid(smooth([(cx - 36, cy - 6), (cx + 34, cy - 14), (cx + 66, cy + 36), (cx + 44, cy + 96), (cx - 12, cy + 108), (cx - 44, cy + 62)], True), tone, depth=18, shadow=2, width=3, edge=line)
            c.solid(ellipse(cx - 28, cy - 58, 70, 65, -14), tone, depth=22, shadow=2, width=3, edge=line)
            for limb in ([(cx - 26, cy + 12), (cx - 66, cy + 36), (cx - 82, cy + 4)], [(cx + 4, cy + 92), (cx - 58, cy + 84), (cx - 66, cy + 116), (cx - 88, cy + 112)]):
                c.line(smooth(limb), 25, line)
                c.line(smooth(limb), 19, tone)
            c.line(smooth([(cx - 72, cy - 58), (cx - 64, cy - 52), (cx - 56, cy - 58)]), 3.6, line)
            c.line(smooth([(cx + 8, cy - 62), (cx + 16, cy - 50), (cx + 8, cy - 42)]), 3.6, line)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q67: parts of a sperm -----------------------------------------------------------------------
def make_four_parts_of_a_sperm(spec) -> Path:
    c = Canvas(1200, 640)
    y = 300
    tail = smooth([(520, y + 2), (640, y + 6), (760, y + 60), (880, y + 50), (980, y - 30), (1080, y - 40), (1156, y + 4)])
    c.line(tail, 21, "#3a5a7a")
    c.line(tail, 14, "#cfe0f0")
    c.line(tail, 3, "#5a7a9a")
    c.solid(rounded(330, y - 37, 548, y + 41, 32), "#cfe0f0", depth=12, shadow=4, width=3.6, edge="#3a5a7a")
    c.line([(336, y + 2), (546, y + 2)], 9, "#5a7a9a")
    for k in range(7):
        for s in (-1, 1):
            c.solid(ellipse(364 + 27.5 * k, y + 2 + 22 * s, 13, 10, 24), "#e0705a", depth=6, width=2.4, edge="#6a1f14")
            c.line([(357 + 27.5 * k, y + 22 * s), (371 + 27.5 * k, y + 4 + 22 * s)], 2, "#6a1f14")
    c.solid(smooth([(96, y), (124, y - 74), (214, y - 100), (300, y - 72), (336, y - 24), (336, y + 26), (300, y + 74), (214, y + 102), (124, y + 76)], True), "#cfe0f0", depth=20, shadow=6, width=4, edge="#3a5a7a")
    c.solid(smooth([(108, y), (134, y - 68), (214, y - 90), (250, y - 84), (222, y - 62), (178, y - 40), (160, y), (178, y + 42), (222, y + 64), (250, y + 86), (214, y + 92), (134, y + 70)], True), "#f0b03a", depth=11, width=3, edge="#7a4a08")
    c.solid(smooth([(172, y), (190, y - 40), (244, y - 64), (300, y - 48), (318, y), (300, y + 50), (244, y + 66), (190, y + 42)], True), "#5a4aa0", depth=22, width=3.2, edge="#241a5a")
    for k in range(7):
        c.line(smooth([(196 + 17 * k, y - 26 + 6 * (k % 2)), (204 + 17 * k, y), (196 + 17 * k, y + 28 - 6 * (k % 2))]), 4, "#8a7ad0")
    # the tail cut across: nine pairs round two single tubes
    ox, oy, r = 960, 490, 92
    c.line([(890, y + 46), (ox - 40, oy - r + 8)], 2.6, INK)
    c.solid(ellipse(ox, oy, r, r), "#eef5fb", depth=8, shadow=4, width=3.6, edge="#3a5a7a")
    for k in range(9):
        t = math.tau * k / 9 - math.pi / 2
        for d in (-0.13, 0.13):
            c.solid(ellipse(ox + 64 * math.cos(t + d), oy + 64 * math.sin(t + d), 9, 9), "#ffffff", depth=0, width=4, edge="#c0503a")
    for s in (-1, 1):
        c.solid(ellipse(ox + 13 * s, oy, 9.6, 9.6), "#ffffff", depth=0, width=4, edge="#c0503a")
    tips = {"cap": ((134, y - 32), (80, 90)), "nucleus": ((262, y - 24), (330, 80)), "middle": ((446, y - 20), (540, 100)), "tail": ((1036, y - 42), (1090, 130))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q68: an egg and its coat ---------------------------------------------------------------------------
def make_egg_coats(spec) -> Path:
    c = Canvas(1200, 800)
    cx, cy = 600, 404
    for k in range(3):
        for j in range(30 + 5 * k):
            t = math.tau * j / (30 + 5 * k) + 0.09 * k
            r = 322 + 29 * k
            if cy + r * math.sin(t) < 44 or cy + r * math.sin(t) > 764:
                continue
            c.solid(ellipse(cx + r * math.cos(t), cy + r * math.sin(t), 16, 15), "#f8dcc8", depth=4, width=2.2, edge="#b07a5a")
            c.solid(ellipse(cx + r * math.cos(t), cy + r * math.sin(t), 5, 5), "#a56ac0", depth=1, width=1)
    c.solid(ellipse(cx, cy, 306, 306), "#c8dcee", depth=14, shadow=6, width=4, edge="#3f6a92")
    c.solid(ellipse(cx, cy, 254, 254), "#fdfeff", depth=0, width=3, edge="#3f6a92")
    c.solid(ellipse(cx + 158, cy - 150, 44, 41), "#f6cda8", depth=13, shadow=2, width=3.2, edge="#8a4a1a")
    for a, b in ((-10, -6), (8, 6), (4, -14)):
        c.line([(cx + 158 + a - 6, cy - 150 + b), (cx + 158 + a + 6, cy - 150 + b + 5)], 5, "#6a3a9a")
    c.solid(ellipse(cx - 22, cy + 22, 204, 204), "#f6cda8", depth=44, shadow=3, width=3.8, edge="#8a4a1a")
    for k in range(46):
        t, r = k * 2.4, 27 * math.sqrt(k)
        c.solid(ellipse(cx - 22 + r * math.cos(t), cy + 22 + r * math.sin(t), 6, 6), "#eab488", depth=2, width=1.2, edge="#c08a5a")
    for s in (-1, 1):
        for k in range(5):
            c.line(smooth([(cx + 78 + 3 * k * s, cy - 56 + 3 * k * s), (cx + 96 + 9 * s * k * 0.6, cy - 84 + 9 * s * k * 0.6), (cx + 122 + 2 * k * s, cy - 100 + 2 * k * s)]), 1.8, "#5a7a9a")
    for d in (-20, -7, 7, 20):
        c.line([(cx + 92 + d, cy - 92 + d), (cx + 108 + d, cy - 78 + d)], 8, "#6a3a9a")
    for t, near in ((168, True), (196, False)):
        a, q = math.radians(t), 306 if near else 392
        x, y = cx + q * math.cos(a), cy + q * math.sin(a)
        u, v = -math.cos(a), -math.sin(a)
        body = smooth([(x - 16 * u, y - 16 * v), (x - 52 * u + 13 * v, y - 52 * v - 13 * u), (x - 86 * u - 11 * v, y - 86 * v + 11 * u), (x - 122 * u + 8 * v, y - 122 * v - 8 * u)])
        c.line(body, 6, "#3a5a7a")
        c.solid(ellipse(x - 6 * u, y - 6 * v, 24, 14, t), "#8aa8d0", depth=7, shadow=2, width=2.6, edge="#24405a")
        for w in (-1, 0, 1) if near else ():
            c.solid(ellipse(x + 22 * u + 13 * w * v, y + 22 * v - 13 * w * u, 5, 5), "#f0a020", depth=1, width=1.4, edge="#7a4a08")
    tips = {"zona": ((cx + 238, cy + 150), (1090, 660)), "polar": ((cx + 164, cy - 150), (1090, 120)), "space": ((cx + 212, cy + 6), (1110, 400)), "egg": ((cx - 60, cy + 90), (110, 690))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q69: a young tadpole cut lengthwise ------------------------------------------------------------------
def make_frog_layers(spec) -> Path:
    c = Canvas(1200, 640)
    blue, red, gold = "#7ab0e0", "#e0604a", "#f0c84a"
    body = smooth([(130, 330), (150, 230), (250, 160), (420, 140), (620, 160), (820, 210), (980, 280), (1110, 372), (1100, 420), (960, 396), (820, 400), (680, 450), (480, 490), (290, 476), (170, 420)], True)
    c.solid(body, blue, depth=12, shadow=6, width=4, edge="#1f4a7a")
    mid = [(600 + (x - 600) * 0.955, 322 + (y - 322) * 0.9) for x, y in body]
    c.solid(mid, "#fbe6da", depth=4, width=2.6, edge="#1f4a7a")
    tube = smooth([(178, 300), (200, 236), (290, 204), (440, 184), (620, 200), (820, 246), (970, 310), (1064, 370)])
    c.line(tube, 45, "#1f4a7a")
    c.line(tube, 37, blue)
    c.line(tube, 11, "#eef6fc")
    c.solid(ellipse(208, 268, 45, 39, -50), blue, depth=7, width=3.4, edge="#1f4a7a")
    c.solid(ellipse(208, 268, 21, 15, -50), "#eef6fc", depth=0, width=2, edge="#1f4a7a")
    rod = smooth([(276, 262), (440, 238), (620, 254), (820, 300), (960, 350), (1034, 384)])
    c.line(rod, 34, "#6a1a10")
    c.line(rod, 27, red)
    for k in range(5, len(rod) - 2, 3):
        x, y = rod[k]
        c.line([(x + 3, y - 10), (x - 3, y + 10)], 2.6, "#a5301f")
    c.solid(smooth([(196, 374), (230, 318), (330, 292), (460, 296), (560, 330), (640, 366), (760, 376), (884, 380), (884, 396), (760, 398), (640, 404), (560, 436), (440, 456), (310, 446), (226, 420)], True), gold, depth=22, shadow=2, width=3.4, edge="#7a5208")
    c.solid(smooth([(252, 366), (300, 334), (430, 330), (540, 364), (690, 384), (540, 396), (420, 416), (300, 406)], True), "#fff6d8", depth=5, width=2.4, edge="#b08a2a")
    for k in range(7):
        c.solid(ellipse(300 + 38 * k, 424 + 7 * math.sin(k * 0.6), 13, 10), "#f8e08a", depth=3, width=1.8, edge="#a57a14")
    c.arrow([(180, 578), (78, 578)], 8, INK, 26)
    c.text(236, 578, "head", 28)
    tips = {"tube": ((560, 190), (640, 60)), "rod": ((760, 284), (900, 100)), "gut": ((470, 446), (560, 584)), "skin": ((1092, 386), (1110, 540))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q70: sacs round a chick --------------------------------------------------------------------------------
def make_four_chick_sacs(spec) -> Path:
    c = Canvas(1200, 820)
    egg = smooth([(270, 420), (300, 230), (440, 96), (630, 64), (820, 120), (930, 270), (950, 430), (900, 600), (770, 726), (590, 762), (410, 716), (300, 590)], True)
    c.solid(egg, "#f6ead8", depth=14, shadow=7, width=5, edge="#a58a64")
    c.solid([(610 + (x - 610) * 0.955, 413 + (y - 413) * 0.955) for x, y in egg], "#fdfaf2", depth=0, width=2.4, edge="#c8b08a")
    c.solid([(610 + (x - 610) * 0.905, 413 + (y - 413) * 0.905) for x, y in egg], "#eef4f0", depth=0, width=9, edge="#3f8a6a")
    c.solid(smooth([(640, 420), (724, 356), (820, 330), (876, 400), (880, 500), (822, 610), (742, 640), (706, 560), (690, 476)], True), "#e2d0ee", depth=14, width=7, edge="#8a5ab0")
    for a, b in ((770, 420), (812, 470), (762, 510), (800, 560), (826, 400), (756, 578), (730, 460), (846, 520)):
        c.solid([(a - 7, b - 6), (a + 8, b - 5), (a + 6, b + 7), (a - 8, b + 5)], "#fbf8fd", depth=2, width=1.8, edge="#6a4a8a")
    c.solid(smooth([(584, 416), (500, 440), (380, 474), (352, 560), (410, 652), (530, 698), (640, 672), (680, 580), (650, 480), (610, 430)], True), "#f8cc4a", depth=32, shadow=2, width=6, edge="#a5700a")
    for path in ([(590, 440), (540, 510), (460, 540), (410, 600)], [(600, 440), (600, 540), (560, 620)], [(540, 510), (510, 590), (470, 640)], [(604, 470), (640, 540), (636, 610)]):
        c.line(smooth(path), 5, "#c0392a")
    c.solid(smooth([(430, 330), (410, 230), (500, 150), (630, 136), (730, 190), (742, 290), (680, 372), (620, 416), (572, 416), (490, 390)], True), "#cfe8f8", depth=9, width=7, edge="#2f7ac0")
    tone, line = "#f2b0a0", "#7a2f24"
    c.solid(smooth([(486, 258), (470, 206), (520, 170), (586, 184), (610, 220), (670, 238), (700, 290), (676, 344), (622, 372), (606, 414), (584, 412), (578, 352), (606, 318), (586, 282), (548, 290), (512, 300)], True), tone, depth=18, shadow=2, width=3.4, edge=line)
    c.solid(ellipse(530, 228, 21, 21), "#2a2430", depth=8, width=3, edge="#ffffff")
    c.solid(ellipse(536, 221, 5, 5), "#ffffff", depth=0, width=0.6, edge="#ffffff")
    c.solid([(490, 254), (456, 268), (494, 278)], "#f0b84a", depth=3, width=2.4, edge="#7a4a08")
    c.solid(smooth([(632, 270), (664, 284), (656, 324), (624, 322)], True), mix(tone, "#ffffff", 0.35), depth=5, width=2.4, edge=line)
    for k in range(5):
        c.line([(620 + 15 * k, 234 + 9 * k), (614 + 15 * k, 246 + 9 * k)], 2.6, line)
    tips = {"amnion": ((416, 288), (110, 180)), "allantois": ((856, 452), (1110, 460)), "yolk": ((430, 580), (110, 600)), "chorion": ((838, 206), (1090, 130))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)
