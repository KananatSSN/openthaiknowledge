"""The pituitary, glands close up, insulin at work, a testis and the uterus through a month.

Drawn with the illustration kit from ``otk.sets._support.gland_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, place, rounded, smooth
from .process_pictures import _letters, _panels

NUCLEUS, NUCLEUS_EDGE = "#7a4fa0", "#4a2a70"
NERVE, NERVE_EDGE = "#e8b84a", "#8a6414"


# ---- Q76: the pituitary -----------------------------------------------------
def make_pituitary_lobes(spec) -> Path:
    c = Canvas(1200, 960)
    c.solid(rounded(12, 12, 1188, 948, 30), "#f8f1ee", depth=0, width=2.2, edge="#c3ced9")
    c.solid(smooth([(250, 60), (600, 40), (950, 60), (980, 200), (860, 300), (700, 340), (660, 420), (540, 420), (500, 340), (340, 300), (220, 200)], True), "#f0d3c4", depth=50, shadow=6, width=3.4, edge="#8a5a48")
    c.solid(smooth([(560, 400), (640, 400), (650, 500), (690, 560), (560, 580), (530, 540), (552, 470)], True), "#f0d3c4", depth=16, width=3, edge="#8a5a48")
    c.solid(smooth([(520, 560), (400, 560), (300, 650), (300, 780), (400, 870), (530, 860), (580, 760), (570, 630)], True), "#eaa79a", depth=50, shadow=6, width=3.4, edge="#8a3a34")
    c.solid(smooth([(640, 540), (740, 570), (840, 660), (840, 780), (750, 860), (640, 850), (596, 760), (600, 630)], True), "#f7e0b0", depth=46, shadow=6, width=3.4, edge="#8a6a24")
    # neurons whose fibres run to the back lobe
    for x, y, ex, ey in ((700, 200, 690, 700), (780, 170, 760, 690), (660, 130, 650, 770)):
        path = smooth([(x, y), (x - 40, y + 130), (618 + (x - 700) * 0.12, 420), (626 + (x - 700) * 0.14, 520), (ex, ey)])
        c.line(path, 9, NERVE_EDGE)
        c.line(path, 5, NERVE)
        for s in (-1, 0, 1):
            c.line([(ex, ey), (ex + 16 * s, ey + 22)], 6, NERVE_EDGE)
        c.solid(ellipse(x, y, 27, 25), NERVE, depth=12, shadow=2, width=2.6, edge=NERVE_EDGE)
        c.solid(ellipse(x, y, 11, 10), NUCLEUS, depth=5, width=1.6, edge=NUCLEUS_EDGE)
        for dx, dy in ((-18, 40), (8, 48), (22, 34)):
            c.solid(ellipse(ex + dx, ey + dy, 6, 6), "#2f8f8a", depth=3, width=1.4)
    # short neurons, then vessels to the front lobe
    for x, y in ((420, 190), (500, 130), (510, 230)):
        path = smooth([(x, y), (x + 40, y + 110), (570, 408)])
        c.line(path, 8, NERVE_EDGE)
        c.line(path, 4.4, "#a9c86a")
        c.solid(ellipse(x, y, 24, 22), "#a9c86a", depth=11, shadow=2, width=2.6, edge="#4a6a20")
        c.solid(ellipse(x, y, 10, 9), NUCLEUS, depth=5, width=1.6, edge=NUCLEUS_EDGE)
    for off in (-12, 2, 16):
        vessel = smooth([(566 + off, 410), (560 + off, 480), (536 + off, 560), (470 + 2.4 * off, 640), (440 + 4 * off, 740)])
        c.line(vessel, 12, "#7a1f1c")
        c.tube(vessel, 8, "#d9483f", depth=3)
    for x, y in ((350, 660), (400, 610), (346, 740), (400, 800), (470, 820), (520, 780), (530, 700)):
        c.solid(ellipse(x, y, 21, 19), "#f7cfc6", depth=8, width=2, edge="#8a3a34")
        c.solid(ellipse(x, y, 8, 8), NUCLEUS, depth=3, width=1.4, edge=NUCLEUS_EDGE)
    places = {"hypothalamus": ((706, 190), (1050, 130)), "portal": ((556, 500), (300, 440)), "front_lobe": ((390, 712), (150, 700)), "back_lobe": ((790, 760), (1040, 760))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q77: glands close up ---------------------------------------------------
def make_gland_close_ups(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 200
        if part in ("thyroid", "parathyroid"):
            pipe = [(cx, py + 66), (cx, py + 332)]
            c.line(pipe, 92, "#6f8494")
            c.tube(pipe, 84, "#dbe6ee", depth=26)
            for k in range(8):
                y = py + 42 + 39 * k
                if part == "thyroid":
                    c.solid(rounded(cx - 42, y, cx + 42, y + 21, 9), "#b9ccd9", depth=7, width=2, edge="#6f8494")
                else:                                      # seen from behind, the rings are open
                    for s in (-1, 1):
                        c.solid(rounded(min(cx + s * 20, cx + s * 42), y, max(cx + s * 20, cx + s * 42), y + 21, 8), "#b9ccd9", depth=6, width=2, edge="#6f8494")
            for s in (-1, 1):
                c.solid(smooth([(cx + s * 30, cy + 34), (cx + s * 48, cy - 40), (cx + s * 84, cy - 118), (cx + s * 126, cy - 96), (cx + s * 138, cy + 8), (cx + s * 112, cy + 96), (cx + s * 62, cy + 108)], True), "#c9564a", depth=30, shadow=5, width=3, edge="#6a1f18")
            if part == "thyroid":
                c.solid(smooth([(cx - 48, cy + 22), (cx, cy + 34), (cx + 48, cy + 22), (cx + 48, cy + 72), (cx, cy + 82), (cx - 48, cy + 72)], True), "#c9564a", depth=16, width=2.6, edge="#6a1f18")
            else:
                for s in (-1, 1):
                    for dy in (-50, 56):
                        c.solid(ellipse(cx + s * 92, cy + dy, 21, 17), "#f2c94a", depth=10, shadow=3, width=2.8, edge="#7a5a10")
        elif part == "pineal":
            c.solid(smooth([(cx - 206, cy + 20), (cx - 196, cy - 80), (cx - 110, cy - 150), (cx + 20, cy - 162), (cx + 140, cy - 120), (cx + 208, cy - 30), (cx + 196, cy + 50), (cx + 120, cy + 74), (cx + 60, cy + 60), (cx + 36, cy + 110), (cx + 30, cy + 178), (cx - 14, cy + 178), (cx - 26, cy + 96), (cx - 120, cy + 76)], True), "#f3c9c0", depth=40, shadow=5, width=3.2, edge="#8a4a48")
            for pts in ([(-170, -20), (-130, -70), (-150, -100)], [(-90, -100), (-70, -140), (-20, -120)], [(30, -110), (60, -140), (100, -110)], [(140, -60), (170, -30), (150, 10)]):
                c.line(smooth([(cx + x, cy + y) for x, y in pts]), 5, "#c98a84")
            c.solid(smooth([(cx - 110, cy + 6), (cx - 60, cy - 52), (cx + 30, cy - 58), (cx + 82, cy - 8), (cx + 60, cy + 2), (cx + 20, cy - 26), (cx - 50, cy - 22), (cx - 90, cy + 20)], True), "#fbeee8", depth=8, width=2.4, edge="#8a4a48")
            c.solid(ellipse(cx - 12, cy + 12, 44, 27), "#e0a094", depth=14, width=2.4, edge="#8a4a48")
            c.solid(ellipse(cx + 126, cy + 74, 60, 40), "#e8b0a4", depth=20, width=2.8, edge="#8a4a48")
            for k in range(5):
                c.line(smooth([(cx + 84, cy + 76), (cx + 120, cy + 52 + 11 * k), (cx + 166, cy + 50 + 12 * k)]), 2.4, "#a5605a")
            c.solid(place(smooth([(-20, 0), (-8, -11), (14, -7), (22, 0), (14, 7), (-8, 11)], True), cx + 56, cy + 24, 24), "#f2c94a", depth=8, shadow=3, width=2.8, edge="#7a5a10")
        else:
            c.solid(smooth([(cx - 60, cy - 60), (cx + 20, cy - 96), (cx + 92, cy - 56), (cx + 104, cy + 40), (cx + 66, cy + 150), (cx - 10, cy + 172), (cx - 66, cy + 126), (cx - 42, cy + 70), (cx - 30, cy + 36), (cx - 66, cy + 4)], True), "#a5483a", depth=50, shadow=6, width=3.4, edge="#4f1a12")
            tube = smooth([(cx - 44, cy + 52), (cx - 100, cy + 72), (cx - 118, cy + 176)])
            c.line(tube, 21, "#8a7a3a")
            c.tube(tube, 15, "#f0dc9a", depth=5)
            for dy, colour in ((8, "#3f6fc0"), (28, "#d9483f")):
                c.line([(cx - 48, cy + dy), (cx - 190, cy + dy - 8)], 20, INK)
                c.line([(cx - 48, cy + dy), (cx - 190, cy + dy - 8)], 15, colour)
            c.solid(smooth([(cx - 58, cy - 62), (cx - 30, cy - 124), (cx + 26, cy - 160), (cx + 74, cy - 118), (cx + 88, cy - 64), (cx + 20, cy - 100)], True), "#f2c94a", depth=20, shadow=4, width=3, edge="#7a5a10")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q78: insulin at work ---------------------------------------------------
def make_insulin_states(spec) -> Path:
    from otk.sets._support.gland_diagrams import INSULIN
    c = Canvas(1200, 885)
    corners = _panels(c)

    def sugar(x, y, r=12):
        c.solid([(x + r * math.cos(math.pi * k / 3), y + r * math.sin(math.pi * k / 3)) for k in range(6)], "#f0a030", depth=5, shadow=1, width=1.8)

    def hormone(x, y):
        c.solid([(x, y - 13), (x + 12, y + 8), (x - 12, y + 8)], "#5f9a4a", depth=5, shadow=1, width=1.8)
    for part, (px, py) in zip(spec.parts, corners):
        insulin, gates, left = INSULIN[part]
        c.solid(rounded(px + 64, py + 26, px + 560, py + 160, 24), "#f7cdc6", depth=18, shadow=3, width=2.8, edge="#a5403a")
        c.solid(rounded(px + 64, py + 226, px + 560, py + 376, 30), "#f3e2ec", depth=24, shadow=3, width=3, edge="#7a4a6a")
        for k in range(left):
            col, row = k % 7, k // 7
            wide = left if left < 7 else 7
            x = px + 106 + (420 / max(1, wide - 1)) * col if left < 7 else px + 104 + 68 * col + (20 if row else 0)
            sugar(x, py + (60 if left >= 7 and row == 0 else 100 if left >= 7 else 74 + (14 if col % 2 else -8)))
        for k in range(3):                                 # receptors, each with its gate
            x = px + 126 + 160 * k
            bound = insulin >= 3
            c.solid([(x - 17, py + 244), (x - 17, py + 204), (x, py + 220), (x + 17, py + 204), (x + 17, py + 244)], "#4f8fd0", depth=8, width=2.4)
            if bound:
                hormone(x, py + 204)
            gx = x + 74
            is_open = k < gates
            for s in (-1, 1):
                w = 13 if is_open else 7
                c.solid(rounded(min(gx + s * w, gx + s * (w + 13)), py + 206, max(gx + s * w, gx + s * (w + 13)), py + 248, 6), "#a58ad0", depth=7, width=2.2)
            if is_open:
                c.arrow([(gx, py + 172), (gx, py + 280)], 6, INK, 18)
            else:
                c.solid(rounded(gx - 8, py + 218, gx + 8, py + 236, 4), "#6a4a98", depth=4, width=1.8)
        extra = insulin - 3 if insulin >= 3 else insulin
        for k in range(extra):
            hormone(px + 170 + 150 * k, py + 138)
        for k in range(3 * gates):
            sugar(px + 128 + 47 * k, py + 316 + (14 if k % 2 else -8))
    for x, draw, words, gap in ((230, hormone, "insulin", 72), (470, sugar, "glucose", 78)):
        draw(x, 857)
        c.text(x + gap, 857, words, 27)
    c.solid([(713, 876), (713, 838), (730, 852), (747, 838), (747, 876)], "#4f8fd0", depth=8, width=2.4)
    c.text(828, 857, "receptor", 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q79: a testis cut across -----------------------------------------------
def make_testis_layers(spec) -> Path:
    c = Canvas(1200, 900)
    c.solid(rounded(12, 12, 1188, 888, 30), "#f7e6dc", depth=0, width=2.2, edge="#c3ced9")

    def sperm(x, y, turn, size=1.0):
        c.line(smooth(place([(0, 0), (22, 5), (44, -5), (66, 4)], x, y, turn, size)), 3.4 * size, "#4a5a7a")
        c.solid(place(ellipse(-8, 0, 11, 7), x, y, turn, size), "#4a5a8a", depth=4, width=1.6)

    def cell(x, y, r, colour, core):
        c.solid(ellipse(x, y, r, r * 0.95), colour, depth=r * 0.35, width=2, edge="#8a5a6a")
        c.solid(ellipse(x, y, r * core, r * core), NUCLEUS, depth=r * 0.2, width=1.6, edge=NUCLEUS_EDGE)

    def tubule(cx, cy, r, full):
        c.solid(ellipse(cx, cy, r, r), "#c98a94", depth=0, shadow=5, width=3.4, edge="#7a3a48")
        c.solid(ellipse(cx, cy, r - 10, r - 10), "#fbeef0", depth=0, width=2, edge="#7a3a48")
        rings = ((r - 36, 21, "#f3c0cc", 0.56), (r - 84, 25, "#eaa9c4", 0.6), (r - 130, 16, "#dcb0e0", 0.55)) if full else ((r - 30, 17, "#f3c0cc", 0.56), (r - 66, 18, "#eaa9c4", 0.6))
        for q, size, colour, core in rings:
            n = int(2 * math.pi * q / (2 * size + 5))
            for k in range(n):
                a = 2 * math.pi * k / n
                cell(cx + q * math.cos(a), cy + q * math.sin(a), size, colour, core)
        if full:                                           # Sertoli cells reach from wall to middle
            for a in (20, 112, 200, 292):
                t = math.radians(a)
                shape = place([(r - 14, -27), (r - 14, 27), (r - 80, 14), (r - 130, 19), (r - 158, 0), (r - 130, -19), (r - 80, -14)], cx, cy, a)
                c.solid(smooth(shape, True), "#a9d6b8", depth=12, width=2.4, edge="#3f7a54")
                c.solid(ellipse(cx + (r - 42) * math.cos(t), cy + (r - 42) * math.sin(t), 14, 12), "#3f7a54", depth=5, width=1.8)
            for k in range(13):
                a = 360 * k / 13 + 6
                sperm(cx + (r - 168) * math.cos(math.radians(a)), cy + (r - 168) * math.sin(math.radians(a)), a + 180, 0.92)
        else:
            for k in range(7):
                a = 360 * k / 7
                sperm(cx + (r - 92) * math.cos(math.radians(a)), cy + (r - 92) * math.sin(math.radians(a)), a + 180, 0.6)
    tubule(560, 470, 318, True)
    tubule(1010, 190, 146, False)
    tubule(1010, 740, 132, False)
    for x, y in ((912, 420), (952, 452), (912, 482), (962, 510), (1000, 472), (1044, 432), (1046, 505), (1004, 550)):
        c.solid(ellipse(x, y, 25, 23), "#f7c95a", depth=11, width=2.4, edge="#8a5a10")
        c.solid(ellipse(x, y, 11, 10), NUCLEUS, depth=4, width=1.6, edge=NUCLEUS_EDGE)
    vessel = ellipse(1116, 468, 36, 32)
    c.solid(vessel, "#d9483f", depth=12, width=3, edge="#7a1f1c")
    places = {"sperm": ((527, 352), (250, 96)), "spermatocyte": ((560 + 234 * math.cos(math.radians(158)), 470 + 234 * math.sin(math.radians(158))), (110, 700)), "sertoli": ((560 + 240 * math.cos(math.radians(200)), 470 + 240 * math.sin(math.radians(200))), (110, 330)), "leydig": ((960, 520), (830, 830))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q80: the uterus through a month ----------------------------------------
def make_uterus_month(spec) -> Path:
    c = Canvas(1240, 860)
    c.solid(rounded(12, 12, 1228, 848, 30), "#fbf4f2", depth=0, width=2.2, edge="#c3ced9")
    x0, x1, base = 90, 1190, 700

    def at(day):
        return x0 + (x1 - x0) * day / 28
    # the ovary above: follicle grows, bursts, turns yellow, fades
    for day, r in ((2, 19), (5, 26), (8, 34), (11, 46)):
        x = at(day)
        c.solid(ellipse(x, 170, r, r), "#f3b8c4", depth=r * 0.4, shadow=3, width=2.8, edge="#8a4a5a")
        c.solid(ellipse(x, 170, r * 0.62, r * 0.62), "#fdf0f3", depth=3, width=1.8, edge="#8a4a5a")
        c.solid(ellipse(x + r * 0.26, 170 + r * 0.2, max(6, r * 0.24), max(6, r * 0.24)), "#e0a02e", depth=4, width=1.6)
    x = at(14)
    c.solid(smooth([(x - 44, 176), (x - 34, 138), (x - 8, 130), (x - 4, 156), (x + 14, 152), (x + 12, 126), (x + 38, 140), (x + 44, 180), (x + 22, 212), (x - 22, 212)], True), "#f3b8c4", depth=14, shadow=3, width=2.8, edge="#8a4a5a")
    c.solid(ellipse(x + 10, 92, 14, 14), "#e0a02e", depth=7, shadow=2, width=2.2)
    c.arrow([(x + 5, 142), (x + 8, 114)], 5, INK, 14)
    for day, r, colour in ((17.5, 40, "#f7d86a"), (21, 52, "#f2c93a"), (24.6, 38, "#e8cf7a"), (27, 24, "#ddd6c0")):
        X = at(day)
        c.solid(smooth([(X + r * (1 + 0.09 * math.cos(6 * a)) * math.cos(a), 170 + r * (1 + 0.09 * math.cos(6 * a)) * math.sin(a)) for a in (2 * math.pi * k / 24 for k in range(24))], True), colour, depth=r * 0.4, shadow=3, width=2.8, edge="#8a6a14")

    def height(day):
        """Thickness of the lining on a day."""
        marks = ((0, 226), (2, 160), (4, 74), (5, 60), (9, 110), (14, 176), (18, 220), (22, 250), (26, 252), (28, 236))
        for (a, p), (b, q) in zip(marks, marks[1:]):
            if a <= day <= b:
                return p + (q - p) * (day - a) / (b - a)
        return marks[-1][1]
    top = [(at(28 * k / 140), base - height(28 * k / 140) - 3 * math.sin(k * 0.8)) for k in range(141)]
    c.solid(top + [(x1, base), (x0, base)], "#f0a9a4", depth=22, shadow=3, width=3, edge="#8a3a3a")
    c.solid(rounded(x0, base, x1, base + 54, 6), "#c96a60", depth=12, width=3, edge="#6a241e")
    for day in (3.4, 5.6, 7.6, 9.6, 11.6, 13.4, 15.4, 17.4, 19.4, 21.4, 23.4, 25.4, 27):
        h, x = height(day), at(day)
        wave = 0 if day < 13 else min(13, 3 + 1.4 * (day - 13))
        line = [(x + wave * math.sin(j * 1.25), base - 8 - (h - 16) * j / 14) for j in range(15)]
        c.line(smooth(line), 15 if day > 14 else 11, "#8a3a3a")
        c.line(smooth(line), 10 if day > 14 else 6.4, "#fbdcd8")
        spiral = [(x + 30 + (4 if day > 14 else 1.5) * math.sin(j * 2.1), base - (h - 26) * j / 16) for j in range(17)]
        if day < 26.6:
            c.line(spiral, 4.4, "#c0201c")
    for k in range(30):                                    # tissue and blood lost in the first days
        day = 0.2 + 3.6 * ((k * 0.7549) % 1)
        y = base - height(day) - 12 - 66 * ((k * k * 0.371) % 1)
        c.solid(ellipse(at(day), y, 5 + 3 * (k % 3), 5 + 2 * (k % 3)), "#c0302a" if k % 2 else "#e58a84", depth=3, width=1.2)
    for day in (0, 7, 14, 21, 28):
        c.line([(at(day), base + 62), (at(day), base + 78)], 3.4, INK)
        c.text(at(day), base + 102, str(day), 27)
    c.text((x0 + x1) / 2 + 80, base + 102, "day", 25, "#4a5a69", italic=True)
    ys = 316
    places = {"shedding": at(1.5), "rebuilding": at(8), "ovulation": at(14), "luteal": at(21.6)}
    for i, part in enumerate(spec.parts):
        X = places[part]
        c.arrow([(X, ys + 32), (X, ys + 74)], 6, INK, 20)
        c.badge(X, ys, str(i + 1))
    return c.save(spec.asset_id)
