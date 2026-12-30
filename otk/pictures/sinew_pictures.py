"""Adaptation, fossils in rock, a muscle on its bone, what nerves drive, and long exercise.

Drawn with the illustration kit from ``otk.sets._support.sinew_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.sinew_diagrams import HOURS

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

SKIN, SKIN_EDGE = "#f0c4a0", "#8a5a3a"


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q91: inherited fit or trained body --------------------------------------------------------
def make_adapted_or_not(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f8f4")
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 318
        if part == "moth":
            c.solid(rounded(px + 92, py + 24, px + 544, py + 372, 16), "#a89c88", depth=14, shadow=4, width=3.2, edge="#4a4234")
            for k in range(13):
                x = px + 112 + 34 * k
                c.line(smooth([(x, py + 34), (x + 9, py + 130), (x - 7, py + 240), (x + 4, py + 362)]), 4.4, "#7a6e5a")
            for a, b, r in ((130, 90, 22), (510, 130, 26), (150, 316, 24), (490, 320, 19)):
                c.solid(blob(px + a, py + b, r, r * 0.7, 0.2, a), "#c8ccb0", depth=2, width=1.4, edge="#8a9078")
            for s in (-1, 1):
                c.solid(smooth([(cx + 6 * s, py + 190), (cx + 60 * s, py + 230), (cx + 96 * s, py + 286), (cx + 54 * s, py + 306), (cx + 8 * s, py + 268)], True), "#a0947e", depth=7, shadow=1, width=2.4, edge="#5a5040")
                c.solid(smooth([(cx + 6 * s, py + 146), (cx + 82 * s, py + 146), (cx + 150 * s, py + 196), (cx + 128 * s, py + 242), (cx + 60 * s, py + 232), (cx + 8 * s, py + 204)], True), "#b4a890", depth=9, shadow=1, width=2.4, edge="#5a5040")
                for d in (34, 66, 98):
                    c.line(smooth([(cx + s * d, py + 152 + d * 0.16), (cx + s * (d + 7), py + 186), (cx + s * (d - 2), py + 222)]), 4, "#7a6e5a")
                c.line(smooth([(cx + 5 * s, py + 132), (cx + 22 * s, py + 110), (cx + 44 * s, py + 104)]), 3.4, "#5a5040")
            c.solid(smooth([(cx, py + 124), (cx + 14, py + 150), (cx + 12, py + 236), (cx, py + 272), (cx - 12, py + 236), (cx - 14, py + 150)], True), "#8a7e68", depth=7, width=2.6, edge="#4a4234")
        elif part == "germs":
            cy = py + 204
            c.solid(ellipse(cx, cy, 168, 164), "#e8eef4", depth=10, shadow=5, width=3.4, edge="#5a7286")
            c.solid(ellipse(cx, cy, 150, 146), "#f2e2a8", depth=5, width=2.4, edge="#a58a3a")
            for k in range(70):
                t, r = k * 2.4, 16.6 * math.sqrt(k + 0.4)
                x, y = cx + r * math.cos(t), cy + r * math.sin(t)
                if math.hypot(x - cx + 62, y - cy + 20) < 58:
                    continue
                c.solid(ellipse(x, y, 8, 8), "#d9843a", depth=3, width=1.6, edge="#7a3a08")
            for x, y, name in ((-62, -20, "1"), (66, 30, "2")):
                c.solid(ellipse(cx + x, cy + y, 22, 22), "#ffffff", depth=4, shadow=2, width=2.6, edge="#5a6672")
                c.text(cx + x, cy + y, name, 23)
        elif part == "finch":
            for x, tone, thick, long in ((190, "#6a5a48", 25, 42), (446, "#7a8a4a", 9, 66)):
                hx, hy = px + x, py + 176
                edge = _dark(tone)
                c.solid(smooth([(hx - 78, py + 362), (hx - 84, hy + 76), (hx - 62, hy - 34), (hx, hy - 66), (hx + 44, hy - 36), (hx + 50, hy + 12), (hx + 40, hy + 66), (hx + 62, py + 362)], True), tone, depth=22, shadow=4, width=3.2, edge=edge)
                c.solid(smooth([(hx + 32, hy - 30 + (0 if thick > 20 else 14)), (hx + 48 + long * 0.55, hy - thick * 0.6), (hx + 48 + long, hy + 8), (hx + 40, hy - 2)], True, 7), "#4a4238", depth=5, width=2.4, edge="#1a1610")
                c.solid(smooth([(hx + 40, hy - 1), (hx + 48 + long, hy + 8), (hx + 46 + long * 0.5, hy + 6 + thick * 0.6), (hx + 38, hy + 4 + thick * 0.8)], True, 7), "#5a5044", depth=4, width=2.4, edge="#1a1610")
                c.solid(ellipse(hx + 12, hy - 24, 9, 9), "#0f0a06", depth=2, width=2, edge="#f0e8d8")
                for a, b in ((-40, 40), (-20, 66), (6, 52), (-46, 90), (-10, 104), (20, 92)):
                    c.line([(hx + a, hy + b), (hx + a + 4, hy + b + 12)], 4, mix(tone, "#ffffff", 0.35))
            for a, b in ((276, 326), (304, 336), (288, 304)):
                c.solid(ellipse(px + a, py + b, 14, 12), "#c89a5a", depth=6, shadow=1, width=2.4, edge="#5a3a10")
            c.line(smooth([(px + 520, py + 330), (px + 534, py + 316), (px + 546, py + 332), (px + 562, py + 318)]), 12, "#6a8a2a")
            c.line(smooth([(px + 520, py + 330), (px + 534, py + 316), (px + 546, py + 332), (px + 562, py + 318)]), 7, "#b8d86a")
        else:
            upper = [(px + 88, py + 368), (px + 92, py + 256), (px + 180, py + 206), (px + 282, py + 196), (px + 366, py + 242), (px + 414, py + 254)]
            arm = [*smooth(upper), *smooth([(px + 426, py + 190), (px + 416, py + 118), (px + 420, py + 86), (px + 476, py + 82), (px + 492, py + 130), (px + 508, py + 230), (px + 492, py + 306), (px + 430, py + 336), (px + 330, py + 338), (px + 230, py + 368)])]
            c.solid(arm, SKIN, depth=26, shadow=5, width=3.4, edge=SKIN_EDGE)
            c.line(smooth([(px + 196, py + 262), (px + 278, py + 222), (px + 354, py + 258)]), 3.4, "#c08a62")
            c.line(smooth([(px + 250, py + 338), (px + 330, py + 312), (px + 404, py + 306)]), 3.4, "#c08a62")
            c.line([(px + 372, py + 70), (px + 530, py + 70)], 15, "#3a4450")
            for x in (366, 536):
                c.solid(rounded(px + x - 20, py + 26, px + x + 20, py + 114, 8), "#5a6a7a", depth=10, shadow=3, width=3, edge="#1f2a34")
            c.solid(rounded(px + 408, py + 48, px + 494, py + 102, 22), SKIN, depth=12, shadow=2, width=3.2, edge=SKIN_EDGE)
            for x in (430, 451, 472):
                c.line([(px + x, py + 52), (px + x, py + 82)], 3, "#b07a52")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q92: fossils in layers of rock ------------------------------------------------------------------
def make_rock_layers(spec) -> Path:
    c = Canvas(1200, 820)
    left = 210
    waves = [[(left + 65 * k, y + 9 * math.sin(k * 0.9 + p)) for k in range(13)] for y, p in ((92, 0.4), (250, 1.7), (412, 0.2), (572, 2.4), (738, 1.0))]
    tones = ("#d8bc8a", "#c09a6a", "#a8a08c", "#7a8290")
    for k, tone in enumerate(tones):
        c.solid([*smooth(waves[k]), *reversed(smooth(waves[k + 1]))], tone, depth=10, shadow=4 if k == 3 else 0, width=3.4, edge=_dark(tone))
        for j in range(26):
            x, y = left + 24 + (j * 137) % 736, 118 + 161 * k + (j * 53) % 108
            c.line([(x, y), (x + 13, y + (2 if j % 2 else -2))], 2.4, mix(tone, "#1c2430", 0.25))
    for k in range(24):
        x = left + 14 + 33 * k
        y = 92 + 9 * math.sin((x - left) / 65 * 0.9 + 0.4)
        c.line(smooth([(x, y), (x + 3, y - 16), (x + 10, y - 25)]), 4.4, "#5a9a3a")
    pale, line = "#f6ecd6", "#5a4a30"
    x, y = 600, 172                                          # mammoth: skull with two long curled tusks
    c.solid(smooth([(x - 104, y - 24), (x - 62, y - 62), (x, y - 58), (x + 26, y - 18), (x + 12, y + 28), (x - 40, y + 44), (x - 92, y + 24)], True), pale, depth=15, shadow=2, width=3, edge=line)
    c.solid(ellipse(x - 14, y - 14, 14, 12), "#6a5638", depth=0, width=2.4, edge=line)
    for d in (0, 17):
        tusk = smooth([(x + 8, y + 18 + d), (x + 90, y + 46 + d * 0.5), (x + 160, y + 14 + d * 0.4), (x + 164, y - 40 + d * 0.4)])
        c.line(tusk, 15, line)
        c.line(tusk, 9.4, pale)
    x, y = 590, 332                                          # dinosaur: long neck, ribs and tail
    c.line(smooth([(x - 178, y - 38), (x - 128, y - 36), (x - 82, y + 6), (x, y - 16), (x + 90, y + 6), (x + 210, y + 36)]), 13, line)
    c.line(smooth([(x - 178, y - 38), (x - 128, y - 36), (x - 82, y + 6), (x, y - 16), (x + 90, y + 6), (x + 210, y + 36)]), 8, pale)
    c.solid(smooth([(x - 172, y - 52), (x - 214, y - 44), (x - 232, y - 30), (x - 196, y - 26), (x - 170, y - 28)], True), pale, depth=5, width=2.8, edge=line)
    c.solid(ellipse(x - 190, y - 41, 4, 4), "#6a5638", depth=0, width=1)
    for k in range(6):
        c.line(smooth([(x - 52 + 20 * k, y - 10), (x - 64 + 20 * k, y + 14), (x - 50 + 20 * k, y + 34)]), 5, pale)
    for a in (-62, 58):
        for s in (0, 23):
            c.line([(x + a + s, y), (x + a + s - 12, y + 34), (x + a + s + 2, y + 62)], 10, line)
            c.line([(x + a + s, y), (x + a + s - 12, y + 34), (x + a + s + 2, y + 62)], 6, pale)
    x, y = 610, 494                                          # fish: skull, backbone and rays
    c.line([(x - 90, y), (x + 128, y)], 7, pale)
    for k in range(11):
        t = 1 - abs(k - 3.4) / 9
        c.line([(x - 66 + 17 * k, y), (x - 54 + 17 * k, y - 39 * t)], 4.4, pale)
        c.line([(x - 66 + 17 * k, y), (x - 54 + 17 * k, y + 39 * t)], 4.4, pale)
    c.solid(smooth([(x - 158, y + 2), (x - 116, y - 37), (x - 82, y - 33), (x - 74, y + 2), (x - 82, y + 35), (x - 116, y + 37)], True), pale, depth=8, width=2.8, edge=line)
    c.solid(ellipse(x - 116, y - 9, 8, 8), "#6a5638", depth=0, width=2, edge=line)
    c.solid([(x + 124, y), (x + 176, y - 41), (x + 158, y), (x + 176, y + 41)], pale, depth=5, width=2.8, edge=line)
    x, y = 600, 656                                          # trilobite: head shield, rings and tail
    c.solid(place(smooth([(-96, 0), (-78, -46), (-20, -56), (56, -44), (104, 0), (56, 44), (-20, 56), (-78, 46)], True), x, y), pale, depth=14, shadow=2, width=3, edge=line)
    c.line(smooth([(x - 40, y - 55), (x - 26, y), (x - 40, y + 55)]), 4, line)
    for k in range(8):
        d = x - 12 + 14 * k
        tall = 52 - 4.4 * k
        c.line(smooth([(d, y - tall), (d + 7, y), (d, y + tall)]), 3, line)
    for s in (-1, 1):
        c.line(smooth([(x - 90, y + 13 * s), (x, y + 17 * s), (x + 96, y + 4 * s)]), 3.4, line)
        c.solid(ellipse(x - 58, y + 30 * s, 9, 6), "#6a5638", depth=0, width=2, edge=line)
    tips = {"mammoth": ((740, 206), (1110, 150)), "dinosaur": ((660, 326), (1110, 340)), "fish": ((700, 494), (1110, 500)), "trilobite": ((662, 668), (1110, 670))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    c.arrow([(116, 700), (116, 130)], 7, INK, 25)
    c.text(108, 92, "younger", 27)
    c.text(108, 738, "older", 27)
    return c.save(spec.asset_id)


# ---- Q93: muscle, tendon and bone -------------------------------------------------------------------------
def make_muscle_tendon_bone(spec) -> Path:
    c = Canvas(1200, 800)
    red, pale, bone = "#d9605a", "#f4e8dc", "#f2e6cc"
    c.solid([*smooth([(60, 700), (200, 636), (520, 560), (840, 482), (1140, 396)]), (1140, 520), *smooth([(1140, 520), (840, 600), (520, 676), (300, 726), (60, 750)])[1:]], bone, depth=24, shadow=7, width=4, edge="#8a6f42")
    for a, b in ((300, 676), (520, 622), (760, 566), (980, 506)):
        c.line(smooth([(a, b), (a + 60, b - 12), (a + 120, b - 30)]), 3, "#d0b98a")
    belly = [(214, 606), (330, 500), (520, 372), (700, 268), (840, 218), (930, 300), (960, 420), (840, 478), (640, 524), (440, 578), (290, 628)]
    c.solid(smooth(belly, True), red, depth=30, shadow=6, width=4, edge="#6a1f1a")
    for k in range(9):
        s = k / 8
        c.line(smooth([(300 + 20 * s, 540 + 66 * s), (540 + 10 * s, 378 + 158 * s), (850 + 60 * s, 232 + 214 * s)]), 4, "#b04440")
    c.solid(smooth([(98, 698), (128, 642), (210, 580), (300, 516), (352, 494), (330, 560), (350, 610), (262, 648), (180, 686), (124, 716)], True), pale, depth=15, shadow=2, width=3.6, edge="#9a8468")
    for k in range(6):
        s = k / 5
        c.line(smooth([(122 + 12 * s, 676 + 30 * s), (214 + 18 * s, 598 + 58 * s), (322 + 10 * s, 520 + 80 * s)]), 3, "#cbb698")
    ends = [(842, 262, 62), (912, 330, 60), (928, 416, 54), (832, 374, 58)]
    for x, y, r in ends:
        c.solid(ellipse(x, y, r, r * 1.04), "#f0b0a8", depth=9, shadow=2, width=3.6, edge="#6a1f1a")
        for k in range(17):
            t, q = k * 2.4, r * 0.205 * math.sqrt(k)
            c.solid(ellipse(x + q * math.cos(t), y + q * math.sin(t), r * 0.16, r * 0.16), "#d9605a", depth=2, width=1.6, edge="#8a2f2a")
    fan = [(838, 208), (984, 116), (1012, 162), (878, 262)]
    c.solid(fan, red, depth=13, shadow=2, width=3.2, edge="#6a1f1a")
    for k in range(3):
        c.line([(850 + 11 * k, 214 + 15 * k), (988 + 7 * k, 126 + 12 * k)], 2.8, "#b04440")
    c.solid(ellipse(998, 139, 26, 28, -30), "#f0b0a8", depth=6, width=3, edge="#6a1f1a")
    for a, b in ((-8, -10), (8, -5), (-4, 8), (10, 10)):
        c.solid(ellipse(998 + a, 139 + b, 5.4, 5.4), "#d9605a", depth=1, width=1.4, edge="#8a2f2a")
    single = smooth([(1000, 134), (1050, 104), (1100, 84)])
    c.line(single, 19, "#6a1f1a")
    c.line(single, 13, "#e88078")
    for k in range(3, len(single) - 1, 3):
        x, y = single[k]
        c.line([(x - 3, y - 7), (x + 3, y + 7)], 2.4, "#8a2f2a")
    tips = {"fibre": ((1076, 94), (1130, 220)), "bundle": ((900, 338), (1110, 330)), "tendon": ((212, 634), (110, 480)), "bone": ((700, 604), (900, 700))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q94: what each nerve drives ------------------------------------------------------------------------------
def make_what_each_nerve_moves(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8f8fb")
    gold, violet = "#e8a82a", "#7a5ac0"
    for part, (px, py) in zip(spec.parts, corners):
        tone = gold if part == "arm" else violet
        c.solid(ellipse(px + 126, py + 204, 50, 66), "#f0e2ea", depth=9, shadow=3, width=3, edge="#6a4a6a")
        for s in (-1, 1):
            c.solid(smooth([(px + 126 + 7 * s, py + 204), (px + 126 + 17 * s, py + 164), (px + 126 + 32 * s, py + 176), (px + 126 + 21 * s, py + 206), (px + 126 + 30 * s, py + 238), (px + 126 + 12 * s, py + 236)], True), "#a88ab0", depth=3, width=1.8, edge="#5a3a6a")

        def nerve(pts):
            c.line(smooth(pts), 13, _dark(tone))
            c.line(smooth(pts), 7.6, tone)
        if part == "arm":
            nerve([(px + 150, py + 232), (px + 220, py + 250), (px + 280, py + 214), (px + 336, py + 206)])
        else:
            nerve([(px + 150, py + 232), (px + 200, py + 250), (px + 244, py + 220)])
            c.solid(ellipse(px + 252, py + 214, 22, 22), mix(violet, "#ffffff", 0.35), depth=8, shadow=2, width=3, edge=_dark(violet))
            nerve([(px + 272, py + 208), (px + 306, py + 190), (px + (372 if part == "gland" else 344), py + 204)])
        x, y = px + 448, py + 206
        if part == "arm":
            for k in range(4):
                yy = y - 84 + 56 * k
                c.solid(rounded(x - 106, yy - 23, x + 112, yy + 23, 20), "#e0706a", depth=11, shadow=2, width=3, edge="#6a1f1a")
                for j in range(14):
                    c.line([(x - 90 + 14.4 * j, yy - 19), (x - 90 + 14.4 * j, yy + 19)], 3, "#a53f3a")
                for j in (0, 1, 2):
                    c.solid(ellipse(x - 58 + 62 * j, yy + 17, 11, 5), "#7a4ac0", depth=2, width=1.6, edge="#2f1a6a")
        elif part == "heart":
            c.solid(smooth([(x - 8, y - 78), (x + 38, y - 104), (x + 92, y - 70), (x + 94, y - 4), (x + 44, y + 74), (x - 4, y + 124), (x - 62, y + 64), (x - 96, y - 8), (x - 84, y - 72), (x - 42, y - 98)], True), "#d9484a", depth=27, shadow=5, width=3.6, edge="#5a1218")
            for a, b, d, e in ((-20, -88, -28, -138), (22, -94, 34, -146)):
                c.line([(x + a, y + b), (x + d, y + e)], 29, "#5a1218")
                c.line([(x + a, y + b), (x + d, y + e)], 21, "#e88a80" if a < 0 else "#6a8ad0")
            c.line(smooth([(x + 8, y - 70), (x + 22, y - 10), (x - 2, y + 40), (x + 6, y + 88)]), 5.4, "#f6c0b0")
            c.line(smooth([(x + 20, y - 12), (x + 52, y + 8), (x + 58, y + 34)]), 4, "#f6c0b0")
        elif part == "gut":
            coil = smooth([(x - 104, y - 88), (x + 58, y - 96), (x + 92, y - 58), (x + 56, y - 24), (x - 62, y - 26), (x - 94, y + 14), (x - 58, y + 46), (x + 60, y + 44), (x + 92, y + 82), (x + 54, y + 118), (x - 104, y + 112)])
            c.line(coil, 53, "#8a4a3a")
            c.line(coil, 45, "#f0b098")
            c.line(coil, 12, "#fbdccc")
        else:
            for a in range(0, 360, 45):
                t = math.radians(a)
                c.solid(place(smooth([(28, -13), (76, -31), (88, 0), (76, 31), (28, 13)], True), x + 8, y - 26, a), "#f0c8a0", depth=9, shadow=1, width=2.6, edge="#8a5a2a")
                c.solid(ellipse(x + 8 + 68 * math.cos(t), y - 26 + 68 * math.sin(t), 9, 9), "#8f6ad0", depth=2, width=1.6, edge="#3a1f6a")
            c.solid(ellipse(x + 8, y - 26, 30, 30), "#cfe8f8", depth=5, width=2.6, edge="#3f7fa0")
            c.solid([(x - 6, y + 30), (x + 22, y + 30), (x + 20, y + 132), (x - 4, y + 132)], "#cfe8f8", depth=5, width=2.8, edge="#3f7fa0")
            for b in (150, 170):
                c.solid(ellipse(x + 8, y + b, 6, 8), "#7ab8e0", depth=2, width=1.8, edge="#1f5a8a")
    for x, tone, name, at in ((120, gold, "one nerve cell, no relay", 372), (650, violet, "relay on the way", 852)):
        c.line([(x, 857), (x + 66, 857)], 13, _dark(tone))
        c.line([(x, 857), (x + 66, 857)], 7.6, tone)
        if tone == violet:
            c.solid(ellipse(x + 33, 857, 14, 14), mix(violet, "#ffffff", 0.35), depth=4, width=2.6, edge=_dark(violet))
        c.text(at, 857, name, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q95: blood sugar and glucagon over two hours ------------------------------------------------------------------
def make_sugar_and_glucagon(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfcfa")
    orange, blue = "#d9782a", "#2f6ac0"
    for part, (px, py) in zip(spec.parts, corners):
        left, right, base = px + 104, px + 548, py + 330
        for level in (0.25, 0.5, 0.75, 1):
            c.line([(left, base - 270 * level), (right, base - 270 * level)], 1.6, "#e2e6e0")
        for way, tone, start in zip(HOURS[part], (orange, blue), (0.58, 0.40)):
            aim = {"up": 0.34, "down": -0.26, "level": 0.0}[way]
            pts = [(left + (right - left - 14) * k / 60, base - 270 * (start + aim * (1 - math.exp(-max(k - 8, 0) / 17)) + 0.006 * math.sin(k * 0.9))) for k in range(61)]
            c.line(pts, 7, tone)
        for k in range(5):
            x = left + (right - left - 14) * k / 4
            c.line([(x, base), (x, base + 9)], 3, INK)
            c.text(x, base + 30, ("0", "", "1", "", "2")[k], 23)
        c.arrow([(left, base + 2), (left, py + 40)], 4, INK, 16)
        c.line([(left - 2, base), (right, base)], 4, INK)
    for x, tone, name, at in ((90, orange, "blood sugar", 258), (450, blue, "glucagon", 602)):
        c.line([(x, 857), (x + 66, 857)], 7, tone)
        c.text(at, 857, name, 25)
    c.text(960, 857, "across: time in hours", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
