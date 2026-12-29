"""A nephron, excretory organs, water balance, the eye and receptor cells.

Drawn with the illustration kit from ``otk.sets._support.filter_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

NUCLEUS, NUCLEUS_EDGE = "#7a4fa0", "#4a2a70"


def _pipe(c: Canvas, points, wide: float, colour: str, edge: str = "") -> None:
    c.line(points, wide + 6, edge or mix(colour, "#1c2430", 0.6))
    c.tube(points, wide, colour, depth=wide * 0.4)


# ---- Q65: a nephron ---------------------------------------------------------
def make_nephron_parts(spec) -> Path:
    c = Canvas(1200, 960)
    c.solid(rounded(12, 12, 1188, 948, 30), "#fbeee4", depth=0, width=2.2, edge="#c3ced9")
    c.shape(rounded(14, 430, 1186, 946, 28), "#f3d3c0", depth=0)
    c.text(110, 70, "cortex", 27, "#8a5a44", italic=True)
    c.text(116, 900, "medulla", 27, "#8a5a44", italic=True)
    tube, thin = "#f0c860", "#f7e2a0"
    collect = smooth([(960, 120), (964, 300), (960, 600), (950, 900)])
    distal = smooth([(640, 420), (640, 330), (700, 250), (780, 290), (770, 370), (850, 380), (880, 280), (956, 250)])
    _pipe(c, distal, 38, "#e8b05a")
    _pipe(c, smooth([(640, 700), (642, 560), (640, 420)]), 42, "#e07a4a")                      # thick ascending limb
    _pipe(c, smooth([(500, 400), (496, 600), (500, 780), (540, 868), (610, 866), (640, 790), (640, 700)]), 22, thin, "#8a6a2a")
    _pipe(c, smooth([(296, 240), (370, 220), (400, 130), (480, 120), (490, 200), (420, 250), (430, 330), (520, 320), (508, 400)]), 40, tube)
    _pipe(c, collect, 48, "#d9a0a8")
    c.solid(ellipse(222, 240, 104, 98), "#fbe8b0", depth=14, shadow=4, width=3.4, edge="#8a6a2a")
    c.solid(ellipse(214, 240, 82, 77), "#fdf6e0", depth=0, width=2.2, edge="#8a6a2a")
    knot = [(214 + (20 + 42 * abs(math.sin(1.7 * k))) * math.cos(0.9 * k), 240 + (18 + 40 * abs(math.sin(1.7 * k))) * math.sin(0.9 * k)) for k in range(26)]
    _pipe(c, smooth(knot), 11, "#d9483f")
    _pipe(c, smooth([(60, 170), (110, 186), (166, 216)]), 19, "#d9483f")
    _pipe(c, smooth([(166, 262), (110, 292), (60, 306)]), 12, "#d9483f")
    for y in (470, 560, 650):                              # salt pumped out
        c.arrow([(616, y), (570, y)], 6, "#2f6fb0", 20)
    c.text(566, 520, "Na⁺", 26, "#1f4f84")
    c.text(566, 610, "Cl⁻", 26, "#1f4f84")
    c.arrow([(953, 750), (951, 870)], 7, INK, 24)
    places = {"glomerulus": ((236, 226), (330, 60)), "proximal": ((484, 170), (610, 90)), "ascending": ((648, 600), (800, 560)), "collecting": ((966, 520), (1100, 440))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q66: excretory organs --------------------------------------------------
def make_excretory_organs(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 200
        if part == "flame_cell":                           # closed cap with beating cilia
            pipe = smooth([(cx, cy - 20), (cx + 4, cy + 60), (cx + 60, cy + 120), (cx + 170, cy + 118), (cx + 222, cy + 146)])
            c.line(pipe, 56, "#4a7a8a")
            c.line(pipe, 46, "#e8f5f8")
            c.solid(smooth([(cx - 78, cy - 84), (cx - 30, cy - 150), (cx + 40, cy - 146), (cx + 76, cy - 80), (cx + 40, cy - 28), (cx + 28, cy + 26), (cx - 28, cy + 26), (cx - 40, cy - 28)], True), "#9fd0d8", depth=30, shadow=5, width=3.2, edge="#2f5a68")
            c.solid(ellipse(cx, cy - 98, 30, 27), NUCLEUS, depth=12, width=2.4, edge=NUCLEUS_EDGE)
            c.shape(rounded(cx - 20, cy - 52, cx + 20, cy + 30, 16), "#e8f5f8", depth=0)
            for k in range(7):
                x = cx - 14 + 4.7 * k
                c.line(smooth([(x, cy - 48), (x + 5, cy - 16), (x - 4, cy + 18), (x + 3 + 0.4 * (k - 3), cy + 58)]), 2.6, "#d9822a")
            for s in (-1, 1):
                for dy in (-20, 10):
                    c.arrow([(cx + s * 118, cy + dy), (cx + s * 48, cy + dy)], 5, "#2f8fc0", 17)
        elif part == "funnel":                             # open funnel in the body cavity
            c.solid(rounded(px + 60, py + 306, px + 556, py + 372, 10), "#e0b09a", depth=8, width=2.4, edge="#8a4a34")
            c.line([(px + 270, py + 30), (px + 270, py + 306)], 9, "#8a4a34")
            c.line([(px + 270, py + 30), (px + 270, py + 306)], 5, "#e0b09a")
            pipe = smooth([(px + 206, py + 170), (px + 300, py + 176), (px + 360, py + 100), (px + 440, py + 90), (px + 470, py + 150), (px + 390, py + 190), (px + 370, py + 240), (px + 460, py + 262), (px + 500, py + 300), (px + 500, py + 370)])
            _pipe(c, pipe, 25, "#f0c860")
            c.solid(smooth([(px + 214, py + 156), (px + 150, py + 108), (px + 122, py + 130), (px + 118, py + 212), (px + 150, py + 234), (px + 214, py + 186)], True), "#f0c860", depth=14, shadow=3, width=3, edge="#7a5a14")
            c.solid(ellipse(px + 132, py + 171, 17, 44), "#7a5a24", depth=0, width=2.4, edge="#7a5a14")
            for k in range(8):
                y = py + 128 + 12 * k
                c.line([(px + 128, y), (px + 104, y + (4 if k % 2 else -4))], 3, "#d9822a")
            net = smooth([(px + 340, py + 56), (px + 470, py + 60), (px + 510, py + 130), (px + 430, py + 210), (px + 330, py + 226), (px + 330, py + 140)], True)
            c.line(net, 6, "#c0302a")
            c.arrow([(px + 44, py + 171), (px + 92, py + 171)], 6, "#2f8fc0", 20)
        elif part == "malpighian":                         # tubes that open into an insect gut
            gut = [(px + 104, cy + 20), (px + 514, cy + 20)]
            c.line(gut, 100, "#7a4a2c")
            c.tube(gut, 92, "#e0a884", depth=26)
            c.line([(px + 104, cy + 20), (px + 514, cy + 20)], 34, "#a5683f")
            for k in range(6):
                x, s = px + 256 + 34 * (k // 2) + 10 * (k % 2), (-1 if k % 2 else 1)
                line = smooth([(x, cy + 20 + s * 42), (x + 14 * s, cy + 20 + s * 84), (x + 60 - 40 * (k // 2), cy + 20 + s * 116), (x + 130 - 116 * (k // 2), cy + 20 + s * (136 - 10 * (k // 2)))])
                _pipe(c, line, 13, "#e8d05a", "#7a6414")
            c.arrow([(px + 420, cy + 20), (px + 520, cy + 20)], 7, "#fff3e0", 24)
        else:                                              # capsule with a knot of capillaries, looped tubule
            _pipe(c, smooth([(px + 206, py + 118), (px + 262, py + 80), (px + 300, py + 140), (px + 336, py + 180), (px + 336, py + 300), (px + 362, py + 356), (px + 392, py + 300), (px + 392, py + 170), (px + 430, py + 96), (px + 490, py + 100)]), 21, "#f0c860")
            _pipe(c, [(px + 506, py + 40), (px + 506, py + 362)], 29, "#d9a0a8")
            c.solid(ellipse(px + 158, py + 142, 74, 70), "#fbe8b0", depth=10, shadow=4, width=3.2, edge="#8a6a2a")
            c.solid(ellipse(px + 154, py + 142, 58, 55), "#fdf6e0", depth=0, width=2, edge="#8a6a2a")
            knot = [(px + 154 + (12 + 31 * abs(math.sin(1.7 * k))) * math.cos(0.9 * k), py + 142 + (12 + 29 * abs(math.sin(1.7 * k))) * math.sin(0.9 * k)) for k in range(24)]
            _pipe(c, smooth(knot), 8, "#d9483f")
            _pipe(c, smooth([(px + 40, py + 260), (px + 66, py + 180), (px + 110, py + 160)]), 13, "#d9483f")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q67: water balance -----------------------------------------------------
def make_water_and_adh(spec) -> Path:
    from otk.sets._support.filter_diagrams import WATER_STATES
    c = Canvas(1200, 885)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        adh, doors, urine = WATER_STATES[part]
        cx = px + 250
        c.solid(rounded(px + 74, py + 22, px + 388, py + 262, 18), "#f8ddd0", depth=0, width=2, edge="#d9b09a")
        for s in (-1, 1):                                  # wall cells of the duct
            for k in range(4):
                x0 = cx + s * 40 if s > 0 else cx - 40 - 46
                c.solid(rounded(x0, py + 26 + 59 * k, x0 + 46, py + 82 + 59 * k, 9), "#e8b0a4", depth=9, width=2.2, edge="#8a4a44")
                c.solid(ellipse(x0 + 23, py + 54 + 59 * k, 9, 9), NUCLEUS, depth=4, width=1.4, edge=NUCLEUS_EDGE)
        tone = {2: "#dc9420", 5: "#f0cf50"}.get(urine, "#fbf4b8")
        c.shape(rounded(cx - 38, py + 24, cx + 38, py + 262, 4), tone, depth=0)
        for k in range(doors):                             # open channels and water leaving
            s, y = (1 if k % 2 else -1), py + 62 + 59 * (k // 2)
            c.solid(rounded(cx + s * 63 - 23, y + 9, cx + s * 63 + 23, y + 25, 6), "#bfe3f7", depth=0, width=2, edge="#2f6f9a")
            c.arrow([(cx + s * 30, y + 17), (cx + s * 124, y + 17)], 6, "#2f8fd0", 20)
        for k in range(adh):                               # hormone in the blood beside the duct
            s, r = (1 if k % 2 else -1), k // 2
            x, y = cx + s * 112 + (10 if r % 2 else -8), py + 47 + 59 * r
            c.solid([(x, y - 10), (x + 9, y + 6), (x - 9, y + 6)], "#7a3fb0", depth=4, width=1.6)
        # the cup
        bx0, bx1, by0, by1 = px + 424, px + 548, py + 190, py + 366
        top = by1 - 6 - 15.4 * urine
        c.solid(rounded(bx0, by0, bx1, by1, 14), "#ffffff", depth=0, shadow=4, width=3, edge="#7d8b99")
        c.solid(rounded(bx0 + 5, top, bx1 - 5, by1 - 5, 10), tone, depth=10, width=1.6, edge="#a5862a")
        for k in range(1, 5):
            c.line([(bx0 + 4, by1 - 34 * k), (bx0 + 24, by1 - 34 * k)], 2.6, "#7d8b99")
        drip = smooth([(cx, py + 262), (cx + 4, py + 312), (cx + 60, py + 330), (cx + 120, py + 296), (cx + 150, py + 180), (px + 486, py + 156), (px + 486, py + 184)])
        c.line(drip, 22, "#8a4a44")
        c.line(drip, 15, tone)
    c.solid([(330, 846), (340, 864), (320, 864)], "#7a3fb0", depth=5, width=1.8)
    c.text(382, 857, "ADH", 27)
    c.arrow([(560, 857), (620, 857)], 6, "#2f8fd0", 20)
    c.text(676, 857, "water", 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q69: an eye ------------------------------------------------------------
def make_eye_parts(spec) -> Path:
    c = Canvas(1200, 860)
    c.solid(rounded(12, 12, 1188, 848, 30), "#eef4f8", depth=0, width=2.2, edge="#c3ced9")
    cx, cy, r = 620, 430, 310
    nerve = [(cx + 240, cy + 120), (cx + 400, cy + 216)]
    c.line(nerve, 104, "#8a7a5a")
    c.line(nerve, 94, "#f0e0b0")
    for d in (-24, 0, 24):
        c.line([(cx + 262 + d * 0.5, cy + 134 - d * 0.86), (cx + 398 + d * 0.5, cy + 214 - d * 0.86)], 5, "#d9b96a")
    c.solid(smooth([(cx - 270, cy - 150), (cx - 350, cy - 90), (cx - 380, cy), (cx - 350, cy + 90), (cx - 270, cy + 150)]) + [(cx - 270, cy - 150)], "#dcecf5", depth=0, width=3.4, edge="#5f7f94")
    c.solid(ellipse(cx, cy, r, r), "#fdfdfb", depth=14, shadow=6, width=3.4, edge="#7d8b99")
    c.solid(ellipse(cx, cy, r - 19, r - 19), "#7a3a2c", depth=0, width=2)
    c.solid(ellipse(cx, cy, r - 36, r - 36), "#f3b56a", depth=0, width=2)
    c.solid(ellipse(cx, cy, r - 54, r - 54), "#e3f1f7", depth=60, width=2, edge="#a5652a")
    c.shape([(cx - 322, cy - 106), (cx - 266, cy - 143), (cx - 236, cy - 104), (cx - 236, cy + 104), (cx - 266, cy + 143), (cx - 322, cy + 106)], "#dcecf5", depth=0)
    for s in (-1, 1):
        c.solid(smooth([(cx - 262, cy + s * 158), (cx - 214, cy + s * 176), (cx - 186, cy + s * 146), (cx - 212, cy + s * 112), (cx - 248, cy + s * 122)], True), "#a5523c", depth=16, width=2.6)   # ciliary body
        for k in range(3):
            c.line([(cx - 214, cy + s * (116 + 9 * k)), (cx - 206 + 6 * k, cy + s * 86)], 2.6, "#8a7a5a")
        c.solid(smooth([(cx - 258, cy + s * 138), (cx - 274, cy + s * 96), (cx - 270, cy + s * 44), (cx - 254, cy + s * 44), (cx - 250, cy + s * 96), (cx - 240, cy + s * 134)], True), "#3f8fb0", depth=9, width=2.6)   # iris
    c.solid(smooth([(cx - 208, cy - 98), (cx - 160, cy - 56), (cx - 148, cy), (cx - 160, cy + 56), (cx - 208, cy + 98), (cx - 238, cy + 54), (cx - 246, cy), (cx - 238, cy - 54)], True), "#cfe6f5", depth=26, shadow=3, width=3, edge="#4f7596")
    vessels = ([(cx + 234, cy + 108), (cx + 170, cy + 20), (cx + 60, cy - 120), (cx - 40, cy - 200)], [(cx + 230, cy + 116), (cx + 120, cy + 120), (cx, cy + 190), (cx - 80, cy + 222)], [(cx + 230, cy + 112), (cx + 120, cy + 60), (cx + 20, cy + 60)])
    for line in vessels:
        c.line(smooth(line), 4, "#d98a80")
    c.solid(place(ellipse(0, 0, 13, 40), cx + 228, cy + 116, 27), "#f7ecc8", depth=5, width=2.6, edge="#8a7a5a")          # optic disc
    c.solid(place(ellipse(0, 0, 9, 25), cx + 252, cy - 26, -6), "#c9622a", depth=5, width=2.4)                            # fovea
    c.arrow([(70, cy), (200, cy)], 9, "#f2b52a", 28)
    places = {"fovea": ((cx + 252, cy - 26), (1090, 260)), "blind_spot": ((cx + 230, cy + 122), (820, 790)), "iris": ((cx - 262, cy - 84), (220, 160)), "lens": ((cx - 196, cy + 24), (240, 740))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q70: receptor cells ----------------------------------------------------
def make_receptor_cells(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 306
        if part == "hair_cell":                            # bundle bent by moving jelly
            c.solid(rounded(cx - 190, py + 24, cx + 200, py + 78, 24), "#bfe0ea", depth=18, shadow=3, width=2.8, edge="#4f8a9a")
            c.arrow([(cx - 60, py + 51), (cx + 70, py + 51)], 8, INK, 26)
            for k in range(7):
                x, tall = cx - 40 + 13 * k, 44 + 8 * k
                line = smooth([(x, py + 184), (x + 8, py + 184 - tall * 0.5), (x + 28, py + 184 - tall)])
                c.line(line, 11, "#6a5a2a")
                c.line(line, 7, "#f0d58a")
            c.solid(smooth([(cx - 62, py + 182), (cx + 62, py + 182), (cx + 66, py + 260), (cx + 40, py + 320), (cx - 40, py + 320), (cx - 66, py + 260)], True), "#f3c08a", depth=28, shadow=4, width=3)
            c.solid(ellipse(cx, py + 262, 27, 25), NUCLEUS, depth=11, width=2.4, edge=NUCLEUS_EDGE)
        elif part == "taste_cell":                         # taste bud with molecules at the pore
            c.solid(smooth([(cx - 26, py + 118), (cx - 96, py + 170), (cx - 112, py + 250), (cx - 70, py + 322), (cx, py + 336), (cx + 70, py + 322), (cx + 112, py + 250), (cx + 96, py + 170), (cx + 26, py + 118)], True), "#f3d0c0", depth=24, shadow=4, width=3)
            for s in (-2, -1, 0, 1, 2):
                c.solid(smooth([(cx + 7 * s, py + 116), (cx + 38 * s - 13, py + 220), (cx + 24 * s, py + 324), (cx + 38 * s + 13, py + 220)], True), "#e8927a" if s % 2 == 0 else "#f0b8a0", depth=9, width=2.2)
                c.line([(cx + 7 * s, py + 118), (cx + 9 * s, py + 90)], 4, "#8a3a2c")
                c.solid(ellipse(cx + 37 * s, py + 232, 8, 13), NUCLEUS, depth=5, width=1.6, edge=NUCLEUS_EDGE)
            for s in (-1, 1):
                c.solid(smooth([(cx + s * 34, py + 104), (cx + s * 130, py + 92), (cx + s * 230, py + 104), (cx + s * 230, py + 150), (cx + s * 120, py + 156), (cx + s * 60, py + 136)], True), "#e8b0a4", depth=14, width=2.6)
            for dx, dy in ((-44, 44), (-14, 62), (20, 38), (50, 60), (4, 24)):
                x, y = cx + dx, py + dy
                c.solid([(x + 12 * math.cos(math.pi * k / 3), y + 12 * math.sin(math.pi * k / 3)) for k in range(6)], "#5f9a4a", depth=5, width=1.8)
        elif part == "rod_cell":                           # stacked discs caught by light
            c.solid(rounded(cx - 38, py + 24, cx + 38, py + 190, 20), "#f0dcea", depth=10, shadow=4, width=3)
            for k in range(10):
                c.solid(rounded(cx - 29, py + 36 + 15 * k, cx + 29, py + 46 + 15 * k, 5), "#b0508f", depth=3, width=1.6)
            c.solid(rounded(cx - 9, py + 186, cx + 9, py + 210, 4), "#f0dcea", depth=0, width=2.4)
            c.solid(rounded(cx - 38, py + 206, cx + 38, py + 312, 26), "#f3c9dc", depth=18, shadow=3, width=3)
            c.solid(ellipse(cx, py + 268, 25, 23), NUCLEUS, depth=10, width=2.2, edge=NUCLEUS_EDGE)
            for dy in (70, 118, 166):
                c.arrow(smooth([(cx - 200, py + dy - 34), (cx - 164, py + dy - 32), (cx - 150, py + dy - 14), (cx - 112, py + dy - 14), (cx - 98, py + dy + 2), (cx - 56, py + dy + 4)]), 7, "#f2b52a", 24)
        else:                                              # bare endings in warm skin
            c.solid(rounded(px + 60, py + 150, px + 556, py + 372, 12), "#f7dcc8", depth=0, width=2.6, edge="#a5724c")
            for k in range(11):
                c.solid(rounded(px + 64 + 44.6 * k, py + 154, px + 106 + 44.6 * k, py + 196, 9), "#f0b896", depth=8, width=2, edge="#a5724c")
            for dx in (-120, 0, 120):
                c.line(smooth([(cx + dx, py + 138), (cx + dx - 12, py + 112), (cx + dx + 12, py + 84), (cx + dx, py + 58), (cx + dx + 6, py + 40)]), 8, "#e0502a")
            trunk = [(cx, py + 330), (cx, py + 372)]
            for ex, ey in ((-150, 212), (-84, 206), (-26, 214), (34, 206), (92, 212), (152, 208)):
                line = smooth([(cx, py + 334), (cx + ex * 0.4, py + 288), (cx + ex, py + ey)])
                c.line(line, 9, "#7a5a14")
                c.line(line, 5, "#f7d86a")
            c.line(trunk, 15, "#7a5a14")
            c.line(trunk, 10, "#f7d86a")
        if part in ("hair_cell", "taste_cell", "rod_cell"):
            y = {"hair_cell": 324, "taste_cell": 338, "rod_cell": 314}[part]
            line = [(cx, py + y), (cx, py + 374)]
            c.line(line, 13, "#7a5a14")
            c.line(line, 8, "#f7d86a")
            if part == "hair_cell":
                for s in (-1, 1):
                    end = smooth([(cx, py + 360), (cx + s * 24, py + 346), (cx + s * 32, py + 322)])
                    c.line(end, 10, "#7a5a14")
                    c.line(end, 6, "#f7d86a")
    _letters(c, corners)
    return c.save(spec.asset_id)
