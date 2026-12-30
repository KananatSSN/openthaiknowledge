"""Leaves under coloured lamps, leaf exchange, four fields, waterweed jars and plant pipe cells.

Drawn with the illustration kit from ``otk.sets._support.waterweed_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.waterweed_diagrams import JARS, LAMPS

from .carpel_pictures import LEAF, LEAF_EDGE, leaf, stem
from .illustration import Canvas, blob, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _sun(c, x, y, r):
    for k in range(12):
        t = math.radians(30 * k)
        c.line([(x + r * 1.25 * math.cos(t), y + r * 1.25 * math.sin(t)), (x + r * 1.6 * math.cos(t), y + r * 1.6 * math.sin(t))], 6, "#e8a820")
    c.solid(ellipse(x, y, r, r), "#f8cc40", depth=10, width=3, edge="#a87010")


def _weed(c, x, low, high):
    """A shoot of waterweed with whorls of small leaves."""
    path = smooth([(x, low), (x + 7, (low * 2 + high) / 3), (x - 6, (low + 2 * high) / 3), (x, high)])
    stem(c, path, 5, "#4a9a4a")
    n = len(path)
    for k in range(2, n, 4):
        a, b = path[k]
        for t in (-158, -22, 176, 4):
            leaf(c, a, b, 25, 8, t, "#5ab85a", "#1c5a24")
    for t in (-120, -90, -60):
        leaf(c, *path[-1], 23, 8, t, "#7ad07a", "#1c5a24")


# ---- Q56: one leaf under four lamps ---------------------------------------------------------------------------
def make_one_leaf_under_four_lamps(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#2a3444")
    tones = {"red": "#ff4a3a", "green": "#4adc5a", "blue": "#4a80ff", "far_red": "#a01c2c"}
    for part, (px, py) in zip(spec.parts, corners):
        wave, taken, _ = LAMPS[part]
        tone, x = tones[part], px + 236
        c.shape([(x - 36, py + 112), (x + 36, py + 112), (x + 140, py + 268), (x - 140, py + 268)], tone, depth=0, alpha=0.30)
        c.solid([(x - 20, py + 44), (x + 20, py + 44), (x + 44, py + 100), (x - 44, py + 100)], "#c8d0dc", depth=7, shadow=2, width=2.8, edge="#0c121c")
        c.solid(ellipse(x, py + 102, 40, 11), mix(tone, "#ffffff", 0.35), depth=3, width=2.4, edge="#0c121c")
        far = 2 + round((100 - taken) / 100 * 8)
        for k in range(-1, 2):
            c.arrow([(x + 34 * k, py + 126), (x + 56 * k, py + 214)], 7, tone, 22)
            c.arrow([(x + 66 * k, py + 290), (x + 72 * k, py + 306 + 6 * far)], max(1.4, far * 0.9), tone, 9 + 1.5 * far)
        leaf(c, x - 172, py + 252, 344, 104, 0)
        for k in range(1, 7):
            for s in (-1, 1):
                c.line([(x - 150 + 44 * k, py + 252), (x - 126 + 44 * k, py + 252 + s * (15 + 18 * math.sin(k * 0.45)))], 2.4, LEAF_EDGE)
        c.solid(rounded(px + 408, py + 74, px + 560, py + 126, 10), "#0e1622", depth=3, width=2.6, edge="#7a8aa0")
        c.text(px + 484, py + 100, f"{wave} nm", 26, "#f4f8fc")
        c.text(px + 484, py + 216, "taken in", 23, "#f4f8fc")
        c.text(px + 484, py + 254, f"{taken}%", 32, "#f8dc70")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q57: what a leaf takes and gives ------------------------------------------------------------------------------
def make_what_a_leaf_takes_and_gives(spec) -> Path:
    c = Canvas(1200, 900)
    c.solid(rounded(30, 30, 1170, 870, 24), "#e6f3fb", depth=0, width=2.4, edge="#bcd0dc")
    _sun(c, 160, 160, 52)
    for k in range(3):
        c.arrow([(236 + 14 * k, 214 - 34 * k), (376 + 14 * k, 300 - 34 * k)], 7, "#e8a820", 23)
    # twig with its two pipes
    for a, tone, edge in ((1040, "#d8b078", "#5a3810"),):
        c.line([(a, 100), (a, 800)], 96, edge)
        c.line([(a, 100), (a, 800)], 88, tone)
    c.line([(1022, 84), (1022, 816)], 22, "#4a90d0")
    c.line([(1062, 84), (1062, 816)], 22, "#e88a3a")
    # leaf, joined to the twig
    body = smooth([(960, 470), (820, 360), (620, 290), (420, 320), (260, 410), (180, 490), (280, 580), (440, 640), (640, 640), (830, 570)], True)
    c.solid(body, LEAF, depth=18, shadow=6, width=4, edge=LEAF_EDGE)
    c.line([(200, 488), (1000, 470)], 15, LEAF_EDGE)
    c.line([(200, 488), (1000, 470)], 9, "#c8e8a0")
    for k in range(6):
        a = 320 + 104 * k
        for s in (-1, 1):
            c.line(smooth([(a, 486 - k), (a - 34, 486 + s * 46), (a - 84, 486 + s * (76 + 9 * math.sin(k)))]), 4.4, "#c8e8a0")
    c.arrow(smooth([(1022, 780), (1022, 640), (1006, 520), (900, 456), (790, 452)]), 13, "#1c5aa0", 38)
    c.arrow(smooth([(740, 506), (900, 506), (1050, 560), (1062, 660), (1062, 790)]), 13, "#b04a08", 38)
    # one breathing pore on the lower side
    x, y = 470, 604
    c.solid(ellipse(x, y, 54, 30), "#9ad070", depth=7, width=3.2, edge=LEAF_EDGE)
    c.solid(ellipse(x, y, 25, 9), "#14341c", depth=1, width=2, edge="#0a1c0e")
    c.arrow(smooth([(330, 800), (390, 740), (450, 626)]), 13, "#5a6474", 38)
    c.arrow(smooth([(490, 626), (550, 740), (612, 796)]), 13, "#2a9ab8", 38)

    def ball(a, b, r, tone):
        c.solid(ellipse(a, b, r, r), tone, depth=r * 0.6, shadow=1, width=2.4, edge=_dark(tone))
    for a, b in ((290, 836), (214, 770)):
        ball(a - 24, b, 14, "#e0483a")
        ball(a + 24, b, 14, "#e0483a")
        ball(a, b, 17, "#4a5260")
    for a, b in ((676, 820), (712, 752)):
        ball(a - 13, b, 15, "#e0483a")
        ball(a + 13, b, 15, "#e0483a")
    for a, b in ((880, 790), (906, 700)):
        ball(a - 15, b + 13, 9, "#f4f6f8")
        ball(a + 15, b + 13, 9, "#f4f6f8")
        ball(a, b, 15, "#e0483a")
    for a, b in ((820, 520), (880, 532)):
        c.solid([(a + 17 * math.cos(math.radians(60 * j)), b + 17 * math.sin(math.radians(60 * j))) for j in range(6)], "#fbe4a0", depth=5, shadow=1, width=2.6, edge="#8a5a10")
    tips = {"gas_in": ((370, 762), (400, 838)), "gas_out": ((560, 750), (600, 690)), "up": ((1022, 640), (900, 632)), "down": ((1062, 700), (1130, 620))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    for k, (word, tone) in enumerate((("water pipe", "#4a90d0"), ("sugar pipe", "#e88a3a"))):
        c.solid(rounded(760, 80 + 46 * k, 796, 110 + 46 * k, 7), tone, depth=4, width=2.4, edge=_dark(tone))
        c.text(884, 95 + 46 * k, word, 24)
    return c.save(spec.asset_id)


# ---- Q58: four fields ------------------------------------------------------------------------------------------------
def make_which_plant_works_hardest(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#dff0fa")
    for part, (px, py) in zip(spec.parts, corners):
        soil = {"drip": "#7a5232", "drought": "#d8b88a", "cool": "#c8a47a", "shade": "#5a4028"}[part]
        line = py + 270
        low = sorted(((a, b) for a, b in rounded(px + 2, py + 2, px + 574, py + 389, 23) if b > line), key=lambda p: -math.atan2(p[1] - line, p[0] - px - 288))
        if part == "shade":
            c.solid(rounded(px + 1, py + 1, px + 575, py + 390, 23), "#7a9a94", depth=0, width=2, edge="#c3ced9")
        c.shape([(px + 2, line), *low, (px + 574, line)], soil, depth=0)
        c.line([(px + 3, line), (px + 573, line)], 6, _dark(soil))
        if part != "shade":
            _sun(c, px + 500, py + 76, 32)
        if part == "drip":
            pipe = "#2c3440"
            c.line([(px + 30, line - 12), (px + 546, line - 12)], 13, pipe)
            for a in (110, 250, 390):
                stem(c, [(px + a, line), (px + a, line - 116)], 8, "#c87a5a")
                for b, k in ((-60, 0.8), (-116, 1.0)):
                    for t in (-168, -138, -108, -72, -42, -12):
                        leaf(c, px + a, line + b, 62 * k, 17 * k, t)
                for j, (d, e) in enumerate(((22, 14), (24, 44), (20, 74))):
                    c.solid(smooth([(px + a + d, line + e - 13), (px + a + d + 8, line + e + 2), (px + a + d, line + e + 9), (px + a + d - 8, line + e + 2)], True), "#5ab4ec", depth=4, width=2, edge="#12486a")
                for t in (118, 92, 66):
                    r = math.radians(t)
                    c.line([(px + a - 4, line + 6), (px + a - 4 + 58 * math.cos(r), line + 6 + 70 * math.sin(r))], 13, "#4a2c14")
                    c.line([(px + a - 4, line + 6), (px + a - 4 + 56 * math.cos(r), line + 6 + 68 * math.sin(r))], 8, "#c89468")
        elif part == "drought":
            for a in (90, 190, 290, 390, 490):
                for t, far in ((-128, 74), (-104, 96), (-80, 90), (-54, 74)):
                    r = math.radians(t)
                    tip = (px + a + far * math.cos(r) + (34 if t > -90 else -34), line + far * 0.62 * math.sin(r) + 20)
                    path = smooth([(px + a, line), (px + a + far * 0.6 * math.cos(r), line + far * math.sin(r)), tip])
                    c.line(path, 8, "#6a5a14")
                    c.line(path, 4.4, "#c8b850")
            for pts in ([(40, 0), (66, 38), (48, 74), (80, 116)], [(66, 38), (130, 50), (160, 96)], [(210, 0), (238, 46), (206, 84), (226, 117)], [(238, 46), (316, 58), (340, 116)], [(400, 0), (418, 40), (380, 78), (396, 116)], [(418, 40), (490, 54), (530, 30)], [(490, 54), (512, 104)]):
                c.line([(px + a, line + b) for a, b in pts], 6, "#7a5a30")
        elif part == "cool":
            for a, k in ((150, 1.0), (360, 1.1)):
                x = px + a
                for s, b, far in ((-1, -90, 74), (1, -110, 78), (-1, -146, 58), (1, -164, 50), (-1, -186, 36), (1, -196, 30)):
                    tip = (x + s * far * k, line + (b - 44) * k)
                    c.line([(x, line + b * k), tip], 10, "#4a3420")
                    c.line([(x, line + b * k), tip], 5, "#a8845c")
                    c.line([((x + tip[0]) / 2, (line + b * k + tip[1]) / 2), ((x + tip[0]) / 2 + s * 26, (line + b * k + tip[1]) / 2 - 2)], 5, "#4a3420")
                c.solid([(x - 15, line + 3), (x - 6, line - 214 * k), (x + 6, line - 214 * k), (x + 15, line + 3)], "#a8845c", depth=8, width=3, edge="#4a3420")
            for k in range(13):
                a, b, t = px + 40 + 41 * k, line + 8 + 15 * (k % 3), 40 * k
                leaf(c, a, b, 42, 21, t % 40 - 20, "#c87a3a", "#5a2c0a")
        else:
            x = px + 330
            c.solid(smooth([(x - 54, line + 4), (x - 42, line - 90), (x - 44, py + 44), (x + 44, py + 44), (x + 42, line - 90), (x + 58, line + 4)], True), "#6a5038", depth=14, shadow=3, width=3.4, edge="#2a1c10")
            for a, b, r in ((40, 30, 76), (150, 12, 80), (270, 30, 84), (400, 12, 86), (520, 36, 72)):
                c.solid([(px + max(4, min(572, p - px)), max(py + 4, q)) for p, q in blob(px + a, py + b, r, 60, 0.08, a)], "#2c5a34", depth=9, width=2.6, edge="#0f2c16")
            stem(c, smooth([(x - 90, line), (x - 50, line - 36), (x + 20, line - 62), (x + 40, line - 96), (x - 20, line - 122), (x - 34, line - 150)]), 6, "#4a8a3a")
            for a, b, t in ((-78, -14, -120), (-40, -44, 200), (10, -60, -60), (38, -84, 10), (10, -108, 230), (-30, -126, 190), (-34, -150, -80)):
                q = (x + a, line + b)
                c.solid([(q[0] + u * math.cos(math.radians(t)) - v * math.sin(math.radians(t)), q[1] + u * math.sin(math.radians(t)) + v * math.cos(math.radians(t))) for u, v in smooth([(0, 0), (10, -22), (34, -24), (62, 0), (34, 24), (10, 22)], True)], "#5a9a44", depth=5, shadow=1, width=2.4, edge="#1c3c14")
                c.line([q, (q[0] + 48 * math.cos(math.radians(t)), q[1] + 48 * math.sin(math.radians(t)))], 4, "#d8e080")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q59: bubbles from waterweed ----------------------------------------------------------------------------------------
def make_counting_waterweed_bubbles(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#eef2f6")
    for part, (px, py) in zip(spec.parts, corners):
        far, salt, count = JARS[part]
        if far is None:
            c.solid(rounded(px + 1, py + 1, px + 575, py + 390, 23), "#3a4454", depth=0, width=2, edge="#c3ced9")
        ink = "#f4f8fc" if far is None else "#1c2a3a"
        c.line([(px + 24, py + 334), (px + 552, py + 334)], 9, "#8a6a4a")
        x = px + 128
        c.solid(rounded(x - 78, py + 96, x + 78, py + 328, 14), "#f4fafd", depth=4, shadow=3, width=3.4, edge="#7a96a8")
        c.solid(rounded(x - 72, py + 130, x + 72, py + 322, 11), "#bfe2f2" if salt else "#e2f1f8", depth=3, width=2, edge="#7ab4d4")
        c.line([(x - 77, py + 130), (x + 77, py + 130)], 3, "#5a9ab8")
        for a in (-26, 26):
            _weed(c, x + a, py + 314, py + 222)
        for k in range(min(count, 40)):
            a = x - 56 + 112 * ((k * 0.7549 + 0.3) % 1)
            b = py + 142 + 74 * ((k * 0.5698 + 0.1) % 1)
            c.solid(ellipse(a, b, 5 + k % 3, 5 + k % 3), "#ffffff", depth=2, width=1.8, edge="#3a84a8")
        if salt:
            for k in range(12):
                c.solid(ellipse(x - 62 + 124 * (k * 0.618 % 1), py + 230 + 84 * (k * 0.445 % 1), 4, 4), "#e88a3a", depth=2, width=1.2, edge="#7a3a08")
        if far:
            lx = px + (290 if far == 10 else 500)
            c.shape([(lx - 24, py + 176), (lx - 24, py + 226), (x + 82, py + 290), (x + 82, py + 120)], "#fbe27a", depth=0, alpha=0.6 if far == 10 else 0.35)
            c.line([(lx + 14, py + 210), (lx + 26, py + 330)], 8, "#4a5668")
            c.solid([(lx - 24, py + 168), (lx + 28, py + 184), (lx + 28, py + 218), (lx - 24, py + 234)], "#e0503a", depth=7, shadow=2, width=2.8, edge="#5a140c")
            c.solid(ellipse(lx - 25, py + 201, 9, 31), "#fff4b8", depth=3, width=2.2, edge="#a87010")
            c.line([(x + 80, py + 358), (lx - 26, py + 358)], 3, ink)
            for a in (x + 80, lx - 26):
                c.line([(a, py + 349), (a, py + 367)], 3, ink)
            if far == 40:
                c.text((x + lx + 54) / 2, py + 374, "40 cm", 23, ink)
            else:
                c.text(lx + 46, py + 358, "10 cm", 23, ink)
        else:
            c.text(px + 380, py + 200, "no light", 27, ink)
    c.solid(ellipse(410, 857, 8, 8), "#e88a3a", depth=3, width=1.8, edge="#7a3a08")
    c.text(626, 857, "hydrogencarbonate added", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q60: pipe cells ------------------------------------------------------------------------------------------------------
def make_living_and_dead_pipe_cells(spec) -> Path:
    c = Canvas(1200, 940)
    c.solid(rounded(30, 30, 1170, 910, 24), "#faf8f2", depth=0, width=2.4, edge="#d8d0bc")
    top, low = 90, 800
    # fibre: thick wall, hardly any room inside
    for k, x in enumerate((172, 226)):
        c.solid(smooth([(x, top + 20 * k), (x + 28, top + 130), (x + 30, 450), (x + 28, low - 120), (x, low - 20 * k), (x - 28, low - 120), (x - 30, 450), (x - 28, top + 130)], True), "#c88a4a", depth=10, shadow=3, width=3, edge="#4a2808")
        c.solid(smooth([(x, top + 90), (x + 8, 260), (x + 8, low - 240), (x, low - 90), (x - 8, low - 240), (x - 8, 260)], True), "#fbf6ea", depth=2, width=2, edge="#7a4a1c")
    # vessel: open pipe with thickened rings, empty
    x = 450
    c.solid(rounded(x - 88, top, x + 88, low, 12), "#e0a050", depth=9, shadow=4, width=3.4, edge="#5a3008")
    c.solid(rounded(x - 68, top + 3, x + 68, low - 3, 6), "#e4f3fb", depth=7, width=2.4, edge="#8a5418")
    for k in range(12):
        b = top + 40 + 58 * k
        c.line(smooth([(x - 74, b), (x - 30, b + 17), (x + 30, b + 17), (x + 74, b)]), 13, "#7a4410")
        c.line(smooth([(x - 74, b), (x - 30, b + 17), (x + 30, b + 17), (x + 74, b)]), 8, "#e0a050")
    for b in (330, 560):
        for s in (-1, 1):
            c.solid(rounded(x + s * 74 - 22, b - 9, x + s * 74 + 22, b + 9, 6), "#e0a050", depth=4, width=2.6, edge="#5a3008")
    c.arrow([(x, low - 60), (x, 480)], 15, "#2a72b8", 44)
    # sieve tube with its companion cells
    x = 760
    for k in range(3):
        a, b = top + 238 * k, top + 238 * (k + 1) - 4
        c.solid(rounded(x - 84, a, x + 84, b, 9), "#7ac07a", depth=6, shadow=3 if k == 0 else 0, width=3, edge="#1c5a24")
        c.solid(rounded(x - 72, a + 9, x + 72, b - 9, 6), "#f0fae4", depth=6, width=2, edge="#3a8a3a")
        for s in (-1, 1):
            for j in range(3):
                q = a + 56 + 56 * j
                c.solid(ellipse(x + s * 60, q, 7, 14), "#e8925a", depth=3, width=1.8, edge="#7a3410")
    for k in (1, 2):
        b = top + 238 * k - 2
        c.solid(rounded(x - 80, b - 13, x + 80, b + 13, 5), "#5aa85a", depth=4, width=2.8, edge="#1c5a24")
        for j in range(6):
            c.solid(rounded(x - 66 + 24 * j, b - 15, x - 54 + 24 * j, b + 15, 4), "#f0fae4", depth=1, width=1.8, edge="#1c5a24")
    for b in (150, 330, 390, 580, 640, 750):
        for a in (-24, 10):
            c.solid([(x + a + 13 * math.cos(math.radians(60 * j)), b + a / 2 + 13 * math.sin(math.radians(60 * j))) for j in range(6)], "#fbd870", depth=4, width=2.2, edge="#8a5a10")
    c.arrow([(x + 38, 180), (x + 38, 300)], 9, "#b04a08", 28)
    for k in range(3):
        a, b = top + 238 * k, top + 238 * (k + 1) - 4
        c.solid(rounded(x + 88, a, x + 168, b, 9), "#7ac07a", depth=6, shadow=3 if k == 0 else 0, width=3, edge="#1c5a24")
        c.solid(rounded(x + 97, a + 9, x + 159, b - 9, 6), "#cdeab0", depth=6, width=2, edge="#3a8a3a")
        c.solid(ellipse(x + 128, a + 112, 23, 31), "#a898d8", depth=7, width=2.6, edge="#4a3a80")
        c.solid(ellipse(x + 131, a + 104, 7, 8), "#5a4896", depth=2, width=1.4, edge="#2c2058")
        for p, q in ((112, 46), (144, 60), (114, 176), (142, 190), (128, 210)):
            c.solid(ellipse(x + p, a + q, 7, 12), "#e8925a", depth=3, width=1.8, edge="#7a3410")
    tips = {"fibre": ((226, 700), (300, 850)), "vessel": ((512, 420), (606, 350)), "sieve": ((x - 40, 480), (606, 540)), "companion": ((x + 146, 420), (1060, 350))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    for a, b, tone, word, off in ((962, 700, "#e8925a", "mitochondria", 108), (962, 756, "#a898d8", "nucleus", 76)):
        c.solid(ellipse(a, b, 13, 13), tone, depth=5, width=2.4, edge=_dark(tone))
        c.text(a + off, b, word, 23)
    return c.save(spec.asset_id)
