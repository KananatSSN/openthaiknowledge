"""Protists, a moss beside two seeds, hydra, a body in the cold and cells of plant pipes.

Drawn with the illustration kit from ``otk.sets._support.polyp_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q41: four protists --------------------------------------------------------------------
def make_partner_or_thief(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6f9f6")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 206
        if part == "slime":
            c.solid(rounded(px + 74, py + 330, px + 562, py + 368, 12), "#8a6440", depth=8, width=2.4, edge="#4a2f18")
            trunk = [[(cx - 170, cy + 116), (cx - 70, cy + 50), (cx + 20, cy + 4)], [(cx - 120, cy + 86), (cx - 150, cy + 10), (cx - 128, cy - 60)], [(cx - 70, cy + 52), (cx - 60, cy - 30), (cx - 20, cy - 86)], [(cx + 20, cy + 4), (cx + 90, cy + 60), (cx + 160, cy + 92)],
                     [(cx + 20, cy + 4), (cx + 40, cy + 70), (cx + 20, cy + 118)], [(cx - 40, cy + 30), (cx - 50, cy + 90), (cx - 80, cy + 122)]]
            for wide, tone in ((37, "#8a6a08"), (29, "#f6d23a")):
                for t in trunk:
                    c.line(smooth(t), wide, tone)
            fan = smooth([(cx - 34, cy - 34), (cx - 40, cy - 116), (cx + 30, cy - 152), (cx + 122, cy - 136), (cx + 186, cy - 66), (cx + 182, cy + 20), (cx + 120, cy + 58), (cx + 40, cy + 40)], True)
            c.solid(fan, "#f6d23a", depth=18, shadow=3, width=3.6, edge="#8a6a08")
            for a, b in ((-4, -40), (22, -92), (66, -118), (112, -96), (148, -50), (146, 4), (104, 28), (60, 6), (70, -58), (28, -30), (108, -34), (-60, 34), (-104, 72), (-138, 100), (100, 66), (-130, 4), (-46, -26)):
                c.solid(ellipse(cx + a, cy + b, 8.6, 8.6), "#8f6ad0", depth=2, width=1.8, edge="#3a1f6a")
        elif part == "volvox":
            c.solid(ellipse(cx, cy, 158, 158), "#e6f6e0", depth=20, shadow=5, width=3.2, edge="#6aa05a")
            for ring, count in ((146, 34), (114, 26), (80, 18), (46, 10)):
                for k in range(count):
                    t = math.tau * k / count + ring * 0.1
                    x, y = cx + ring * math.cos(t), cy + ring * math.sin(t)
                    if ring == 146:
                        c.line([(x, y), (x + 25 * math.cos(t - 0.14), y + 25 * math.sin(t - 0.14))], 2, "#3f7a2a")
                    c.solid(ellipse(x, y, 6.6, 6.6), "#4a9a3a", depth=2, width=1.6, edge="#1f5a14")
            for a, b, r in ((-52, 32, 37), (54, 48, 32), (14, -58, 35)):
                c.solid(ellipse(cx + a, cy + b, r, r), "#7ac05a", depth=12, shadow=2, width=2.8, edge="#2a6a1a")
                for k in range(9):
                    t = math.tau * k / 9
                    c.solid(ellipse(cx + a + r * 0.62 * math.cos(t), cy + b + r * 0.62 * math.sin(t), 5, 5), "#2f7a24", depth=1, width=1.2)
        elif part == "termite":
            c.solid(ellipse(px + 126, py + 124, 41, 35), "#d98a3a", depth=12, shadow=3, width=3, edge="#6a3a10")
            c.solid(ellipse(px + 190, py + 144, 41, 31, 14), "#e8b070", depth=11, width=3, edge="#6a3a10")
            c.solid(ellipse(px + 226, py + 220, 60, 92, -14), "#f2d2a0", depth=20, shadow=3, width=3, edge="#6a3a10")
            for k in range(5):
                c.line(smooth([(px + 174 + 4 * k, py + 164 + 27 * k), (px + 226 + 4 * k, py + 172 + 27 * k), (px + 276 + 3 * k, py + 160 + 27 * k)]), 2.8, "#a5743a")
            for a, b in ((160, 172), (190, 178), (146, 158)):
                c.line([(px + a, py + b), (px + a - 32, py + b + 40), (px + a - 42, py + b + 72)], 5, "#6a3a10")
            for s in (-1, 1):
                c.line(smooth([(px + 100, py + 106), (px + 82, py + 84 + 6 * s), (px + 78 + 6 * s, py + 74 + 4 * s)]), 3.6, "#6a3a10")
            c.line([(px + 262, py + 200), (px + 352, py + 92)], 2.6, INK)
            c.line([(px + 262, py + 246), (px + 372, py + 356)], 2.6, INK)
            c.solid(ellipse(px + 452, py + 210, 108, 158), "#fdf6e6", depth=5, shadow=3, width=3, edge="#6a3a10")
            for k in range(26):
                t = math.radians(-172 + 13.2 * k)
                c.line(smooth([(px + 452 + 46 * math.cos(t), py + 196 + 84 * math.sin(t)), (px + 452 + 72 * math.cos(t + 0.16), py + 204 + 108 * math.sin(t + 0.1)), (px + 452 + 86 * math.cos(t + 0.3), py + 216 + 112 * math.sin(t + 0.2))]), 2.6, "#4a8a9a")
            c.solid(smooth([(px + 452, py + 92), (px + 486, py + 134), (px + 506, py + 216), (px + 484, py + 292), (px + 452, py + 316), (px + 420, py + 292), (px + 398, py + 216), (px + 418, py + 134)], True), "#a8dce4", depth=17, width=3, edge="#2a6a7a")
            c.solid(ellipse(px + 452, py + 166, 20, 20), "#8f6ad0", depth=6, width=2.4, edge="#3a1f6a")
            for a, b, t in ((-22, 232, 20), (16, 224, -30), (0, 262, 5), (26, 254, 60), (-14, 288, -20)):
                c.solid(place(rounded(-15, -6, 15, 6, 3), px + 452 + a, py + b, t), "#b07a3a", depth=3, width=1.8, edge="#5a3410")
        else:
            c.solid(rounded(cx - 190, cy - 78, cx + 190, cy + 78, 76), "#e6eef0", depth=16, shadow=5, width=4, edge="#5a7078")
            c.solid(rounded(cx - 172, cy - 60, cx + 172, cy + 60, 58), "#f8f2dc", depth=6, width=2.6, edge="#8a9aa0")
            for s in (-1, 1):
                c.solid(smooth([(cx - 146, cy + 24 * s), (cx - 60, cy + 44 * s), (cx + 60, cy + 44 * s), (cx + 146, cy + 24 * s), (cx + 60, cy + 18 * s), (cx - 60, cy + 18 * s)], True), "#b8862a", depth=7, width=2.4, edge="#5a3a08")
            for k in range(19):
                x = cx - 162 + 18 * k
                for s in (-1, 1):
                    c.line([(x, cy + s * 74), (x, cy + s * 58)], 3.4, "#5a7078")
            c.solid(ellipse(cx, cy, 19, 15), "#8f6ad0", depth=5, width=2.2, edge="#3a1f6a")
            c.line([(cx - 156, cy), (cx - 30, cy)], 4, "#8a9aa0")
            c.line([(cx + 30, cy), (cx + 156, cy)], 4, "#8a9aa0")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q42: moss, ginkgo and longan --------------------------------------------------------------
def make_moss_and_seeds(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8faf4")
    green, edge = "#6ab04a", "#235a1f"

    def moss(x, base, top, faint):
        tone, line = (mix(green, "#ffffff", 0.6), mix(edge, "#ffffff", 0.55)) if faint else (green, edge)
        c.line([(x, base), (x, top)], 9, line)
        for k in range(int((base - top) / 17)):
            y, long = base - 6 - 17 * k, 50 - 2.2 * k
            for s in (-1, 1):
                c.solid(place(smooth([(0, 0), (long * 0.4, -10), (long, 0), (long * 0.4, 10)], True), x, y, -32 if s > 0 else 212), tone, depth=0 if faint else 5, width=2.2, edge=line)
        c.solid(place(smooth([(0, 0), (14, -9), (38, 0), (14, 9)], True), x, top + 4, -90), tone, depth=0 if faint else 5, width=2.2, edge=line)
        for d in (-20, -7, 8, 22):
            c.line(smooth([(x, base), (x + d * 0.6, base + 14), (x + d, base + 30)]), 3, "#8a6a4a" if not faint else "#d8ccc0")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 206
        if part in ("shoot", "stalk"):
            faint = part == "stalk"
            for x in (cx - 112, cx, cx + 112):
                moss(x, py + 332, py + 216, faint)
                tone, line = ("#c8743a", "#5a2a0a") if faint else ("#ecd6c4", "#c8b4a4")
                stem = smooth([(x, py + 212), (x + 5, py + 140), (x - 2, py + 84)])
                c.line(stem, 9, line)
                c.line(stem, 4.4, tone)
                c.solid(ellipse(x + 7, py + 66, 16, 29, 18), "#e0a04a" if faint else "#f3e6d8", depth=9 if faint else 0, width=2.6, edge=line)
                c.solid(smooth([(x + 2, py + 48), (x + 15, py + 26), (x + 28, py + 50)], True, 7), tone, depth=4 if faint else 0, width=2.4, edge=line)
        elif part == "ginkgo":
            c.line(smooth([(cx - 40, py + 30), (cx - 12, py + 60), (cx - 6, py + 96)]), 10, "#5a7a2a")
            fan = smooth([(cx + 74, py + 178), (cx + 128, py + 60), (cx + 184, py + 42), (cx + 206, py + 84), (cx + 236, py + 96), (cx + 238, py + 150), (cx + 168, py + 182)], True, 7)
            c.solid(fan, "#a8c84a", depth=8, shadow=2, width=2.6, edge="#4a6a14")
            for a, b in ((140, 72), (176, 66), (214, 108), (226, 142)):
                c.line([(cx + 84, py + 174), (cx + a, py + b)], 2.4, "#6a8a24")
            c.line(smooth([(cx - 12, py + 60), (cx + 40, py + 140), (cx + 78, py + 176)]), 5, "#4a6a14")
            c.solid(ellipse(cx - 6, py + 230, 118, 134), "#f0b23a", depth=26, shadow=5, width=3.4, edge="#7a4a08")
            c.solid(ellipse(cx - 6, py + 232, 100, 116), "#fbdc8a", depth=5, width=2, edge="#d99a2a")
            c.solid(smooth([(cx - 6, py + 146), (cx + 56, py + 196), (cx + 58, py + 268), (cx - 6, py + 322), (cx - 70, py + 268), (cx - 68, py + 196)], True), "#e6d0a8", depth=9, width=4, edge="#8a6430")
            c.solid(smooth([(cx - 6, py + 166), (cx + 42, py + 204), (cx + 42, py + 262), (cx - 6, py + 304), (cx - 54, py + 262), (cx - 54, py + 204)], True), "#cfe09a", depth=8, width=2.4, edge="#6a8a2a")
            c.solid(smooth([(cx - 6, py + 186), (cx + 4, py + 224), (cx + 1, py + 250), (cx - 12, py + 250), (cx - 16, py + 224)], True), "#7ab04a", depth=4, width=2.2, edge="#2f5a1a")
        else:
            c.line(smooth([(cx + 30, py + 28), (cx + 12, py + 52), (cx, py + 82)]), 12, "#5a3a18")
            c.solid(ellipse(cx, cy + 18, 148, 142), "#c89a5a", depth=22, shadow=5, width=3.4, edge="#5a3a14")
            c.solid(ellipse(cx, cy + 18, 133, 127), "#f6eee0", depth=8, width=2.4, edge="#c8b494")
            c.solid(ellipse(cx, cy + 24, 80, 78), "#2a1a14", depth=24, width=3, edge="#0f0806")
            c.solid(ellipse(cx + 24, cy - 6, 15, 10, -30), "#8a6a5a", depth=0, width=0.8, edge="#8a6a5a")
            c.solid(ellipse(cx, cy - 46, 25, 12), "#f0e6d4", depth=4, width=2.4, edge="#a58a64")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q43: a hydra ------------------------------------------------------------------------------------
def make_polyp_life(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f1f8fb")
    tone, edge = "#e8b87a", "#7a4a14"
    for part, (px, py) in zip(spec.parts, corners):
        x, top, base = px + 288, py + 176, py + 354
        c.solid(rounded(px + 74, py + 350, px + 562, py + 372, 9), "#8a9a8a", depth=6, width=2.4, edge="#4a5a4a")
        open_mouth = part in ("eating", "emptying")
        for k, a in enumerate((-162, -138, -112, -68, -42, -18)):
            if part == "eating" and a in (-68, -112):
                continue
            t = math.radians(a)
            arm = smooth([(x + 31 * math.cos(t), top + 6 + 12 * math.sin(t)), (x + 80 * math.cos(t), top + 74 * math.sin(t)), (x + 142 * math.cos(t + 0.1), top + 118 * math.sin(t + 0.1)), (x + 168 * math.cos(t - 0.16), top + 136 * math.sin(t - 0.16))])
            c.line(arm, 15, edge)
            c.line(arm, 9.6, tone)
        wide = 1.3 if part == "eating" else 1
        body = smooth([(x - 34, top), (x - 44 * wide, top + 60), (x - 37 * wide, top + 116), (x - 30, base - 22), (x - 40, base), (x + 40, base), (x + 30, base - 22), (x + 37 * wide, top + 116), (x + 44 * wide, top + 60), (x + 34, top)], True, 8)
        if part == "bud":
            bx, by = x + 138, top + 34
            stalk = smooth([(x + 36, top + 102), (x + 92, top + 92), (bx, by)])
            c.line(stalk, 41, edge)
            c.line(stalk, 34, tone)
            for a in (-150, -112, -76, -40, -4):
                t = math.radians(a)
                arm = smooth([(bx + 11 * math.cos(t), by + 11 * math.sin(t)), (bx + 40 * math.cos(t), by + 40 * math.sin(t)), (bx + 72 * math.cos(t + 0.2), by + 66 * math.sin(t + 0.2))])
                c.line(arm, 9.6, edge)
                c.line(arm, 5, tone)
            c.solid(ellipse(bx, by, 24, 21), tone, depth=8, width=2.8, edge=edge)
        c.solid(body, tone, depth=17, shadow=4, width=3.2, edge=edge)
        c.solid(smooth([(x - 13, top + 10), (x - 25 * wide, top + 62), (x - 20 * wide, top + 112), (x - 11, base - 32), (x + 11, base - 32), (x + 20 * wide, top + 112), (x + 25 * wide, top + 62), (x + 13, top + 10)], True, 8), "#fdf3e0", depth=5, width=2.4, edge="#b08040")
        c.solid(smooth([(x - 30, top + 6), (x - 15, top - 21), (x + 15, top - 21), (x + 30, top + 6)], True, 7), tone, depth=7, width=2.8, edge=edge)
        if open_mouth:
            c.solid(ellipse(x, top - 17, 17, 9), "#fdf3e0", depth=2, width=2.6, edge=edge)
        if part == "sexual":
            for s, b in ((-1, 34), (1, 40), (-1, 62)):
                c.solid(smooth([(x + s * 39, top + b - 17), (x + s * 70, top + b), (x + s * 39, top + b + 17)], True, 7), "#a8c8f0", depth=5, width=2.6, edge="#2f4f8a")
                for j in range(3):
                    q = (x + s * (90 + 15 * j), top + b - 9 + 9 * j)
                    c.solid(ellipse(*q, 5, 4), "#2f6ac0", depth=1, width=1.2)
                    c.line(smooth([q, (q[0] - s * 9, q[1] + 4), (q[0] - s * 17, q[1] - 2)]), 2, "#2f6ac0")
            c.solid(ellipse(x + 57, top + 116, 34, 31), "#f0a0a0", depth=10, shadow=2, width=2.8, edge="#7a2a34")
            c.solid(ellipse(x + 63, top + 114, 14, 14), "#d9484a", depth=4, width=2, edge="#7a1a22")
        elif part == "eating":
            for bx, by, k in ((x, top - 60, 1), (x, top + 62, 0.86)):
                c.solid(ellipse(bx, by, 25 * k, 31 * k), "#a8d870", depth=9, shadow=1, width=2.6, edge="#3a6a1a")
                c.solid(ellipse(bx + 7 * k, by - 15 * k, 5, 5), INK, depth=0, width=1)
                for s in (-1, 1):
                    c.line(smooth([(bx + s * 8 * k, by - 25 * k), (bx + s * 27 * k, by - 39 * k), (bx + s * 41 * k, by - 25 * k)]), 3.4, "#3a6a1a")
            for s in (-1, 1):
                arm = smooth([(x + s * 26, top - 4), (x + s * 62, top - 44), (x + s * 48, top - 92), (x + s * 18, top - 96)])
                c.line(arm, 15, edge)
                c.line(arm, 9.6, tone)
            c.arrow([(x + 120, top + 4), (x + 120, top + 92)], 8, "#2a6fb0", 25)
        elif part == "emptying":
            for a, b in ((-13, -52), (11, -66), (-3, -88), (20, -100), (-19, -112), (4, -128), (6, 40), (-8, 62), (7, 84)):
                c.solid(blob(x + a, top + b, 8, 7, 0.16, abs(a) + 2), "#6a4a2a", depth=2, width=1.6, edge="#2f1f0f")
            c.arrow([(x + 120, top + 74), (x + 120, top - 26)], 8, "#2a6fb0", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q44: a body in the cold ---------------------------------------------------------------------------
def make_cold_body(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f3f8fc")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 206
        if part == "skin":
            left, right = px + 74, px + 562
            for y0, y1, tone in ((108, 152, "#f0c8a4"), (152, 290, "#f8dcd0"), (290, 368, "#f8e6a4")):
                c.solid([(left, py + y0), (right, py + y0), (right, py + y1), (left, py + y1)], tone, depth=3, width=2.4, edge="#9a6a4a")
            for x in (150, 318, 486):
                c.line([(px + x + 8, py + 250), (px + x, py + 108), (px + x - 3, py + 42)], 8, "#4a2f1a")
                c.solid(ellipse(px + x + 9, py + 254, 14, 17), "#e0a08a", depth=5, width=2.4, edge="#7a3a2a")
                c.solid(smooth([(px + x - 30, py + 108), (px + x, py + 90), (px + x + 30, py + 108)], True, 6), "#f0c8a4", depth=3, width=2, edge="#9a6a4a")
            for k in range(3):
                x = px + 234 + 168 * k
                if x < right:
                    loop = smooth([(x - 28, py + 330), (x - 24, py + 240), (x - 6, py + 188), (x + 12, py + 188), (x + 26, py + 240), (x + 30, py + 330)])
                    c.line(loop, 8, "#7a1a1a")
                    c.line(loop, 4, "#e05a50")
            c.line([(left + 4, py + 334), (right - 4, py + 334)], 25, "#7a1a1a")
            c.line([(left + 4, py + 334), (right - 4, py + 334)], 18, "#e05a50")
        elif part == "adrenal":
            for s in (-1, 1):
                k = smooth([(cx + s * 60, cy - 60), (cx + s * 118, cy - 76), (cx + s * 164, cy - 10), (cx + s * 156, cy + 80), (cx + s * 104, cy + 130), (cx + s * 58, cy + 100), (cx + s * 74, cy + 40), (cx + s * 74, cy + 4)], True)
                tube = smooth([(cx + s * 72, cy + 26), (cx + s * 34, cy + 66), (cx + s * 28, cy + 158)])
                c.line(tube, 13, "#8a6a1a")
                c.line(tube, 8, "#f0d88a")
                c.solid(k, "#b0503a", depth=24, shadow=4, width=3.2, edge="#4a1a10")
                c.solid(smooth([(cx + s * 52, cy - 62), (cx + s * 74, cy - 118), (cx + s * 112, cy - 142), (cx + s * 146, cy - 82), (cx + s * 110, cy - 88)], True, 7), "#f2c23a", depth=14, shadow=2, width=3.2, edge="#7a5208")
                for j in range(6):
                    c.solid(ellipse(cx + s * (170 + 15 * (j % 3)), cy - 146 + 26 * (j // 2) + 5 * (j % 3), 7, 7), "#7a4ac0", depth=2, width=1.6, edge="#3a1f6a")
                c.arrow([(cx + s * 126, cy - 116), (cx + s * 156, cy - 124)], 5, INK, 16)
            c.line([(cx, py + 40), (cx, py + 366)], 23, "#7a1a1a")
            c.line([(cx, py + 40), (cx, py + 366)], 16, "#e05a50")
        elif part == "thyroid":
            c.solid(smooth([(cx - 86, py + 26), (cx - 80, py + 130), (cx - 108, py + 206), (cx - 204, py + 252), (cx - 212, py + 368), (cx + 212, py + 368), (cx + 204, py + 252), (cx + 108, py + 206), (cx + 80, py + 130), (cx + 86, py + 26)], True, 7), "#f8dcc6", depth=14, shadow=3, width=3, edge="#a5745a")
            c.solid(rounded(cx - 27, py + 40, cx + 27, py + 372, 9), "#e6eef0", depth=10, width=3, edge="#5a7078")
            for k in range(11):
                c.line([(cx - 25, py + 66 + 28 * k), (cx + 25, py + 66 + 28 * k)], 6, "#9ab4bc")
            wing = [(9, 212), (40, 200), (52, 128), (76, 114), (92, 160), (84, 236), (56, 270), (34, 250), (9, 240)]
            c.solid(smooth([(cx + a, py + b) for a, b in wing] + [(cx - a, py + b) for a, b in reversed(wing)], True, 8), "#c8404a", depth=18, shadow=3, width=3.2, edge="#5a1018")
            for s in (-1, 1):
                for j, (a, b) in enumerate(((112, 138), (128, 168), (116, 196), (142, 146), (150, 184))):
                    c.solid(ellipse(cx + s * a, py + b, 7, 7), "#2f8a6a", depth=2, width=1.6, edge="#0f4a34")
        else:
            c.solid(smooth([(px + 82, py + 196), (px + 150, py + 180), (px + 236, py + 112), (px + 360, py + 104), (px + 452, py + 164), (px + 554, py + 194), (px + 554, py + 222), (px + 452, py + 246), (px + 356, py + 296), (px + 232, py + 290), (px + 150, py + 226), (px + 82, py + 218)], True), "#d9584a", depth=28, shadow=5, width=3.2, edge="#5a1410")
            for b in (-62, -34, -6, 22, 50):
                c.line(smooth([(px + 152, py + 203 + b * 0.14), (px + 236, py + 202 + b), (px + 360, py + 200 + b), (px + 450, py + 206 + b * 0.36)]), 3, "#f0a094")
            for x in (238, 318, 398):
                for y, s in ((76, -1), (328, 1)):
                    c.line([(px + x - 27, py + y), (px + x - 13, py + y + 11 * s), (px + x, py + y - 7 * s), (px + x + 13, py + y + 11 * s), (px + x + 27, py + y)], 6, "#2a6fb0")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q50: cells of the plant's pipes ---------------------------------------------------------------------
def make_two_pipe_cells(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8faf5")
    for part, (px, py) in zip(spec.parts, corners):
        cx, top, base = px + 318, py + 48, py + 352
        if part == "sieve":
            c.solid(rounded(cx + 58, top + 24, cx + 112, base - 24, 13), "#a8d880", depth=9, shadow=3, width=3, edge="#3a6a1a")
            c.solid(ellipse(cx + 85, py + 170, 17, 25), "#8f6ad0", depth=6, width=2.4, edge="#3a1f6a")
            c.solid(rounded(cx - 70, top - 24, cx + 58, base + 20, 6), "#e6f2c8", depth=9, shadow=4, width=3.4, edge="#4a7a24")
            for y in (top, base):
                c.solid([(cx - 68, y - 9), (cx + 56, y - 9), (cx + 56, y + 9), (cx - 68, y + 9)], "#8ab05a", depth=3, width=2.4, edge="#3a6a1a")
                for k in range(7):
                    c.solid(ellipse(cx - 56 + 17 * k, y, 5, 7), "#fdfef4", depth=0, width=1.8, edge="#3a6a1a")
            for k in range(5):
                x = cx - 48 + 21 * k
                c.line(smooth([(x, top + 20), (x + 6, py + 160), (x - 6, py + 250), (x, base - 20)]), 2.6, "#b8cc8a")
        elif part == "vessel":
            c.solid([(cx - 98, top - 18), (cx + 98, top - 18), (cx + 98, base + 18), (cx - 98, base + 18)], "#c8743a", depth=17, shadow=4, width=3.4, edge="#5a2a08")
            c.solid([(cx - 70, top - 17), (cx + 70, top - 17), (cx + 70, base + 17), (cx - 70, base + 17)], "#fdf6ec", depth=6, width=2.6, edge="#5a2a08")
            for k in range(9):
                y = top + 18 + 33.6 * k
                for s in (-1, 1):
                    c.solid([(cx + s * 97, y - 5), (cx + s * 71, y - 5), (cx + s * 71, y + 5), (cx + s * 97, y + 5)], "#fdf6ec", depth=0, width=1.8, edge="#5a2a08")
            for y in (top, base):
                for s in (-1, 1):
                    c.solid([(cx + s * 70, y - 8), (cx + s * 50, y - 4), (cx + s * 50, y + 4), (cx + s * 70, y + 8)], "#c8743a", depth=2, width=2.2, edge="#5a2a08")
            c.arrow([(cx, base - 8), (cx, top + 10)], 11, "#3f8ac8", 32)
        elif part == "tracheid":
            outer = smooth([(cx, top - 28), (cx + 54, top + 74), (cx + 58, base - 74), (cx, base + 24), (cx - 58, base - 74), (cx - 54, top + 74)], True)
            c.solid(outer, "#c8743a", depth=15, shadow=4, width=3.4, edge="#5a2a08")
            c.solid([(cx + (x - cx) * 0.56, py + 200 + (y - py - 200) * 0.82) for x, y in outer], "#fdf6ec", depth=5, width=2.4, edge="#5a2a08")
            for k in range(8):
                y = top + 48 + 32 * k
                for s in (-1, 1):
                    c.solid(ellipse(cx + s * 41, y, 9, 8), "#fdf6ec", depth=0, width=2, edge="#5a2a08")
                    c.solid(ellipse(cx + s * 41, y, 3, 3), "#5a2a08", depth=0, width=0.8)
        else:
            c.solid(smooth([(cx - 74, top + 14), (cx + 74, top + 14), (cx + 132, py + 130), (cx + 132, py + 270), (cx + 74, base - 8), (cx - 74, base - 8), (cx - 132, py + 270), (cx - 132, py + 130)], True, 8), "#a8d880", depth=12, shadow=4, width=3.4, edge="#3a6a1a")
            c.solid(ellipse(cx + 16, py + 214, 84, 96), "#d6ecf8", depth=10, width=2.6, edge="#4a7a9a")
            c.solid(ellipse(cx - 88, py + 156, 27, 27), "#8f6ad0", depth=9, width=2.6, edge="#3a1f6a")
            for a, b, t in ((-96, 236, 80), (-52, 316, 30), (50, 328, -10), (112, 262, 84), (108, 150, 70), (32, 92, 6), (-34, 92, -20)):
                c.solid(ellipse(cx + a, py + b, 16, 9, t), "#4a9a3a", depth=4, width=2, edge="#1f5a14")
    _letters(c, corners)
    return c.save(spec.asset_id)
