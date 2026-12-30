"""Ways genes enter bacteria, slices of ovaries, a cut celery stalk and the arms of root wood.

Drawn with the illustration kit from ``otk.sets._support.shuttle_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.shuttle_diagrams import ARMS, SLICES

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


GREEN, LEAF_EDGE = "#7ab85a", "#2a5a1f"


# ---- Q51: how genes get into bacteria ------------------------------------------------------------
def make_genes_into_bacteria(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8fafb")
    own, new = "#4a6ac8", "#d9403a"

    def cell(x, y, wide, tall=64):
        c.solid(rounded(x - wide, y - tall, x + wide, y + tall, min(wide, tall) * 0.9), "#cfe6b8", depth=17, shadow=4, width=3.4, edge="#3a5f24")
        c.solid(rounded(x - wide + 11, y - tall + 11, x + wide - 11, y + tall - 11, min(wide - 11, tall - 11) * 0.88), "#f4fae8", depth=4, width=1.8, edge="#6a8a50")

    def ring(x, y, r, tone, wave=0.12, n=7, piece=None):
        pts = [(x + r * (1 + wave * math.sin(n * math.tau * t / 72)) * math.cos(math.tau * t / 72), y + 0.62 * r * (1 + wave * math.sin(n * math.tau * t / 72)) * math.sin(math.tau * t / 72)) for t in range(73)]
        c.line(pts, 8, _dark(tone))
        c.line(pts, 4.6, tone)
        if piece:
            c.line(pts[8:22], 9, _dark(piece))
            c.line(pts[8:22], 5.4, piece)
    for part, (px, py) in zip(spec.parts, corners):
        if part == "naked":
            cell(px + 400, py + 226, 148, 96)
            ring(px + 440, py + 232, 74, own)
            for x, y, k in ((px + 126, py + 122, 0), (px + 146, py + 214, 1), (px + 124, py + 306, 2)):
                ring(x, y, 34, new, 0.06, 5)
            c.arrow([(px + 190, py + 212), (px + 290, py + 218)], 7, INK, 24)
            ring(px + 316, py + 222, 25, new, 0.06, 5)
        elif part == "virus":
            cell(px + 340, py + 262, 196, 92)
            ring(px + 412, py + 270, 80, own)
            hx, hy = px + 226, py + 84
            c.solid([(hx + 41 * math.cos(math.radians(60 * j + 30)), hy + 44 * math.sin(math.radians(60 * j + 30))) for j in range(6)], "#d8c4ec", depth=9, shadow=3, width=3, edge="#4a2f7a")
            c.line(smooth([(hx - 17, hy - 12), (hx + 15, hy - 18), (hx - 14, hy + 2), (hx + 14, hy + 12), (hx, hy + 28)]), 6, new)
            c.solid(rounded(hx - 10, hy + 44, hx + 10, hy + 88, 4), "#c4b0e0", depth=4, width=2.4, edge="#4a2f7a")
            for s in (-1, 1):
                for reach in (32, 54):
                    c.line([(hx + 8 * s, hy + 86), (hx + reach * s, hy + 60), (hx + (reach + 13) * s, hy + 94)], 4, "#4a2f7a")
            c.line(smooth([(hx, hy + 88), (hx - 5, hy + 130), (hx + 11, hy + 160), (hx - 8, hy + 192), (hx + 16, hy + 212)]), 9, _dark(new))
            c.line(smooth([(hx, hy + 88), (hx - 5, hy + 130), (hx + 11, hy + 160), (hx - 8, hy + 192), (hx + 16, hy + 212)]), 5, new)
        elif part == "bridge":
            c.line([(px + 270, py + 206), (px + 370, py + 206)], 25, "#3a5f24")
            for x in (px + 176, px + 464):
                cell(x, py + 206, 94, 122)
            c.line([(px + 258, py + 206), (px + 384, py + 206)], 17, "#f4fae8")
            ring(px + 176, py + 140, 45, own)
            ring(px + 470, py + 140, 45, own)
            ring(px + 184, py + 254, 38, new, 0.05, 5)
            path = smooth([(px + 218, py + 238), (px + 260, py + 207), (px + 330, py + 205), (px + 400, py + 214), (px + 440, py + 246), (px + 478, py + 252)])
            c.line(path, 8, _dark(new))
            c.line(path, 4.6, new)
        else:
            for x in (px + 206, px + 432):
                cell(x, py + 206, 116, 96)
            c.solid(ellipse(px + 319, py + 206, 13, 52), "#a8c890", depth=3, width=2.4, edge="#3a5f24")
            for x in (px + 196, px + 442):
                ring(x, py + 208, 72, own, piece=new)
    c.line(smooth([(130, 857), (150, 851), (170, 863), (190, 857)]), 8, _dark(own))
    c.line(smooth([(130, 857), (150, 851), (170, 863), (190, 857)]), 4.6, own)
    c.text(348, 857, "the cell's own DNA", 25)
    c.line(smooth([(620, 857), (640, 851), (660, 863), (680, 857)]), 8, _dark(new))
    c.line(smooth([(620, 857), (640, 851), (660, 863), (680, 857)]), 4.6, new)
    c.text(832, 857, "DNA being passed", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q52: ovaries sliced across ------------------------------------------------------------------------
def make_carpels_in_a_slice(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7faf4")
    for part, (px, py) in zip(spec.parts, corners):
        n, ovules = SLICES[part]
        cx, cy = px + 318, py + 206
        if n == 1:
            out = smooth([(cx, cy + 146), (cx - 76, cy + 104), (cx - 104, cy + 8), (cx - 72, cy - 96), (cx, cy - 150), (cx + 72, cy - 96), (cx + 104, cy + 8), (cx + 76, cy + 104)], True)
            c.solid(out, GREEN, depth=19, shadow=5, width=3.6, edge=LEAF_EDGE)
            c.solid(smooth([(cx, cy + 106), (cx - 48, cy + 76), (cx - 70, cy + 4), (cx - 46, cy - 72), (cx, cy - 106), (cx + 46, cy - 72), (cx + 70, cy + 4), (cx + 48, cy + 76)], True), "#fbfdf2", depth=5, width=2.6, edge=LEAF_EDGE)
            c.line([(cx, cy - 146), (cx, cy - 108)], 3, LEAF_EDGE)
            for s in (-1, 1):
                c.line(smooth([(cx, cy - 106), (cx + 15 * s, cy - 70), (cx + 25 * s, cy - 40)]), 8, "#8a9a3a")
                c.solid(place(ellipse(0, 0, 21, 31), cx + 29 * s, cy - 6, -13 * s), "#f8e8a8", depth=9, shadow=2, width=2.8, edge="#6a5a14")
            continue
        r = 154
        out = []
        for t in range(0, 360, 4):
            a = math.radians(t - 90 + 180 / n)
            out.append((cx + r * (1 + 0.075 * math.cos(n * math.radians(t + 180 / n - 180 / n))) * math.cos(a), cy + r * (1 + 0.075 * math.cos(n * math.radians(t))) * math.sin(a)))
        c.solid(smooth(out, True), GREEN, depth=19, shadow=5, width=3.6, edge=LEAF_EDGE)
        each = ovules // n
        for k in range(n):
            mid = 360 * k / n - 90 + 180 / n
            half = 180 / n - (13 if n < 4 else 9)
            room = []
            for t in range(-10, 11):
                a = math.radians(mid + half * t / 10)
                room.append((cx + 122 * math.cos(a), cy + 122 * math.sin(a)))
            a = math.radians(mid)
            hub = 17 if n == 2 else 23 if n == 3 else 34
            for t in range(4, -5, -2):
                b = math.radians(mid + half * 0.8 * t / 4)
                room.append((cx + (hub + 12) * math.cos(b), cy + (hub + 12) * math.sin(b)))
            c.solid(smooth(room, True), "#fbfdf2", depth=5, width=2.6, edge=LEAF_EDGE)
            for j in range(each):
                if n == 2:
                    ang = mid + (-54 + 36 * j)
                    root = (cx + 25 * math.cos(math.radians(ang)), cy + 25 * math.sin(math.radians(ang)))
                    spot = (cx + 76 * math.cos(math.radians(ang)), cy + 76 * math.sin(math.radians(ang)))
                    size = (18, 13)
                else:
                    ang = mid + (j - 0.5) * (46 if n == 3 else 29)
                    root = (cx + (hub + 6) * math.cos(math.radians(ang)), cy + (hub + 6) * math.sin(math.radians(ang)))
                    spot = (cx + (80 if n == 3 else 88) * math.cos(math.radians(ang)), cy + (80 if n == 3 else 88) * math.sin(math.radians(ang)))
                    size = (24, 17) if n == 3 else (19, 13)
                c.line([root, spot], 6, "#8a9a3a")
                c.solid(place(ellipse(0, 0, *size), *spot, ang), "#f8e8a8", depth=7, shadow=1, width=2.6, edge="#6a5a14")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q53: a slice of celery stalk -----------------------------------------------------------------------------
def make_celery_stalk_cut(spec) -> Path:
    c = Canvas(1200, 800)
    # the stalk with its cut end
    c.solid(smooth([(120, 130), (112, 420), (96, 700), (330, 700), (318, 420), (306, 130)]), "#a8d47a", depth=22, shadow=5, width=3.6, edge=LEAF_EDGE)
    for k in range(5):
        c.line(smooth([(146 + 34 * k, 180), (142 + 36 * k, 420), (132 + 40 * k, 694)]), 3, "#6a9a44")
    c.solid(smooth([(118, 130), (150, 88), (214, 76), (278, 88), (308, 130), (270, 152), (214, 160), (156, 152)], True), "#e4f4c8", depth=8, width=3.2, edge=LEAF_EDGE)
    for k in range(5):
        c.solid(ellipse(148 + 33 * k, 116 + (4 - abs(k - 2) * 3), 8, 7), "#5a9a3a", depth=2, width=1.8, edge=LEAF_EDGE)
    for a, b in (((292, 106), (470, 60)), ((292, 126), (470, 740))):
        c.line([a, b], 2.4, "#8a8a7a")
    c.solid(rounded(470, 50, 1130, 750, 26), "#eef8dc", depth=8, shadow=5, width=3, edge="#8a8a7a")
    # storing cells
    for row in range(9):
        for col in range(9):
            x, y = 516 + 72 * col + (36 if row % 2 else 0), 232 + 62 * row
            if x > 1108 or y > 728:
                continue
            c.solid([(x + 40 * math.cos(math.radians(60 * j + 30)), y + 38 * math.sin(math.radians(60 * j + 30))) for j in range(6)], "#f6fbe8", depth=4, width=2.2, edge="#8ab06a")
            if (row * 3 + col) % 3 == 0:
                for j in range(3):
                    c.solid(ellipse(x - 9 + 9 * j, y + (j % 2) * 8 - 3, 6, 5), "#e8dca8", depth=1, width=1.3, edge="#8a7a3a")
    # skin
    for k in range(10):
        c.solid(rounded(474 + 65.4 * k, 62, 536 + 65.4 * k, 108, 11), "#c4e49c", depth=8, width=2.6, edge=LEAF_EDGE)
    c.line([(474, 59), (1126, 59)], 7, "#e0b83a")
    # cells with thick corners
    for row in range(2):
        for k in range(7):
            x, y = 640 + 54 * k + 27 * row, 140 + 45 * row
            if x > 1000:
                continue
            c.solid([(x + 33 * math.cos(math.radians(60 * j + 30)), y + 32 * math.sin(math.radians(60 * j + 30))) for j in range(6)], "#4a8a3a", depth=0, width=1.6, edge=LEAF_EDGE)
            c.solid(ellipse(x, y, 22, 21), "#dff2c8", depth=4, width=1.6, edge=LEAF_EDGE)
    # a bundle: food pipes above, water pipes below
    c.solid(ellipse(804, 440, 156, 190), "#f4eed4", depth=8, shadow=2, width=2.8, edge="#8a7a4a")
    for k in range(17):
        a, b = 738 + 134 * (k * 0.7549 % 1), 300 + 72 * (k * 0.5698 % 1)
        c.solid(ellipse(a, b, 17, 15), "#a8c8ec", depth=4, width=2, edge="#24456e")
    c.line(smooth([(664, 396), (804, 410), (944, 396)]), 9, "#5a9a7a")
    for x, y, r in ((740, 464, 34), (812, 478, 40), (886, 462, 33), (770, 546, 29), (842, 556, 31), (806, 604, 19)):
        c.solid(ellipse(x, y, r, r * 0.95), "#b8483a", depth=3, shadow=1, width=2.6, edge="#4a120c")
        c.solid(ellipse(x, y, r - 9, r * 0.95 - 9), "#ffffff", depth=5, width=2, edge="#4a120c")
    tips = {"skin": ((560, 84), (400, 60)), "corner": ((694, 186), (400, 250)), "wood": ((740, 464), (412, 356)), "ground": ((1064, 540), (1160, 640))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q58: arms of wood in a slice of root ---------------------------------------------------------------------------
def make_arms_of_the_xylem(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#faf9f5")
    for part, (px, py) in zip(spec.parts, corners):
        n = ARMS[part]
        cx, cy = px + 318, py + 206
        c.solid(ellipse(cx, cy, 170, 164), "#e8dcb8", depth=17, shadow=5, width=3.6, edge="#5a4a1f")
        for ring in range(2):
            count = 30 - 6 * ring
            for k in range(count):
                a = math.tau * (k + ring * 0.5) / count
                r = 148 - 25 * ring
                c.solid(ellipse(cx + r * math.cos(a), cy + r * 0.965 * math.sin(a), 14.5, 13), "#fbf6e2", depth=3, width=1.8, edge="#a8946a")
        c.solid(ellipse(cx, cy, 107, 103), "#d89a5a", depth=4, width=2.6, edge="#6a3a10")
        for k in range(36):
            a = math.tau * k / 36
            c.line([(cx + 99 * math.cos(a), cy + 95 * math.sin(a)), (cx + 107 * math.cos(a), cy + 103 * math.sin(a))], 1.8, "#6a3a10")
        c.solid(ellipse(cx, cy, 98, 94), "#f6f0d8", depth=4, width=2, edge="#6a3a10")

        def vessel(x, y, r):
            c.solid(ellipse(x, y, r, r), "#c0483a", depth=2, width=1.8, edge="#4a120c")
            c.solid(ellipse(x, y, r - 4.6, r - 4.6), "#ffffff", depth=2, width=1.4, edge="#4a120c")
        for k in range(n):
            a = math.tau * k / n - math.pi / 2
            b = a + math.pi / n
            if n <= 4:
                for r, size in ((74, 9), (55, 12), (33, 15)):
                    vessel(cx + r * math.cos(a), cy + r * 0.96 * math.sin(a), size)
                spread = {2: ((-0.62, 60), (-0.2, 62), (0.22, 62), (0.64, 60), (0, 38)), 3: ((-0.34, 66), (0.06, 70), (0.42, 66), (0.04, 46)), 4: ((-0.24, 68), (0.2, 68), (0, 48))}[n]
                for lean, r in spread:
                    c.solid(ellipse(cx + r * math.cos(b + lean), cy + r * 0.96 * math.sin(b + lean), 9.4, 8.6), "#7ab0e4", depth=3, width=1.8, edge="#1f3f6a")
            else:
                vessel(cx + 82 * math.cos(a), cy + 79 * math.sin(a), 6.6)
                vessel(cx + 64 * math.cos(a), cy + 62 * math.sin(a), 11)
                c.solid(ellipse(cx + 82 * math.cos(b), cy + 79 * math.sin(b), 8, 7.4), "#7ab0e4", depth=3, width=1.8, edge="#1f3f6a")
        if n <= 4:
            vessel(cx, cy, 17)
        else:
            for k in range(13):
                r = 0 if k == 0 else 20 if k < 6 else 41
                a = math.tau * k / (5 if k < 6 else 7)
                c.solid(ellipse(cx + r * math.cos(a), cy + r * math.sin(a), 10, 10), "#ffffff", depth=3, width=1.6, edge="#a8946a")
    c.solid(ellipse(150, 857, 15, 15), "#c0483a", depth=2, width=2, edge="#4a120c")
    c.solid(ellipse(150, 857, 9, 9), "#ffffff", depth=2, width=1.6, edge="#4a120c")
    c.text(228, 857, "xylem", 25)
    c.solid(ellipse(380, 857, 14, 13), "#7ab0e4", depth=4, width=2, edge="#1f3f6a")
    c.text(462, 857, "phloem", 25)
    c.solid(ellipse(620, 857, 18, 17), "#d89a5a", depth=2, width=2.2, edge="#6a3a10")
    c.solid(ellipse(620, 857, 11, 10), "#f6f0d8", depth=1, width=1.6, edge="#6a3a10")
    c.text(732, 857, "endodermis", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
