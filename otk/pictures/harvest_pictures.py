"""Photosynthesis at work, gas by the hour, iodine tests, carbon dioxide curves and saps.

Drawn with the illustration kit from ``otk.sets._support.harvest_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, place, rounded, smooth
from .process_pictures import _letters, _panels

GREEN, GREEN_EDGE = "#8cc26e", "#2f6a2a"


# ---- Q56: traffic at a thylakoid --------------------------------------------
def make_thylakoid_traffic(spec) -> Path:
    c = Canvas(1240, 860)
    c.solid(rounded(12, 12, 1228, 848, 30), "#f0f7e6", depth=0, width=2.2, edge="#c3ced9")
    c.solid([(14, 470), (1226, 470), (1226, 700), (14, 700)], "#dcebf7", depth=0, width=0.1, edge="#dcebf7")
    c.solid([(14, 760), (1226, 760), (1226, 812), (1206, 838), (1190, 846), (50, 846), (28, 832), (14, 812)], "#f0f7e6", depth=0, width=0.1, edge="#f0f7e6")
    for top in (410, 700):                                 # the two membranes of a sac
        for k in range(44):
            x = 30 + 27.4 * k
            for s, y in ((1, top + 10), (-1, top + 52)):
                c.line([(x - 4, y), (x - 4, y + s * 17)], 2.4, "#a58a4a")
                c.line([(x + 4, y), (x + 4, y + s * 17)], 2.4, "#a58a4a")
                c.solid(ellipse(x, y, 10, 10), "#f0c86a", depth=4, width=1.4, edge="#8a6a24")

    def protein(x, half, tone, edge, high=74):
        c.solid(rounded(x - half, 441 - high, x + half, 441 + high, 34), tone, depth=22, shadow=4, width=3.2, edge=edge)
    protein(210, 62, "#6fb85a", "#24561c")
    protein(450, 46, "#8fb0dc", "#2a4a84", 64)
    protein(690, 62, "#8fcf5a", "#3a6a14")
    c.text(210, 432, "PS II", 27, "#ffffff")
    c.text(690, 432, "PS I", 27, "#ffffff")
    for x, y in ((222, 340), (702, 340)):                  # light
        for d in (-24, 0, 24):
            c.arrow([(x - 78 + d, y - 96), (x - 20 + d * 0.6, y + 16)], 5, "#f0a81a", 17)
    for pts in ([(276, 420), (340, 408), (402, 424)], [(498, 460), (560, 474), (626, 458)]):
        c.arrow(smooth(pts), 6, "#2f5fd0", 18)
        c.text(pts[1][0], 382 if pts[1][1] < 440 else 512, "e⁻", 25, "#2f5fd0")
    c.arrow([(210, 566), (210, 520)], 6, "#2f5fd0", 18)    # water gives electrons
    c.text(248, 546, "e⁻", 25, "#2f5fd0")
    c.text(150, 604, "H₂O", 30, "#1f6a9a")
    c.arrow([(188, 604), (296, 604)], 6, INK, 18)
    c.text(364, 604, "O₂ + H⁺", 30, "#c0392b")
    for k in range(20):
        x, y = 486 + 64 * (k % 10) + 26 * (k // 10), 578 + 52 * (k // 10) + 11 * ((k * 3) % 4)
        c.solid(ellipse(x, y, 13, 13), "#ffffff", depth=4, width=2, edge="#c0392b")
        c.text(x, y, "+", 23, "#c0392b")
    c.arrow([(450, 340), (450, 540)], 5, "#c0392b", 18)
    c.solid(rounded(972, 402, 1048, 484, 16), "#e0b03a", depth=16, shadow=3, width=3, edge="#7a5414")
    c.solid([(998, 330), (1022, 330), (1022, 404), (998, 404)], "#c9962a", depth=5, width=2.4, edge="#7a5414")
    for k, dx in enumerate((-34, 0, 34)):
        c.solid(ellipse(1010 + dx, 304, 29, 37), "#f0c25a" if k % 2 else "#e0a53a", depth=12, shadow=2, width=2.8, edge="#7a5414")
    c.arrow([(1010, 552), (1010, 494)], 8, "#c0392b", 24)
    c.arrow(smooth([(1060, 300), (1110, 270), (1150, 226)]), 6, INK, 18)
    c.text(1156, 196, "ATP", 31, "#8a5a0a")
    c.arrow(smooth([(740, 384), (790, 330), (800, 270)]), 6, "#2f5fd0", 18)
    c.text(806, 240, "NADPH", 31, "#2f5fd0")
    # carbon fixed outside the sac
    c.solid(smooth([(430, 96), (500, 76), (566, 108), (572, 176), (510, 210), (440, 190), (410, 142)], True), "#c9a8e0", depth=26, shadow=5, width=3.2, edge="#5a2f7a")
    c.text(310, 142, "CO₂", 30, "#4a5a69")
    c.arrow([(348, 142), (406, 142)], 6, INK, 18)
    c.arrow([(580, 142), (640, 142)], 6, INK, 18)
    for j in range(2):
        for k in range(3):
            c.solid(ellipse(672 + 27 * k, 120 + 46 * j, 14, 14), "#4a5563", depth=5, width=1.8)
    places = {"splitting": ((210, 590), (70, 500)), "synthase": ((1010, 446), (1160, 380)), "reducing": ((782, 338), (900, 330)), "fixing": ((500, 142), (560, 290))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q57: carbon dioxide through a day --------------------------------------
def make_gas_by_hour(spec) -> Path:
    from otk.sets._support.harvest_diagrams import HOURS
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfcfd")
    for part, (px, py) in zip(spec.parts, corners):
        x0, x1, zero, unit = px + 102, px + 552, py + 294, 7.0

        def at(hour, value, x0=x0, x1=x1, zero=zero, unit=unit):
            return x0 + (x1 - x0) * hour / 24, zero - unit * value
        for a, b, tone in ((0, 6, "#dfe3ee"), (6, 18, "#fff6d6"), (18, 24, "#dfe3ee")):
            c.solid([at(a, 31), at(b, 31), at(b, -6.4), at(a, -6.4)], tone, depth=0, width=0.1, edge=tone)
        for value in (10, 20, 30):
            c.line([at(0, value), at(24, value)], 1.6, "#cfd6dc")
        for value in (0, 10, 20, 30):
            c.text(px + 78, at(0, value)[1], str(value), 21)
        c.line([at(0, 0), at(24, 0)], 3, INK)
        c.line([at(0, 31), at(0, -6.4)], 3.4, INK)
        curve = smooth([at(2 * k, v) for k, v in enumerate(HOURS[part])])
        c.line(curve, 7.4, "#2f8a3a")
        for hour in (0, 6, 12, 18, 24):
            c.text(at(hour, 0)[0] - (6 if hour == 24 else 0), py + 361, str(hour), 21)
    c.solid(rounded(196, 844, 240, 870, 6), "#fff6d6", depth=4, width=2, edge="#c9b06a")
    c.text(282, 857, "day", 26)
    c.solid(rounded(360, 844, 404, 870, 6), "#dfe3ee", depth=4, width=2, edge="#8a94a8")
    c.text(458, 857, "night", 26)
    c.line([(560, 857), (610, 857)], 8, "#2f8a3a")
    c.text(818, 857, "net CO₂ taken in, by hour", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q58: iodine on parts of a potato plant ---------------------------------
def make_iodine_tests(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    dark, pale, pale_edge = "#27305a", "#f3e2b0", "#a5803a"

    def leaf(x, y, size, tone, edge, angle=0.0):
        shape = [(-150, 0), *smooth([(-150, 0), (-70, -82), (50, -76), (156, 0)])[1:], *smooth([(156, 0), (50, 76), (-70, 82), (-150, 0)])[1:-1]]
        c.solid(place(shape, x, y, angle, size), tone, depth=14 * size, shadow=2, width=3, edge=edge)
        c.line(place([(-186, 0), (142, 0)], x, y, angle, size), 5 * size, edge)
        for k in range(5):
            for s in (-1, 1):
                c.line(place([(-104 + 46 * k, 0), (-70 + 46 * k, s * (46 - 5 * abs(k - 1)))], x, y, angle, size), 3 * size, edge)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 214
        c.solid(ellipse(cx, cy + 10, 236, 158), "#c9d6de", depth=10, shadow=6, width=3, edge="#6a7a88")
        c.solid(ellipse(cx, cy + 2, 222, 146), "#fbfdfe", depth=6, width=2.4, edge="#8a9aa8")
        if part == "tuber":
            slab = smooth([(cx - 140, cy + 4), (cx - 92, cy - 74), (cx + 20, cy - 88), (cx + 122, cy - 50), (cx + 142, cy + 20), (cx + 76, cy + 80), (cx - 40, cy + 88), (cx - 118, cy + 58)], True)
            c.solid(slab, "#8a5a34", depth=8, shadow=3, width=3, edge="#4a2f14")
            c.solid([(cx + (x - cx) * 0.93, cy + (y - cy) * 0.92) for x, y in slab], dark, depth=12, width=1.8, edge="#141a34")
        elif part == "young_tip":
            c.line(smooth([(cx - 20, cy + 112), (cx - 6, cy + 40), (cx, cy - 40)]), 15, pale_edge)
            c.line(smooth([(cx - 20, cy + 112), (cx - 6, cy + 40), (cx, cy - 40)]), 9, pale)
            for x, y, a, size in ((-62, 4, 216, 0.42), (62, -10, -34, 0.42), (-34, -68, 236, 0.34), (36, -76, -58, 0.34)):
                leaf(cx + x, cy + y, size, pale, pale_edge, a)
        elif part == "old_leaf":
            leaf(cx + 14, cy + 2, 1.14, dark, "#0f1530", -8)
        else:
            shape = [(-150, 0), *smooth([(-150, 0), (-70, -82), (50, -76), (156, 0)])[1:], *smooth([(156, 0), (50, 76), (-70, 82), (-150, 0)])[1:-1]]
            c.solid(place(shape, cx + 14, cy + 2, -8, 1.14), pale, depth=14, shadow=2, width=3, edge=pale_edge)
            c.solid(place([(max(8, x), y) for x, y in shape if x >= 0], cx + 14, cy + 2, -8, 1.14), dark, depth=8, width=2, edge="#0f1530")
            c.line(place([(-186, 0), (8, 0)], cx + 14, cy + 2, -8, 1.14), 5, pale_edge)
            for k in range(3):
                for s in (-1, 1):
                    c.line(place([(-104 + 46 * k, 0), (-78 + 46 * k, s * 42)], cx + 14, cy + 2, -8, 1.14), 3, pale_edge)
        # dropper of iodine
        c.solid(place([(-9, -40), (9, -40), (9, 14), (3, 40), (-3, 40), (-9, 14)], px + 520, py + 74, 34), "#e8f0f4", depth=4, shadow=2, width=2.4, edge="#5a6a78")
        c.solid(place([(-7, -8), (7, -8), (7, 14), (3, 36), (-3, 36), (-7, 14)], px + 520, py + 74, 34), "#a5561a", depth=3, width=1.4, edge="#5a2a0a")
        c.solid(place(ellipse(0, -56, 15, 20), px + 520, py + 74, 34), "#c0392b", depth=7, width=2.4, edge="#5a1414")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q59: carbon dioxide and two kinds of plant -----------------------------
def make_co2_curves(spec) -> Path:
    from otk.sets._support.harvest_diagrams import POINTS, rate
    c = Canvas(1240, 860)
    c.solid(rounded(12, 12, 1228, 848, 30), "#fbfcfd", depth=0, width=2.2, edge="#c3ced9")
    x0, x1, y0, y1 = 170, 1130, 90, 690

    def at(ppm, value):
        return x0 + (x1 - x0) * ppm / 1000, y1 - (y1 - y0) * value / 40
    for value in (10, 20, 30, 40):
        c.line([at(0, value), at(1000, value)], 2, "#dfe5ea")
        c.text(134, at(0, value)[1], str(value), 27)
    for ppm in range(0, 1001, 200):
        c.line([at(ppm, 0), at(ppm, -0.6)], 3, INK)
        c.text(at(ppm, 0)[0], 730, str(ppm), 27)
    c.line([(x0, y0 - 12), (x0, y1), (x1, y1)], 4.6, INK)
    for ppm in (320, 700):
        for k in range(28):
            y = y0 + 22 * k
            if y + 11 < y1:
                c.line([(at(ppm, 0)[0], y), (at(ppm, 0)[0], y + 11)], 2.4, "#8a94a0")
    tones = {"C3": "#2f8a3a", "C4": "#d9762a"}
    for kind, tone in tones.items():
        start = 50 if kind == "C3" else 0
        c.line([at(ppm, rate(kind, ppm)) for ppm in range(start, 1001, 10)], 8, tone)
    c.text(1096, at(1000, rate("C3", 1000))[1] - 32, "C₃", 32, tones["C3"])
    c.text(1096, at(1000, rate("C4", 1000))[1] + 34, "C₄", 32, tones["C4"])
    c.text(650, 790, "CO₂ (ppm)", 30)
    c.text(390, 50, "photosynthesis (μmol m⁻² s⁻¹)", 27)
    badge = {"c4_low": (-70, -78), "c3_low": (92, 96), "c4_high": (74, 100), "c3_high": (-84, -56)}
    for i, part in enumerate(spec.parts):
        kind, ppm = POINTS[part]
        x, y = at(ppm, rate(kind, ppm))
        dx, dy = badge[part]
        c.label((x, y), (x + dx, y + dy), str(i + 1))
    return c.save(spec.asset_id)


# ---- Q60: what saps hold ----------------------------------------------------
def make_sap_contents(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7faf4")
    glucose, fructose = "#4f8fd0", "#e8762a"

    def hexagon(x, y, r=13):
        c.solid([(x + r * math.cos(math.radians(60 * k)), y + r * math.sin(math.radians(60 * k))) for k in range(6)], glucose, depth=5, width=1.8)

    def pentagon(x, y, r=13):
        c.solid([(x + r * math.cos(math.radians(72 * k - 90)), y + r * math.sin(math.radians(72 * k - 90))) for k in range(5)], fructose, depth=5, width=1.8)
    spots = [(-58, -74), (20, -88), (74, -34), (-12, -30), (-82, -8), (40, 24), (-40, 42), (80, 60), (14, 84), (-70, 86)]
    for part, (px, py) in zip(spec.parts, corners):
        ax, bx, by = px + 162, px + 416, py + 200
        if part in ("phloem", "xylem"):                    # stem cut across; the arrow shows the tissue
            c.solid(ellipse(ax, py + 208, 98, 98), "#b9d89a", depth=10, shadow=4, width=3, edge=GREEN_EDGE)
            c.solid(ellipse(ax, py + 208, 80, 80), "#eef6dc", depth=0, width=1.8, edge="#8aa86a")
            for k in range(8):
                a = k * math.pi / 4 + 0.2
                c.solid(ellipse(ax + 59 * math.cos(a), py + 208 + 59 * math.sin(a), 13, 13), "#e2a5c4", depth=4, width=1.8, edge="#8a3a64")
                c.solid(ellipse(ax + 35 * math.cos(a), py + 208 + 35 * math.sin(a), 13, 13), "#d98a7a", depth=4, width=1.8, edge="#7a1f1c")
            a = 0.2
            start = (ax + (59 if part == "phloem" else 35) * math.cos(a), py + 208 + (59 if part == "phloem" else 35) * math.sin(a))
        elif part == "tuber_cell":
            c.solid(smooth([(ax - 92, py + 208), (ax - 60, py + 146), (ax + 24, py + 134), (ax + 88, py + 176), (ax + 92, py + 236), (ax + 30, py + 284), (ax - 58, py + 274)], True), "#c9965a", depth=26, shadow=4, width=3, edge="#6a4414")
            for x, y in ((-44, -26), (30, -36), (-10, 34), (56, 18)):
                c.line(smooth([(ax + x - 11, py + 208 + y), (ax + x, py + 214 + y), (ax + x + 11, py + 208 + y)]), 4, "#6a4414")
            start = (ax + 62, py + 204)
        else:
            c.line([(ax, py + 360), (ax, py + 270)], 10, GREEN_EDGE)
            for t in (-160, -125, -55, -20):
                petal = [(0, 0), *smooth([(0, 0), (50, -27), (106, -19), (124, 0)])[1:], *smooth([(124, 0), (106, 19), (50, 27), (0, 0)])[1:-1]]
                c.solid(place(petal, ax, py + 270, t), "#f2a0bc", depth=9, shadow=1, width=2.4, edge="#a53a6a")
            c.solid(ellipse(ax, py + 268, 28, 21), GREEN, depth=9, width=2.6, edge=GREEN_EDGE)
            c.solid(ellipse(ax + 14, py + 253, 10, 9), "#fbe07a", depth=4, width=1.8, edge="#8a6414")
            start = (ax + 14, py + 253)
        for s in (-1, 1):
            c.line([start, (bx - 92, by + s * 104)], 2.4, "#7d8b99")
        c.solid(ellipse(bx, by, 142, 150), "#ffffff", depth=0, shadow=4, width=3.4, edge="#7d8b99")
        if part == "phloem":
            for k, (x, y) in enumerate(spots):
                q = place([(-12, 0), (12, 0)], bx + x, by + y, 34 * k)
                c.line(q, 5, INK)
                hexagon(*q[0])
                pentagon(*q[1])
        elif part == "xylem":
            for k, (x, y) in enumerate(spots[:7]):
                c.solid(ellipse(bx + x, by + y, 13, 13), ("#8a5fc0", "#5fae6a", "#d0a02a")[k % 3], depth=5, width=1.8)
                c.text(bx + x, by + y, "+" if k % 3 else "−", 23, "#ffffff")
        elif part == "tuber_cell":
            for y0 in (-74, -4, 66):
                pts = [(bx - 88 + 25 * k, by + y0 + 15 * math.sin(k * 1.0)) for k in range(8)]
                c.line(pts, 5, INK)
                for q in pts:
                    hexagon(*q, 14)
        else:
            for k, (x, y) in enumerate(spots):
                (hexagon if k % 2 else pentagon)(bx + x, by + y, 15)
    hexagon(300, 857, 14)
    c.text(390, 857, "glucose", 26)
    pentagon(520, 857, 14)
    c.text(610, 857, "fructose", 26)
    c.solid(ellipse(750, 857, 13, 13), "#8a5fc0", depth=5, width=1.8)
    c.text(750, 857, "−", 23, "#ffffff")
    c.text(862, 857, "mineral ion", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)
