"""PCR temperatures, where pieces cross over, the path of electrons, and light for plants.

Drawn with the illustration kit from ``otk.sets._support.amplify_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.amplify_diagrams import BALANCES, COLOURS, STAGES

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

RED, BLUE, GOLD = "#d0304a", "#3f7fd0", "#f0b42a"


def _dash(c: Canvas, points, wide: float, colour: str, on: float = 15, off: float = 10) -> None:
    """A dashed open line."""
    gone, piece = 0.0, [points[0]]
    for (xa, ya), (xb, yb) in zip(points, points[1:]):
        n = max(1, int(math.hypot(xb - xa, yb - ya) / 2))
        for k in range(1, n + 1):
            q = (xa + (xb - xa) * k / n, ya + (yb - ya) * k / n)
            gone = (gone + math.hypot(xb - xa, yb - ya) / n) % (on + off)
            if gone < on:
                piece.append(q)
            elif len(piece) > 1:
                c.line(piece, wide, colour)
                piece = []
            else:
                piece = []
    if len(piece) > 1:
        c.line(piece, wide, colour)


# ---- Q51: temperatures of the test --------------------------------------------------
def make_pcr_temperatures(spec) -> Path:
    c = Canvas(1240, 800)
    c.solid(rounded(12, 12, 1228, 788, 30), "#fbfcfd", depth=0, width=2.2, edge="#c3ced9")
    x0, y0 = 130, 640
    level = lambda t: y0 - (t - 30) * 7.0
    for x_a, x_b, tone in ((150, 366, "#e6f3ec"), (380, 1190, "#eef2fb")):
        c.solid(rounded(x_a, 110, x_b, y0 - 4, 16), tone, depth=0, width=1.4, edge=mix(tone, "#1c2430", 0.2))
    for t in range(40, 101, 20):
        c.line([(x0, level(t)), (1200, level(t))], 1.8, "#cfd8e0")
        c.text(x0 - 36, level(t), str(t), 25)
    c.line([(x0, 96), (x0, y0), (1204, y0)], 4.5, INK)
    c.text(76, 74, "°C", 28)
    c.arrow([(520, 700), (800, 700)], 6, INK, 22)
    c.text(660, 740, "time", 28)
    c.text(258, 82, "once", 27)
    c.text(785, 82, "repeated about 35 times", 27)
    trace = [(152, level(STAGES["rna_copy"])), (346, level(STAGES["rna_copy"]))]
    for k in range(3):
        x = 392 + 262 * k
        trace += [(x, level(STAGES["part"])), (x + 56, level(STAGES["part"])), (x + 82, level(STAGES["primer"])), (x + 134, level(STAGES["primer"])), (x + 152, level(STAGES["extend"])), (x + 232, level(STAGES["extend"]))]
    c.line(trace, 12, "#7a1424")
    c.line(trace, 7, RED)
    places = {"rna_copy": ((240, level(50)), (240, 360)), "part": ((682, level(95)), (740, 134)), "primer": ((764, level(58)), (730, 566)), "extend": ((590, level(72)), (584, 230))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q52: which cells swap pieces --------------------------------------------------------
def _chromosome(c: Canvas, x: float, y: float, a: float, left, right, size: float = 1) -> None:
    """Two sister threads joined at the middle; each thread is a list of (from, to, colour)."""
    for s, bands in ((-1, left), (1, right)):
        path = lambda t: (s * (7 + 13 * abs(t) ** 1.3), 58 * t)
        for t0, t1, colour in bands:
            pts = [path(t0 + (t1 - t0) * k / 10) for k in range(11)]
            c.line(place(pts, x, y, a, size), 19 * size, INK)
        for t0, t1, colour in bands:
            pts = [path(t0 + (t1 - t0) * k / 10) for k in range(11)]
            c.line(place(pts, x, y, a, size), 14 * size, colour)
    c.solid(ellipse(x, y, 9 * size, 9 * size), "#f6f0d0", depth=3, width=1.8)


def make_crossing_where(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7f9f5")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 317, py + 204
        whole_r, whole_b = [(-1, 1, "#e0505a")], [(-1, 1, "#4f8fe0")]
        if part == "meiosis":
            c.solid(ellipse(cx, cy, 204, 158), "#fdf0e4", depth=20, shadow=5, width=3.8, edge="#a5703a")
            c.solid(ellipse(cx, cy, 158, 124), "#f0e4f6", depth=0, width=2.6, edge="#8a6aa8")
            _chromosome(c, cx - 88, cy - 4, 0, whole_r, [(-1, 0.42, "#e0505a"), (0.42, 1, "#4f8fe0")], 1.25)
            _chromosome(c, cx - 28, cy - 4, 0, [(-1, 0.42, "#4f8fe0"), (0.42, 1, "#e0505a")], whole_b, 1.25)
            _chromosome(c, cx + 56, cy + 6, 0, whole_r, [(-0.45, 1, "#e0505a"), (-1, -0.45, "#4f8fe0")], 0.86)
            _chromosome(c, cx + 100, cy + 6, 0, [(-0.45, 1, "#4f8fe0"), (-1, -0.45, "#e0505a")], whole_b, 0.86)
        elif part == "mitosis":
            c.solid(ellipse(cx, cy, 204, 158), "#fdf0e4", depth=20, shadow=5, width=3.8, edge="#a5703a")
            ys = (-108, -40, 32, 92)
            for s in (-1, 1):
                for y in ys:
                    c.line(smooth([(cx + s * 176, cy), (cx + s * 90, cy + y * 0.78), (cx, cy + y)]), 2.6, "#7a9a6a")
                c.solid(ellipse(cx + s * 178, cy, 11, 11), "#5a8a4a", depth=4, width=1.8)
            for y, bands, size in zip(ys, (whole_r, whole_b, whole_r, whole_b), (0.5, 0.5, 0.38, 0.38)):
                _chromosome(c, cx, cy + y, 0, bands, bands, size)
        elif part == "sieve":
            for x0, x1, tone in ((cx - 98, cx + 34, "#f6efd2"), (cx + 40, cx + 104, "#e2efc8")):
                c.solid(rounded(x0, py + 38, x1, py + 370, 12), tone, depth=15, shadow=4, width=5, edge="#7a8a3a")
            for y in (py + 46, py + 362):
                for k in range(6):
                    c.line([(cx - 90 + 21 * k, y), (cx - 80 + 21 * k, y)], 14, "#7a8a3a")
            for x, y in ((-62, 90), (-10, 150), (-56, 214), (2, 262), (-44, 316), (-20, 96)):
                c.solid(ellipse(cx + x, py + y, 9, 7), "#f0c04a", depth=3, width=1.6, edge="#8a6a14")
            c.solid(ellipse(cx + 72, py + 196, 21, 42), "#a07ac0", depth=11, width=2.6, edge="#4a2f6a")
            c.solid(ellipse(cx + 72, py + 186, 8, 9), "#6a4a8a", depth=3, width=1.2)
        else:                                              # empty pipe with thick rings
            c.solid(rounded(cx - 74, py + 38, cx + 74, py + 370, 8), "#eef6fb", depth=0, shadow=4, width=15, edge="#a5502a")
            for k in range(8):
                y = py + 64 + 40 * k
                c.line(smooth([(cx - 68, y), (cx, y + 13), (cx + 68, y)]), 13, "#7a3414")
                c.line(smooth([(cx - 68, y), (cx, y + 13), (cx + 68, y)]), 8, "#d9804a")
            for x in (-28, 28):
                c.arrow([(cx + x, py + 326), (cx + x, py + 96)], 6, BLUE, 21)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q56: where the electrons go -------------------------------------------------------------
def make_electron_path(spec) -> Path:
    c = Canvas(1240, 760)
    c.solid(rounded(12, 12, 1228, 748, 30), "#eef7ea", depth=0, width=2.2, edge="#c3ced9")
    c.solid(rounded(20, 440, 1220, 740, 26), "#dcefd6", depth=0, width=0.4, edge="#dcefd6")
    for k in range(48):                                    # membrane
        x = 40 + 24.7 * k
        for s in (-1, 1):
            c.line([(x - 4, 390 + s * 40), (x - 4, 390 + s * 6)], 3.4, "#b9a04a")
            c.line([(x + 4, 390 + s * 40), (x + 4, 390 + s * 6)], 3.4, "#b9a04a")
            c.solid(ellipse(x, 390 + s * 47, 11, 11), "#f0d98a", depth=4, width=1.6, edge="#8a7424")
    for x in (290, 790):
        c.solid(smooth([(x - 82, 316), (x, 292), (x + 82, 316), (x + 90, 392), (x + 74, 466), (x, 488), (x - 74, 466), (x - 90, 392)], True), "#4fa04a", depth=40, shadow=5, width=3.8, edge="#1f4a1c")
        for k in range(8):
            a = math.radians(45 * k)
            c.solid(ellipse(x + 50 * math.cos(a), 392 + 56 * math.sin(a), 12, 12), "#a8e07a", depth=4, width=1.8, edge="#1f4a1c")
        c.solid(ellipse(x, 392, 23, 23), "#f6e04a", depth=8, width=2.6, edge="#7a6a0a")
        c.line(smooth([(x - 96, 110), (x - 66, 158), (x - 78, 180), (x - 46, 222), (x - 58, 246), (x - 22, 294)]), 8, "#e0a01a")
        c.arrow([(x - 40, 268), (x - 14, 318)], 8, "#e0a01a", 28)
    c.solid(smooth([(496, 320), (560, 304), (614, 330), (618, 452), (556, 478), (496, 454)], True), "#7fa8d8", depth=28, shadow=4, width=3.6, edge="#1f3f6a")
    c.solid(ellipse(652, 516, 35, 25), "#5fc0d0", depth=11, shadow=2, width=2.8, edge="#1a5a68")
    for pts in ([(290, 584), (290, 500)], smooth([(326, 366), (410, 344), (484, 372)]), smooth([(596, 448), (640, 494), (712, 474), (754, 424)]), smooth([(826, 360), (930, 290), (1010, 222)])):
        c.arrow(pts, 8, RED, 27)
    for x, y in ((410, 326), (690, 512), (906, 280), (320, 548)):
        c.solid(ellipse(x, y, 19, 19), "#fbd2d8", depth=5, width=2.4, edge="#7a1424")
        c.text(x, y, "e⁻", 19)
    for x, y in ((262, 634), (330, 644)):                  # water
        for dx in (-19, 19):
            c.solid(ellipse(x + dx, y + 15, 12, 12), "#ffffff", depth=4, width=2, edge="#5a6474")
        c.solid(ellipse(x, y, 20, 20), "#e0505a", depth=8, width=2.4, edge="#6a141c")
    c.arrow([(214, 640), (120, 640)], 6, INK, 21)
    for dx in (-15, 15):
        c.solid(ellipse(78 + dx, 640, 18, 18), "#e0505a", depth=7, width=2.4, edge="#6a141c")
    c.solid(rounded(1010, 150, 1136, 220, 32), "#f6b45a", depth=16, shadow=4, width=3.2, edge="#7a4a0a")
    c.solid(ellipse(1116, 142, 19, 19), "#f6e04a", depth=6, width=2.4, edge="#7a6a0a")
    places = {"water": ((334, 652), (480, 670)), "first": ((330, 440), (420, 560)), "second": ((830, 440), (960, 560)), "nadp": ((1050, 186), (910, 90))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q57: sugar made against sugar burnt --------------------------------------------------------
def make_light_balance(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8faf4")
    for part, (px, py) in zip(spec.parts, corners):
        made, burnt = BALANCES[part]
        base = py + 332
        for k in range(0, 9, 2):
            c.line([(px + 84, base - 29 * k), (px + 236, base - 29 * k)], 1.8, "#d9e0e6")
        for x, v, tone in ((126, made, "#5fae4a"), (198, burnt, "#e07a3a")):
            if v:
                c.solid(rounded(px + x - 25, base - 29 * v, px + x + 25, base, 5), tone, depth=9, width=2.4, edge=mix(tone, "#1c2430", 0.55))
        c.line([(px + 84, py + 92), (px + 84, base), (px + 240, base)], 4, INK)
        for x, size in ((326, 1.0), (484, {"even": 1.0, "gain": 1.62, "loss": 0.8, "dark": 0.62}[part])):
            weak = x == 484 and part in ("loss", "dark")
            tone = {"loss": "#b9c04a", "dark": "#d9c46a"}.get(part, "#5fae4a") if weak else "#5fae4a"
            gx, gy = px + x, py + 270
            c.line(smooth([(gx, gy), (gx + 4, gy - 56 * size), (gx, gy - 108 * size)]), 9, mix(tone, "#1c2430", 0.55))
            c.line(smooth([(gx, gy), (gx + 4, gy - 56 * size), (gx, gy - 108 * size)]), 5, tone)
            pairs = 2 if size <= 1 else 3
            for j in range(pairs):
                for s in (-1, 1):
                    y = gy - (34 + 62 * j / max(1, pairs - 1)) * size
                    droop = 24 if weak else -24
                    c.solid(place(smooth([(0, 0), (24, -15), (62, 0), (24, 15)], True), gx + 2, y, droop if s > 0 else 180 - droop, min(size, 1.08)), tone, depth=8, shadow=1, width=2.2, edge=mix(tone, "#1c2430", 0.55))
            c.solid([(gx - 42, gy), (gx + 42, gy), (gx + 31, gy + 66), (gx - 31, gy + 66)], "#c9703a", depth=12, shadow=3, width=3, edge="#5a2a0e")
            c.solid(rounded(gx - 48, gy - 12, gx + 48, gy + 9, 6), "#d9844a", depth=5, width=2.8, edge="#5a2a0e")
        c.arrow([(px + 384, py + 356), (px + 430, py + 356)], 7, INK, 22)
    for x, tone, words, tx in ((150, "#5fae4a", "photosynthesis", 306), (468, "#e07a3a", "respiration", 600)):
        c.solid(rounded(x, 843, x + 28, 871, 5), tone, depth=5, width=2.2, edge=mix(tone, "#1c2430", 0.55))
        c.text(tx, 857, words, 25)
    c.text(912, 857, "right: 1 week later", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q58: colours of light ------------------------------------------------------------------------
def make_light_spectrum(spec) -> Path:
    c = Canvas(1240, 800)
    c.solid(rounded(12, 12, 1228, 788, 30), "#fbfcfd", depth=0, width=2.2, edge="#c3ced9")
    at = lambda nm: 130 + (nm - 400) * 2.72
    stops = ((400, "#5a2fa0"), (440, "#3a4fe0"), (480, "#2aa0e0"), (520, "#3ac05a"), (560, "#b0d83a"), (585, "#f6e03a"), (610, "#f69a2a"), (650, "#e8302a"), (690, "#a8141a"), (720, "#6a0c14"), (780, "#2f0a10"))
    for nm in range(400, 780, 4):
        for (a, tone_a), (b, tone_b) in zip(stops, stops[1:]):
            if a <= nm < b:
                tone = mix(tone_a, tone_b, (nm - a) / (b - a))
        c.solid([(at(nm), 560), (at(nm + 4) + 1, 560), (at(nm + 4) + 1, 624), (at(nm), 624)], tone, depth=0, width=0.4, edge=tone)
    c.outline(rounded(at(400), 560, at(780), 624, 3), 3, INK)
    bump = lambda nm, mid, wide, tall: tall * math.exp(-((nm - mid) / wide) ** 2)
    curves = (("#2f7a34", lambda n: bump(n, 432, 21, 0.98) + bump(n, 405, 16, 0.4) + bump(n, 663, 14, 0.82) + bump(n, 615, 20, 0.13), False),
              ("#a03a9a", lambda n: bump(n, 668, 34, 0.62) + bump(n, 395, 30, 0.3), False),
              ("#a03a9a", lambda n: bump(n, 730, 27, 0.6) + bump(n, 400, 32, 0.26), True))
    for tone, height, dashed in curves:
        pts = [(at(n), 536 - 380 * height(n)) for n in range(400, 781, 2)]
        _dash(c, pts, 6, tone) if dashed else c.line(pts, 6, tone)
    c.line([(at(400), 130), (at(400), 540), (at(780), 540)], 4, INK)
    for nm in range(400, 781, 50):
        c.text(at(nm), 648, str(nm), 24)
    c.text(655, 690, "wavelength (nm)", 26)
    for x, tone, words, tx, dashed in ((150, "#2f7a34", "chlorophyll a", 294, False), (440, "#a03a9a", "phytochrome Pr", 610, False), (790, "#a03a9a", "phytochrome Pfr", 964, True)):
        (_dash(c, [(x, 742), (x + 42, 742)], 7, tone) if dashed else c.line([(x, 742), (x + 42, 742)], 7, tone))
        c.text(tx, 742, words, 25)
    for i, part in enumerate(spec.parts):
        x = at(COLOURS[part])
        c.arrow([(x, 98), (x, 138)], 5, "#8a94a0", 18)
        c.line([(x, 146), (x, 552)], 2, "#b4bdc7")
        c.badge(x, 70, str(i + 1), 27)
    return c.save(spec.asset_id)


# ---- Q59: how leaves catch carbon --------------------------------------------------------------------
def _ring(c: Canvas, x: float, y: float, r: float = 38) -> None:
    c.arrow([(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(-60, 246, 9)], 9, "#2f7a34", 27)


def _gas(c: Canvas, x: float, y: float, tone: str = "#5a6474") -> None:
    for dx in (-16, 16):
        c.solid(ellipse(x + dx, y, 10, 10), "#e0505a", depth=3, width=1.8, edge="#6a141c")
    c.solid(ellipse(x, y, 11, 11), tone, depth=4, width=1.8, edge="#1c2430")


def _chain(c: Canvas, x: float, y: float, n: int, tone: str) -> None:
    c.line([(x, y), (x + 20 * (n - 1), y)], 5, INK)
    for k in range(n):
        c.solid(ellipse(x + 20 * k, y, 9.5, 9.5), tone, depth=3, width=1.8)


def make_carbon_catchers(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6faf1")
    for part, (px, py) in zip(spec.parts, corners):
        def cell(x0, x1, tone="#d9efc0"):
            c.solid(rounded(px + x0, py + 80, px + x1, py + 336, 40), tone, depth=18, shadow=4, width=5, edge="#4f7a2a")
        if part == "rice":
            cell(206, 510)
            _gas(c, px + 124, py + 206)
            c.arrow([(px + 158, py + 206), (px + 268, py + 206)], 7, INK, 23)
            _ring(c, px + 324, py + 206, 44)
            _chain(c, px + 416, py + 206, 3, "#f0b42a")
            c.arrow([(px + 376, py + 206), (px + 400, py + 206)], 5, INK, 14)
        elif part == "maize":
            cell(168, 334)
            cell(342, 548, "#a8d888")
            _gas(c, px + 108, py + 154)
            c.arrow([(px + 140, py + 154), (px + 200, py + 154)], 7, INK, 23)
            _chain(c, px + 216, py + 154, 4, "#8a5ac0")
            c.arrow([(px + 290, py + 154), (px + 400, py + 154)], 7, INK, 23)
            _gas(c, px + 446, py + 154)
            _ring(c, px + 446, py + 246, 42)
        elif part == "pineapple":
            for x0, night in ((88, True), (332, False)):
                c.solid(rounded(px + x0, py + 80, px + x0 + 218, py + 336, 40), "#c9d8e6" if night else "#d9efc0", depth=18, shadow=4, width=5, edge="#3f5a7a" if night else "#4f7a2a")
            c.solid(smooth([(px + 214, py + 24), (px + 186, py + 32), (px + 184, py + 58), (px + 212, py + 68), (px + 200, py + 46)], True), "#b9c4d8", depth=4, width=2.2, edge="#4a5468")
            c.solid(ellipse(px + 441, py + 46, 17, 17), "#ffc93a", depth=6, width=2.2, edge="#b07a0a")
            for k in range(8):
                a = math.radians(45 * k)
                c.line([(px + 441 + 23 * math.cos(a), py + 46 + 23 * math.sin(a)), (px + 441 + 31 * math.cos(a), py + 46 + 31 * math.sin(a))], 4, "#e0a01a")
            _gas(c, px + 197, py + 128)
            c.arrow([(px + 197, py + 146), (px + 197, py + 184)], 7, INK, 21)
            _chain(c, px + 167, py + 208, 4, "#8a5ac0")
            _chain(c, px + 143, py + 256, 4, "#8a5ac0")
            _chain(c, px + 181, py + 292, 4, "#8a5ac0")
            c.arrow([(px + 292, py + 208), (px + 356, py + 208)], 8, INK, 25)
            _chain(c, px + 411, py + 124, 4, "#8a5ac0")
            _gas(c, px + 441, py + 170)
            _ring(c, px + 441, py + 256, 42)
        else:                                              # oxygen gets in, carbon dioxide gets out
            cell(206, 510, "#f0e6b0")
            for dx in (-13, 13):
                c.solid(ellipse(px + 122 + dx, py + 150, 15, 15), "#e0505a", depth=5, width=2, edge="#6a141c")
            c.arrow([(px + 160, py + 152), (px + 268, py + 180)], 7, INK, 23)
            _ring(c, px + 326, py + 200, 44)
            c.arrow([(px + 372, py + 228), (px + 420, py + 262)], 7, INK, 21)
            _gas(c, px + 456, py + 280)
            c.arrow(smooth([(px + 428, py + 292), (px + 320, py + 312), (px + 140, py + 284)]), 7, INK, 23)
            _gas(c, px + 106, py + 282)
    _letters(c, corners)
    return c.save(spec.asset_id)
