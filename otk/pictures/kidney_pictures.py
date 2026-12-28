"""How a nephron treats four substances, a collecting-duct cell, and plasma, filtrate and urine.

Drawn with the illustration kit from ``otk.sets._support.kidney_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from .illustration import INK, Canvas, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels

BLOOD, TUBE = "#d8604f", "#f3d58a"
DOT = "#2f6fae"


# ---- Q78: filtered, taken back, or left in urine ----------------------------

def make_nephron_handling(spec) -> Path:
    from otk.sets._support.kidney_diagrams import HANDLING
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        filtered, back = HANDLING[part]
        top, low = py + 126, py + 288
        vessel = smooth([(px + 52, top), (px + 92, top), (px + 126, top + 44), (px + 170, top + 44), (px + 206, top), (px + 330, top), (px + 530, top)])
        cup = smooth([(px + 78, top + 40), (px + 80, top + 104), (px + 148, top + 132), (px + 214, top + 104), (px + 218, top + 40)])
        c.line(cup, 27, "#8a6a22")
        c.tube(cup, 20, TUBE, depth=10)
        tubule = smooth([(px + 148, top + 126), (px + 170, low - 8), (px + 250, low), (px + 400, low), (px + 528, low)])
        c.line(tubule, 63, "#8a6a22")
        c.tube(tubule, 56, mix(TUBE, "#ffffff", 0.35), depth=22, shadow=3)
        c.line(vessel, 63, "#7a2f28")
        c.tube(vessel, 56, mix(BLOOD, "#ffffff", 0.35), depth=22, shadow=3)
        for k in range(5):                                 # the knot of capillaries
            c.outline(ellipse(px + 112 + 18 * k, top + 46 + (8 if k % 2 else -4), 17, 21), 6, BLOOD)

        def dots(points, colour=DOT):
            for x, y in points:
                c.solid(ellipse(x, y, 8.5, 8.5), colour, depth=6, width=1.6)
        dots([(px + 48 + 15 * (k % 3), top - 12 + 23 * (k // 3)) for k in range(6)])
        stay = 6 - filtered
        dots([(px + 250 + 20 * k, top + (8 if k % 2 else -9)) for k in range(stay)])
        if filtered:
            c.arrow([(px + 148, top + 66), (px + 148, top + 116)], 8, DOT, 26)
            dots([(px + 216 + 22 * k, low + (9 if k % 2 else -9)) for k in range(filtered)])
        if back:
            c.arrow([(px + 356, low - 22), (px + 356, top + 26)], 5 + 2.2 * back, DOT, 24 + 5 * back)
        dots([(px + 426 + 22 * k, top + (8 if k % 2 else -9)) for k in range(stay + back)])
        dots([(px + 426 + 22 * k, low + (9 if k % 2 else -9)) for k in range(filtered - back)])
        c.text(px + 470, top - 52, "Blood", 23, "#7a2f28")
        c.text(px + 470, low + 54, "Urine", 23, "#8a6a22")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q79: ADH and the collecting duct ---------------------------------------

def _channel(c: Canvas, x, y, upright=True, size=1.0) -> None:
    for side in (-1, 1):
        if upright:
            c.solid(rounded(x - 21 * size, y + side * 11 * size - 8 * size, x + 21 * size, y + side * 11 * size + 8 * size, 7 * size), "#3f8fc4", depth=8 * size, width=2)
        else:
            c.solid(rounded(x + side * 11 * size - 8 * size, y - 21 * size, x + side * 11 * size + 8 * size, y + 21 * size, 7 * size), "#3f8fc4", depth=8 * size, width=2)


def make_collecting_duct(spec) -> Path:
    c = Canvas(1200, 820)
    c.shape(rounded(16, 40, 300, 780, 20), "#fbf0cc", depth=0, shadow=5)
    c.shape(rounded(900, 40, 1184, 780, 20), "#f6c6bc", depth=0, shadow=5)
    for top, low in ((40, 180), (640, 780)):               # the cells above and below
        c.solid(rounded(300, top, 850, low, 26), "#e3efd6", depth=18, width=3, edge="#7a9a52")
    c.solid(rounded(300, 186, 850, 634, 34), "#eef6e2", depth=30, shadow=3, width=4, edge="#6a8f45")
    c.solid(rounded(886, 40, 906, 780, 6), "#e58f7e", depth=6, width=2, edge="#9c3f30")
    c.solid(ellipse(600, 540, 72, 54), "#a58ac9", depth=28, width=2.4)
    c.text(158, 84, "Inside the duct", 27, "#8a6a22")
    c.text(576, 112, "Cell of the duct wall", 27, "#4a6a2a")
    rng = Random(79)
    for k in range(4):
        c.solid(ellipse(1040 + rng.uniform(-60, 60), 150 + 170 * k + (40 if k else 0), 36, 25, rng.uniform(-40, 40)), "#d8483a", depth=15, shadow=1, width=1.8, edge="#7d1f16")
    # ADH arrives from the blood and docks.
    for x, y in ((1010, 250), (1070, 300), (960, 300)):
        c.solid([(x, y - 13), (x + 14, y), (x, y + 13), (x - 14, y)], "#e0902a", depth=8, width=2)
    c.text(1094, 246, "ADH", 27)
    c.solid(smooth([(806, 282), (880, 270), (880, 294), (854, 306), (880, 318), (880, 342), (806, 330)], True), "#8c6bb8", depth=12, shadow=2, width=2.6)
    c.solid([(886, 293), (900, 306), (886, 319), (872, 306)], "#e0902a", depth=7, width=2)
    c.arrow([(938, 304), (912, 305)], 4, INK, 16)
    c.arrow(smooth([(796, 306), (690, 316), (584, 352)]), 6, "#8c6bb8", 26)
    # Vesicles with water channels travel to the duct side.
    for x, y, r in ((520, 380, 43), (430, 300, 38)):
        c.solid(ellipse(x, y, r, r), "#ffffff", depth=10, shadow=2, width=4, edge="#6a8f45")
        for a in (0, 90, 180, 270):
            ax, ay = x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))
            _channel(c, ax, ay, a % 180 == 0, 0.62)
    c.arrow([(476, 352), (456, 334)], 5, INK, 18)
    c.arrow([(394, 282), (340, 262)], 5, INK, 20)
    for y in (420, 500, 580):
        _channel(c, 302, y)
        c.arrow([(196, y), (392, y)], 7, "#2f7fc4", 28)
    c.arrow(smooth([(420, 474), (500, 460), (740, 450), (860, 470), (984, 470)]), 10, "#2f7fc4", 40)
    c.text(118, 460, "H₂O", 28, "#1f5f94")
    c.text(1040, 430, "H₂O", 28, "#1f5f94")
    tips = {"receptor": ((834, 316), (760, 226)), "vesicle": ((548, 404), (690, 400)), "channel": ((300, 500), (170, 660)), "blood": ((1090, 610), (1090, 690))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q80: plasma, filtrate and urine ----------------------------------------

def make_fluid_levels(spec) -> Path:
    from otk.sets._support.kidney_diagrams import FLUID_LEVELS
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        levels = FLUID_LEVELS[part]
        high = 100 if max(levels) > 5 else 1.25
        ticks = (0, 25, 50, 75, 100) if high == 100 else (0, 0.25, 0.5, 0.75, 1, 1.25)
        base, tall = py + 320, 226
        c.text(px + 208, py + 36, "times the plasma", 22, "#5b6876")
        for value in ticks:
            y = base - tall * value / high
            c.line([(px + 116, y), (px + 546, y)], 1.8 if value else 4, "#d5dbe2" if value else INK)
            c.text(px + 78, y, f"{value:g}", 21, "#5b6876")
        for k, (words, colour, value) in enumerate(zip(("Plasma", "Filtrate", "Urine"), ("#c9584a", "#e0a04a", "#d9c23a"), levels)):
            x = px + 192 + 139 * k
            tall_bar = tall * value / high
            if tall_bar > 12:
                c.solid(rounded(x - 41, base - tall_bar, x + 41, base, 8), colour, depth=18, shadow=4, width=2.4)
            else:
                c.solid(rounded(x - 41, base - max(tall_bar, 4), x + 41, base, 2), colour, depth=2, width=1.4)
            c.text(x, base + 32, words, 24)
    _letters(c, corners)
    return c.save(spec.asset_id)
