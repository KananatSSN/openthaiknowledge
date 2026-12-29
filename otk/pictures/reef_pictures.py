"""Life tables, neighbours on a reef, poison in a food chain, enriched water and lost wolves.

Drawn with the illustration kit from ``otk.sets._support.reef_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

LEAF, STEM = "#6fae4a", "#3f6e2a"


def _fish(c: Canvas, x: float, y: float, size: float, colour: str, turn: float = 0, dead: bool = False, bands: bool = False) -> None:
    edge = mix(colour, "#1c2430", 0.55)

    flip = -1 if abs(turn) > 90 and not dead else 1        # keep a live fish the right way up

    def at(points):
        return place([(a, flip * b) for a, b in points], x, y, turn, size)
    c.solid(at(smooth([(-40, 0), (-76, -26), (-68, 0), (-76, 26)], True)), colour, depth=5 * size, width=2, edge=edge)
    c.solid(at(smooth([(-20, -22), (4, -44), (26, -20)], True)), colour, depth=4 * size, width=2, edge=edge)
    c.solid(at(smooth([(-50, 0), (-14, -27), (30, -25), (60, 0), (30, 25), (-14, 27)], True)), colour, depth=12 * size, shadow=2, width=2.4, edge=edge)
    if bands:
        for dx, h in ((-22, 21), (10, 27), (34, 21)):
            c.line(at([(dx, -h), (dx + 3, 0), (dx, h)]), 12 * size, edge)
            c.line(at([(dx, -h), (dx + 3, 0), (dx, h)]), 9 * size, "#ffffff")
    if dead:
        for s in (-1, 1):
            c.line(at([(35, -5 * s - 5), (47, 5 * s - 5)]), 2.6, INK)
    else:
        c.solid(at(ellipse(43, -6, 4.6, 4.6)), "#14181d", depth=0, width=1.6, edge="#ffffff")


# ---- Q96: life tables drawn as bars -----------------------------------------
def make_age_tables(spec) -> Path:
    from otk.sets._support.reef_diagrams import AGE_TABLES
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        x0, y0, high = px + 102, py + 314, 205
        for n in (0, 50, 100):
            y = y0 - high * n / 100
            c.line([(x0, y), (px + 556, y)], 1.8, "#d3dde6")
            c.text(x0 - 30, y, str(n), 23)
        for age, left in enumerate(AGE_TABLES[part]):
            x = x0 + 20 + 74 * age
            if left:
                c.solid(rounded(x, y0 - high * left / 100, x + 52, y0, 5), mix("#4f9fc0", "#2f5f94", age / 5), depth=10, shadow=2, width=2.4)
            c.text(x + 26, y0 - high * left / 100 - 17, str(left), 23)
            c.text(x + 26, y0 + 20, str(age), 24)
        c.line([(x0, y0 - high - 14), (x0, y0), (px + 558, y0)], 3.6, INK)
        c.text(px + 326, py + 362, "age (years)", 23, "#4a5a69", italic=True)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q97: neighbours on a reef ----------------------------------------------
def make_reef_neighbours(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#dff0f7")

    def coral(x, y, size, colour, seed=0):
        for turn, reach in ((-40, 100), (-14, 128), (14, 118), (40, 96)):
            arm = place(smooth([(0, 0), (4, -0.5 * reach), (0, -reach)]), x, y, turn + seed, size)
            c.line(arm, 27 * size, mix(colour, "#1c2430", 0.5))
            c.tube(arm, 22 * size, colour, depth=8 * size)
            for k in range(4):
                p = arm[min(len(arm) - 1, int(len(arm) * (0.35 + 0.2 * k)))]
                c.solid(ellipse(*p, 4.6 * size, 4.6 * size), mix(colour, "#ffffff", 0.6), depth=1, width=1)
    for part, (px, py) in zip(spec.parts, corners):
        c.solid(rounded(px + 10, py + 320, px + 566, py + 380, 18), "#e8d3a0", depth=8, width=2, edge="#a5884a")
        if part == "seaweed":                              # feathery weed grows over the coral
            coral(px + 150, py + 336, 1.0, "#e88a7a")
            coral(px + 330, py + 336, 0.94, "#d9cfc4", 5)
            for k in range(9):
                x = px + 224 + 41 * k
                h = 170 + 60 * math.sin(1.9 * k) + 12 * k
                h = min(h, 270)
                blade = smooth([(x, py + 344), (x - 11, py + 344 - h * 0.5), (x + 5, py + 344 - h)])
                c.line(blade, 6, "#2f6e3a")
                n = len(blade)
                for j in range(2, n, max(1, n // 13)):
                    bx, by = blade[j]
                    for s in (-1, 1):
                        c.line([(bx, by), (bx + s * 19 * (1 - 0.5 * j / n), by - 12)], 4.6, "#4f9f4a")
            c.line([(px + 200, py + 350), (px + 560, py + 350)], 8, "#2f6e3a")
        elif part == "clownfish":
            for k in range(17):
                t = -64 + 8 * k
                arm = place(smooth([(0, 0), (9 * math.sin(k), -66), (12 * math.sin(k + 1), -126 - 11 * (k % 3))]), px + 300, py + 306, t)
                c.line(arm, 21, "#8a3f78")
                c.tube(arm, 16, "#e59acb", depth=6)
            c.solid(smooth([(px + 216, py + 296), (px + 300, py + 278), (px + 384, py + 296), (px + 370, py + 352), (px + 230, py + 352)], True), "#c86aa8", depth=22, shadow=4, width=3, edge="#6a2a58")
            _fish(c, px + 214, py + 168, 0.98, "#f08a2a", 6, bands=True)
            _fish(c, px + 408, py + 206, 0.78, "#f08a2a", 172, bands=True)
        elif part == "remora":
            body = smooth([(px + 60, py + 176), (px + 150, py + 130), (px + 320, py + 116), (px + 470, py + 140), (px + 552, py + 184), (px + 470, py + 218), (px + 300, py + 232), (px + 150, py + 212)], True)
            c.solid(smooth([(px + 90, py + 172), (px + 26, py + 90), (px + 56, py + 176), (px + 36, py + 246)], True), "#8a9cab", depth=9, shadow=3, width=2.8, edge="#3a4a58")
            c.solid(smooth([(px + 270, py + 126), (px + 290, py + 48), (px + 356, py + 122)], True), "#8a9cab", depth=9, width=2.8, edge="#3a4a58")
            c.solid(body, "#9fb0bf", depth=32, shadow=5, width=3.2, edge="#3a4a58")
            c.solid(smooth([(px + 340, py + 218), (px + 290, py + 296), (px + 390, py + 226)], True), "#8a9cab", depth=9, width=2.8, edge="#3a4a58")
            for k in range(4):
                c.line(smooth([(px + 412 + 15 * k, py + 156), (px + 406 + 15 * k, py + 178), (px + 412 + 15 * k, py + 200)]), 3, "#3a4a58")
            c.solid(ellipse(px + 500, py + 166, 6, 6), "#14181d", depth=0, width=2, edge="#ffffff")
            c.line(smooth([(px + 540, py + 192), (px + 510, py + 200), (px + 486, py + 196)]), 3, "#3a4a58")
            c.solid(smooth([(px + 146, py + 238), (px + 118, py + 222), (px + 122, py + 262)], True), "#4a5560", depth=4, width=2)
            c.solid(smooth([(px + 140, py + 240), (px + 200, py + 226), (px + 266, py + 232), (px + 262, py + 248), (px + 200, py + 256)], True), "#5a6672", depth=8, shadow=2, width=2.4)
            for k in range(5):
                c.line([(px + 214 + 10 * k, py + 229), (px + 218 + 10 * k, py + 237)], 2.4, "#ffffff")
        else:                                              # crown-of-thorns feeding
            coral(px + 440, py + 336, 1.0, "#e88a7a")
            coral(px + 200, py + 342, 1.02, "#f3efe8", -4)
            X, Y = px + 232, py + 236
            for k in range(13):
                a = 360 * k / 13
                c.solid(place(smooth([(24, -14), (74, -11), (104, 0), (74, 11), (24, 14)], True), X, Y, a), "#8a5a9a", depth=9, shadow=2, width=2.4, edge="#4a2a58")
                for q in (50, 74, 94):
                    p = place([(q, 0), (q + 12, -13)], X, Y, a)
                    c.line(p, 3.4, "#e0503a")
            c.solid(ellipse(X, Y, 42, 42), "#9a6aaa", depth=17, width=2.6, edge="#4a2a58")
            for k in range(10):
                a = 0.63 * k
                c.line([(X + 14 * math.cos(a), Y + 14 * math.sin(a)), (X + 32 * math.cos(a), Y + 32 * math.sin(a) - 7)], 3.4, "#e0503a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q98: poison passed up a food chain -------------------------------------
def make_chain_poison(spec) -> Path:
    c = Canvas(1200, 800)
    c.solid(rounded(12, 12, 1188, 788, 30), "#e6f3fa", depth=0, width=2.2, edge="#c3ced9")
    c.solid([*smooth([(14, 330), (200, 318), (420, 332), (640, 318), (860, 332), (1030, 320), (1186, 330)]), (1186, 756), (1177, 777), (1156, 786), (44, 786), (23, 777), (14, 756)], "#a9d6e8", depth=14, width=2.6, edge="#4f8fab")

    def dots(points, r=7.4):
        for x, y in points:
            c.solid(ellipse(x, y, r, r), "#d9308a", depth=3, width=1.6)
    # plankton
    for k in range(17):
        x, y = 84 + 40 * (k % 5) + 9 * (k % 2), 520 + 48 * (k // 5) + 11 * (k % 3)
        if k % 3 == 0:
            c.solid(ellipse(x, y, 15, 11), "#8fc35a", depth=5, width=1.8, edge=STEM)
        elif k % 3 == 1:
            c.solid([(x - 14, y + 9), (x, y - 14), (x + 14, y + 9)], "#5fae8a", depth=4, width=1.8)
        else:
            c.solid(rounded(x - 17, y - 6, x + 17, y + 6, 6), "#b9d86a", depth=4, width=1.8, edge=STEM)
    dots(((102, 506), (226, 634)))
    for x, y in ((420, 470), (490, 540), (400, 600), (480, 660)):
        _fish(c, x, y, 0.72, "#f0c04a")
        dots(((x - 8, y + 3),))
    _fish(c, 760, 562, 2.0, "#6fa0b8")
    dots([(690 + 38 * k, 560 + (17 if k % 2 else -14)) for k in range(4)] + [(708 + 40 * k, 586 - 40 * (k % 2)) for k in range(3)])
    # wading bird
    X, Y = 1010, 250
    for dx in (-14, 14):
        c.line([(X + dx, Y + 60), (X + dx + 3, Y + 210), (X + dx + 26, Y + 218)], 7, "#6a5a3a")
    c.solid(smooth([(X - 90, Y + 40), (X - 30, Y - 34), (X + 40, Y - 26), (X + 76, Y + 20), (X + 40, Y + 72), (X - 30, Y + 74)], True), "#c3cdd6", depth=32, shadow=4, width=3, edge="#4a5560")
    neck = smooth([(X + 52, Y - 4), (X + 98, Y - 50), (X + 56, Y - 100), (X + 80, Y - 150)])
    c.line(neck, 29, "#4a5560")
    c.tube(neck, 23, "#dfe6ec", depth=8)
    c.solid(ellipse(X + 82, Y - 156, 25, 19), "#dfe6ec", depth=9, width=2.8, edge="#4a5560")
    c.solid([(X + 100, Y - 164), (X + 162, Y - 144), (X + 100, Y - 146)], "#e8a030", depth=4, width=2.4, edge="#7a4a10")
    c.solid(ellipse(X + 88, Y - 160, 4.4, 4.4), "#14181d", depth=0, width=1)
    c.solid(smooth([(X - 100, Y + 46), (X - 30, Y - 12), (X + 36, Y + 8), (X, Y + 50), (X - 60, Y + 62)], True), "#9aabb9", depth=13, width=2.4, edge="#4a5560")
    dots([(X - 56 + 23 * (k % 5) + 10 * (k // 5 % 2), Y + 2 + 21 * (k // 5)) for k in range(15)])
    for a, b in (((286, 572), (346, 572)), ((556, 566), (606, 566)), ((880, 500), (960, 400))):
        c.arrow([a, b], 9, INK, 28)
    places = {"plankton": ((170, 584), (150, 430)), "small_fish": ((508, 534), (470, 390)), "big_fish": ((770, 530), (720, 400)), "bird": ((980, 232), (830, 150))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    c.solid(ellipse(70, 74, 12, 12), "#d9308a", depth=4, width=2)
    c.text(172, 74, "pesticide", 28)
    return c.save(spec.asset_id)


# ---- Q99: what extra nutrients do -------------------------------------------
def make_enriched_water(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f3f8fb")
    for part, (px, py) in zip(spec.parts, corners):
        tone = {"nutrients": "#a9d9ea", "bloom": "#a9d0a0", "decay": "#a5a878", "fish_kill": "#8f9a90"}[part]
        left, right, top, low = px + 60, px + 560, py + 92, py + 374
        c.solid([(left, top), (right, top), (right, low), (left, low)], tone, depth=10, width=2.8, edge="#3f6a7a")
        c.solid([(left, low - 30), (right, low - 30), (right, low), (left, low)], "#8a6a44", depth=5, width=2.2, edge="#4a3418")
        green = {"nutrients": 9, "bloom": 70, "decay": 26, "fish_kill": 8}[part]
        if part == "nutrients":                            # pipe pouring fertiliser salts in
            c.line([(px + 98, py + 56), (px + 172, py + 56)], 45, INK)
            c.tube([(px + 98, py + 56), (px + 172, py + 56)], 39, "#9aa7b3", depth=14)
            c.solid(smooth([(px + 170, py + 40), (px + 214, py + 56), (px + 226, py + 104), (px + 188, py + 104), (px + 182, py + 74), (px + 170, py + 72)], True), "#c9a87a", depth=7, width=2.2)
            for k in range(26):
                X, Y = px + 130 + 330 * ((k * 0.618) % 1), py + 120 + 140 * ((k * k * 0.371) % 1)
                c.solid([(X, Y - 8), (X + 8, Y), (X, Y + 8), (X - 8, Y)], "#e08a2a", depth=3, width=1.4)
        for k in range(green):
            if part == "bloom":
                X, Y = left + 14 + 474 * ((k * 0.618) % 1), top + 8 + 46 * ((k * k * 0.371) % 1)
            elif part == "decay":
                X, Y = left + 20 + 460 * ((k * 0.618) % 1), low - 36 - 130 * ((k * k * 0.371) % 1) ** 2
            else:
                X, Y = left + 24 + 450 * ((k * 0.618) % 1), top + 14 + 40 * ((k * k * 0.371) % 1)
            colour = "#8a7a3a" if part in ("decay", "fish_kill") else "#4f9f3a"
            c.solid(ellipse(X, Y, 10, 8), colour, depth=4, width=1.6, edge=mix(colour, "#1c2430", 0.55))
        if part == "decay":                                # bacteria at work on the dead algae
            for k in range(26):
                X, Y = left + 24 + 452 * ((k * 0.7549) % 1), low - 44 - 96 * ((k * k * 0.263) % 1)
                c.solid(place(rounded(-12, -5, 12, 5, 5), X, Y, 47 * k), "#b05ab0", depth=4, width=1.6)
        bubbles = {"nutrients": 12, "bloom": 9, "decay": 4, "fish_kill": 1}[part]
        for k in range(bubbles):
            X, Y = left + 40 + 420 * ((k * 0.7549 + 0.2) % 1), top + 86 + 130 * ((k * 0.5698 + 0.1) % 1)
            c.solid(ellipse(X, Y, 9, 9), "#ffffff", depth=3, width=2, edge="#2f7fb0")
        if part == "fish_kill":
            for X, Y, t in ((px + 170, top + 14, 176), (px + 320, top + 20, 184), (px + 470, top + 12, 178)):
                _fish(c, X, Y, 0.8, "#c3cdd6", t, dead=True)
        elif part != "decay":
            _fish(c, px + 210, py + 262, 0.74, "#e8a04a")
            _fish(c, px + 420, py + 288, 0.74, "#e8a04a", 180 if part == "bloom" else 0)
        else:
            _fish(c, px + 300, top + 52, 0.74, "#e8a04a", -24)
    items = ((66, "diamond", "nutrient"), (326, "algae", "algae"), (540, "germ", "bacteria"), (812, "air", "oxygen"))
    for x, kind, words in items:
        if kind == "diamond":
            c.solid([(x, 846), (x + 11, 857), (x, 868), (x - 11, 857)], "#e08a2a", depth=4, width=1.8)
        elif kind == "algae":
            c.solid(ellipse(x, 857, 13, 10), "#4f9f3a", depth=5, width=1.8, edge="#24511a")
        elif kind == "germ":
            c.solid(rounded(x - 15, 850, x + 15, 864, 7), "#b05ab0", depth=5, width=1.8)
        else:
            c.solid(ellipse(x, 857, 11, 11), "#ffffff", depth=4, width=2.2, edge="#2f7fb0")
        c.text(x + 28 + 7.6 * len(words), 857, words, 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q100: after the wolves are gone ----------------------------------------
def make_wolves_removed(spec) -> Path:
    from otk.sets._support.reef_diagrams import WOLF_YEARS

    from .tally_pictures import _deer
    c = Canvas(1200, 820)
    c.solid(rounded(12, 12, 1188, 808, 30), "#f3f8f0", depth=0, width=2.2, edge="#c3ced9")
    x0, x1, y0, high = 90, 1160, 730, 420
    spots = {"before": 180, "boom": 470, "peak": 720, "crash": 1040}
    c.solid([(x0, y0 - high - 30), (x1, y0 - high - 30), (x1, y0), (x0, y0)], "#ffffff", depth=0, width=1.6, edge="#d3dde6")
    gone = 318
    c.solid([(x0, y0 - high - 30), (gone, y0 - high - 30), (gone, y0), (x0, y0)], "#e6edf3", depth=0, width=0.8, edge="#d3dde6")
    for j in range(23):
        c.line([(gone, y0 - high - 30 + 19.6 * j), (gone, y0 - high - 20 + 19.6 * j)], 3.4, "#5a6570")

    def curve(which, ends):
        pts = [(x0, y0 - high * ends[0])] + [(spots[k], y0 - high * v[which]) for k, v in WOLF_YEARS.items()] + [(x1, y0 - high * ends[1])]
        return smooth(pts)
    c.line(curve(1, (0.87, 0.16)), 8, "#4f9f3a")
    c.line(curve(0, (0.32, 0.28)), 8, "#a5602a")
    c.line([(x0, y0 - high - 34), (x0, y0), (x1 + 6, y0)], 4, INK)
    c.text((x0 + x1) / 2, y0 + 42, "time", 28)
    # scene above the graph: wolf, then its absence, thriving and starving deer
    X, Y = 176, 224

    def wolf(points):
        return [(X + a, Y + b) for a, b in points]
    grey, edge = "#8a94a0", "#3a4552"
    for dx in (-44, -30, 30, 44):
        c.line(wolf([(dx, -34), (dx + 2, 0)]), 11, edge)
        c.line(wolf([(dx, -34), (dx + 2, -2)]), 7, grey)
    c.solid(wolf(smooth([(-54, -58), (-100, -46), (-112, -18), (-88, -26), (-50, -38)], True)), grey, depth=6, width=2.4, edge=edge)
    c.solid(wolf(smooth([(-60, -60), (0, -70), (48, -78), (66, -52), (44, -28), (0, -24), (-52, -26)], True)), grey, depth=16, shadow=3, width=2.6, edge=edge)
    c.solid(wolf(smooth([(40, -76), (60, -104), (86, -100), (124, -78), (118, -66), (84, -60), (60, -46)], True)), grey, depth=11, width=2.6, edge=edge)
    for dx in (56, 74):
        c.solid(wolf([(dx, -96), (dx + 4, -124), (dx + 16, -98)]), grey, depth=3, width=2.2, edge=edge)
    c.solid(wolf(ellipse(88, -86, 3.6, 3.6)), "#14181d", depth=0, width=1)
    for x, size, face in ((430, 0.66, 1), (560, 0.72, -1), (668, 0.66, 1), (770, 0.72, -1)):
        _deer(c, x, 224, size, face)
    _deer(c, 1020, 224, 0.8, 1, True)
    for a, b in ((x0, 292), (346, 866), (926, x1)):
        c.line([(a, 230), (b, 230)], 5, "#8fae5a" if a < 900 else "#c9a86a")
    c.text(972, y0 - high * 0.8, "deer", 27, "#7a4214")
    c.text(1096, y0 - high * 0.15 + 30, "plants", 27, "#2f6e24")
    for i, part in enumerate(spec.parts):
        x = spots[part]
        y = y0 - high * max(WOLF_YEARS[part]) - (46 if part != "peak" else 40)
        c.badge(x, max(y, 276), str(i + 1))
        for j in range(30):
            Y1 = max(y, 276) + 30 + 15 * j
            if Y1 < y0 - 8:
                c.line([(x, Y1), (x, Y1 + 6)], 2, "#8a97a5")
    return c.save(spec.asset_id)
