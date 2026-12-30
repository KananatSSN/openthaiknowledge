"""Cuts through a sperm, a stopped electron chain, giant molecules, kinds of cells and endosperm.

Drawn with the illustration kit from ``otk.sets._support.bristle_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.bristle_diagrams import ENDOSPERMS

from .illustration import Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q3: cuts through a sperm ---------------------------------------------------------
def _tubule(c: Canvas, x: float, y: float, r: float = 9) -> None:
    c.solid(ellipse(x, y, r, r), "#8fc0ea", depth=3, width=2.4, edge="#1f4a7a")
    c.solid(ellipse(x, y, r * 0.42, r * 0.42), "#ffffff", depth=0, width=1, edge="#1f4a7a")


def _axoneme(c: Canvas, cx: float, cy: float, r: float) -> None:
    for k in range(9):
        t = math.tau * k / 9 - math.pi / 2
        c.line([(cx + 20 * math.cos(t), cy + 20 * math.sin(t)), (cx + (r - 12) * math.cos(t), cy + (r - 12) * math.sin(t))], 3, "#8a9aa8")
    for k in range(9):
        t = math.tau * k / 9 - math.pi / 2
        for d in (-0.13, 0.13):
            _tubule(c, cx + r * math.cos(t + d), cy + r * math.sin(t + d))
    for s in (-1, 1):
        _tubule(c, cx + 9.5 * s, cy)


def make_sperm_cross_cuts(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f8fb")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 208
        if part == "head":
            c.solid(ellipse(cx, cy, 196, 104), "#f0d8b0", depth=14, shadow=4, width=3.4, edge="#7a5a2a")
            c.solid(ellipse(cx, cy, 170, 82), "#e08a6a", depth=9, width=2.8, edge="#8a3a20")
            c.solid(ellipse(cx, cy, 138, 58), "#6a5ab0", depth=18, width=3, edge="#2f2560")
            for a, b, r in ((-70, -12, 26), (-10, 14, 30), (52, -14, 27), (84, 12, 17), (-38, 26, 15)):
                c.solid(ellipse(cx + a, cy + b, r, r * 0.6, 18), "#574897", depth=2, width=1, edge="#574897")
        elif part == "midpiece":
            c.solid(ellipse(cx, cy, 158, 156), "#f3e2c4", depth=8, shadow=4, width=3.4, edge="#7a5a2a")
            for k in range(8):
                t = math.tau * k / 8 + 0.2
                x, y = cx + 116 * math.cos(t), cy + 116 * math.sin(t)
                a = math.degrees(t) + 90
                c.solid(place(ellipse(0, 0, 43, 30), x, y, a), "#e8924a", depth=10, width=2.8, edge="#7a3a0a")
                fold = [(-30 + 12 * j, 13 if j % 2 else -13) for j in range(6)]
                c.line(place(fold, x, y, a), 4, "#fbe0b8")
            _axoneme(c, cx, cy, 58)
        elif part == "principal":
            c.solid(ellipse(cx, cy, 134, 132), "#f3e2c4", depth=8, shadow=4, width=3.4, edge="#7a5a2a")
            c.solid(ellipse(cx, cy, 118, 116), "#6a7a8a", depth=9, width=2.8, edge="#2a3540")
            c.solid(ellipse(cx, cy, 90, 90), "#f8f2e4", depth=0, width=2.6, edge="#2a3540")
            for s in (-1, 1):
                c.solid(ellipse(cx, cy + s * 102, 27, 17), "#4a5866", depth=5, width=2.4, edge="#1f2830")
            _axoneme(c, cx, cy, 64)
        else:
            c.solid(ellipse(cx, cy, 142, 140), "#f3ead6", depth=6, shadow=4, width=3, edge="#a59a7a")
            for k in range(9):
                t = math.tau * k / 9 - math.pi / 2
                x, y = cx + 94 * math.cos(t), cy + 94 * math.sin(t)
                for d in (-20, 0, 20):
                    q = place([(d, 0)], x, y, math.degrees(t) + 38)[0]
                    _tubule(c, *q, 11.5)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q4: a chain that stops ------------------------------------------------------------------
def make_chain_stoppers(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbf8f4")
    for part, (px, py) in zip(spec.parts, corners):
        mid = py + 226
        c.solid(rounded(px + 74, py + 74, px + 562, mid, 14), "#fdeed6", depth=0, width=1.6, edge="#e2cfa8")
        c.solid(rounded(px + 74, mid, px + 562, py + 368, 14), "#e4eef6", depth=0, width=1.6, edge="#b8cad8")
        holes = (172, 306, 430) if part == "leak" else ()
        for row in (-1, 1):
            for k in range(31):
                x = px + 82 + 15.8 * k
                if any(abs(x - px - h) < 13 for h in holes):
                    continue
                c.line([(x, mid + row * 5), (x, mid + row * 22)], 3.4, "#c8a04a")
                c.solid(ellipse(x, mid + row * 26, 7.4, 7.4), "#f0c860", depth=3, width=1.7, edge="#8a6410")
        items = {"one": (px + 124, "I", 34), "three": (px + 262, "III", 34), "four": (px + 384, "IV", 34)}
        tones = {"one": "#5a9ad0", "three": "#6ab08a", "four": "#a07ad0"}
        path = [(px + 124, mid), (px + 193, mid + 2), (px + 262, mid), (px + 324, mid - 45), (px + 384, mid)]
        c.line(path, 4.4, "#e0a010")
        for name, (x, word, half) in items.items():
            c.solid(rounded(x - half, mid - 47, x + half, mid + 47, 22), tones[name], depth=14, shadow=2, width=2.8, edge=_dark(tones[name]))
            c.text(x, mid, word, 27, "#ffffff")
        c.solid(ellipse(px + 193, mid + 2, 22, 22), "#f6d24a", depth=7, width=2.6, edge="#7a5a00")
        c.text(px + 193, mid + 2, "Q", 25)
        c.solid(ellipse(px + 324, mid - 45, 21, 21), "#f08a6a", depth=7, width=2.6, edge="#7a2a10")
        c.text(px + 324, mid - 46, "c", 27)
        sx = px + 494
        c.solid(rounded(sx - 26, mid - 36, sx + 26, mid + 36, 12), "#e86a8a", depth=9, width=2.8, edge="#7a1a34")
        c.solid(rounded(sx - 8, mid + 30, sx + 8, mid + 66, 4), "#e86a8a", depth=4, width=2.4, edge="#7a1a34")
        c.solid(ellipse(sx, mid + 90, 45, 33), "#e86a8a", depth=14, shadow=2, width=2.8, edge="#7a1a34")
        crowd = {"synthase": 26, "leak": 7}.get(part, 7)
        for k in range(crowd):
            x, y = px + 100 + 35 * (k * 5 % 13) + 9 * (k % 3), py + 98 + 25 * (k % 3) + 5 * (k % 2)
            c.solid(ellipse(x, y, 9.4, 9.4), "#ffffff", depth=2, width=2.4, edge="#c0303a")
            c.line([(x - 4.6, y), (x + 4.6, y)], 2.4, "#c0303a")
            c.line([(x, y - 4.6), (x, y + 4.6)], 2.4, "#c0303a")
        if part == "leak":
            for h in holes:
                c.arrow([(px + h - (0 if h != 430 else -2), mid - 42), (px + h, mid + 62)], 5.6, "#c0303a", 20)
        else:
            x, y = {"carrier": (px + 193, mid + 2), "cytochrome": (px + 324, mid - 45), "synthase": (sx, mid + 90)}[part]
            for s in (-1, 1):
                c.line([(x - 30, y - 30 * s), (x + 30, y + 30 * s)], 14, "#ffffff")
            for s in (-1, 1):
                c.line([(x - 29, y - 29 * s), (x + 29, y + 29 * s)], 8.4, "#d0202c")
    for s in (-1, 1):
        c.line([(120, 857 - 13 * s), (146, 857 + 13 * s)], 6.4, "#d0202c")
    c.text(214, 857, "stopped", 25)
    c.solid(ellipse(380, 857, 11, 11), "#ffffff", depth=2, width=2.6, edge="#c0303a")
    c.line([(374, 857), (386, 857)], 2.6, "#c0303a")
    c.line([(380, 851), (380, 863)], 2.6, "#c0303a")
    c.text(446, 857, "proton", 25)
    c.solid(ellipse(610, 857, 27, 15), "#e86a8a", depth=8, width=2.4, edge="#7a1a34")
    c.text(754, 857, "ATP synthase", 25)
    c.line([(890, 857), (938, 857)], 5, "#e0a010")
    c.text(1024, 857, "electrons", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q7: giant molecules ---------------------------------------------------------------------------
def _sugar(c: Canvas, x: float, y: float, r: float, tone: str, turn: float = 0) -> None:
    c.solid([(x + r * math.cos(math.radians(turn + 60 * j)), y + r * math.sin(math.radians(turn + 60 * j))) for j in range(6)], tone, depth=r * 0.42, width=1.9, edge=_dark(tone))


def _branch(c: Canvas, x: float, y: float, a: float, count: int, depth: int) -> None:
    for k in range(count):
        q = (x + 19 * math.cos(math.radians(a)), y + 19 * math.sin(math.radians(a)))
        c.line([(x, y), q], 4, "#7a5a1a")
        x, y = q
        if depth and k == count // 2:
            _branch(c, x, y, a + 52, count - 1, depth - 1)
            _branch(c, x, y, a - 52, count - 1, depth - 1)
        _sugar(c, x, y, 9.6, "#f2c24a", a)


def make_chains_and_brushes(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fbfaf7")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 210
        if part == "glycogen":
            for a in (8, 130, 248):
                _branch(c, cx, cy, a, 5, 2)
            c.solid(ellipse(cx, cy, 20, 20), "#8f7fc0", depth=7, width=2.6, edge="#4a3f7a")
        elif part == "cellulose":
            for row in range(7):
                y = py + 90 + 40 * row
                if row < 6:
                    for k in range(8):
                        for d in (12, 20, 28):
                            c.solid(ellipse(px + 128 + 54 * k, y + d, 2.1, 2.1), "#8a96a2", depth=0, width=0.6, edge="#8a96a2")
                c.line([(px + 90, y), (px + 546, y)], 4, "#3f6a24")
                for k in range(17):
                    _sugar(c, px + 92 + 28.2 * k, y, 11.6, "#9fd06a", 0)
        elif part == "dna":
            wave = lambda t, s: cy + s * 74 * math.sin(math.tau * t / 210)
            for k in range(33):
                t = 7 + 14.4 * k
                y0, y1 = wave(t, 1), wave(t, -1)
                if abs(y1 - y0) < 26:
                    continue
                pair = (("#d9484a", "#f2c230"), ("#3f7fd0", "#4aa06a"))[k * 5 % 3 % 2]
                c.line([(px + 80 + t, y0), (px + 80 + t, (y0 + y1) / 2)], 7, pair[0])
                c.line([(px + 80 + t, (y0 + y1) / 2), (px + 80 + t, y1)], 7, pair[1])
            for s, tone in ((-1, "#5a6ab8"), (1, "#8a9ae0")):
                strand = [(px + 80 + 4 * k, wave(4 * k, s)) for k in range(120)]
                c.line(strand, 17, _dark(tone))
                c.line(strand, 11, tone)
        else:                                              # a sugar thread with bristly protein cores
            thread = smooth([(px + 82, py + 332), (px + 200, py + 268), (px + 330, py + 220), (px + 450, py + 172), (px + 552, py + 84)])
            for x, y, a, n in ((176, 280, -112, 9), (262, 246, 64, 6), (338, 216, -110, 9), (434, 178, 62, 9)):
                ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a))
                n = min(n, 9)
                size = 15 * n
                tip = (px + x + size * ux, py + y + size * uy)
                for k in range(2, n + 1):
                    bx, by = px + x + 15 * k * ux, py + y + 15 * k * uy
                    for s in (-1, 1):
                        far = (bx + s * 44 * -uy + 12 * ux, by + s * 44 * ux + 12 * uy)
                        c.line([(bx, by), far], 4.6, "#3f7a4a")
                        c.line([(bx, by), far], 2.4, "#8fd09a")
                c.line([(px + x, py + y), tip], 11, "#7a2a4a")
                c.line([(px + x, py + y), tip], 6.6, "#e07aa0")
            c.line(thread, 13, "#1f5a3a")
            c.line(thread, 8, "#5ab87a")
            for x, y in ((176, 280), (262, 246), (338, 216), (434, 178)):
                c.solid(ellipse(px + x, py + y, 14, 14), "#e07aa0", depth=5, width=2.4, edge="#7a2a4a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q8: cells and a virus ---------------------------------------------------------------------------
def make_cell_or_not(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f4f8fa")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 210
        if part == "virus":
            for s in (-1, 1):
                for a, b in ((64, 74), (104, 96)):
                    leg = [(cx + s * 12, cy + 92), (cx + s * a, cy + 52), (cx + s * b, cy + 148)]
                    c.line(leg, 7, "#3a4a7a")
                    c.line(leg, 3.6, "#9fb0e0")
            c.solid(rounded(cx - 15, cy - 26, cx + 15, cy + 94, 5), "#8fa0dc", depth=8, width=2.8, edge="#2f3a6a")
            for k in range(7):
                c.line([(cx - 14, cy - 8 + 15 * k), (cx + 14, cy - 8 + 15 * k)], 2.6, "#4a5a9a")
            c.solid(rounded(cx - 30, cy + 90, cx + 30, cy + 106, 5), "#5a6ab0", depth=5, width=2.6, edge="#2f3a6a")
            c.solid([(cx, cy - 166), (cx + 66, cy - 128), (cx + 66, cy - 60), (cx, cy - 22), (cx - 66, cy - 60), (cx - 66, cy - 128)], "#a9b8ee", depth=16, shadow=4, width=3.2, edge="#2f3a6a")
            coil = [(cx + 38 * math.sin(k * 0.9) * (1 - abs(k - 20) / 34), cy - 128 + 1.75 * k) for k in range(41)]
            c.line(smooth(coil), 5, "#c0303a")
        elif part == "bacterium":
            for k, b in enumerate((-24, 6, 34)):
                whip = smooth([(cx + 146, cy + b), (cx + 176, cy + b - 20), (cx + 204, cy + b + 10), (cx + 238, cy + b - 10)])
                c.line(whip, 6, "#4a5a2a")
                c.line(whip, 3, "#b8cc7a")
            c.solid(rounded(cx - 208, cy - 88, cx + 158, cy + 88, 86), "#8a9a4a", depth=10, shadow=4, width=3.2, edge="#3f4a1a")
            c.solid(rounded(cx - 196, cy - 76, cx + 146, cy + 76, 75), "#e6eec0", depth=8, width=2.4, edge="#6a7a2a")
            loop = [(cx - 28 + (92 + 15 * math.sin(5 * t)) * math.cos(t), cy + (34 + 13 * math.cos(7 * t)) * math.sin(t)) for t in [math.tau * k / 90 for k in range(91)]]
            c.line(loop, 6.4, "#c0303a")
            c.line(smooth([(cx - 104, cy - 6), (cx - 52, cy + 14), (cx - 14, cy - 12), (cx + 32, cy + 10), (cx + 54, cy - 4)]), 6, "#c0303a")
            for k in range(20):
                t = math.tau * k / 20
                c.solid(ellipse(cx - 25 + 146 * math.cos(t), cy + 59 * math.sin(t), 5, 5), "#7a6ab0", depth=1, width=1.4, edge="#3f3570")
        elif part == "onion":
            c.solid(rounded(cx - 232, cy - 112, cx + 232, cy + 112, 22), "#a8c878", depth=9, shadow=4, width=3.4, edge="#3f5a1f")
            c.solid(rounded(cx - 214, cy - 94, cx + 214, cy + 94, 18), "#f0f4dc", depth=5, width=2.4, edge="#7a9a4a")
            c.solid(blob(cx + 22, cy + 6, 164, 66, 0.05, 5), "#d6eaf6", depth=9, width=2.4, edge="#6a9ab8")
            c.solid(ellipse(cx - 172, cy - 48, 33, 30), "#9f8fd0", depth=10, width=2.8, edge="#4a3f7a")
            c.solid(ellipse(cx - 168, cy - 50, 11, 10), "#5a4a94", depth=3, width=1.6, edge="#3a2f6a")
            for x, y, a in ((-176, 42, 60), (-90, 80, 4), (62, 82, -4), (192, 46, 70), (190, -52, -60), (26, -78, 3)):
                c.solid(ellipse(cx + x, cy + y, 18, 9, a), "#e8924a", depth=4, width=2, edge="#7a3a0a")
        else:
            c.solid(blob(cx, cy, 196, 142, 0.09, 7), "#f6d0bc", depth=15, shadow=4, width=3.2, edge="#9a5a40")
            c.solid(ellipse(cx - 6, cy + 2, 46, 40), "#9f8fd0", depth=12, width=2.8, edge="#4a3f7a")
            c.solid(ellipse(cx + 4, cy - 2, 14, 13), "#5a4a94", depth=4, width=1.8, edge="#3a2f6a")
            for x, y, a in ((-124, -32, 30), (-98, 58, -30), (84, -74, 10), (118, 30, 60), (30, 88, 0), (-50, -84, -20)):
                c.solid(ellipse(cx + x, cy + y, 21, 11, a), "#e8924a", depth=5, width=2, edge="#7a3a0a")
            for x, y in ((-60, 40), (74, -20), (60, 58), (-84, 4), (20, -66), (-20, 72)):
                c.solid(ellipse(cx + x, cy + y, 5, 5), "#b06a7a", depth=1, width=1.4, edge="#6a2a3a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q9: alleles in the endosperm -----------------------------------------------------------------------
def make_endosperm_alleles(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfaf4")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 212
        seed = smooth([(cx - 224, cy + 8), (cx - 176, cy - 92), (cx - 40, cy - 142), (cx + 120, cy - 124), (cx + 222, cy - 30), (cx + 206, cy + 66), (cx + 90, cy + 136), (cx - 80, cy + 136), (cx - 188, cy + 88)], True)
        c.solid(seed, "#c8925a", depth=13, shadow=4, width=3.4, edge="#5a3410")
        inner = [(cx + (x - cx) * 0.91, cy + (y - cy) * 0.88) for x, y in seed]
        c.solid(inner, "#fdf3d4", depth=6, width=2.4, edge="#a5803a")
        for k, letter in enumerate(ENDOSPERMS[part]):
            x = cx - 112 + 112 * k
            big = letter == "A"
            c.solid(rounded(x - 21, cy - 92, x + 21, cy + 92, 21), "#d9dfe6", depth=11, shadow=2, width=3, edge="#4a5562")
            c.solid(ellipse(x, cy + 32, 14, 12), "#8a96a4", depth=3, width=2)
            c.solid(rounded(x - 29, cy - 56, x + 29, cy, 9), "#d9484a" if big else "#f7dcdc", depth=8, width=3, edge="#7a1a22" if big else "#b06a6e")
            c.text(x, cy - 28, letter, 40, "#ffffff" if big else "#8a2a32")
    c.text(600, 857, "one gene in an endosperm cell: three sets of chromosomes", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
