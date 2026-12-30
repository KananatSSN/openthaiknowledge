"""Tree shapes, a lake cut open, growth counts, survivors, rock to forest, and yearly growth.

Drawn with the illustration kit from ``otk.sets._support.taiga_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.taiga_diagrams import ALIVE, GROWTH, YIELDS

from .illustration import INK, Canvas, ellipse, place, rounded, smooth
from .process_pictures import _letters, _panels

GREEN, LEAF_EDGE = "#6aa84a", "#24521a"
BARK, BARK_EDGE = "#9a6a40", "#4a2a10"


def _crown(c, x, y, wide, tall, tone, lumps=9, phase=0.0):
    pts = []
    for t in range(60):
        a = math.tau * t / 60
        k = 1 + 0.075 * math.sin(lumps * a + phase)
        pts.append((x + wide * k * math.cos(a), y + tall * k * math.sin(a)))
    c.solid(smooth(pts, True), tone, depth=min(wide, tall) * 0.34, shadow=3, width=2.8, edge=LEAF_EDGE)


# ---- Q72: tree shapes -----------------------------------------------------------------------------
def make_four_tree_shapes(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef6fb")
    ground = {"spruce": ("#f6fafd", "#a8bccc"), "acacia": ("#e4c878", "#9a7a2a"), "kapok": ("#8a6a3a", "#4a2f10"), "willow": ("#c0c49a", "#6a7048")}
    for part, (px, py) in zip(spec.parts, corners):
        tone, edge = ground[part]
        c.solid(smooth([(px + 80, py + 330), (px + 240, py + 322), (px + 400, py + 332), (px + 562, py + 324)]) + [(px + 562, py + 376), (px + 80, py + 376)], tone, depth=4, width=2, edge=edge)
        cx = px + 318
        if part == "spruce":
            for k in range(26):
                a, b = 84 + 474 * (k * 0.7549 % 1), 34 + 270 * (k * 0.5698 % 1)
                if abs(a - 318) > 24 + b * 0.36:
                    c.solid(ellipse(px + a, py + b, 5, 5), "#ffffff", depth=1, width=1.4, edge="#a8c0d4")
            c.solid([(cx - 12, py + 290), (cx + 12, py + 290), (cx + 14, py + 334), (cx - 14, py + 334)], BARK, depth=4, width=2.4, edge=BARK_EDGE)
            for k in range(6):
                y = py + 262 - 35 * k
                half = 108 - 16 * k
                c.solid(smooth([(cx, y - 58), (cx + half * 0.5, y - 12), (cx + half, y + 36), (cx + half * 0.4, y + 27), (cx, y + 34), (cx - half * 0.4, y + 27), (cx - half, y + 36), (cx - half * 0.5, y - 12)], True), "#3f7a52", depth=11, shadow=1, width=2.6, edge="#143420")
                c.line(smooth([(cx - half * 0.86, y + 26), (cx - half * 0.5, y - 2), (cx - half * 0.2, y - 27)]), 5, "#ffffff")
        elif part == "acacia":
            c.solid(ellipse(px + 528, py + 60, 25, 25), "#f8c83a", depth=7, width=2, edge="#b87a10")
            for path, w in (([(cx, py + 330), (cx - 3, py + 236), (cx + 5, py + 190)], 21), ([(cx + 3, py + 204), (cx - 52, py + 156), (cx - 112, py + 124)], 11), ([(cx + 3, py + 204), (cx + 54, py + 156), (cx + 116, py + 124)], 11), ([(cx + 3, py + 200), (cx, py + 122)], 10)):
                c.line(smooth(path) if len(path) > 2 else path, w + 5, BARK_EDGE)
                c.line(smooth(path) if len(path) > 2 else path, w, BARK)
            c.solid(smooth([(cx - 196, py + 122), (cx - 130, py + 82), (cx, py + 68), (cx + 130, py + 82), (cx + 196, py + 122), (cx + 100, py + 134), (cx, py + 130), (cx - 100, py + 134)], True), "#8aa83f", depth=15, shadow=3, width=2.8, edge="#3f5214")
            for k in range(13):
                x = px + 100 + 36 * k
                c.line([(x, py + 330), (x - 6, py + 308)], 3, "#9a7a2a")
                c.line([(x, py + 330), (x + 5, py + 304)], 3, "#9a7a2a")
        elif part == "kapok":
            for x, r, y in ((116, 54, 252), (206, 44, 268), (446, 52, 260), (512, 40, 250)):
                _crown(c, px + x, py + y, r, r * 0.86, "#3f8a4a", 8)
            c.solid([(cx - 17, py + 118), (cx + 17, py + 118), (cx + 24, py + 236), (cx + 48, py + 292), (cx + 86, py + 336), (cx + 24, py + 326), (cx, py + 340), (cx - 24, py + 326), (cx - 86, py + 336), (cx - 48, py + 292), (cx - 24, py + 236)], "#b8a888", depth=11, shadow=3, width=3, edge="#5a4a30")
            for s in (-1, 1):
                c.line(smooth([(cx + 9 * s, py + 232), (cx + 18 * s, py + 290), (cx + 44 * s, py + 326)]), 2.6, "#5a4a30")
            for x, y, w in ((-74, 100, 72), (74, 98, 72), (0, 74, 88)):
                _crown(c, cx + x, py + y, w, 38, "#5aa84a", 10)
        else:
            for k in range(5):
                y = 62 + 34 * k
                c.arrow(smooth([(px + 100 + 14 * k, py + y), (px + 180 + 14 * k, py + y - 9), (px + 260 + 14 * k, py + y + 5), (px + 350 + 14 * k, py + y - 3)]), 4, "#8ab0c8", 17)
            for s in (-1, 1):
                for reach in (70, 128, 176):
                    c.line(smooth([(cx, py + 328), (cx + reach * 0.5 * s, py + 318), (cx + reach * s, py + 312)]), 7, BARK_EDGE)
            for k in range(23):
                x = cx - 192 + 17.4 * k
                y = py + 306 - 9 * math.sin(math.pi * k / 22) - (7 if k % 2 else 0)
                c.solid(place(smooth([(-17, 0), (0, -10), (17, 0), (0, 10)], True), x, y, -35 + 70 * (k % 2)), "#7a9a4a", depth=4, shadow=1, width=2, edge="#3a4a18")
                if k % 5 == 2:
                    c.solid(ellipse(x, y - 14, 6, 10), "#f0e090", depth=2, width=1.6, edge="#8a7a20")
            c.solid(ellipse(px + 132, py + 330, 34, 20), "#b0b4b8", depth=7, width=2.4, edge="#5a6066")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q73: a lake cut open -------------------------------------------------------------------------------
def make_lake_cut_open(spec) -> Path:
    c = Canvas(1200, 800)
    c.solid([(30, 40), (1170, 40), (1170, 214), (30, 214)], "#e2f2fc", depth=0, width=0.6, edge="#e2f2fc")
    c.solid(ellipse(1050, 100, 36, 36), "#f8d03a", depth=9, width=2.4, edge="#b87a10")
    bed = smooth([(30, 178), (150, 200), (270, 262), (390, 400), (520, 560), (700, 632), (880, 600), (1000, 470), (1090, 280), (1170, 186)])
    water = [(p[0], max(p[1], 212)) for p in bed]
    c.solid([(120, 212), *[p for p in water if 120 < p[0] < 1150], (1150, 212)], "#8accec", depth=0, width=1, edge="#5a9abc")
    inside = [p for p in bed if p[1] >= 396]
    c.solid([inside[0], *inside, inside[-1]], "#3f6a9a", depth=0, width=1, edge="#3f6a9a")
    c.solid([*bed, (1170, 760), (30, 760)], "#a87a4a", depth=6, width=3.4, edge="#5a3a18")
    ooze = [p for p in bed if 470 < p[0] < 950]
    c.line(ooze, 21, "#5a4028")
    for k in range(12):
        t = ooze[int((len(ooze) - 1) * (k + 0.5) / 12)]
        c.solid(place(ellipse(0, 0, 9, 4), t[0], t[1] - 11, 40 * math.sin(k * 5)), "#c0a068", depth=1, width=1.6, edge="#3a2408")
    c.line([(120, 212), (1150, 212)], 4, "#3f8ab0")
    for t in range(400, 1040, 34):
        c.line([(t, 396), (t + 18, 396)], 3, "#ffffff")
    c.text(790, 372, "light ends here", 24, "#12324a")
    # rooted plants
    for x, base, tip in ((176, 214, 128), (200, 226, 112), (226, 238, 132), (252, 252, 146)):
        c.line(smooth([(x, base), (x + 4, (base + tip) / 2), (x - 3, tip)]), 6, "#3f7a2a")
        c.solid(ellipse(x - 3, tip + 13, 6, 18), "#8a4f20", depth=3, width=2, edge="#3f2008")
    for x, base in ((296, 292), (330, 330)):
        c.line(smooth([(x, base), (x + 9, (base + 212) / 2), (x + 4, 216)]), 4, "#3f7a2a")
        c.solid(ellipse(x + 4, 210, 30, 8), "#5aa84a", depth=4, width=2.2, edge=LEAF_EDGE)
    c.solid(ellipse(338, 197, 11, 9), "#f4a8c0", depth=3, width=1.8, edge="#8a2f4a")
    # plankton
    for k in range(46):
        x, y = 440 + 590 * (k * 0.7549 % 1), 236 + 116 * (k * 0.5698 % 1)
        if k % 3 == 0:
            c.solid(place(ellipse(0, 0, 10, 4), x, y, 60 * math.sin(k)), "#4a9a3a", depth=1, width=1.5, edge="#174010")
        else:
            c.solid(ellipse(x, y, 5, 5), "#7ac04a", depth=1, width=1.5, edge="#174010")
    # a deep fish
    c.solid(smooth([(640, 494), (672, 474), (722, 480), (748, 494), (722, 508), (672, 512)], True), "#a8b4c4", depth=7, shadow=1, width=2.6, edge="#2a3444")
    c.solid([(746, 494), (774, 476), (768, 494), (774, 512)], "#a8b4c4", depth=3, width=2.4, edge="#2a3444")
    c.solid(ellipse(662, 490, 4, 4), "#101820", depth=0, width=1, edge="#101820")
    tips = {"shore": ((226, 180), (120, 90)), "open": ((580, 270), (520, 120)), "deep": ((830, 500), (1050, 560)), "bed": ((640, 616), (500, 710))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q74: growth counts ----------------------------------------------------------------------------------------
def make_four_growth_counts(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fafafa")
    for part, (px, py) in zip(spec.parts, corners):
        x0, y0 = px + 112, py + 318
        step, unit = 74, 3.7
        for v in (20, 40, 60):
            c.line([(x0, y0 - v * unit), (x0 + 430, y0 - v * unit)], 1.8, "#dfe4ea")
            c.text(x0 - 22, y0 - v * unit, str(v), 20)
        pts = [(x0 + 26 + step * k, y0 - n * unit) for k, n in enumerate(GROWTH[part])]
        c.line(pts, 5, "#c0482a")
        for k, (x, y) in enumerate(pts):
            c.solid(ellipse(x, y, 9, 9), "#f08a5a", depth=3, width=2.2, edge="#6a1f0a")
            c.text(x, y0 + 21, str(k + 1), 20)
        c.arrow([(x0, y0), (x0, py + 52)], 4, INK, 18)
        c.arrow([(x0, y0), (x0 + 446, y0)], 4, INK, 18)
        c.text(px + 230, py + 44, "number of animals", 20)
        c.text(x0 + 216, y0 + 48, "time", 21)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q75: ten young over time ------------------------------------------------------------------------------------------
def make_ten_young_over_time(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f9faf6")

    def chick(x, y, living):
        body, edge = ("#f4c04a", "#7a5208") if living else ("#eceef0", "#c0c6cc")
        c.solid(ellipse(x, y + 6, 15, 13), body, depth=5 if living else 0, width=2, edge=edge)
        c.solid(ellipse(x + 7, y - 10, 9.6, 9.6), body, depth=3 if living else 0, width=2, edge=edge)
        c.solid([(x + 15, y - 13), (x + 24, y - 9), (x + 15, y - 6)], "#e8803a" if living else "#eceef0", depth=0, width=1.4, edge=edge)
        if living:
            c.solid(ellipse(x + 9, y - 12, 1.8, 1.8), INK, depth=0, width=0.6, edge=INK)
    for part, (px, py) in zip(spec.parts, corners):
        for row, n in enumerate(ALIVE[part]):
            y = py + 78 + 78 * row
            c.text(px + 104, y, ("born", "young", "grown", "old")[row], 21)
            if row:
                c.line([(px + 74, y - 39), (px + 560, y - 39)], 1.6, "#dfe2da")
            for k in range(10):
                chick(px + 166 + 42 * k, y, k < n)
    chick(360, 857, True)
    c.text(436, 857, "alive", 25)
    chick(690, 857, False)
    c.text(766, 857, "dead", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q76: bare rock to forest ------------------------------------------------------------------------------------------------
def make_bare_rock_to_forest(spec) -> Path:
    c = Canvas(1200, 800)
    c.solid(rounded(30, 30, 1170, 770, 20), "#e8f4fb", depth=0, width=2, edge="#b8d0de")
    top = smooth([(30, 560), (170, 556), (330, 548), (480, 540), (640, 528), (800, 514), (980, 500), (1170, 492)])
    rock = smooth([(30, 566), (170, 566), (330, 572), (480, 584), (640, 604), (800, 634), (980, 664), (1170, 684)])
    c.solid([*top, *reversed(rock)], "#7a5230", depth=3, width=2.4, edge="#3f2408")
    c.solid([*rock, (1170, 768), (30, 768)], "#b4b8bc", depth=8, width=3, edge="#5a6066")
    for pts in ([(110, 600), (150, 640), (140, 700)], [(330, 610), (380, 660), (370, 730)], [(900, 700), (930, 740)]):
        c.line(pts, 3, "#7a8086")
    # crusts and moss
    for x, r, tone in ((70, 22, "#c8b84a"), (118, 27, "#9ab87a"), (172, 21, "#d8a04a"), (222, 25, "#7aa04a"), (262, 17, "#c8b84a")):
        y = 558 - (x - 30) * 0.02
        c.solid(smooth([(x - r, y), (x - r * 0.6, y - 11), (x, y - 15), (x + r * 0.6, y - 10), (x + r, y), (x, y + 5)], True), tone, depth=4, width=2, edge="#4a4a18")
    # grass
    for k in range(19):
        x = 318 + 12.4 * k
        y = 549 - (x - 330) * 0.055
        for lean in (-9, 2, 11):
            c.line(smooth([(x, y), (x + lean * 0.4, y - 30), (x + lean, y - 52 - 9 * (k % 3))]), 3.4, "#6a9a34")
        if k % 4 == 1:
            c.solid(ellipse(x + 2, y - 70, 7, 7), "#f0d84a" if k % 8 == 1 else "#e47aa0", depth=2, width=1.6, edge="#7a4a10")
    # bushes
    for x, y, w in ((604, 494, 46), (688, 480, 58), (772, 480, 45)):
        for a in (-17, 0, 17):
            c.line([(x, y + 42), (x + a, y + 4)], 6, BARK_EDGE)
        _crown(c, x, y - 8, w, 42, "#7ab04a", 9)
    # trees
    for x, y, tall in ((880, 506, 250), (980, 498, 320), (1088, 494, 280)):
        c.solid([(x - 14, y + 4), (x - 9, y - tall * 0.6), (x + 9, y - tall * 0.6), (x + 14, y + 4)], BARK, depth=6, width=2.6, edge=BARK_EDGE)
        _crown(c, x, y - tall * 0.72, 62, tall * 0.35, "#3f8a42", 10, x)
    c.arrow([(60, 736), (1140, 736)], 6, "#ffffff", 26)
    c.text(600, 706, "hundreds of years", 26, "#26303a")
    tips = {"crust": ((118, 548), (140, 440)), "grass": ((430, 512), (420, 390)), "bush": ((688, 450), (660, 330)), "forest": ((940, 260), (820, 150))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q79: area and rate --------------------------------------------------------------------------------------------------------------
def make_area_and_rate_bars(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fafbfc")
    for part, (px, py) in zip(spec.parts, corners):
        area, rate = YIELDS[part]
        x0 = px + 96
        for y, value, full, tone, edge, title in ((128, area, 332, "#5a9ad8", "#1f3f6a", "area, million square kilometres"), (276, rate, 2500, "#6ab04a", "#24521a", "grams made on 1 square metre a year")):
            c.text(px + 318, py + y - 48, title, 21)
            c.solid(rounded(x0, py + y - 26, x0 + 360, py + y + 26, 7), "#eceff2", depth=0, width=1.6, edge="#c8d0d8")
            c.solid(rounded(x0, py + y - 26, x0 + max(8, 360 * value / full), py + y + 26, min(7, max(4, 180 * value / full))), tone, depth=8 if value / full > 0.1 else 0, width=2.4, edge=edge)
            c.text(x0 + 412, py + y, f"{value:g}", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)
