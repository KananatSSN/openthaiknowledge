"""NADPH over time, a C4 and a C3 leaf, the thylakoid membrane, mutants and the Calvin cycle.

Drawn with the illustration kit from ``otk.sets._support.chloroplast_diagrams``. Every
picture is original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, LEADER, Canvas, ellipse, rounded, smooth
from .photosynthesis_pictures import _granum
from .process_pictures import _letters, _panels

CURVE_COLOURS = ("#2f7d4f", "#c9762b", "#5b6876", "#7a4fa3")
ELECTRON = "#e0a21e"


def _bends(points, off_again: bool):
    """Straight until the light goes on, then smooth, with a corner where it goes off again."""
    if off_again:
        return points[:2] + smooth(points[1:5], steps=10) + smooth(points[4:], steps=10)
    return points[:2] + smooth(points[1:], steps=10)


# ---- Q53: NADPH when the light goes on --------------------------------------

def make_nadph_curves(spec) -> Path:
    from otk.sets._support.chloroplast_diagrams import NADPH_CURVES
    c = Canvas(1200, 800)
    x0, x1, y0, y1 = 130, 1040, 660, 70

    def at(minute, value):
        return x0 + (x1 - x0) * minute / 8, y0 + (y1 - y0) * value / 105
    c.shape([at(0, 0), at(1, 0), at(1, 105), at(0, 105)], "#dfe4ea", depth=0)
    c.shape([at(1, 0), at(8, 0), at(8, 105), at(1, 105)], "#fffaea", depth=0)
    for value in (25, 50, 75, 100):
        c.line([at(0, value), at(8, value)], 1.6, "#d5dbe2")
        c.text(x0 - 40, at(0, value)[1], str(value), 25, "#5b6876")
    c.text(x0 - 34, y0, "0", 25, "#5b6876")
    for minute in range(9):
        c.line([at(minute, 0), (at(minute, 0)[0], y0 + 9)], 3, INK)
        c.text(at(minute, 0)[0], y0 + 34, str(minute), 25, "#5b6876")
    c.line([at(0, 105), at(0, 0), at(8, 0)], 4, INK)
    c.line([at(1, 0), at(1, 105)], 3, ELECTRON)
    c.text(at(0.5, 0)[0], 100, "dark", 25, "#5b6876")
    c.text(at(1.66, 0)[0], 100, "light on", 25, "#a87410")
    c.text(190, 34, "NADPH (%)", 27)
    c.text((x0 + x1) / 2, 744, "Time (minutes)", 27)
    lift = {"light_no_co2": 0, "light_with_co2": 0, "always_dark": 5, "dark_again": -4}
    ends = {"light_no_co2": 0, "light_with_co2": 0, "always_dark": 20, "dark_again": -30}
    for (name, values), colour in zip(NADPH_CURVES.items(), CURVE_COLOURS):
        points = [at(k, v) for k, v in enumerate(values)]
        path = [(x, y + lift[name]) for x, y in _bends(points, name == "dark_again")]
        c.line(path, 13, "#ffffff", 0.9)
        c.line(path, 7, colour)
        end = path[-1]
        c.line([end, (1088, end[1] + ends[name])], 3, colour)
        c.badge(1108, end[1] + ends[name], str(spec.parts.index(name) + 1), 27)
    drop = at(4, 55)
    c.line([(drop[0], drop[1] + 14), (drop[0], drop[1] + 62)], 3, CURVE_COLOURS[3])
    c.text(drop[0] - 74, drop[1] + 82, "light off", 23, CURVE_COLOURS[3])
    return c.save(spec.asset_id)


# ---- Q54: a C4 leaf and a C3 leaf -------------------------------------------

def _green(c: Canvas, x, y, rx, ry, angle, grains, fill="#c5e3a4", edge="#5d8a43", grain="#4f963c") -> None:
    c.solid(ellipse(x, y, rx, ry, angle), fill, depth=min(rx, ry) * 0.45, width=2.2, edge=edge)
    turn = math.radians(angle)
    for k in range(grains):
        a = 2 * math.pi * k / grains
        px, py = 0.62 * rx * math.cos(a), 0.62 * ry * math.sin(a)
        c.solid(ellipse(x + px * math.cos(turn) - py * math.sin(turn), y + px * math.sin(turn) + py * math.cos(turn), 6.6, 4.6, angle + math.degrees(a) + 90),
                grain, depth=4, width=1)


def _skin_row(c: Canvas, x0, x1, y, count, pore=None) -> None:
    wide = (x1 - x0) / count
    for k in range(count):
        left = x0 + wide * k
        if pore is not None and k == pore:
            for side in (-1, 1):
                c.solid(ellipse(left + wide / 2 + side * 13, y + 19, 11, 18), "#6fb04e", depth=8, width=2.2, edge="#2f6a22")
            continue
        c.solid(rounded(left + 1, y, left + wide - 1, y + 40, 12), "#f3f3d6", depth=11, width=2.2, edge="#94a067")


def _vein(c: Canvas, x, y, r) -> None:
    c.solid(ellipse(x, y, r, r), "#fbf6e6", depth=5, width=2)
    for dx, dy, size in ((-0.36, -0.34, 0.26), (0.30, -0.38, 0.27), (0.0, -0.06, 0.22)):
        c.solid(ellipse(x + dx * r, y + dy * r, size * r, size * r), "#f3b6ab", depth=5, width=2.6, edge="#b3473a")
    for dx, dy in ((-0.42, 0.36), (-0.12, 0.46), (0.18, 0.44), (0.46, 0.28)):
        c.solid(ellipse(x + dx * r, y + dy * r, 0.15 * r, 0.15 * r), "#b5cff0", depth=3, width=1.7, edge="#3f6fae")


def make_c3_and_c4_leaf(spec) -> Path:
    c = Canvas(1200, 720)
    top, low = 120, 560
    for x0, x1, top, low in ((40, 560, 176, 500), (640, 1160, 120, 560)):
        c.shape(rounded(x0, top, x1, low + 40, 10), "#eef6de", depth=0, shadow=6)
        c.line([(x0, top - 1), (x1, top - 1)], 6, "#d9bb58")
    # C4: two rings of cells round each vein.
    for vx in (170, 430):
        vy = 360
        for k in range(18):
            a = 2 * math.pi * (k + 0.5) / 18
            _green(c, vx + 106 * math.cos(a), vy + 106 * math.sin(a), 24, 17, math.degrees(a), 5)
        for k in range(10):
            a = 2 * math.pi * k / 10
            _green(c, vx + 61 * math.cos(a), vy + 61 * math.sin(a), 20, 19, math.degrees(a), 6, "#7cbf8a", "#2f7d4f", "#1f6a35")
        _vein(c, vx, vy, 40)
    # C3: tall cells above, loose cells below, a pale sheath.
    for k in range(14):
        x = 640 + 37.1 * (k + 0.5)
        c.solid(rounded(x - 17, top + 44, x + 17, top + 186, 15), "#b9dc93", depth=11, width=2.2, edge="#5d8a43")
        for j in range(5):
            for side in (-1, 1):
                c.solid(ellipse(x + side * 8.5, top + 64 + 25 * j, 4.6, 7), "#4f963c", depth=4, width=1)
    for x, y, turn in ((676, 346, 10), (742, 336, -20), (690, 414, 40), (762, 408, 0), (670, 484, -10), (744, 488, 20), (826, 508, 0), (1000, 342, 14),
                       (1066, 336, -16), (1124, 356, 30), (1022, 412, -30), (1096, 420, 0), (1000, 492, 16), (1072, 496, -12), (1130, 486, 24), (914, 526, 0)):
        _green(c, x, y, 34, 26, turn, 6)
    for k in range(12):
        a = 2 * math.pi * k / 12
        c.solid(ellipse(888 + 67 * math.cos(a), 398 + 67 * math.sin(a), 18, 17), "#f4f5e2", depth=8, width=2.2, edge="#94a067")
    _vein(c, 888, 398, 48)
    for x0, x1, top, low, pore in ((40, 560, 176, 500, 5), (640, 1160, 120, 560, 4)):
        _skin_row(c, x0, x1, top, 10)
        _skin_row(c, x0, x1, low, 10, pore)
        c.line([(x0, low + 42), (x1, low + 42)], 6, "#d9bb58")
    c.text(300, 40, "Plant X", 32)
    c.text(900, 40, "Plant Y", 32)
    tips = {"c4_mesophyll": ((116, 452), (90, 620)), "c4_sheath": ((206, 410), (300, 620)), "c3_mesophyll": ((1085, 246), (1112, 60)),
            "epidermis": ((452, 196), (490, 96))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q55: the thylakoid membrane --------------------------------------------

def make_thylakoid_membrane(spec) -> Path:
    c = Canvas(1200, 760)
    c.shape(rounded(14, 14, 1186, 300, 26), "#eaf4d9", depth=0)
    c.shape(rounded(14, 390, 1186, 746, 26), "#dcedf6", depth=0)
    for k in range(59):                                    # the double layer of lipids
        x = 24 + 19.9 * k
        for side in (-1, 1):
            y = 345 + side * 40
            for dx in (-3.6, 3.6):
                c.line([(x + dx, y - side * 6), (x + dx, 345 + side * 5)], 2.6, "#c99a52")
            c.solid(ellipse(x, y, 9, 9), "#e8b65f", depth=6, width=1.4, edge="#96682a")
    c.text(140, 44, "Stroma", 29, "#4a7434")
    c.text(200, 716, "Thylakoid lumen", 29, "#2f6f8f")
    # The four complexes.
    c.solid(smooth([(120, 292), (200, 276), (282, 292), (294, 350), (276, 420), (200, 444), (126, 420), (108, 350)], True), "#5fae55", depth=34, shadow=5, width=2.8)
    c.solid(ellipse(200, 348, 34, 30), "#a6dc8a", depth=14, width=1.8)
    c.solid(smooth([(452, 288), (510, 276), (568, 288), (574, 350), (566, 428), (510, 446), (454, 428), (446, 350)], True), "#d98a5a", depth=32, shadow=5, width=2.8)
    c.solid(smooth([(700, 280), (780, 262), (858, 280), (872, 350), (854, 416), (780, 434), (704, 416), (688, 350)], True), "#3f9a78", depth=34, shadow=5, width=2.8)
    c.solid(ellipse(780, 346, 34, 30), "#8fd8bb", depth=14, width=1.8)
    c.solid(rounded(1035, 292, 1109, 424, 22), "#9a7cc4", depth=24, shadow=4, width=2.6)
    c.solid(rounded(1057, 206, 1087, 300, 10), "#b9a2da", depth=12, width=2.2)
    for k, dx in enumerate((-44, 44, 0)):
        c.solid(ellipse(1072 + dx, 178 + (8 if k == 2 else 0), 42, 48), "#b9a2da" if k < 2 else "#a68bcf", depth=26, shadow=3, width=2.4)
    # The small carriers between them.
    for x, y, words in ((370, 345, "PQ"), (632, 432, "PC"), (872, 240, "Fd")):
        c.solid(ellipse(x, y, 29, 25), "#f6d879", depth=14, shadow=3, width=2.2, edge="#a8741e")
        c.text(x, y, words, 23, "#5f4210")
    c.solid(rounded(886, 128, 984, 184, 22), "#c9ccd6", depth=16, shadow=3, width=2.2)
    c.text(935, 156, "FNR", 23)
    ways = ([(236, 348), (336, 345)], [(402, 345), (450, 346)], [(566, 406), (604, 424)], [(658, 420), (704, 390)], [(812, 322), (850, 262)], [(884, 214), (906, 190)])
    for way in ways:
        c.arrow(way, 6, ELECTRON, 22)
    for x in (160, 742):                                   # light
        for off in (0, 26):
            c.arrow([(x - 34 + off, 170), (x + 4 + off, 258 - (14 if x > 700 else 0))], 6, "#f0b92e", 22)
        c.text(x - 26, 146, "light", 25, "#a87410")
    c.arrow(smooth([(160, 462), (190, 508), (246, 520)]), 6, LEADER, 24)
    c.text(118, 480, "H₂O", 27)
    c.text(330, 522, "O₂ + H⁺", 27)
    c.arrow([(536, 452), (536, 546)], 6, "#2f6fae", 26)
    c.text(536, 572, "H⁺", 27, "#2f6fae")
    for x, y in ((420, 612), (600, 640), (700, 560), (800, 620), (880, 540), (960, 634), (480, 668), (700, 690)):
        c.text(x, y, "H⁺", 24, "#2f6fae")
    c.arrow([(1072, 560), (1072, 440)], 8, "#2f6fae", 32)
    c.arrow([(935, 122), (935, 76)], 6, LEADER, 24)
    c.text(905, 48, "NADP⁺ → NADPH", 25)
    spots = {"photosystem_2": (200, 348), "cytochrome": (510, 356), "photosystem_1": (780, 346), "atp_synthase": (1072, 356)}
    for i, part in enumerate(spec.parts):
        c.badge(*spots[part], str(i + 1), 28)
    return c.save(spec.asset_id)


# ---- Q56: what each kind of chloroplast makes -------------------------------

def make_chloroplast_mutants(spec) -> Path:
    from otk.sets._support.chloroplast_diagrams import MUTANTS
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        base, tall = py + 322, 240
        for value in (0, 50, 100):
            y = base - tall * value / 100
            c.line([(px + 158, y), (px + 520, y)], 1.8 if value else 4, "#c3ccd6" if value else INK)
            c.text(px + 122, y, str(value), 23, "#5b6876")
        c.text(px + 156, py + 42, "% of healthy", 21, "#5b6876")
        for k, (words, colour, value) in enumerate(zip(("ATP", "NADPH"), ("#e08a3a", "#4f8fc4"), MUTANTS[part])):
            x = px + 250 + 172 * k
            if value:
                c.solid(rounded(x - 48, base - tall * value / 100, x + 48, base, 8), colour, depth=20, shadow=4, width=2.4)
            else:
                c.solid(rounded(x - 48, base - 5, x + 48, base, 2), colour, depth=2, width=1.4)
            c.text(x, base + 32, words, 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q57: the Calvin cycle --------------------------------------------------

def _carbons(c: Canvas, x, y, count, phosphates, colour="#4a5563") -> None:
    wide = 25
    left = x - wide * (count - 1) / 2
    c.line([(left - (24 if phosphates > 1 else 0), y), (left + wide * (count - 1) + (24 if phosphates else 0), y)], 5, "#7d8a99")
    for k in range(count):
        c.solid(ellipse(left + wide * k, y, 12.5, 12.5), colour, depth=9, shadow=1, width=1.6)
    for k in range(phosphates):
        c.solid(ellipse(left - 25 if k else left + wide * (count - 1) + 25, y, 11, 11), "#f0b92e", depth=7, shadow=1, width=1.6, edge="#a87410")


def make_calvin_steps(spec) -> Path:
    c = Canvas(1200, 880)
    c.shape(rounded(14, 14, 1186, 866, 40), "#eef6de", depth=0)
    _granum(c, 128, 756, 5, 70, 25)
    x, y, r = 580, 440, 262

    def on(angle, reach=r):
        return x + reach * math.cos(math.radians(angle)), y + reach * math.sin(math.radians(angle))

    def arc(start, stop, colour):
        path = [on(a) for a in range(start, stop + 1, 3)]
        c.line(path[:-4], 30, "#ffffff")
        c.arrow([*path[:-5], path[-1]], 19, colour, 56)
    arc(-70, 4, "#5fae55")
    arc(36, 142, "#d98a3a")
    arc(176, 248, "#8c6bb8")

    def card(cx, cy, words, count, phosphates, times):
        c.solid(rounded(cx - 108, cy - 46, cx + 108, cy + 46, 20), "#ffffff", depth=8, shadow=5, width=2.6)
        c.text(cx, cy - 22, f"{times} {words}", 25)
        _carbons(c, cx, cy + 17, count, phosphates)
    card(*on(-90), "RuBP", 5, 2, 3)
    card(on(20)[0] + 6, on(20)[1], "PGA", 3, 1, 6)
    card(on(160)[0] - 6, on(160)[1], "G3P", 3, 1, 6)
    c.arrow(smooth([(930, 120), (850, 150), (782, 232)]), 9, LEADER, 34)
    c.text(1012, 88, "3 CO₂", 31)
    for k in range(3):
        c.solid(ellipse(982 + 32 * k, 126, 12.5, 12.5), "#4a5563", depth=9, shadow=1, width=1.6)
    # Energy from the light reactions.
    for path, words, at in ((smooth([(912, 792), (820, 780), (748, 696)]), "6 ATP + 6 NADPH", (1000, 828)), (smooth([(168, 250), (250, 262), (318, 316)]), "3 ATP", (112, 242))):
        c.arrow(path, 8, "#c98a12", 30)
        c.text(*at, words, 27, "#8a5c08")
    c.arrow(smooth([(322, 584), (330, 680), (392, 784)]), 9, LEADER, 34)
    c.text(414, 826, "1 G3P", 27)
    c.text(x, y - 18, "Calvin", 40, "#4a7434")
    c.text(x, y + 28, "cycle", 40, "#4a7434")
    spots = {"fixation": on(-32), "reduction": on(88), "sugar_out": (332, 680), "regeneration": on(212)}
    for i, part in enumerate(spec.parts):
        c.badge(*spots[part], str(i + 1), 30)
    return c.save(spec.asset_id)
