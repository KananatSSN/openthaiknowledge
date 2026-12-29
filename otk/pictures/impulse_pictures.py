"""Synapses, nerve layouts, moving single cells, moving bodies and an insect's jumping leg.

Drawn with the illustration kit from ``otk.sets._support.impulse_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, place, rounded, smooth
from .process_pictures import _letters, _panels

NUCLEUS, NUCLEUS_EDGE = "#7a4fa0", "#4a2a70"
NERVE = "#e0a02e"


def _rib(c: Canvas, points, wide: float, colour: str, edge: str) -> None:
    c.line(points, wide + 5, edge)
    c.tube(points, wide, colour, depth=wide * 0.4)


# ---- Q71: synapses ----------------------------------------------------------
def make_synapse_states(spec) -> Path:
    from otk.sets._support.impulse_diagrams import SYNAPSES
    c = Canvas(1200, 885)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        drops, working, free = SYNAPSES[part]
        cx = px + 306
        end = smooth([(cx - 40, py + 6), (cx - 44, py + 44), (cx - 150, py + 80), (cx - 176, py + 134), (cx - 130, py + 172), (cx, py + 180), (cx + 130, py + 172), (cx + 176, py + 134), (cx + 150, py + 80), (cx + 44, py + 44), (cx + 40, py + 6)])
        c.solid(end + [end[0]], "#f3d58a", depth=28, shadow=4, width=3, edge="#8a6414")
        for k, (dx, dy) in enumerate(((-110, 118), (-62, 100), (-14, 118), (40, 100), (94, 120), (-84, 148), (62, 146))):
            c.solid(ellipse(cx + dx, py + dy, 18, 17), "#fff7e0", depth=5, width=2.2, edge="#8a6414")
            for a in range(4):
                c.solid(ellipse(cx + dx + 7 * math.cos(1.6 * a + k), py + dy + 7 * math.sin(1.6 * a + k), 4.2, 4.2), "#d9483f", depth=2, width=1)
        if part == "no_release":                           # vesicles held back
            c.line([(cx - 120, py + 162), (cx + 120, py + 162)], 6, "#3a4552")
        c.solid(rounded(px + 60, py + 270, px + 556, py + 376, 20), "#e8a9a0", depth=22, shadow=3, width=3, edge="#8a3a34")
        for k in range(5):
            x = cx - 160 + 80 * k
            c.solid([(x - 17, py + 288), (x - 17, py + 250), (x - 5, py + 262), (x + 5, py + 262), (x + 17, py + 250), (x + 17, py + 288)], "#4f8fd0", depth=7, width=2.4)
            if not free:
                c.solid(smooth([(x - 16, py + 246), (x, py + 230), (x + 16, py + 246), (x, py + 262)], True), "#3a4552", depth=6, width=2)
        for k in range(4):                                 # enzyme between the receptors
            x = cx - 120 + 80 * k
            c.solid(smooth([(x - 16, py + 268), (x - 17, py + 246), (x - 4, py + 242), (x, py + 254), (x + 6, py + 242), (x + 17, py + 247), (x + 16, py + 268)], True), "#5fae6a" if working else "#aab4bd", depth=7, width=2.2)
            if not working:
                c.line([(x - 13, py + 238), (x + 13, py + 270)], 5, "#b8241c")
                c.line([(x + 13, py + 238), (x - 13, py + 270)], 5, "#b8241c")
        for k in range(drops):
            row, col = (k // 10, k % 10) if drops > 10 else (k % 2, k)
            x = cx - 160 + (34 if drops > 10 else 62) * col + (14 if row else 0) + 5 * math.sin(2.3 * k)
            y = py + 198 + 21 * row + 5 * math.sin(1.7 * k)
            c.solid(ellipse(x, y, 7, 7), "#d9483f", depth=3, width=1.4)
    c.solid(ellipse(120, 857, 11, 11), "#d9483f", depth=5, width=1.6)
    c.text(178, 857, "ACh", 26)
    c.solid([(313, 876), (313, 838), (325, 850), (335, 850), (347, 838), (347, 876)], "#4f8fd0", depth=7, width=2.4)
    c.text(424, 857, "receptor", 26)
    c.solid(smooth([(604, 872), (603, 850), (616, 846), (620, 858), (626, 846), (637, 851), (636, 872)], True), "#5fae6a", depth=7, width=2.2)
    c.text(758, 857, "cholinesterase", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q72: nerve layouts -----------------------------------------------------
def make_nerve_layouts(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef6f8")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 200
        if part == "hydra":                                # a net with no centre
            for k in range(6):
                a = -90 + (k - 2.5) * 34
                arm = smooth(place([(34, 0), (80, 10), (126, -6), (158, 8)], cx, py + 154, a, 0.84))
                _rib(c, arm, 14, "#9fcf9a", "#3f6e3a")
                c.line(arm, 3, NERVE)
            c.solid(smooth([(cx - 46, py + 136), (cx, py + 112), (cx + 46, py + 136), (cx + 40, py + 250), (cx + 36, py + 350), (cx + 56, py + 378), (cx - 56, py + 378), (cx - 36, py + 350), (cx - 40, py + 250)], True), "#b5dcae", depth=26, shadow=4, width=3, edge="#3f6e3a")
            pts = [(cx - 28 + 28 * i + (14 if j % 2 else 0) - 5, py + 146 + 30 * j) for j in range(8) for i in range(3 - j % 2)]
            for i, a in enumerate(pts):
                for b in pts[i + 1:]:
                    if math.hypot(a[0] - b[0], a[1] - b[1]) < 38:
                        c.line([a, b], 3, NERVE)
            for x, y in pts:
                c.solid(ellipse(x, y, 5, 5), NERVE, depth=2, width=1.4)
        elif part == "flatworm":                           # two cords with cross links
            c.solid(smooth([(cx - 64, py + 34), (cx, py + 22), (cx + 64, py + 34), (cx + 96, py + 62), (cx + 60, py + 88), (cx + 62, py + 200), (cx + 46, py + 310), (cx, py + 380), (cx - 46, py + 310), (cx - 62, py + 200), (cx - 60, py + 88), (cx - 96, py + 62)], True), "#c9a586", depth=30, shadow=4, width=3, edge="#6a4a30")
            for s in (-1, 1):
                c.solid(ellipse(cx + s * 27, py + 56, 9, 10), "#ffffff", depth=0, width=2)
                c.solid(ellipse(cx + s * 24, py + 57, 5, 6), "#1c1c1c", depth=0, width=1)
                c.line(smooth([(cx + s * 16, py + 84), (cx + s * 32, py + 130), (cx + s * 34, py + 220), (cx + s * 22, py + 320), (cx + s * 6, py + 356)]), 7, NERVE)
            for k in range(8):
                y = py + 126 + 27 * k
                w = 33 if k < 5 else 33 - 5 * (k - 4)
                c.line([(cx - w, y), (cx + w, y)], 4, NERVE)
            for s in (-1, 1):
                c.solid(ellipse(cx + s * 15, py + 84, 17, 13), NERVE, depth=7, width=2)
        elif part == "shrimp":                             # brain, ring and a chain below
            body = smooth([(cx - 190, cy - 20), (cx - 120, cy - 78), (cx - 20, cy - 92), (cx + 90, cy - 60), (cx + 160, cy + 20), (cx + 176, cy + 100), (cx + 140, cy + 104), (cx + 96, cy + 50), (cx + 20, cy + 12), (cx - 80, cy + 14), (cx - 160, cy + 16)], True)
            for k in range(7):                             # legs
                x = cx - 110 + 32 * k
                c.line(smooth([(x, cy + 8), (x - 14, cy + 60), (x - 4, cy + 104 - 6 * k)]), 6, "#b5563a")
            for t in (-26, 6, 34):
                c.solid(place(smooth([(0, 0), (30, -15), (70, 0), (30, 15)], True), cx + 156, cy + 100, 70 + t), "#ef9a78", depth=8, width=2.4, edge="#8a3a20")
            for dy in (0, 18):
                c.line(smooth([(cx - 180, cy - 34), (cx - 226, cy - 90 - dy), (cx - 160, cy - 148 - dy), (cx + 20, cy - 160 - dy)]), 3.6, "#b5563a")
            c.solid(body, "#f7b89a", depth=34, shadow=5, width=3, edge="#8a3a20")
            for x0, y0, x1, y1 in ((-20, -90, -24, 12), (30, -84, 26, 14), (78, -66, 58, 30), (122, -32, 90, 48), (152, 14, 116, 74)):
                c.line(smooth([(cx + x0, cy + y0), (cx + (x0 + x1) / 2 + 10, cy + (y0 + y1) / 2), (cx + x1, cy + y1)]), 2.6, "#c0714f")
            c.solid(ellipse(cx - 160, cy - 34, 12, 12), "#1c1c1c", depth=4, width=2)
            chain = [(cx - 136, cy - 24), (cx - 122, cy + 0), (cx - 84, cy + 2), (cx - 46, cy + 2), (cx - 6, cy + 2), (cx + 34, cy + 6), (cx + 72, cy + 26), (cx + 102, cy + 44), (cx + 134, cy + 76)]
            c.line(smooth(chain), 6, NERVE)
            for k, (x, y) in enumerate(chain):
                r = 15 if k == 0 else 8
                c.solid(ellipse(x, y, r, r * 0.85), NERVE, depth=5, width=1.8)
        else:                                              # squid: large brain, giant fibres
            c.solid(smooth([(cx + 20, cy - 66), (cx + 150, cy - 40), (cx + 246, cy), (cx + 150, cy + 40), (cx + 20, cy + 66), (cx - 60, cy + 54), (cx - 70, cy), (cx - 60, cy - 54)], True), "#eab8c8", depth=38, shadow=5, width=3, edge="#7a3a54")
            for s in (-1, 1):
                c.solid(smooth([(cx + 120, cy + s * 44), (cx + 176, cy + s * 92), (cx + 236, cy + s * 22), (cx + 180, cy + s * 26)], True), "#e09ab0", depth=12, width=2.6, edge="#7a3a54")
            for k in range(8):
                y = -34 + 9.7 * k
                c.line(smooth([(cx - 120, cy + y * 0.8), (cx - 170, cy + y * 1.4), (cx - 206, cy + y * 1.6 + 8 * math.sin(k)), (cx - 236, cy + y * 1.9)]), 11, "#7a3a54")
                c.line(smooth([(cx - 120, cy + y * 0.8), (cx - 170, cy + y * 1.4), (cx - 206, cy + y * 1.6 + 8 * math.sin(k)), (cx - 236, cy + y * 1.9)]), 7, "#eab8c8")
            c.solid(ellipse(cx - 98, cy, 48, 50), "#eab8c8", depth=22, shadow=3, width=3, edge="#7a3a54")
            c.solid(ellipse(cx - 100, cy + 30, 14, 14), "#ffffff", depth=0, width=2.4)
            c.solid(ellipse(cx - 100, cy + 30, 7, 7), "#1c1c1c", depth=0, width=1)
            for s in (-1, 1):
                c.line(smooth([(cx - 78, cy - 8), (cx - 30, cy + s * 18), (cx + 20, cy + s * 26)]), 7, NERVE)
                c.solid(ellipse(cx + 24, cy + s * 27, 13, 11), NERVE, depth=5, width=1.8)
                for t in (6, 20, 34):
                    c.line(smooth([(cx + 28, cy + s * 27), (cx + 90, cy + s * (t + 8)), (cx + 150, cy + s * t)]), 4, NERVE)
            for dx, dy, r in ((-112, -8, 21), (-88, -10, 18), (-98, 8, 17)):
                c.solid(ellipse(cx + dx, cy + dy, r, r * 0.8), NERVE, depth=9, width=2)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q73: moving single cells -----------------------------------------------
def make_protist_motion(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef7fa")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 200
        if part == "amoeba":
            c.solid(smooth([(cx - 190, cy + 10), (cx - 120, cy - 50), (cx - 60, cy - 130), (cx - 20, cy - 80), (cx + 60, cy - 90), (cx + 110, cy - 40), (cx + 214, cy - 60), (cx + 226, cy - 26), (cx + 130, cy + 20), (cx + 190, cy + 90), (cx + 150, cy + 112), (cx + 50, cy + 70), (cx - 30, cy + 130), (cx - 70, cy + 80), (cx - 140, cy + 60)], True), "#c9e0ec", depth=32, shadow=5, width=3.2, edge="#4f7f98")
            c.solid(ellipse(cx - 30, cy + 4, 34, 29), NUCLEUS, depth=14, width=2.4, edge=NUCLEUS_EDGE)
            c.solid(ellipse(cx + 60, cy - 26, 25, 25), "#eef7fc", depth=5, width=2.2, edge="#4f7f98")
            for dx, dy in ((40, 34), (-86, 30), (96, 4)):
                c.solid(ellipse(cx + dx, cy + dy, 14, 12), "#8fbf6a", depth=6, width=1.8)
        elif part == "euglena":
            tail = smooth([(cx + 158, cy - 30), (cx + 186, cy - 70), (cx + 210, cy - 36), (cx + 232, cy - 78), (cx + 252, cy - 48)])
            c.line(tail, 6, "#3f6e2a")
            c.solid(smooth([(cx - 220, cy + 60), (cx - 130, cy + 20), (cx - 20, cy - 42), (cx + 90, cy - 70), (cx + 158, cy - 52), (cx + 160, cy - 20), (cx + 96, cy + 24), (cx - 10, cy + 62), (cx - 120, cy + 60)], True), "#b9dc8a", depth=30, shadow=5, width=3.2, edge="#3f6e2a")
            for dx, dy, t in ((-80, 34, -20), (-40, 10, -30), (0, 34, -20), (24, -20, -24), (64, 0, -26), (80, -42, -20), (-116, 42, -14)):
                c.solid(place(ellipse(0, 0, 21, 11), cx + dx, cy + dy, t), "#4f9a3a", depth=6, width=1.8, edge="#2f5a1e")
            c.solid(ellipse(cx - 6, cy + 4, 22, 20), NUCLEUS, depth=9, width=2.2, edge=NUCLEUS_EDGE)
            c.solid(ellipse(cx + 128, cy - 42, 9, 8), "#e0402a", depth=4, width=1.6)
        elif part == "paramecium":
            outline = [(-200, 0), (-170, -48), (-80, -74), (40, -66), (150, -50), (206, -4), (170, 44), (60, 72), (-70, 74), (-170, 46)]
            ring = smooth([(cx + x, cy + y) for x, y in outline], True)
            n = len(ring)
            for k in range(0, n - 1, max(1, n // 84)):
                (ax, ay), (bx, by) = ring[k - 1], ring[(k + 1) % n]
                d = math.hypot(bx - ax, by - ay) or 1
                x, y = ring[k]
                nx, ny = (by - ay) / d, -(bx - ax) / d
                if (x - cx) * nx + (y - cy) * ny < 0:
                    nx, ny = -nx, -ny
                c.line(smooth([(x, y), (x + 12 * nx - 4, y + 12 * ny), (x + 22 * nx - 12, y + 22 * ny)]), 2.8, "#5a7a8a")
            c.solid(ring, "#d9d3ec", depth=32, shadow=4, width=3.2, edge="#5a4a84")
            c.solid(ellipse(cx - 20, cy - 10, 54, 30), NUCLEUS, depth=15, width=2.4, edge=NUCLEUS_EDGE)
            c.solid(ellipse(cx + 40, cy + 14, 12, 10), NUCLEUS, depth=5, width=2, edge=NUCLEUS_EDGE)
            c.line(smooth([(cx + 20, cy + 70), (cx + 6, cy + 46), (cx - 20, cy + 36)]), 15, "#5a4a84")
            for dx in (-134, 134):
                for k in range(8):
                    a = math.pi * k / 4
                    c.line([(cx + dx + 14 * math.cos(a), cy - 4 + 14 * math.sin(a)), (cx + dx + 28 * math.cos(a), cy - 4 + 28 * math.sin(a))], 3.4, "#8a7ab8")
                c.solid(ellipse(cx + dx, cy - 4, 14, 14), "#f3f8fc", depth=4, width=2, edge="#5a4a84")
        else:                                              # glassy case with rows of pores
            shell = [(-216, 0), (-140, -44), (0, -62), (140, -44), (216, 0), (140, 44), (0, 62), (-140, 44)]
            c.solid(smooth([(cx + x, cy + y) for x, y in shell], True), "#e6c98a", depth=26, shadow=5, width=3.6, edge="#7a5a1a")
            for s in (-1, 1):
                c.solid(smooth([(cx - 150, cy + s * 12), (cx - 80, cy + s * 34), (cx + 80, cy + s * 34), (cx + 150, cy + s * 12), (cx, cy + s * 14)], True), "#a5842a", depth=8, width=1.8, edge="#6a5010")
            for k in range(23):
                x = cx - 176 + 16 * k
                half = 58 * (1 - (abs(x - cx) / 216) ** 1.8)
                for s in (-1, 1):
                    c.line([(x, cy + s * half * 0.62), (x, cy + s * half * 0.98)], 3, "#7a5a1a")
            c.line([(cx - 190, cy), (cx - 22, cy)], 4, "#7a5a1a")
            c.line([(cx + 22, cy), (cx + 190, cy)], 4, "#7a5a1a")
            c.solid(ellipse(cx, cy, 17, 15), NUCLEUS, depth=6, width=2, edge=NUCLEUS_EDGE)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q74: moving bodies -----------------------------------------------------
def make_moving_bodies(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef6f8")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 200
        if part == "jellyfish":                            # wide, then squeezed with a jet
            for side, (wide, tall) in enumerate(((104, 78), (68, 112))):
                x, y = cx - 128 + 262 * side, cy - 10 - 34 * side
                for k in range(7):
                    dx = -0.8 * wide + 1.6 * wide * k / 6
                    c.line(smooth([(x + dx, y + 8), (x + dx * (0.8 if side else 1.05) + 8, y + 60), (x + dx * (0.7 if side else 1.1) - 6, y + 112), (x + dx * 0.8, y + 150)]), 4, "#c07ab0")
                bell = smooth([(x - wide, y + 16), (x - wide * 0.94, y - tall * 0.46), (x - wide * 0.5, y - tall * 0.9), (x, y - tall), (x + wide * 0.5, y - tall * 0.9), (x + wide * 0.94, y - tall * 0.46), (x + wide, y + 16)])
                c.solid(bell + smooth([(x + wide, y + 16), (x + wide * 0.5, y - 2), (x, y - 8), (x - wide * 0.5, y - 2), (x - wide, y + 16)]), "#edb8dc", depth=34, shadow=4, width=3, edge="#8a3f78")
                if side:
                    for dx in (-24, 24):
                        c.arrow([(x + dx, y + 70), (x + dx, y + 176)], 9, "#2f8fc0", 26)
                    c.arrow([(x + 104, y + 50), (x + 104, y - 70)], 7, INK, 24)
        elif part == "earthworm":                          # segments short and fat, or long and thin
            xs, widths = [], []
            for k in range(96):
                t = k / 95
                xs.append(cx - 236 + 472 * t)
                widths.append(33 + 17 * math.sin(4.2 * math.pi * t + 0.5) * (0.4 + 0.6 * math.sin(math.pi * t)) - 22 * (abs(2 * t - 1) ** 7))
            c.solid([(x, cy - w) for x, w in zip(xs, widths)] + [(x, cy + w) for x, w in zip(xs[::-1], widths[::-1])], "#e0a094", depth=30, shadow=5, width=3.2, edge="#7a3a34")
            x = cx - 214
            while x < cx + 214:
                w = widths[round((x - cx + 236) / 472 * 95)]
                c.line(smooth([(x, cy - w), (x + 6, cy), (x, cy + w)]), 2.4, "#a55a4e")
                for s in (-1, 1):
                    c.line([(x + 5, cy + w * 0.86), (x + 5 + 3 * s, cy + w + 9)], 2.6, "#5a2a24")
                x += 9 + 14 * (50 - w) / 34
            c.arrow([(cx - 60, cy + 124), (cx + 70, cy + 124)], 8, INK, 26)
        elif part == "starfish":                           # tube feet seen from below
            tips = []
            for k in range(10):
                r = 172 if k % 2 == 0 else 58
                tips.append((cx + r * math.cos(math.radians(-90 + 36 * k)), cy + 14 + r * math.sin(math.radians(-90 + 36 * k))))
            pts = []
            for k in range(10):
                (ax, ay), (bx, by) = tips[k], tips[(k + 1) % 10]
                pts += [(ax, ay), ((ax * 0.55 + bx * 0.45), (ay * 0.55 + by * 0.45))]
            c.solid(smooth(pts, True), "#ef9a4a", depth=28, shadow=5, width=3.2, edge="#8a4410")
            for k in range(5):
                a = math.radians(-90 + 72 * k)
                c.line([(cx + 24 * math.cos(a), cy + 14 + 24 * math.sin(a)), (cx + 142 * math.cos(a), cy + 14 + 142 * math.sin(a))], 6, "#2f7fb0")
                for j in range(8):
                    r = 42 + 13 * j
                    for s in (-1, 1):
                        x, y = cx + r * math.cos(a) - s * 12 * math.sin(a), cy + 14 + r * math.sin(a) + s * 12 * math.cos(a)
                        c.solid(ellipse(x, y, 5.6, 5.6), "#bfe3f7", depth=3, width=1.6, edge="#2f6f94")
            c.solid(ellipse(cx, cy + 14, 26, 26), "#2f7fb0", depth=6, width=2.2)
            c.solid(ellipse(cx, cy + 14, 17, 17), "#ef9a4a", depth=0, width=2)
        else:                                              # thorax cut across, muscles on the wing roots
            for s in (-1, 1):
                c.solid(smooth([(cx + s * 78, cy - 62), (cx + s * 150, cy - 112), (cx + s * 244, cy - 134), (cx + s * 250, cy - 116), (cx + s * 160, cy - 84), (cx + s * 80, cy - 48)], True), "#d3eaf5", depth=8, shadow=3, width=2.6, edge="#4f7f98")
                c.arrow(smooth([(cx + s * 226, cy - 70), (cx + s * 234, cy - 20), (cx + s * 214, cy + 24)]), 7, INK, 22)
            c.solid(ellipse(cx, cy + 30, 124, 130), "#6fa88a", depth=0, shadow=5, width=3.4, edge="#2f5a44")
            c.solid(ellipse(cx, cy + 30, 108, 114), "#eef5e6", depth=14, width=2.2, edge="#2f5a44")
            for s in (-1, 1):
                for top, bottom, colour in (((62, -56), (44, 122), "#d9564a"), ((92, -40), (76, 100), "#e88a7a")):
                    c.solid(smooth([(cx + s * (top[0] - 8), cy + top[1]), (cx + s * (top[0] + 8), cy + top[1]), (cx + s * ((top[0] + bottom[0]) / 2 + 17), cy + 34), (cx + s * (bottom[0] + 9), cy + bottom[1]), (cx + s * (bottom[0] - 9), cy + bottom[1]), (cx + s * ((top[0] + bottom[0]) / 2 - 17), cy + 34)], True), colour, depth=12, width=2.4, edge="#7a241c")
                c.solid(ellipse(cx + s * 80, cy - 54, 11, 11), "#3a4552", depth=5, width=2)
            c.solid(ellipse(cx, cy + 40, 24, 30), "#e0c078", depth=10, width=2.2)
            c.solid(ellipse(cx, cy + 116, 17, 11), NERVE, depth=5, width=2)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q75: a jumping leg -----------------------------------------------------
def make_leg_muscles(spec) -> Path:
    from otk.sets._support.impulse_diagrams import LEGS
    c = Canvas(1200, 885)
    corners = _panels(c)
    tight, loose = "#c8372d", "#f3b8b0"
    for part, (px, py) in zip(spec.parts, corners):
        extensor, flexor = LEGS[part]
        turn = {"straight": -4, "bent": 128, "locked": 128, "slack": 84}[part]
        hip, knee = (px + 128, py + 262), (px + 396, py + 122)
        a = math.degrees(math.atan2(knee[1] - hip[1], knee[0] - hip[0]))
        long = math.hypot(knee[0] - hip[0], knee[1] - hip[1])
        shin = place([(0, 0), (190 if part != "straight" else 150, 0)], *knee, a + turn)
        shell = smooth(place([(-24, -40), (60, -64), (180, -44), (long - 6, -24), (long + 16, 0), (long - 6, 24), (180, 42), (60, 58), (-24, 36)], *hip, a), True)
        c.line(shin, 27, "#4a6a20")
        c.line(shin, 20, "#a5c85a")
        for k in range(4):
            c.line(place([(56 + 28 * k, 10), (62 + 28 * k, 24)], *knee, a + turn), 4, "#4a6a20")
        foot = shin[1]
        c.line([foot, (foot[0] + (34 if part != "straight" else 30), foot[1] + 12)], 11, "#4a6a20")
        c.solid(shell, "#dcecb0", depth=0, shadow=4, width=3.6, edge="#4a6a20")

        def muscle(side, on):
            """One muscle along the upper leg; a contracted one is short and thick."""
            colour, thick, reach = (tight, 19, 186) if on else (loose, 10, 216)
            y = side * 25
            c.solid(smooth(place([(2, y), (40, y - thick), (reach * 0.55, y - thick), (reach, y * 0.72), (reach * 0.55, y + thick), (40, y + thick)], *hip, a), True), colour, depth=thick * 0.6, width=2.4, edge="#7a241c")
            c.line(place([(reach - 4, y * 0.72), (long - 2, side * 13)], *hip, a), 5, "#f7f3e6")
            c.line(place([(reach - 4, y * 0.72), (long - 2, side * 13)], *hip, a), 2.4, "#8a7a5a")
        muscle(-1, extensor)
        muscle(1, flexor)
        c.solid(ellipse(*knee, 17, 17), "#7a9a40", depth=8, width=2.6, edge="#3a5a14")
        c.solid(ellipse(hip[0] - 26, hip[1] + 4, 40, 44), "#8fb84a", depth=18, shadow=3, width=3, edge="#4a6a20")
    for x, colour, words, gap in ((310, tight, "contracted", 142), (660, loose, "relaxed", 122)):
        c.solid(rounded(x, 842, x + 50, 872, 14), colour, depth=8, width=2.4, edge="#7a241c")
        c.text(x + gap, 857, words, 27)
    _letters(c, corners)
    return c.save(spec.asset_id)
