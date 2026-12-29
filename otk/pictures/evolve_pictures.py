"""Proteins made in bacteria, changed DNA, beetles, barriers between flowers and hybrid lines.

Drawn with the illustration kit from ``otk.sets._support.evolve_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels
from .toolkit_pictures import BASES

BEADS = ("#4f8fd0", "#e0a02e", "#4f9a5a", "#d9543f", "#8c5fc0", "#4f9a8a")
LEAF, STEM = "#6fae4a", "#3f6e2a"


# ---- Q31: proteins made in bacteria -----------------------------------------
def make_bacterial_products(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 204

        def chain(points, colours, r=17):
            c.line(smooth(points), 8, "#4a5663")
            for (x, y), colour in zip(points, colours):
                c.solid(ellipse(x, y, r, r), colour, depth=r * 0.7, shadow=2, width=2.2)
        own = [BEADS[k % 6] for k in range(18)]
        compact = [(-104, 34), (-108, -8), (-84, -46), (-44, -66), (0, -72), (44, -62), (80, -36), (96, 4), (82, 44), (46, 66), (4, 72), (-36, 62), (-62, 34), (-60, -6), (-28, -30), (12, -34), (40, -6), (24, 28)]
        if part == "folded":
            c.shape(ellipse(cx - 4, cy, 142, 108), "#dce9f5", depth=18)
            chain([(cx + x, cy + y) for x, y in compact], own)
            c.solid([(cx + 128, cy - 22), (cx + 176, cy - 40), (cx + 176, cy + 40), (cx + 128, cy + 22)], "#f0c23c", depth=9, shadow=3, width=2.6)
        elif part == "tangled":
            for dx, dy, turn, count in ((-118, -8, 20, 18), (112, 10, -50, 18)):
                points = [(cx + dx + (64 + 34 * math.sin(2.3 * k + turn)) * math.cos(1.93 * k + turn), cy + dy + (74 + 26 * math.cos(1.7 * k)) * math.sin(1.93 * k + turn)) for k in range(count)]
                chain(points, own, 15)
            c.line(smooth([(cx - 60, cy + 46), (cx - 6, cy + 14), (cx + 46, cy + 52)]), 7, "#4a5663")
        elif part == "intron_kept":
            points = [(cx - 214 + 47 * (k % 10), cy - 74 + 74 * (k // 10) + (13 if k % 2 else -13)) for k in range(30)]
            rows = [points[:10], points[10:20][::-1], points[20:30]]
            line = [p for row in rows for p in row]
            chain(line, own[:9] + ["#aeb8c2"] * 12 + own[9:], 17)
        else:
            chain([(cx - 128 + 42 * k, cy + (20 if k % 2 else -20)) for k in range(7)], own)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q33: changes in DNA ----------------------------------------------------
def make_point_changes(spec) -> Path:
    from otk.sets._support.evolve_diagrams import CHANGED, CODONS, ORIGINAL
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        for row, dna in enumerate((ORIGINAL, CHANGED[part])):
            y = py + (112 if row == 0 else 266)
            c.text(px + 330, y - 50, "before" if row == 0 else "after", 23, "#4a5a69", italic=True)
            stopped = False
            for k, base in enumerate(dna):
                x = px + 62 + 38 * k + 15 * (k // 3)
                new = row and (k == 4 if part == "frameshift" else base != ORIGINAL[k])
                if new:
                    c.solid(rounded(x - 21, y - 29, x + 21, y + 29, 9), "#fff1a8", depth=0, width=3.4, edge="#c8372d")
                c.solid(rounded(x - 15, y - 23, x + 15, y + 23, 6), BASES[base], depth=8, shadow=1.5, width=2)
                c.text(x, y, base, 27, "#ffffff")
            for k in range(0, 12, 3):
                x = px + 100 + 129 * (k // 3)
                acid = CODONS[dna[k:k + 3]]
                if stopped:
                    c.text(x, y + 58, "–", 27, "#8a97a5")
                    continue
                stopped = acid == "stop"
                c.solid(rounded(x - 46, y + 38, x + 46, y + 78, 18), "#d9543f" if stopped else "#e8edf2", depth=8, shadow=1.5, width=2.2)
                c.text(x, y + 58, acid, 25, "#ffffff" if stopped else INK)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q34: beetles -----------------------------------------------------------
def _beetle(c: Canvas, x: float, y: float, colour: str, angle: float = 0, size: float = 1.0, pale: bool = False) -> None:
    dark = "#9aa3ab" if pale else mix(colour, "#1c2430", 0.6)
    body = "#dfe3e6" if pale else colour
    for side in (-1, 1):
        for dx, reach in ((-9, -7), (0, 0), (9, 7)):
            c.line(place([(dx, side * 9), (dx + reach, side * 21)], x, y, angle, size), 3, dark)
    c.solid(place(ellipse(19, 0, 8, 9), x, y, angle, size), dark, depth=4, width=1.4)
    c.solid(place(ellipse(0, 0, 19, 14), x, y, angle, size), body, depth=10 * size, shadow=2, width=2, edge=dark)
    c.line(place([(-18, 0), (13, 0)], x, y, angle, size), 2.2, dark)


def make_beetle_changes(spec) -> Path:
    from otk.sets._support.evolve_diagrams import BEETLES
    c = Canvas(1200, 830)
    corners = _panels(c, "#f3efe2")
    green, brown = "#5fae4a", "#a5682f"
    for part, (px, py) in zip(spec.parts, corners):
        before, after = BEETLES[part]
        for side, (g, b) in enumerate((before, after)):
            cx, cy = px + 152 + 286 * side, py + 216
            ground = {"selection": "#c9a878", "founder": "#dfe8c0" if side == 0 else "#f0e0a8"}.get(part, "#dfe8c0")
            if part == "founder" and side:
                c.solid(ellipse(cx, cy, 122, 128), "#a9d4ea", depth=0, width=2.2, edge="#6f9ab8")
                c.solid(ellipse(cx, cy, 88, 92), ground, depth=12, width=2.4, edge="#b9a05a")
            else:
                c.solid(ellipse(cx, cy, 122, 142), ground, depth=14, shadow=3, width=2.4, edge="#a99a6a")
            order = [green] * g + [brown] * b
            count = len(order)
            for k in range(count):
                j = (k * 5) % count if count in (12, 8, 7) else k
                a, r = 2.399 * k + 0.5, (94 if count > 5 else 58) * math.sqrt((k + 0.55) / count)
                _beetle(c, cx + r * math.cos(a), cy + 1.14 * r * math.sin(a), order[j], (k * 67) % 360)
        mx = px + 295
        if part == "gene_flow":
            for dx, dy in ((-34, 44), (14, 58), (-14, 96)):
                _beetle(c, mx + dx, py + dy, brown, 24, 0.9)
            c.arrow([(mx + 40, py + 78), (mx + 84, py + 98)], 7, INK, 22)
        c.arrow([(mx - 24, py + 216), (mx + 28, py + 216)], 9, INK, 26)
        if part == "bottleneck":                           # a storm that spares a few by chance
            for dx, r in ((-28, 21), (0, 29), (30, 22)):
                c.solid(ellipse(mx + dx, py + 74, r, r * 0.86), "#8a97a5", depth=12, width=0.1, edge="#8a97a5")
            c.solid([(mx + 4, py + 92), (mx - 16, py + 130), (mx, py + 130), (mx - 10, py + 166), (mx + 22, py + 120), (mx + 6, py + 120), (mx + 18, py + 92)], "#f0c23c", depth=5, width=2)
        elif part == "selection":                          # a bird that sees green on brown
            y = py + 92
            c.solid(smooth([(mx - 44, y + 4), (mx - 14, y - 20), (mx + 22, y - 18), (mx + 40, y - 2), (mx + 18, y + 18), (mx - 14, y + 18)], True), "#4f7fb0", depth=14, shadow=3, width=2.4)
            c.solid(smooth([(mx - 26, y - 6), (mx - 8, y - 44), (mx + 14, y - 10)], True), "#3a6290", depth=8, width=2.2)
            c.solid([(mx + 36, y - 8), (mx + 60, y - 1), (mx + 36, y + 6)], "#f0a030", depth=4, width=1.8)
            c.solid(ellipse(mx + 25, y - 6, 4, 4), "#1c1c1c", depth=0, width=1)
            _beetle(c, mx + 72, y + 6, green, 90, 0.62)
        elif part == "founder":
            for k in range(5):
                c.line([(mx - 44 + 19 * k, py + 300), (mx - 34 + 19 * k, py + 294), (mx - 26 + 19 * k, py + 300)], 4, "#6fb0d8")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q35: barriers between flowers ------------------------------------------
def _petals(c: Canvas, x: float, y: float, r: float, colour: str, count: int = 6) -> None:
    for k in range(count):
        a = 360 * k / count - 90
        c.solid(place(smooth([(0, 0), (r * 0.45, -r * 0.32), (r, -r * 0.2), (r * 1.08, 0), (r, r * 0.2), (r * 0.45, r * 0.32)], True), x, y, a), colour, depth=r * 0.25, shadow=2, width=2.2)
    c.solid(ellipse(x, y, r * 0.3, r * 0.3), "#f0c23c", depth=r * 0.15, width=2)


def make_pollen_barriers(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f1f6ea")
    violet, pink = "#9a7fd0", "#ea8aa5"
    for part, (px, py) in zip(spec.parts, corners):
        if part == "no_tube":                              # close-up of a stigma: own pollen grows, the other does not
            cx = px + 306
            c.solid(smooth([(cx - 170, py + 176), (cx - 120, py + 132), (cx, py + 118), (cx + 120, py + 132), (cx + 170, py + 176), (cx + 104, py + 250), (cx + 74, py + 320), (cx + 66, py + 366), (cx - 66, py + 366), (cx - 74, py + 320), (cx - 104, py + 250)], True),
                    "#b9d68a", depth=36, shadow=5, width=3.2, edge="#5a7a34")
            for k in range(13):
                x = cx - 132 + 22 * k
                c.solid(ellipse(x, py + 138 - 14 * math.cos((x - cx) / 100), 10, 13), "#d3e6a8", depth=6, width=1.8, edge="#5a7a34")
            tube = smooth([(cx - 74, py + 106), (cx - 66, py + 170), (cx - 34, py + 240), (cx - 20, py + 352)])
            c.line(tube, 17, "#6a4fa0")
            c.tube(tube, 12, mix(violet, "#ffffff", 0.35), depth=5)
            c.solid(ellipse(cx - 74, py + 92, 31, 31), violet, depth=18, shadow=4, width=2.8)
            for x in (cx + 28, cx + 102):
                c.solid(ellipse(x, py + 88, 31, 31), pink, depth=18, shadow=4, width=2.8)
        elif part == "opening_time":
            for side, (sky, colour, words) in enumerate((("#cfe9fa", violet, "07:00"), ("#2f3f66", pink, "19:00"))):
                x = px + 180 + 252 * side
                c.solid(rounded(x - 112, py + 30, x + 112, py + 324, 18), sky, depth=0, width=2.4, edge="#7d8b99")
                if side == 0:
                    c.solid(ellipse(x + 72, py + 72, 23, 23), "#f7c948", depth=10, width=2)
                else:
                    c.solid(ellipse(x + 72, py + 72, 23, 23), "#f5efcf", depth=8, width=2, edge="#b8ae80")
                    c.shape(ellipse(x + 83, py + 65, 20, 20), sky, depth=0)
                c.tube(smooth([(x, py + 322), (x + 5, py + 260), (x, py + 200)]), 10, LEAF)
                _petals(c, x, py + 172, 62, colour)
                c.text(x, py + 354, words, 27)
        elif part == "flower_shape":                       # a long tongue fits one flower only
            for side, (colour, deep) in enumerate(((violet, 154), (pink, 42))):
                x, y = px + 196 + 236 * side, py + 172
                c.tube(smooth([(x, y + deep - 12), (x - 6, y + deep + 40), (x, py + 384)]), 10, LEAF)
                c.solid(smooth([(x - 62, y - 34), (x - 25, y), (x - 15, y + deep * 0.6), (x, y + deep), (x + 15, y + deep * 0.6), (x + 25, y), (x + 62, y - 34), (x + 24, y - 20), (x, y - 32), (x - 24, y - 20)], True),
                        colour, depth=16, shadow=4, width=2.8)
                bx, by = x, y - 86
                c.line([(bx, by + 14), (bx, by + 14 + 118)], 5, "#4a3a2a")
                for s in (-1, 1):
                    c.solid(smooth([(bx + s * 6, by - 4), (bx + s * 44, by - 42), (bx + s * 66, by - 24), (bx + s * 46, by + 6), (bx + s * 6, by + 10)], True), "#d9a05a", depth=10, shadow=3, width=2.2)
                c.solid(ellipse(bx, by, 11, 24), "#7a5230", depth=8, width=2.2)
        else:                                              # bees go to violet, a bird to red
            for side, colour in enumerate((violet, pink)):
                x = px + 190 + 246 * side
                c.tube(smooth([(x, py + 386), (x + 5, py + 320), (x, py + 268)]), 10, LEAF)
                _petals(c, x, py + 250, 66, colour)
                y = py + 112
                if side == 0:
                    for s in (-1, 1):
                        c.solid(place(ellipse(0, -28, 14, 27), x - 4, y, 26 * s), "#dcecf7", depth=6, width=2, edge="#7d95a8")
                    c.solid(ellipse(x, y, 41, 25), "#f0c23c", depth=16, shadow=4, width=2.6)
                    for dx in (-12, 6, 22):
                        c.line([(x + dx, y - 23 + abs(dx) * 0.16), (x + dx, y + 23 - abs(dx) * 0.16)], 9, "#3a2a1a")
                    c.solid(ellipse(x - 42, y + 2, 16, 15), "#3a2a1a", depth=7, width=1.8)
                    c.arrow([(x - 6, y + 34), (x - 3, y + 72)], 5, INK, 18)
                else:
                    c.solid(smooth([(x - 34, y - 8), (x, y - 24), (x + 40, y - 6), (x + 78, y + 30), (x + 34, y + 18), (x - 6, y + 20)], True), "#4f9a8a", depth=14, shadow=4, width=2.6)
                    c.solid(smooth([(x - 2, y - 14), (x + 18, y - 66), (x + 44, y - 58), (x + 30, y - 8)], True), "#377a6c", depth=9, width=2.4)
                    c.solid(ellipse(x - 34, y - 12, 18, 16), "#4f9a8a", depth=9, width=2.4)
                    c.line([(x - 49, y - 8), (x - 84, y + 12)], 5, "#2a2a2a")
                    c.solid(ellipse(x - 38, y - 15, 4, 4), "#1c1c1c", depth=0, width=1)
                    c.arrow([(x, y + 34), (x + 1, y + 72)], 5, INK, 18)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q36: hybrid lines ------------------------------------------------------
def _plant(c: Canvas, x: float, y: float, state: str, flower: str, size: float = 1.0) -> None:
    """A plant in a pot, its base at (x, y); fit plants bear pods."""
    dead, weak = state == "dead", state == "weak"
    leaf, stem = ("#a8895a", "#7a5f38") if dead else ("#c9c86a", "#8a8a3a") if weak else (LEAF, STEM)
    tall = (22 if dead else 40 if weak else 74) * size
    lean = 16 * size if dead or weak else 0
    top = (x + lean, y - tall)
    c.tube(smooth([(x, y), (x + lean * 0.2, y - tall * 0.6), top]), 6.5 * size, stem, depth=3)
    for k in range(1 if dead else 2 if weak else 3):
        at = y - tall * (0.3 + 0.24 * k)
        for s in (-1, 1):
            droop = 12 if dead or weak else -9
            c.solid(smooth([(x + lean * 0.3, at), (x + s * 15 * size, at + (droop - 7) * size), (x + s * 30 * size, at + droop * size), (x + s * 15 * size, at + (droop + 5) * size)], True), leaf, depth=5, width=1.8, edge=stem)
    if state in ("fit", "sterile"):
        for k in range(5):
            a = math.radians(72 * k - 90)
            c.solid(ellipse(top[0] + 11 * size * math.cos(a), top[1] - 6 + 11 * size * math.sin(a), 8.5 * size, 8.5 * size), flower, depth=5, width=1.6)
        c.solid(ellipse(top[0], top[1] - 6, 5.5 * size, 5.5 * size), "#f7dc6a", depth=3, width=1.2)
    if state == "fit":
        for s in (-1, 1):                                  # pods with seeds
            c.solid(place(smooth([(-17, 0), (0, -7), (17, 0), (0, 7)], True), x + s * 24 * size, y - tall * 0.16, 28 * s, size), "#d9b45a", depth=5, width=1.8)
    c.solid([(x - 21 * size, y), (x + 21 * size, y), (x + 15 * size, y + 25 * size), (x - 15 * size, y + 25 * size)], "#c0683a", depth=8, shadow=3, width=2.2)


def make_hybrid_lines(spec) -> Path:
    from otk.sets._support.evolve_diagrams import HYBRIDS
    c = Canvas(1200, 965)
    corners = [(12, 12), (612, 12), (12, 487), (612, 487)]
    for x, y in corners:
        c.solid(rounded(x, y, x + 576, y + 466, 24), "#f6f9fb", depth=0, edge="#c3ced9", width=2)
    for part, (px, py) in zip(spec.parts, corners):
        first, second = HYBRIDS[part]
        cx = px + 326
        _plant(c, cx - 82, py + 118, "fit", "#e0608a")
        _plant(c, cx + 82, py + 118, "fit", "#5a7fd0")
        c.text(cx, py + 94, "×", 38)
        c.arrow([(cx, py + 130), (cx, py + 164)], 6, INK, 18)
        _plant(c, cx, py + 262, first, "#a070b8")
        if second:
            c.arrow([(cx, py + 296), (cx, py + 326)], 6, INK, 18)
            for k in range(4):
                _plant(c, cx - 150 + 100 * k, py + 424, second, "#a070b8", 0.9)
        else:
            c.text(cx, py + 392, "no offspring", 27, "#8a3a2a", italic=True)
        c.text(px + 122, py + 90, "species", 23, "#4a5a69")
        c.text(px + 122, py + 118, "1 and 2", 23, "#4a5a69")
        c.text(px + 70, py + 236, "F₁", 30, "#4a5a69")
        c.text(px + 70, py + 398, "F₂", 30, "#4a5a69")
    _letters(c, corners)
    return c.save(spec.asset_id)
