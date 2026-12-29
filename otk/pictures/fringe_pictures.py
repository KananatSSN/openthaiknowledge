"""Prokaryotes, protists that look like moulds, and four ways of life among fungi.

Drawn with the illustration kit from ``otk.sets._support.fringe_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _rod(c: Canvas, x: float, y: float, half: float, r: float, turn: float, colour: str) -> None:
    c.solid(place(rounded(-half, -r, half, r, r), x, y, turn), colour, depth=r * 0.6, shadow=2, width=2.4, edge=mix(colour, "#1c2430", 0.6))


# ---- Q38: prokaryotes ---------------------------------------------------------------
def make_microbe_portraits(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f5f8f3")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 317, py + 200
        if part == "clostridium":                          # drumsticks
            for x, y, a in ((-150, -66, -28), (6, -104, 14), (146, -44, 62), (-70, 62, 8), (84, 84, -36)):
                _rod(c, cx + x, cy + y, 58, 15, a, "#a07ac8")
                tip = place([(62, 0)], cx + x, cy + y, a)[0]
                c.solid(ellipse(*tip, 25, 25), "#f3e9c8", depth=10, shadow=2, width=4, edge="#5a3a7a")
                c.solid(ellipse(*tip, 13, 13), "#d9b85a", depth=5, width=2, edge="#7a5a1a")
        elif part == "mycoplasma":                         # soft shapes with one thin membrane
            for x, y, rx, ry, s in ((-128, -40, 78, 58, 4), (54, -72, 62, 52, 8), (152, 48, 66, 54, 11), (-20, 82, 74, 46, 15)):
                c.solid(blob(cx + x, cy + y, rx, ry, 0.13, s), "#f8d9b0", depth=17, shadow=3, width=3, edge="#b0702a")
                c.line([(cx + x + 26 * math.sin(k * 1.9) * rx / 70, cy + y - ry * 0.45 + ry * 0.9 * k / 14) for k in range(15)], 3.4, "#7a4fa0")
                for k in range(9):
                    a = 2.4 * k
                    c.solid(ellipse(cx + x + rx * 0.62 * math.cos(a), cy + y + ry * 0.6 * math.sin(a), 4, 4), "#c0605a", depth=1, width=1)
        elif part == "leptospira":
            for x, y, a in ((-10, -84, -5), (8, 10, 4), (-8, 108, -4)):
                line = []
                for k in range(141):
                    u = -190 + 380 * k / 140
                    hook = 22 * max(0, abs(u) - 160) / 30
                    line.append((u - math.copysign(hook * 0.35, u), 10 * math.sin(k * 0.95) - hook))
                line = place(line, cx + x, cy + y, a)
                c.line(line, 11, "#1f5a5a")
                c.line(line, 6.5, "#6fc8c0")
        else:                                              # steaming spring with its colony
            c.solid(smooth([(px + 90, py + 238), (px + 160, py + 196), (px + 318, py + 184), (px + 476, py + 196), (px + 546, py + 238), (px + 526, py + 336), (px + 318, py + 372), (px + 110, py + 336)], True), "#c98a4a", depth=20, shadow=3, width=3.2, edge="#6a3f14")
            c.solid(ellipse(px + 318, py + 262, 196, 60), "#f0b83a", depth=0, width=2.4, edge="#a5641a")
            c.solid(ellipse(px + 318, py + 262, 164, 47), "#4fb0c8", depth=13, width=2.4, edge="#1f6a84")
            for x, y, a in ((232, 254, 20), (296, 272, -30), (362, 250, 8), (410, 270, 40), (330, 290, 0)):
                _rod(c, px + x, py + y, 19, 8.5, a, "#e05a4a")
            for x in (228, 318, 408):
                pts = smooth([(px + x, py + 176), (px + x + 19, py + 140), (px + x - 15, py + 100), (px + x + 11, py + 54)])
                c.line(pts, 11, "#b9c8d4", 0.9)
            for x, y in ((262, 246), (386, 284), (286, 296), (442, 250)):
                c.solid(ellipse(px + x, py + y, 7, 6), "#d8f0f6", depth=2, width=1.4, edge="#1f6a84")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q39: protists that look like moulds ------------------------------------------------
def make_mould_lookalikes(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7f7ef")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 317, py + 200
        if part == "amoeba":
            body = smooth([(cx - 176, cy - 58), (cx - 98, cy - 96), (cx - 20, cy - 128), (cx + 66, cy - 104), (cx + 150, cy - 118), (cx + 172, cy - 78), (cx + 112, cy - 44), (cx + 156, cy + 28), (cx + 120, cy + 100), (cx + 34, cy + 122), (cx - 66, cy + 96), (cx - 172, cy + 88), (cx - 188, cy + 52), (cx - 116, cy + 34), (cx - 92, cy + 2), (cx - 116, cy - 26)], True)
            c.solid(body, "#d8d2f0", depth=30, shadow=5, width=3.6, edge="#5a4f8a")
            c.solid(ellipse(cx + 44, cy - 28, 40, 36), "#8f7ac0", depth=14, width=2.8, edge="#3f2f6a")
            c.solid(ellipse(cx + 50, cy - 32, 13, 12), "#5a3f8a", depth=4, width=1.4)
            for x, y, a in ((-10, 52, 24), (76, 58, -24)):
                c.solid(ellipse(cx + x, cy + y, 36, 28), "#fbf8ff", depth=6, width=2.4, edge="#7a6aa8")
                _rod(c, cx + x, cy + y, 20, 9, a, "#6fb04a")
            _rod(c, cx - 146, cy + 12, 24, 10, 80, "#6fb04a")
            _rod(c, cx - 206, cy - 34, 24, 10, 30, "#6fb04a")
            _rod(c, cx - 214, cy + 116, 24, 10, -20, "#6fb04a")
        elif part == "plasmodium":                         # veins that fan out into a sheet
            c.solid(rounded(px + 74, py + 40, px + 562, py + 366, 20), "#8a6440", depth=0, width=2.6, edge="#4a2f18")
            for k in range(6):
                c.line(smooth([(px + 84, py + 70 + 54 * k), (px + 240, py + 60 + 56 * k), (px + 420, py + 74 + 54 * k), (px + 552, py + 64 + 55 * k)]), 3, "#75522f")
            fan = smooth([(px + 300, py + 200), (px + 330, py + 84), (px + 440, py + 62), (px + 526, py + 116), (px + 540, py + 214), (px + 504, py + 310), (px + 410, py + 340), (px + 326, py + 306)], True)
            c.solid(fan, "#f6c81e", depth=16, shadow=4, width=3, edge="#a57a08")
            for k in range(7):
                a = math.radians(-66 + 22 * k)
                mid = (px + 318 + 96 * math.cos(a), py + 204 + 80 * math.sin(a))
                end = (px + 312 + 200 * math.cos(a), py + 204 + 122 * math.sin(a))
                c.line(smooth([(px + 258, py + 204), mid, end]), 10, "#d9a010")
                for s in (-1, 1):
                    c.line([mid, (mid[0] + 58 * math.cos(a + s * 0.42), mid[1] + 50 * math.sin(a + s * 0.42))], 5, "#d9a010")
            for pts in (((260, 204), (190, 168), (146, 110), (108, 88)), ((260, 204), (182, 214), (110, 196)), ((260, 206), (196, 262), (160, 318), (112, 336)), ((166, 138), (112, 150)), ((172, 300), (212, 340))):
                line = smooth([(px + x, py + y) for x, y in pts])
                c.line(line, 15, "#a57a08")
                c.line(line, 10, "#f6c81e")
            for k in range(24):                            # nuclei share one cell
                r, a = 74 + 34 * (k % 4), math.radians(-55 + 22 * (k // 4) + 9 * (k % 2))
                c.solid(ellipse(px + 312 + r * math.cos(a), py + 204 + r * 0.72 * math.sin(a), 4, 4), "#7a3f0a", depth=0, width=1)
        elif part == "stalks":
            c.solid(smooth([(px + 90, py + 332), (px + 200, py + 308), (px + 420, py + 312), (px + 538, py + 332), (px + 510, py + 364), (px + 118, py + 364)], True), "#7a5a3a", depth=11, width=3, edge="#3f2a14")
            for x, top, lean, r in ((142, 150, -8, 31), (220, 96, 6, 36), (310, 132, -5, 33), (398, 84, 9, 37), (484, 144, 5, 31)):
                stem = smooth([(px + x, py + 322), (px + x + lean, py + (322 + top) / 2), (px + x + lean * 0.4, py + top)])
                c.line(stem, 11, "#5a3f1a")
                c.line(stem, 6.5, "#e8c07a")
                c.solid(ellipse(px + x + lean * 0.4, py + top, r, r * 1.14), "#c0603a", depth=17, shadow=3, width=3, edge="#5a240e")
                for k in range(12):
                    a, q = 2.4 * k, r * 0.72 * math.sqrt((k + 0.5) / 12)
                    c.solid(ellipse(px + x + lean * 0.4 + q * math.cos(a), py + top + 1.1 * q * math.sin(a), 4, 4), "#f6d0a0", depth=1, width=1, edge="#7a3414")
        else:
            c.solid(rounded(px + 74, py + 40, px + 562, py + 366, 20), "#cfe8f2", depth=0, width=2.4, edge="#8ab4c8")
            for k in range(46):                            # furry coat of threads
                t = k / 45
                x = cx - 146 + 270 * t
                edge = 60 * math.sin(math.pi * (0.12 + 0.8 * t))
                for s in (-1, 1):
                    y = cy + 14 + s * edge
                    tip = (x + 15 * math.sin(k * 2.1), y + s * (34 + 13 * math.sin(k * 1.3)))
                    c.line(smooth([(x, y - s * 14), (x + 7 * math.cos(k), y + s * 17), tip]), 3, "#8a94a4")
                    if k % 5 == 2:
                        c.solid(ellipse(*tip, 7.5, 9), "#ffffff", depth=3, width=1.8, edge="#5a6474")
            c.solid(smooth([(cx + 116, cy + 14), (cx + 204, cy - 48), (cx + 188, cy + 14), (cx + 204, cy + 76)], True), "#a5b4bc", depth=8, width=3, edge="#4a5a64")
            c.solid(smooth([(cx - 206, cy + 18), (cx - 130, cy - 34), (cx - 20, cy - 52), (cx + 84, cy - 24), (cx + 140, cy + 14), (cx + 84, cy + 50), (cx - 20, cy + 76), (cx - 130, cy + 62)], True), "#b8c8cf", depth=26, shadow=3, width=3.6, edge="#4a5a64")
            c.line(smooth([(cx - 118, cy - 26), (cx - 98, cy + 16), (cx - 118, cy + 54)]), 4, "#4a5a64")
            for a, b in (((-9, -9), (9, 9)), ((9, -9), (-9, 9))):
                c.line([(cx - 156 + a[0], cy + 2 + a[1]), (cx - 156 + b[0], cy + 2 + b[1])], 5, INK)
            for r in range(3):
                for k in range(6):
                    c.line(smooth([(cx - 74 + 32 * k + 14 * (r % 2), cy - 14 + 24 * r), (cx - 66 + 32 * k + 14 * (r % 2), cy - 6 + 24 * r), (cx - 74 + 32 * k + 14 * (r % 2), cy + 2 + 24 * r)]), 2.6, "#7a8c96")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q40: ways of life among fungi ---------------------------------------------------------
def make_fungus_lives(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f6ef")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 317, py + 200
        if part == "mycorrhiza":
            c.solid(rounded(px + 74, py + 84, px + 562, py + 372, 20), "#a57a4e", depth=0, width=2.4, edge="#5a3a1a")
            main = smooth([(px + 318, py + 34), (px + 314, py + 140), (px + 322, py + 240), (px + 312, py + 344)])
            sides = [smooth([(px + 316, py + 150), (px + 236, py + 180), (px + 150, py + 176)]), smooth([(px + 320, py + 196), (px + 410, py + 216), (px + 486, py + 192)]), smooth([(px + 318, py + 262), (px + 246, py + 306), (px + 184, py + 312)]), smooth([(px + 316, py + 284), (px + 384, py + 316), (px + 446, py + 306)])]
            for j, side in enumerate(sides):
                for k in range(2, len(side), 2):
                    x, y = side[k]
                    for s in (-1, 1):
                        w = math.sin(k * 1.7 + j)
                        a = (x + 16 * w, y + s * 36)
                        b = (x + 30 * math.cos(k + j), y + s * (58 + 10 * w))
                        if py + 92 < b[1] < py + 364:
                            c.line(smooth([(x, y), a, b]), 3, "#fdf6e0")
            for pts, wide in [(main, 26)] + [(s, 17) for s in sides]:
                c.line(pts, wide + 6, "#7a5a34")
                c.tube(pts, wide, "#e8cfa0", depth=6)
            for side in sides:                             # sheath around each tip
                c.line(side[-16:], 30, "#c9b98a")
                c.line(side[-16:], 24, "#fdf6e0")
                c.line(side[-18:-2], 13, "#e8cfa0")
        elif part == "chytrid":
            frog, edge = "#7fb04a", "#2f5a14"
            for s in (-1, 1):
                leg = smooth([(cx + s * 62, cy + 92), (cx + s * 158, cy + 66), (cx + s * 132, cy + 138), (cx + s * 178, cy + 156)])
                c.line(leg, 38, edge)
                c.line(leg, 31, frog)
                arm = smooth([(cx + s * 74, cy + 4), (cx + s * 124, cy + 26), (cx + s * 140, cy - 22)])
                c.line(arm, 28, edge)
                c.line(arm, 21, frog)
            c.solid(smooth([(cx - 92, cy + 20), (cx - 74, cy - 74), (cx - 40, cy - 112), (cx + 40, cy - 112), (cx + 74, cy - 74), (cx + 92, cy + 20), (cx + 70, cy + 116), (cx, cy + 142), (cx - 70, cy + 116)], True), frog, depth=34, shadow=5, width=3.8, edge=edge)
            for s in (-1, 1):
                c.solid(ellipse(cx + s * 54, cy - 100, 23, 21), frog, depth=9, width=3, edge=edge)
                c.solid(ellipse(cx + s * 57, cy - 103, 13, 12), "#f6d84a", depth=4, width=2, edge=INK)
                c.solid(ellipse(cx + s * 57, cy - 103, 8, 3.4), INK, depth=0, width=1)
            for x, y, r in ((-36, -32, 15), (18, -54, 12), (42, 4, 16), (-10, 22, 13), (-50, 46, 14), (22, 66, 15), (-16, 92, 12), (54, 72, 10)):
                c.solid(ellipse(cx + x, cy + y, r, r), "#f2ddc8", depth=5, width=2.4, edge="#a5503a")
                for k in range(5):
                    a = 1.257 * k
                    c.solid(ellipse(cx + x + r * 0.5 * math.cos(a), cy + y + r * 0.5 * math.sin(a), 2.4, 2.4), "#a5503a", depth=0, width=0.8)
        elif part == "mushroom":
            c.solid(smooth([(px + 142, py + 346), (px + 152, py + 238), (px + 146, py + 176), (px + 206, py + 176), (px + 200, py + 240), (px + 212, py + 346)], True), "#f3e6cc", depth=15, shadow=3, width=3, edge="#8a6a3a")
            c.solid(smooth([(px + 80, py + 186), (px + 104, py + 114), (px + 176, py + 78), (px + 250, py + 114), (px + 274, py + 186), (px + 176, py + 206)], True), "#b9704a", depth=26, shadow=4, width=3.4, edge="#5a2a10")
            for k in range(11):
                c.line([(px + 98 + 15.6 * k, py + 188), (px + 146 + 6 * k, py + 206)], 2.6, "#6a3a18")
            c.line([(px + 248, py + 190), (px + 330, py + 74)], 2.4, "#8a94a0")
            c.line([(px + 248, py + 196), (px + 330, py + 330)], 2.4, "#8a94a0")
            c.solid(ellipse(px + 432, py + 204, 128, 142), "#fdf7e6", depth=0, shadow=4, width=3.4, edge="#8a94a0")
            c.solid(smooth([(px + 402, py + 324), (px + 398, py + 250), (px + 382, py + 196), (px + 398, py + 170), (px + 466, py + 170), (px + 482, py + 196), (px + 466, py + 250), (px + 462, py + 324)], True), "#e8c48a", depth=17, width=3, edge="#7a5420")
            for k in range(4):
                x = px + 372 + 40 * k
                base = px + 402 + 20 * k
                c.line([(base, py + 174), (x, py + 138)], 7, "#7a5420")
                c.solid(ellipse(x, py + 118, 17, 21), "#a5603a", depth=8, shadow=1, width=2.4, edge="#4a2410")
        else:
            c.solid(smooth([(px + 84, py + 156), (px + 122, py + 114), (px + 180, py + 128), (px + 238, py + 114), (px + 276, py + 156), (px + 254, py + 242), (px + 180, py + 292), (px + 106, py + 242)], True), "#e0673a", depth=26, shadow=4, width=3.4, edge="#6a2408")
            c.solid(ellipse(px + 180, py + 154, 80, 27), "#f6a45a", depth=10, width=2.6, edge="#a54410")
            c.solid(rounded(px + 164, py + 284, px + 196, py + 346, 8), "#d9a878", depth=8, width=2.8, edge="#6a4420")
            c.line([(px + 246, py + 152), (px + 330, py + 74)], 2.4, "#8a94a0")
            c.line([(px + 246, py + 160), (px + 330, py + 330)], 2.4, "#8a94a0")
            c.solid(ellipse(px + 432, py + 204, 128, 142), "#fdf7e6", depth=0, shadow=4, width=3.4, edge="#8a94a0")
            c.solid(smooth([(px + 432, py + 76), (px + 468, py + 104), (px + 474, py + 230), (px + 452, py + 326), (px + 412, py + 326), (px + 390, py + 230), (px + 396, py + 104)], True), "#f8dcb0", depth=14, width=3, edge="#7a5420")
            for k in range(8):
                c.solid(place(ellipse(0, 0, 19, 11), px + 432, py + 108 + 27 * k, 24 if k % 2 else -24), "#a5603a", depth=6, width=2.2, edge="#4a2410")
    _letters(c, corners)
    return c.save(spec.asset_id)
