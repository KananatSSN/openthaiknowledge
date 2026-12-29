"""Animals and trees on maps, a wetland's food ladder, fires, forest plots and biomes.

Drawn with the illustration kit from ``otk.sets._support.habitat_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from .brood_pictures import _fish
from .illustration import LEADER, Canvas, blob, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels


def _tree(c: Canvas, x, ground, tall, wide, colour, trunk="#8a5f36", crown=0.55) -> None:
    """A tree with a lumpy crown; ``crown`` is the share of its height that is leaves."""
    dark = mix(colour, "#101820", 0.45)
    top = ground - tall
    c.solid([(x - wide * 0.09, ground), (x - wide * 0.05, top + tall * crown * 0.7), (x + wide * 0.05, top + tall * crown * 0.7), (x + wide * 0.09, ground)], trunk, depth=4, width=1.8,
            edge=mix(trunk, "#101820", 0.5))
    middle, half = top + tall * crown / 2, tall * crown / 2
    points = [(x + wide / 2 * (1 + 0.12 * math.cos(5 * a + x)) * math.cos(a), middle + half * (1 + 0.1 * math.sin(4 * a + x)) * math.sin(a)) for a in (2 * math.pi * k / 14 for k in range(14))]
    c.solid(smooth(points, True), colour, depth=wide * 0.2, shadow=2, width=2, edge=dark)


# ---- Q112: how a population is spread ---------------------------------------

def make_spread_maps(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        rng = Random(12)
        ground = {"penguins": "#e9f1f7", "elephants": "#ecdcae", "dandelions": "#cbe3a5", "stream_trees": "#efe2bd"}[part]
        c.shape(rounded(px + 6, py + 6, px + 570, py + 385, 16), ground, depth=0)
        if part == "penguins":
            for row in range(4):
                for k in range(7 - row % 2):
                    x, y = px + 78 + 72 * k + 36 * (row % 2) + rng.uniform(-3, 3), py + 72 + 84 * row + rng.uniform(-3, 3)
                    if row == 0 and k == 0:
                        continue
                    c.solid(ellipse(x, y + 26, 25, 10), "#a8a196", depth=4, width=1.8, edge="#5f5a50")
                    c.solid(ellipse(x, y, 16, 27), "#2a3440", depth=9, width=1.8)
                    c.solid(ellipse(x, y + 6, 10, 19), "#ffffff", depth=4, width=1)
                    c.solid([(x - 4, y - 14), (x + 4, y - 14), (x, y - 6)], "#f0a02e", depth=2, width=1)
        elif part == "elephants":
            for hx, hy, n in ((px + 190, py + 130, 6), (px + 396, py + 264, 7)):
                for k in range(n):
                    a = 2.4 * k + 0.5
                    r = 34 * math.sqrt(k + 0.3)
                    x, y = hx + 1.3 * r * math.cos(a), hy + r * math.sin(a)
                    s = 0.72 if k in (2, 4) else 1.0
                    skin, dark = "#8f98a3", "#3f4852"
                    c.line(smooth([(x + 30 * s, y), (x + 46 * s, y + 4 * s), (x + 56 * s, y - 5 * s)], steps=5), 9 * s, dark)
                    c.solid(ellipse(x, y, 27 * s, 18 * s), skin, depth=13, shadow=2, width=2, edge=dark)
                    for side in (-1, 1):
                        c.solid(ellipse(x + 22 * s, y + side * 15 * s, 9 * s, 13 * s, side * 24), mix(skin, "#ffffff", 0.18), depth=4, width=1.6, edge=dark)
                    c.solid(ellipse(x + 28 * s, y, 13 * s, 11 * s), skin, depth=7, width=1.8, edge=dark)
        elif part == "dandelions":
            placed = []
            while len(placed) < 25:
                x, y = px + rng.uniform(40, 540), py + rng.uniform(34, 356)
                if (x < px + 100 and y < py + 100) or any(math.dist((x, y), q) < 34 for q in placed):
                    continue
                placed.append((x, y))
                for k in range(5):
                    a = 2 * math.pi * k / 5 + x
                    c.line([(x, y), (x + 19 * math.cos(a), y + 19 * math.sin(a))], 7, "#5f9a3a")
                c.solid(ellipse(x, y, 11, 11), "#f7cf2e", depth=6, width=1.6, edge="#a87a0c")
        else:
            stream = smooth([(px + 32, py + 292), (px + 130, py + 250), (px + 250, py + 190), (px + 370, py + 210), (px + 470, py + 130), (px + 542, py + 76)], steps=16)
            c.line(stream, 47, "#5f9fc4")
            c.line(stream, 41, "#a9d3ea")
            for k in range(3, len(stream) - 5, 7):
                (ax, ay), (bx, by) = stream[k - 1], stream[k + 1]
                size = math.hypot(bx - ax, by - ay)
                for side in (-1, 1):
                    r = 46 + rng.uniform(0, 14)
                    x, y = stream[k][0] - side * r * (by - ay) / size, stream[k][1] + side * r * (bx - ax) / size
                    if px + 36 < x < px + 540 and py + 34 < y < py + 356:
                        c.solid(blob(x, y, 25, 23, 0.09, k * 3 + side), "#4f9a4a", depth=14, shadow=3, width=2, edge="#1f4f1c")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q115: a substance climbing the food web --------------------------------

def make_food_ladder(spec) -> Path:
    c = Canvas(1200, 880)
    c.shape(rounded(20, 20, 1180, 860, 24), "#eaf5fa", depth=0)
    c.shape([(20, 420), (1180, 420)] + [(1156 + 24 * math.cos(t * math.pi / 16), 836 + 24 * math.sin(t * math.pi / 16)) for t in range(9)]
            + [(44 - 24 * math.sin(t * math.pi / 16), 836 + 24 * math.cos(t * math.pi / 16)) for t in range(9)], "#c3e1ee", depth=0)
    c.line(smooth([(24, 420), (300, 414), (600, 424), (900, 414), (1176, 420)]), 4, "#7fb4cc")
    rng = Random(115)

    def dots(count, x, y, rx, ry):
        for k in range(count):
            a, r = 2.39996 * k, math.sqrt((k + 0.5) / count)
            c.solid(ellipse(x + rx * r * math.cos(a), y + ry * r * math.sin(a), 6.5, 6.5), "#c0282a", depth=4, width=1.2)
    # Green threads.
    for k in range(17):
        x = 110 + 17 * k
        c.line(smooth([(x, 842), (x + rng.uniform(-16, 16), 790), (x + rng.uniform(-22, 22), 730), (x + rng.uniform(-20, 20), 676)]), 9, "#3f8a3a")
        c.line(smooth([(x + 3, 842), (x + 3 + rng.uniform(-10, 10), 800), (x + rng.uniform(-14, 14), 750)]), 5, "#7fbf5a")
    dots(1, 250, 770, 1, 1)
    # A pond snail.
    c.solid(smooth([(452, 790), (470, 760), (520, 770), (600, 776), (640, 792), (600, 804), (480, 806)], True), "#c9b48a", depth=14, shadow=3, width=2.6, edge="#6a5424")
    for dy in (-18, -4):
        c.line([(464, 772), (440, 762 + dy)], 5, "#6a5424")
    c.solid(ellipse(560, 724, 78, 66), "#a8743a", depth=36, shadow=4, width=3, edge="#5a3414")
    c.line([(560 + (62 - 3.2 * k) * math.cos(0.45 * k + 0.4), 724 + (52 - 2.7 * k) * math.sin(0.45 * k + 0.4)) for k in range(19)], 5, "#5a3414")
    dots(4, 560, 724, 44, 38)
    # A small fish.
    _fish(c, 500, 530, 1.35, "#8fa9b8", 1)
    dots(9, 486, 532, 66, 30)
    # An openbill stork standing in the water.
    for x in (900, 944):
        c.line([(x, 470), (x - 4, 600), (x + 4, 770)], 10, "#a85a5a")
        c.line([(x - 26, 776), (x + 4, 768), (x + 38, 778)], 8, "#a85a5a")
    c.solid(smooth([(1040, 300), (1110, 370), (1130, 440), (1050, 420), (980, 380)], True), "#2f3640", depth=12, width=2.6)
    neck = smooth([(850, 350), (800, 290), (826, 214), (806, 142)])
    c.line(neck, 41, "#7d8a99")
    c.line(neck, 35, "#fafcfd")
    c.solid(smooth([(820, 360), (880, 284), (980, 272), (1072, 326), (1080, 410), (1000, 466), (890, 470), (828, 424)], True), "#fafcfd", depth=44, shadow=6, width=3, edge="#7d8a99")
    c.solid(smooth([(940, 310), (1050, 340), (1104, 410), (1020, 420), (950, 390)], True), "#dfe6ec", depth=16, width=2.4, edge="#7d8a99")
    c.solid(ellipse(800, 128, 37, 31), "#fafcfd", depth=18, width=2.8, edge="#7d8a99")
    c.solid(smooth([(774, 112), (706, 128), (640, 170), (700, 150), (770, 134)], True), "#b98a5a", depth=8, width=2.4, edge="#5a3c1c")
    c.solid(smooth([(774, 140), (720, 172), (640, 184), (704, 194), (780, 156)], True), "#b98a5a", depth=8, width=2.4, edge="#5a3c1c")
    c.shape(ellipse(792, 122, 5, 5), "#101820", depth=0)
    dots(46, 938, 376, 102, 72)
    # Who eats whom.
    for path in ([(386, 772), (424, 772)], [(556, 646), (548, 616), (528, 594)], [(650, 700), (760, 610), (838, 480)], [(640, 520), (740, 480), (812, 432)]):
        c.arrow(smooth(path) if len(path) > 2 else path, 8, LEADER, 30)
    c.solid(ellipse(70, 62, 9, 9), "#c0282a", depth=5, width=1.4)
    c.text(176, 62, "substance X", 27)
    tips = {"algae": ((160, 740), (80, 600)), "snail": ((610, 756), (720, 800)), "small_fish": ((470, 482), (330, 420)), "stork": ((1050, 380), (1120, 230))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q117: fire and the forest ----------------------------------------------

def make_forest_fires(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        rng = Random(117)
        top = py + 262
        c.shape(rounded(px + 6, py + 6, px + 570, py + 385, 16), {"new_lava": "#f3e3dc", "burnt_soil": "#ebe7e2"}.get(part, "#e6f2f8"), depth=0)
        if part == "new_lava":
            c.solid(smooth([(px + 300, py + 200), (px + 380, py + 60), (px + 420, py + 52), (px + 462, py + 64), (px + 560, py + 200)]) + [(px + 566, py + 262), (px + 260, py + 262)], "#8a7f7c", depth=20, width=2.4,
                    edge="#4a4240")
            for k in range(4):
                c.solid(ellipse(px + 420 - 26 * k, py + 48 - 7 * k + 4, 25 + 3 * k, 13), "#cfc8c4", depth=6, width=0.8, edge="#b0a8a4")
            c.solid(smooth([(px + 10, top - 6), (px + 120, top - 22), (px + 260, top), (px + 400, top - 18), (px + 566, top - 4)]) + [(px + 566, py + 380), (px + 10, py + 380)], "#4f4a4c", depth=22, width=2.6,
                    edge="#24201f")
            for k in range(15):
                x, y = px + rng.uniform(40, 520), top + rng.uniform(18, 98)
                c.line(smooth([(x - 28, y), (x, y + rng.uniform(-10, 10)), (x + 26, y + 4)], steps=4), 3.4, "#8a8284" if k % 4 else "#e0703a")
        else:
            c.solid([(px + 8, top), (px + 568, top), (px + 568, py + 380), (px + 8, py + 380)], "#9c7048", depth=10, width=2.2, edge="#5a3c1c")
            c.shape([(px + 9, top), (px + 567, top), (px + 567, top + 15), (px + 9, top + 15)], {"burnt_soil": "#3a3432"}.get(part, "#7fae52"), depth=0)
            for k in range(12):                            # roots and seeds left in the soil
                x = px + 46 + 43 * k
                if k % 2:
                    c.line(smooth([(x, top + 14), (x - 8, top + 46), (x + 9, top + 84)]), 5, "#e3c79a")
                    c.line(smooth([(x - 4, top + 40), (x - 20, top + 60)], steps=4), 3.4, "#e3c79a")
                else:
                    c.solid(ellipse(x, top + 50 + 14 * math.sin(k), 8, 6), "#f0d58a", depth=4, width=1.6, edge="#7a5a1c")
        if part == "burnt_soil":
            for x, tall in ((px + 130, 172), (px + 250, 206), (px + 372, 160), (px + 486, 190)):
                c.line([(x, top + 6), (x + 4, top - tall)], 17, "#2a2523")
                for side, at in ((-1, 0.62), (1, 0.78)):
                    c.line([(x + 2, top - tall * at), (x + side * 36, top - tall * at - 34)], 8, "#2a2523")
            for x in (px + 190, px + 306, px + 436):
                c.line(smooth([(x, top - 8), (x + 12, top - 34), (x - 8, top - 60), (x + 6, top - 92)]), 7, "#b9b2ac", 0.7)
                c.line([(x + 20, top + 2), (x + 20, top - 18)], 4, "#5f9a3a")
                c.solid(ellipse(x + 27, top - 20, 9, 5, -30), "#7fbf5a", depth=3, width=1.2)
        elif part == "packed_fuel":
            for x, tall in ((px + 130, 214), (px + 300, 226), (px + 470, 210)):
                _tree(c, x, top + 6, tall, 120, "#7fae5a", crown=0.5)
            for k in range(44):
                x = px + 26 + 12.2 * k
                tall = rng.uniform(70, 124)
                lean = rng.uniform(-11, 11)
                c.line([(x, top + 6), (x + lean, top - tall)], 6, "#8a9a3a")
                for j in range(3):
                    y = top - tall * (0.5 + 0.22 * j)
                    c.solid(ellipse(x + lean * (0.5 + 0.22 * j) + (9 if (j + k) % 2 else -9), y, 14, 5, 34 if (j + k) % 2 else -34), "#a9b84a", depth=3, width=1.1, edge="#5a6a1c")
            for k in range(26):
                x = px + 28 + 20.5 * k
                c.solid(ellipse(x, top + 4, 14, 6, rng.uniform(-24, 24)), "#c98a3a", depth=3, width=1.2, edge="#6a4414")
        elif part == "open_forest":
            for x, tall in ((px + 126, 208), (px + 296, 222), (px + 466, 204)):
                _tree(c, x, top + 6, tall, 136, "#8fbf5a", crown=0.5)
            for k in range(30):
                x = px + 24 + 18 * k
                for lean in (-7, 0, 7):
                    c.line([(x, top + 6), (x + lean, top - 18)], 3, "#5f9a3a")
                if k % 4 == 1:
                    c.solid(ellipse(x, top - 22, 6, 6), ("#e0709a", "#f0c03a", "#8c6bc4")[k % 3], depth=3, width=1)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q119: which forest is most varied --------------------------------------

def make_forest_plots(spec) -> Path:
    from otk.sets._support.habitat_diagrams import FORESTS
    c = Canvas(1200, 900)
    corners = [(px, py) for px, py in _panels(c)]
    kinds = ("#4f9a4a", "#e0963a", "#5f8fd0", "#b0508a")
    for part, (px, py) in zip(spec.parts, corners):
        trees = [kind for kind, count in enumerate(FORESTS[part]) for _ in range(count // 5)]
        Random(119).shuffle(trees)
        for k, kind in enumerate(trees):
            x, ground = px + 122 + 57 * (k % 8) - (18 if k // 8 % 2 else 0), py + 118 + 100 * (k // 8)
            if kind == 0:
                _tree(c, x, ground, 84, 54, kinds[0])
            elif kind == 1:                                # a pointed crown
                c.line([(x, ground), (x, ground - 30)], 8, "#7a5230")
                c.solid([(x - 25, ground - 18), (x, ground - 86), (x + 25, ground - 18)], kinds[1], depth=11, shadow=2, width=2, edge="#8a4f0c")
            elif kind == 2:                                # an umbrella crown
                c.line([(x, ground), (x, ground - 56)], 7, "#7a5230")
                c.solid(smooth([(x - 29, ground - 46), (x - 18, ground - 74), (x + 18, ground - 74), (x + 29, ground - 46), (x, ground - 53)], True), kinds[2], depth=10, shadow=2, width=2, edge="#2a4f84")
            else:                                          # a tall narrow crown
                c.line([(x, ground), (x, ground - 30)], 8, "#7a5230")
                c.solid(ellipse(x, ground - 52, 15, 36), kinds[3], depth=10, shadow=2, width=2, edge="#5f1c44")
    c.text(600, 862, "one tree in the picture = 5 trees in the forest", 28, "#4a5765")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q120: land biomes ------------------------------------------------------

def make_biome_views(spec) -> Path:
    from otk.sets._support.habitat_diagrams import BIOMES
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        rng = Random(120)
        warm, rain = BIOMES[part]
        ground = py + 300
        c.shape(rounded(px + 6, py + 6, px + 570, py + 326, 16), {"rain_forest": "#dcefe6", "savanna": "#fdf0cf", "leaf_fall": "#eaf1f7", "grassland": "#e3f1fa"}[part], depth=0)
        soil = {"rain_forest": "#7a5a34", "savanna": "#dcb458", "leaf_fall": "#b98448", "grassland": "#a9b84a"}[part]
        c.shape([(px + 6, ground - 8), (px + 570, ground - 8), (px + 570, py + 326), (px + 6, py + 326)], soil, depth=0)
        if part == "rain_forest":
            for x, tall, wide, tone in ((px + 210, 258, 120, "#2f7a3a"), (px + 440, 266, 128, "#2f7a3a"), (px + 116, 186, 96, "#4f9a4a"), (px + 324, 196, 104, "#4f9a4a"), (px + 520, 180, 88, "#4f9a4a"),
                                        (px + 60, 116, 76, "#74b85a"), (px + 176, 122, 80, "#74b85a"), (px + 262, 108, 72, "#74b85a"), (px + 384, 118, 78, "#74b85a"), (px + 470, 106, 72, "#74b85a")):
                _tree(c, x, ground, tall, wide, tone, crown=0.45)
            for x, y, drop in ((px + 296, py + 124, 120), (px + 160, py + 142, 92), (px + 492, py + 130, 116)):
                c.line(smooth([(x, y), (x + 10, y + drop * 0.5), (x - 4, y + drop)]), 4, "#2f5a24")
            for k in range(20):
                x = px + 24 + 28 * k
                for lean in (-15, 0, 15):
                    c.line(smooth([(x, ground + 2), (x + lean * 0.6, ground - 16), (x + lean, ground - 21)], steps=4), 5, "#5fae4a")
        elif part == "savanna":
            for k in range(78):
                x = px + 14 + 7.1 * k
                c.line([(x, ground + 6), (x + rng.uniform(-8, 8), ground - rng.uniform(16, 36))], 3, "#c99a2e")
            for x, tall in ((px + 170, 178), (px + 436, 150)):
                c.line([(x, ground), (x - 4, ground - tall * 0.55), (x - 44, ground - tall * 0.9)], 13, "#7a5230")
                c.line([(x - 4, ground - tall * 0.55), (x + 46, ground - tall * 0.9)], 11, "#7a5230")
                c.solid(smooth([(x - 104, ground - tall * 0.86), (x - 62, ground - tall * 1.12), (x + 20, ground - tall * 1.18), (x + 92, ground - tall * 1.04), (x + 112, ground - tall * 0.86),
                                (x, ground - tall * 0.92)], True), "#8fa844", depth=20, shadow=4, width=2.4, edge="#4a5a1c")
            c.solid(ellipse(px + 512, py + 60, 27, 27), "#f7c23a", depth=10, width=1.4, edge="#d99a1e")
        elif part == "leaf_fall":
            for k, x in enumerate((px + 110, px + 220, px + 330, px + 430, px + 502)):
                _tree(c, x, ground, 206 + 14 * (k % 2), 106, ("#e0803a", "#d9543a", "#e9b03a", "#c96a34", "#e0963a")[k], crown=0.6)
            for k in range(52):
                x, y = px + rng.uniform(24, 552), ground + rng.uniform(-4, 18)
                c.solid(ellipse(x, y, 9, 5, rng.uniform(-60, 60)), rng.choice(("#e0803a", "#d9543a", "#e9b03a")), depth=2, width=1)
            for k in range(9):
                x, y = px + rng.uniform(60, 540), py + rng.uniform(190, 280)
                c.solid(ellipse(x, y, 8, 5, rng.uniform(-60, 60)), "#e0803a", depth=2, width=1)
        else:
            for k, tone in enumerate(("#b9cc6a", "#a3bf52")):
                y = ground - 76 + 34 * k
                c.shape(smooth([(px + 8, y), (px + 150, y - 24 + 14 * k), (px + 330, y + 8), (px + 470, y - 18), (px + 568, y)]) + [(px + 568, ground + 24), (px + 8, ground + 24)], tone, depth=0)
            for k in range(110):
                x, y = px + 14 + 5.05 * k, ground + rng.uniform(-6, 20)
                c.line([(x, y), (x + rng.uniform(-10, 10), y - rng.uniform(24, 54))], 3, rng.choice(("#6f9a34", "#8fae3f", "#5f8a2e")))
            for k in range(11):
                x, y = px + 40 + 50 * k, ground - rng.uniform(24, 50)
                c.solid(ellipse(x, y, 6, 6), rng.choice(("#e0709a", "#f0c03a", "#ffffff")), depth=3, width=1)
        c.text(px + 288, py + 356, f"{warm} °C      {rain:,} mm of rain a year", 25, "#2f3d4c")
    _letters(c, corners)
    return c.save(spec.asset_id)
