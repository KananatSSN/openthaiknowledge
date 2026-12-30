"""Food-carrying tissue, flows in a plant, water potential, a gel of sperm cells and signals.

Drawn with the illustration kit from ``otk.sets._support.sieve_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.sieve_diagrams import LANES, WATERS

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q61: cells of the food-carrying tissue ----------------------------------------------
def make_food_pipe_tissue(spec) -> Path:
    c = Canvas(1200, 800)
    edge, top, base = "#3a6a1a", 80, 720
    c.solid(rounded(236, top - 20, 1010, base + 20, 16), "#cfe0a8", depth=10, shadow=6, width=4, edge=edge)
    for x, shift in ((262, 0), (308, 56), (354, 20)):
        for y0, y1 in ((top - 4, 360 + shift), (374 + shift, base + 4)):
            c.solid(smooth([(x + 19, y0), (x + 39, y0 + 60), (x + 39, y1 - 60), (x + 19, y1), (x, y1 - 60), (x, y0 + 60)], True), "#8a4a1a", depth=8, width=2.8, edge="#2f1404")
            c.line([(x + 19, y0 + 46), (x + 19, y1 - 46)], 5, "#fdf4e6")
    c.solid([(420, top - 14), (592, top - 14), (592, base + 14), (420, base + 14)], "#f4f8dc", depth=9, width=3.6, edge=edge)
    for k in range(6):
        x = 446 + 24 * k
        c.line(smooth([(x, top), (x + 8, 260), (x - 7, 460), (x, base)]), 2.6, "#c8d49a")
    for y in (232, 520):
        c.solid([(421, y - 13), (591, y - 13), (591, y + 13), (421, y + 13)], "#8ab05a", depth=4, width=2.8, edge=edge)
        for k in range(8):
            c.solid(ellipse(438 + 19.6 * k, y, 5.8, 9), "#fdfef4", depth=0, width=2, edge=edge)
    for a, b in ((452, 130), (520, 164), (560, 120), (470, 330), (548, 380), (500, 440), (450, 600), (540, 640), (510, 580)):
        c.solid([(a + 9 * math.cos(math.radians(60 * j)), b + 9 * math.sin(math.radians(60 * j))) for j in range(6)], "#f0b83a", depth=2, width=1.8, edge="#7a5208")
    for y0, y1 in ((top - 8, 222), (242, 510), (530, base + 8)):
        c.solid(rounded(600, y0, 678, y1, 14), "#a8d880", depth=9, width=3, edge=edge)
        mid = (y0 + y1) / 2
        c.solid(ellipse(639, mid, 23, 31), "#8f6ad0", depth=7, width=2.6, edge="#3a1f6a")
        for s in (-1, 1):
            c.solid(ellipse(639, mid + 53 * s, 17, 9, 20 * s), "#e0705a", depth=3, width=2, edge="#6a1f14")
    for col, x in enumerate((692, 792, 892)):
        for k in range(6):
            y = top - 6 + 112 * k - (50 if col == 1 else 0)
            y0, y1 = max(y, top - 8), min(y + 104, base + 8)
            if y1 - y0 < 34:
                continue
            c.solid(rounded(x, y0, x + 92, y1, 12), "#e2f2d0", depth=6, width=2.8, edge=edge)
            if y1 - y0 > 90:
                c.solid(ellipse(x + 30, y0 + 34, 15, 15), "#8f6ad0", depth=5, width=2, edge="#3a1f6a")
                for u, v in ((62, 30), (70, 62), (34, 74), (54, 80)):
                    c.solid(ellipse(x + u, y0 + v, 9, 7, u), "#fffdf4", depth=3, width=1.8, edge="#8a8a5a")
    tips = {"sieve": ((506, 280), (110, 200)), "companion": ((640, 420), (1110, 300)), "fibre": ((281, 560), (110, 620)), "store": ((940, 640), (1110, 640))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q62: what drives the flow up and down -------------------------------------------------------
def make_up_and_down_pipes(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f1f8fc")
    blue, gold = "#2f7ac0", "#e08a1a"
    for part, (px, py) in zip(spec.parts, corners):
        cx, ground = px + 318, py + 268
        night = part == "push"
        if night:
            c.solid(rounded(px + 4, py + 4, px + 572, ground, 14), "#3a4a6a", depth=0, width=1, edge="#3a4a6a")
            c.solid(ellipse(px + 500, py + 62, 27, 27), "#f6eec8", depth=6, width=2, edge="#c8b87a")
            c.solid(ellipse(px + 512, py + 54, 24, 24), "#3a4a6a", depth=0, width=1, edge="#3a4a6a")
        else:
            for k in range(12):
                t = math.tau * k / 12
                c.line([(px + 500 + 34 * math.cos(t), py + 64 + 34 * math.sin(t)), (px + 500 + 47 * math.cos(t), py + 64 + 47 * math.sin(t))], 4, "#e8a020")
            c.solid(ellipse(px + 500, py + 64, 27, 27), "#fbd040", depth=7, width=2.6, edge="#b87a08")
        c.solid(rounded(px + 4, ground, px + 572, py + 388, 14), "#a87c50", depth=0, width=1.6, edge="#6a4a28")
        green, edge = "#6ab04a", "#235a1f"
        store = part == "spring"
        fat = 47 if store else 14
        root = smooth([(cx - fat, ground - 6), (cx - fat * 0.9, ground + 44), (cx - 8, ground + 104), (cx + 8, ground + 104), (cx + fat * 0.9, ground + 44), (cx + fat, ground - 6)], True)
        c.solid(root, "#f0dfb8" if not store else "#e8a05a", depth=8, width=3, edge="#6a4a1a")
        for s in (-1, 1):
            c.line(smooth([(cx + s * fat * 0.7, ground + 40), (cx + s * (fat + 42), ground + 62), (cx + s * (fat + 74), ground + 92)]), 8, "#6a4a1a")
            c.line(smooth([(cx + s * fat * 0.7, ground + 40), (cx + s * (fat + 42), ground + 62), (cx + s * (fat + 74), ground + 92)]), 4, "#f0dfb8")
        c.solid([(cx - 19, ground), (cx - 16, py + 88), (cx + 16, py + 88), (cx + 19, ground)], "#a8d880", depth=5, width=3, edge=edge)

        def leaf(x, y, a, long, wide, tone=green):
            c.solid(place(smooth([(0, 0), (long * 0.34, -wide), (long, 0), (long * 0.34, wide)], True), x, y, a), tone, depth=wide * 0.35, shadow=1, width=2.8, edge=edge)
            c.line(place([(4, 0), (long * 0.9, 0)], x, y, a), 2.4, mix(tone, "#ffffff", 0.5))
        if store:
            for a, long in ((-90, 48), (-52, 46), (-128, 46)):
                leaf(cx, py + 92, a, long, 13, "#b8e08a")
        else:
            for y, a, long in ((96, -90, 60), (130, -26, 132), (150, 206, 132), (206, -12, 118), (222, 190, 118)):
                leaf(cx, py + y, a, long, 28)
        tone = blue if part in ("pull", "push") else gold
        up = part != "summer"
        ends = [(cx, ground + 82), (cx, py + 112)] if up else [(cx, py + 112), (cx, ground + 82)]
        c.arrow(ends, 11, "#ffffff", 34)
        c.arrow(ends, 7, tone, 28)
        if part == "pull":
            for x, y, d in ((cx + 112, 88, 1), (cx + 122, 206, 1), (cx - 128, 124, -1), (cx - 122, 220, -1)):
                c.line(smooth([(x, py + y - 12), (x + 13 * d, py + y - 24), (x + 7 * d, py + y - 36), (x + 20 * d, py + y - 50)]), 5, "#7ab8e0")
        elif part == "push":
            for x, y in ((cx + 122, 82), (cx + 120, 190), (cx - 122, 100), (cx - 120, 208)):
                c.solid(smooth([(x, py + y - 10), (x + 9, py + y + 8), (x, py + y + 18), (x - 9, py + y + 8)], True), "#8ad0f6", depth=4, width=2, edge="#1f5a8a")
            for a, b in ((-70, 34), (-96, 74), (-48, 84), (64, 32), (92, 80), (44, 86), (-128, 46), (126, 50)):
                c.solid(ellipse(cx + a, ground + b, 6.4, 6.4), "#fff3c0", depth=2, width=1.8, edge="#7a5a08")
        else:
            spots = ((60, 118), (92, 106), (-60, 132), (-92, 122), (58, 200), (-60, 214)) if part == "summer" else ((-26, 288), (24, 286), (-20, 314), (20, 316), (-14, 338), (14, 340))
            for a, b in spots:
                q = (cx + a, py + b)
                c.solid([(q[0] + 9 * math.cos(math.radians(60 * j)), q[1] + 9 * math.sin(math.radians(60 * j))) for j in range(6)], "#fbe08a", depth=3, width=2, edge="#7a5208")
    for x, tone, name, tx in ((40, blue, "water", 142), (240, gold, "sugar sap", 366)):
        c.arrow([(x, 857), (x + 54, 857)], 8, tone, 24)
        c.text(tx + 6, 857, name, 25)
    c.solid([(484 + 9 * math.cos(math.radians(60 * j)), 857 + 9 * math.sin(math.radians(60 * j))) for j in range(6)], "#fbe08a", depth=3, width=2, edge="#7a5208")
    c.text(540, 857, "sugar", 25)
    c.solid(ellipse(638, 857, 6.4, 6.4), "#fff3c0", depth=2, width=1.8, edge="#7a5a08")
    c.text(684, 857, "salt", 25)
    c.line(smooth([(770, 872), (783, 862), (777, 852), (790, 840)]), 5, "#7ab8e0")
    c.text(866, 857, "vapour", 25)
    c.solid(smooth([(966, 844), (975, 860), (966, 870), (957, 860)], True), "#8ad0f6", depth=4, width=2, edge="#1f5a8a")
    c.text(1062, 857, "water drop", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q63: water potential ---------------------------------------------------------------------------
def make_water_potential_steps(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8fafb")
    for part, (px, py) in zip(spec.parts, corners):
        solute, push = WATERS[part]
        cx, cy = px + 220, py + 206
        if part in ("pure", "syrup"):
            tone = "#c4e4f6" if part == "pure" else "#f0d8a0"
            c.solid([(cx - 108, py + 92), (cx + 108, py + 92), (cx + 98, py + 346), (cx - 98, py + 346)], "#f6fafc", depth=6, shadow=4, width=3.4, edge="#5a7a8a")
            c.solid([(cx - 103, py + 146), (cx + 103, py + 146), (cx + 96, py + 342), (cx - 96, py + 342)], tone, depth=8, width=2.2, edge=_dark(tone))
            c.solid(ellipse(cx, py + 146, 103, 15), mix(tone, "#ffffff", 0.45), depth=0, width=2.2, edge=_dark(tone))
            count = 0 if part == "pure" else 26
            for k in range(count):
                x, y = cx - 80 + (k * 67) % 162, py + 176 + (k * 41) % 156
                c.solid(ellipse(x, y, 6.4, 6.4), "#d9582a", depth=2, width=1.6, edge="#6a1f08")
        else:
            firm = part == "firm"
            wall = rounded(cx - 118, cy - 126, cx + 118, cy + 132, 26) if firm else smooth([(cx - 108, cy - 112), (cx - 20, cy - 98), (cx + 104, cy - 114), (cx + 94, cy - 10), (cx + 108, cy + 118), (cx + 14, cy + 104), (cx - 106, cy + 120), (cx - 92, cy + 10)], True)
            c.solid(wall, "#8fc46a", depth=9, shadow=4, width=3.4, edge="#2f5a1a")
            size = 0.88 if firm else 0.8
            c.solid([(cx + (x - cx) * size, cy + (y - cy) * size) for x, y in wall], "#e2f4cc", depth=5, width=2.6, edge="#5a8a3a")
            c.solid(ellipse(cx + 4, cy + 6, 80 if firm else 55, 84 if firm else 58), "#c4e4f6", depth=8, width=2.6, edge="#3f7fa0")
            for k in range(11):
                t = k * 2.4
                r = (16 + 5.2 * k) * (1 if firm else 0.7)
                c.solid(ellipse(cx + 4 + r * math.cos(t), cy + 6 + r * math.sin(t), 6.4, 6.4), "#d9582a", depth=2, width=1.6, edge="#6a1f08")
            if firm:
                for t in (0, 90, 180, 270):
                    u, v = math.cos(math.radians(t)), math.sin(math.radians(t))
                    c.arrow([(cx + 4 + 88 * u, cy + 6 + 90 * v), (cx + 4 + 110 * u, cy + 6 + 114 * v)], 6, "#2a5a9a", 18)
        sign = lambda v: "0" if v == 0 else (f"+{v:.1f}" if v > 0 else f"−{-v:.1f}")
        for y, sym, v, tone in ((150, "Ψs", solute, "#b0401a"), (212, "Ψp", push, "#2a5a9a")):
            c.text(px + 394, py + y, f"{sym}", 31, tone)
            c.text(px + 484, py + y, sign(v), 31, tone)
        c.line([(px + 366, py + 248), (px + 540, py + 248)], 3, INK)
        c.text(px + 394, py + 284, "Ψ", 31)
        c.text(px + 484, py + 284, "?", 31)
    c.text(210, 857, "Ψs from solutes", 25)
    c.text(560, 857, "Ψp from pressure", 25)
    c.text(930, 857, "in megapascals (MPa)", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q64: a gel of cells from the testis -----------------------------------------------------------------
def make_sperm_gel_lanes(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7f8fa")
    for part, (px, py) in zip(spec.parts, corners):
        big, small = LANES[part]
        x0, x1, y0, y1 = px + 206, px + 544, py + 62, py + 352
        c.solid(rounded(x0, y0, x1, y1, 10), "#22304a", depth=6, shadow=4, width=3.4, edge="#0f1828")
        ladder, lane = px + 276, px + 440
        for x in (ladder, lane):
            c.solid(rounded(x - 48, y0 + 12, x + 48, y0 + 27, 4), "#0f1828", depth=0, width=1.8, edge="#5a6a8a")
        rows = {1500: 84, 1000: 134, 500: 208, 250: 256}
        for size, y in rows.items():
            c.solid(rounded(ladder - 42, y0 + y - 4, ladder + 42, y0 + y + 4, 4), "#a8b8d0", depth=0, width=0.8, edge="#a8b8d0")
            c.text(px + 138, y0 + y, f"{size} bp", 24)
        for copies, y in ((big, rows[1000]), (small, rows[500])):
            if copies:
                half = 5 if copies == 1 else 14
                for grow, tone in ((9, "#2f6a4a"), (4, "#4ac07a"), (0, "#b8ffd0")):
                    c.solid(rounded(lane - 44 - grow, y0 + y - half - grow, lane + 44 + grow, y0 + y + half + grow, half + grow), tone, depth=0, width=0.6, edge=tone)
        c.text(ladder, py + 38, "sizes", 24)
        c.text(lane, py + 38, "one cell", 24)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q65: signals of the monthly cycle and pregnancy ---------------------------------------------------------
def make_four_cycle_signals(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fdf8f6")
    pink, deep = "#f2b8b0", "#8a3a34"

    def ovary(x, y, inside):
        c.solid(smooth([(x - 96, y), (x - 60, y - 72), (x + 24, y - 82), (x + 90, y - 34), (x + 88, y + 42), (x + 20, y + 80), (x - 66, y + 62)], True), "#f6dcc8", depth=16, shadow=4, width=3.2, edge="#8a5a3a")
        if inside == "yellow":
            c.solid(smooth([(x + 58 * (1 + 0.09 * math.sin(7 * t)) * math.cos(t), y + 53 * (1 + 0.09 * math.sin(7 * t)) * math.sin(t)) for t in [math.tau * k / 42 for k in range(42)]], True, 2), "#f6c83a", depth=15, shadow=1, width=3, edge="#8a6008")
            c.solid(ellipse(x, y, 17, 14), "#fdeeb0", depth=2, width=2, edge="#b88a1a")
            return
        for a, b, r in ((-56, -14, 12), (-34, 26, 19)):
            c.solid(ellipse(x + a, y + b, r, r), "#f0a88a", depth=4, width=2.4, edge=deep)
            c.solid(ellipse(x + a, y + b, r * 0.45, r * 0.45), "#fdf3e8", depth=0, width=1.8, edge=deep)
        if inside == "follicle":
            c.solid(ellipse(x + 32, y - 8, 46, 45), "#f0a88a", depth=8, width=2.8, edge=deep)
            c.solid(ellipse(x + 32, y - 8, 34, 33), "#cfe6f4", depth=4, width=2, edge="#5a8aa5")
            c.solid(ellipse(x + 46, y + 8, 14, 14), "#fdf3e8", depth=4, width=2.4, edge=deep)
        else:
            c.solid(smooth([(x + 6, y - 40), (x + 74, y - 52), (x + 66, y - 20), (x + 72, y + 14), (x + 6, y + 22), (x - 10, y - 8)], True), "#f0a88a", depth=6, width=2.8, edge=deep)
            c.solid(smooth([(x + 16, y - 24), (x + 84, y - 36), (x + 76, y - 18), (x + 82, y - 2), (x + 16, y + 6)], True), "#cfe6f4", depth=2, width=2, edge="#5a8aa5")
            c.solid(ellipse(x + 118, y - 34, 18, 18), "#fdf3e8", depth=6, shadow=2, width=2.8, edge=deep)
            c.solid(ellipse(x + 118, y - 34, 6, 6), "#a56ac0", depth=0, width=1)

    def gland(x, y):
        c.solid(smooth([(x - 62, y - 118), (x + 60, y - 118), (x + 34, y - 66), (x + 14, y - 40), (x - 14, y - 40), (x - 36, y - 66)], True, 7), "#f0b8a8", depth=9, width=3, edge=deep)
        c.line([(x, y - 44), (x, y - 6)], 21, deep)
        c.line([(x, y - 44), (x, y - 6)], 14, "#f0b8a8")
        c.solid(smooth([(x - 60, y + 30), (x - 40, y - 12), (x + 24, y - 14), (x + 58, y + 18), (x + 44, y + 66), (x - 18, y + 76)], True), "#c88ad0", depth=18, shadow=4, width=3.2, edge="#5a2a6a")

    def womb(x, y, embryo):
        c.solid([(x - 84, y - 118), (x + 84, y - 118), (x + 84, y + 122), (x - 84, y + 122)], "#d9786a", depth=9, shadow=4, width=3.2, edge=deep)
        c.solid([(x - 82, y - 116), *smooth([(x + 6, y - 116), (x + 22, y - 70), (x + 6, y - 20), (x + 24, y + 30), (x + 6, y + 76), (x + 16, y + 120)]), (x - 82, y + 120)], pink, depth=6, width=2.6, edge=deep)
        for b in (-90, -46, 0, 46, 92):
            c.line(smooth([(x + 78, y + b), (x + 34, y + b - 5), (x - 8, y + b + 4), (x - 46, y + b - 3)]), 3.4, "#b0303a")
        if embryo:
            c.solid(ellipse(x + 34, y, 37, 36), "#fdf3e8", depth=6, shadow=2, width=5, edge="#b0683a")
            c.solid(ellipse(x + 49, y + 6, 17, 21), "#f0a83a", depth=6, width=2.4, edge="#7a4a08")
    looks = {"hcg": ("#2f8a6a", 9), "fsh": ("#7a4ac0", 7), "estrogen": ("#d9582a", 8), "lh": ("#2f6ac0", 17)}
    for part, (px, py) in zip(spec.parts, corners):
        tone, count = looks[part]
        y = py + 210
        lx, rx = px + 154, px + 458
        if part == "hcg":
            womb(lx, y, True)
            ovary(rx, y, "yellow")
        elif part == "estrogen":
            ovary(lx + 6, y, "follicle")
            womb(rx + 6, y, False)
        else:
            gland(lx, y)
            ovary(rx - (34 if part == "lh" else 0), y, "follicle" if part == "fsh" else "burst")
        end = 316 if part == "lh" else 352
        c.arrow([(px + (228 if part == "lh" else 260), y + 62), (px + end, y + 62)], 8, INK, 26)
        row = 4 if part == "lh" else 6
        for k in range(count):
            a = px + (238 if part == "lh" else 270) + (19 if part == "lh" else 14.6) * (k % row) + 5 * ((k // row) % 2)
            b = y - 10 + 26 * (k // row) - 13 * ((k % row) % 2) - (62 if count > 12 else 0)
            c.solid(ellipse(a, b, 6.6, 6.6), tone, depth=2, width=1.6, edge=_dark(tone))
    _letters(c, corners)
    return c.save(spec.asset_id)
