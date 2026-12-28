"""Fields of view, micrometer scales, microscope images, the cytoskeleton at work and egg cells.

Drawn with the illustration kit from ``otk.sets._support.microscope_diagrams``. Every picture
is original.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

import numpy as np

from .cell_pictures import MATERNAL, PATERNAL, _chromosome, _nuclear_ring
from .illustration import SCALE, Canvas, ellipse, place, rounded, smooth
from .process_pictures import _letters, _panels


def _round_view(c: Canvas, x: float, y: float, r: float, art, light: float = 1.0) -> None:
    """``art(canvas)`` seen through a round eyepiece of radius ``r``, ``light`` times as bright."""
    before = c.pixels.copy()
    art(c)
    c.pixels *= light
    seen = np.clip(c.pixels, 0, 255)
    ys, xs = np.ogrid[:c.pixels.shape[0], :c.pixels.shape[1]]
    away = np.hypot(xs / SCALE - x, ys / SCALE - y)
    inside = np.clip((r - away) * SCALE + 0.5, 0, 1)[..., None].astype(np.float32)
    vignette = (1 - 0.18 * np.clip(away / r, 0, 1) ** 4)[..., None].astype(np.float32)
    c.pixels = before * (1 - inside) + seen * vignette * inside
    c.outline(ellipse(x, y, r + 5, r + 5), 11, "#28323d")


# ---- Q6: changing the objective ---------------------------------------------

def _onion(c: Canvas, x: float, y: float, r: float, zoom: float) -> None:
    """A plant epidermis about (x, y), one nucleus at the centre of the view."""
    c.shape(rounded(x - r - 6, y - r - 6, x + r + 6, y + r + 6, 4), "#f7f0c8", depth=0)
    w, h = 104 * zoom, 47 * zoom
    rows, columns = int(r / h) + 2, int(r / w) + 2
    for j in range(-rows, rows + 1):
        for i in range(-columns, columns + 1):
            cx, cy = x + (i + 0.5 * (j % 2)) * w, y + j * h
            if math.hypot(max(abs(cx - x) - w / 2, 0), max(abs(cy - y) - h / 2, 0)) > r:
                continue
            box = rounded(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 8 * zoom)
            c.solid(box, "#dcebaa", depth=7 * zoom, width=max(2.8 * zoom, 1.4), edge="#7c8f3a", shade=0.16)
            shift = 0 if i == j == 0 else ((i * 7 + j * 5) % 5 - 2) * 0.11 * w
            c.solid(ellipse(cx + shift, cy, 10 * zoom, 8.5 * zoom), "#b9743c", depth=6 * zoom, width=max(1.4 * zoom, 0.8))


def make_field_views(spec) -> Path:
    from otk.sets._support.microscope_diagrams import VIEWS
    c = Canvas(1200, 830)
    c.solid(rounded(12, 190, 392, 640, 24), "#eef2f6", depth=0, edge="#c3ced9", width=2)
    _round_view(c, 202, 398, 160, lambda k: _onion(k, 202, 398, 160, 1.0), 0.86)
    c.text(202, 604, "10×", 34)
    spots = [(606, 212), (1000, 212), (606, 618), (1000, 618)]
    for part, (x, y) in zip(spec.parts, spots):
        zoom, light = VIEWS[part]
        c.solid(rounded(x - 190, y - 200, x + 188, y + 200, 24), "#ffffff", depth=0, edge="#c3ced9", width=2)
        _round_view(c, x + 14, y + 8, 160, lambda k, x=x, y=y, zoom=zoom: _onion(k, x + 14, y + 8, 160, zoom), 0.86 * light)
    for letter, (x, y) in zip("ABCD", spots):
        c.badge(x - 150, y - 160, letter)
    return c.save(spec.asset_id)


# ---- Q7: two scales, one over the other -------------------------------------

def make_micrometer(spec) -> Path:
    c = Canvas(1200, 560)
    c.solid(rounded(12, 12, 1188, 548, 26), "#fbf8ec", depth=0, edge="#c9bf9a", width=2)
    left, right = 80, 1120
    c.solid(rounded(40, 92, 1160, 226, 16), "#d9ecf5", depth=14, shadow=4, width=2, edge="#7ba6bd", shade=0.12)
    c.solid(rounded(40, 330, 1160, 464, 16), "#fde7c4", depth=14, shadow=4, width=2, edge="#c99a4c", shade=0.12)
    for x in (left, right):                         # where the two scales meet exactly
        for k in range(8):
            c.line([(x, 228 + 13 * k), (x, 235 + 13 * k)], 3.4, "#c8362d")
    step = (right - left) / spec.stage
    major = 5 if spec.stage % 5 == 0 else 2 if spec.stage < 10 else 4 if spec.stage % 4 == 0 else 6
    for k in range(spec.stage + 1):
        x, long = left + step * k, k % major == 0
        c.line([(x, 224), (x, 158 if long else 184)], 4.4 if long else 3, "#1f4a60")
        if long:
            c.text(x, 128, str(k), 25, "#1f4a60")
    step = (right - left) / spec.ocular
    for k in range(spec.ocular + 1):
        x, long = left + step * k, k % 10 == 0
        c.line([(x, 332), (x, 398 if long else 380 if k % 5 == 0 else 364)], 4 if long else 2.4, "#7a4b0c")
        if long:
            c.text(x, 430, str(k), 25, "#7a4b0c")
    c.text(170, 56, "stage micrometer", 25, "#1f4a60")
    c.text(1010, 56, f"1 div = {spec.microns} µm", 25, "#1f4a60")
    c.text(178, 502, "ocular micrometer", 25, "#7a4b0c")
    return c.save(spec.asset_id)


# ---- Q8: which microscope took this? ----------------------------------------

def _paramecium(c: Canvas, x: float, y: float) -> None:
    c.shape(rounded(x - 175, y - 175, x + 175, y + 175, 4), "#e6f1f3", depth=0)
    body = [(-132, 8), (-108, -34), (-40, -52), (40, -50), (108, -34), (134, 4), (112, 40), (40, 54), (-10, 34), (-60, 48), (-112, 38)]
    out = smooth(place(body, x, y, -24), True)
    for k in range(0, len(out), 3):
        a, b = out[k], out[(k + 1) % len(out)]
        size = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        nx, ny = (b[1] - a[1]) / size, (a[0] - b[0]) / size
        c.line([a, (a[0] + nx * 13, a[1] + ny * 13)], 1.6, "#6f8f95")
    c.solid(out, "#c4dcc6", depth=34, width=2.6, alpha=0.92)
    c.solid(place(smooth([(-6, 30), (10, 6), (46, -4), (40, 16), (18, 36)], True), x, y, -24), "#a7c7ad", depth=10, width=1.6)
    c.solid(place(ellipse(-26, -6, 34, 19), x, y, -24), "#8f9fc7", depth=14, width=1.8)
    c.solid(place(ellipse(14, -16, 9, 8), x, y, -24), "#6b7cb0", depth=6, width=1.4)
    for px in (-90, 92):
        c.solid(place(ellipse(px, -2, 14, 14), x, y, -24), "#f2f9fa", depth=6, width=1.8)
        for a in range(0, 360, 60):
            c.line(place([(px + 15 * math.cos(math.radians(a)), -2 + 15 * math.sin(math.radians(a))),
                          (px + 26 * math.cos(math.radians(a)), -2 + 26 * math.sin(math.radians(a)))], x, y, -24), 2.2, "#7fa39a")
    rng = Random(5)
    for _ in range(9):
        px, py = rng.uniform(-72, 84), rng.uniform(-30, 26)
        c.solid(place(ellipse(px, py, 7, 7), x, y, -24), rng.choice(("#7fae62", "#c9a25a")), depth=5, width=1)


def _beetle(c: Canvas, x: float, y: float) -> None:
    c.shape(rounded(x - 175, y - 175, x + 175, y + 175, 4), "#f3efe4", depth=0)
    for side in (-1, 1):
        for py, knee, foot in ((-34, (92, -74), (126, -108)), (12, (104, 14), (142, 34)), (56, (90, 84), (120, 126))):
            c.tube(smooth([(x + side * 46, y + py), (x + side * knee[0], y + knee[1]), (x + side * foot[0], y + foot[1])]), 9, "#2c2a30", depth=6)
        c.tube(smooth([(x + side * 14, y - 112), (x + side * 40, y - 138), (x + side * 74, y - 136)]), 6, "#2c2a30", depth=4)
    c.solid(ellipse(x, y - 96, 32, 26), "#2f2d35", depth=16, shadow=5)
    c.solid(ellipse(x, y - 60, 58, 36), "#3c3a44", depth=20, shadow=5)
    for side in (-1, 1):
        c.solid(smooth([(x + side * 3, y - 46), (x + side * 48, y - 40), (x + side * 80, y + 14), (x + side * 60, y + 82), (x + side * 3, y + 116)], True),
                "#d9402f", depth=40, shadow=6, width=2.6)
        for px, py, r in ((34, -6, 15), (46, 44, 13), (20, 74, 10)):
            c.solid(ellipse(x + side * px, y + py, r, r), "#2c2a30", depth=8, width=1.2)
        c.shape(ellipse(x + side * 40, y - 66, 11, 9), "#f5f0e2", depth=5)


def _pollen(c: Canvas, x: float, y: float) -> None:
    c.shape(rounded(x - 175, y - 175, x + 175, y + 175, 4), "#23262a", depth=0)
    for px, py, r in ((-104, 84, 60), (104, 98, 48), (16, -22, 102)):
        gx, gy = x + px, y + py
        spikes = []
        for ring, count in ((0.0, 1), (0.38, 7), (0.70, 13), (0.92, 18), (1.0, 22)):
            for k in range(count):
                a = 2 * math.pi * (k + 0.5 * ring) / count
                spikes.append((ring, a))
        for ring, a in sorted(spikes, reverse=True)[:22]:
            c.shape([(gx + r * 0.94 * math.cos(a - 0.09), gy + r * 0.94 * math.sin(a - 0.09)), (gx + r * 1.2 * math.cos(a), gy + r * 1.2 * math.sin(a)),
                     (gx + r * 0.94 * math.cos(a + 0.09), gy + r * 0.94 * math.sin(a + 0.09))], "#9da2a6", depth=4)
        c.solid(ellipse(gx, gy, r, r), "#a9adb0", depth=r * 0.95, light=0.7, shade=0.75, edge="#565b60", width=1.6)
        for ring, a in spikes:
            if ring < 1:
                sx, sy = gx + r * ring * math.cos(a), gy + r * ring * math.sin(a)
                size = r * 0.105 * (1 - 0.45 * ring)
                c.shape(ellipse(sx + 2, sy + 3, size * 1.5, size * 1.3), "#5b6065", depth=4, alpha=0.6)
                c.shape(ellipse(sx, sy, size, size), "#e4e7e8", depth=size, light=0.8, shade=0.5)


def _thin_section(c: Canvas, x: float, y: float) -> None:
    c.shape(rounded(x - 175, y - 175, x + 175, y + 175, 4), "#c9cbcc", depth=0)
    rng = Random(9)
    for _ in range(420):
        c.shape(ellipse(x + rng.uniform(-172, 172), y + rng.uniform(-172, 172), 2.1, 2.1), "#6c7073", depth=0, alpha=0.7)
    for px, py, a, w, h in ((-30, -42, -22, 118, 58), (78, 96, 34, 84, 44)):
        def at(points, px=px, py=py, a=a):
            return place(points, x + px, y + py, a)
        c.shape(at(ellipse(0, 0, w, h)), "#2f3336", depth=0)
        c.shape(at(ellipse(0, 0, w - 4, h - 4)), "#dfe1e1", depth=0)
        c.shape(at(ellipse(0, 0, w - 9, h - 9)), "#2f3336", depth=0)
        c.shape(at(ellipse(0, 0, w - 13, h - 13)), "#8d9193", depth=0)
        for k in range(-3, 4):
            cx = k * w * 0.235
            half = (h - 13) * math.sqrt(max(1 - (cx / (w - 13)) ** 2, 0))
            top = -half if k % 2 else half
            tip = top * -0.45
            c.line(at(smooth([(cx - 6, top), (cx - 7, tip), (cx, tip * 1.25), (cx + 7, tip), (cx + 6, top)])), 3.4, "#2f3336")
            c.line(at([(cx, top), (cx, tip * 1.05)]), 6, "#dfe1e1")
    for k in range(4):
        c.line(smooth([(x - 176, y + 70 + 22 * k), (x - 96, y + 92 + 22 * k), (x - 34, y + 142 + 18 * k), (x - 10, y + 180 + 18 * k)]), 3, "#3a3e41")
        for j in range(9):
            t = j / 9
            c.shape(ellipse(x - 172 + 150 * t, y + 64 + 22 * k + 78 * t * t, 3.4, 3.4), "#26292b", depth=0)


def make_microscope_images(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    art = {"compound": _paramecium, "stereo": _beetle, "sem": _pollen, "tem": _thin_section}
    for part, (x, y) in zip(spec.parts, corners):
        cx, cy = x + 306, y + 196
        _round_view(c, cx, cy, 166, lambda k, part=part, cx=cx, cy=cy: art[part](k, cx, cy))
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q9: jobs of the cytoskeleton -------------------------------------------

def _cell_body(c: Canvas, points) -> None:
    c.solid(points, "#f0bd98", depth=24, shadow=6, width=2.8, edge="#a9683f")


def _division(c: Canvas, x: float, y: float) -> None:
    _cell_body(c, ellipse(x, y, 206, 158))
    for k in range(-3, 4):
        c.line(smooth([(x - 164, y), (x, y + 40 * k), (x + 164, y)]), 4.2, "#4b8f5c")
    for side in (-1, 1):
        c.solid(ellipse(x + side * 166, y, 12, 12), "#4fa39a", depth=8, width=1.8)
        for k, colour in ((-2, MATERNAL), (-0.7, PATERNAL), (0.7, MATERNAL), (2, PATERNAL)):
            px, py = x + side * 92, y + 34 * k
            c.tube(smooth([(px - side * 38, py - 15), (px - side * 10, py - 10), (px, py), (px - side * 10, py + 10), (px - side * 38, py + 15)]),
                   11, colour, depth=7)


def _cleavage(c: Canvas, x: float, y: float) -> None:
    _cell_body(c, smooth([(x - 226, y), (x - 180, y - 112), (x - 92, y - 134), (x - 14, y - 56), (x + 14, y - 56), (x + 92, y - 134), (x + 180, y - 112),
                          (x + 226, y), (x + 180, y + 112), (x + 92, y + 134), (x + 14, y + 56), (x - 14, y + 56), (x - 92, y + 134),
                          (x - 180, y + 112)], True))
    for side in (-1, 1):
        _nuclear_ring(c, x + side * 122, y, 50)
        for px, py, a in ((-16, -8, 30), (14, 10, -40), (4, -22, 80)):
            c.tube(place([(-15, 0), (0, 5), (15, 0)], x + side * 122 + px, y + py, a), 8, MATERNAL if a == 30 else PATERNAL, depth=5)
    for k in range(-2, 3):
        c.line(smooth([(x + 5 * k, y - 60), (x + 5 * k + 13, y), (x + 5 * k, y + 60)]), 3.6, "#c8362d")
    for way in (-1, 1):
        c.arrow([(x, y + way * 138), (x, y + way * 78)], 7, "#5d6b7a", 24)


def _fingers(c: Canvas, x: float, y: float) -> None:
    fingers = [x - 176 + 50.3 * k for k in range(8)]
    outline = [(x - 206, y + 160), (x - 206, y - 24)]
    for fx in fingers:
        tip = [(fx + 17 * math.cos(math.radians(a)), y - 126 + 17 * math.sin(math.radians(a))) for a in range(180, 361, 12)]
        outline += [(fx - 17, y - 28), *tip, (fx + 17, y - 28)]
    outline += [(x + 206, y - 24), (x + 206, y + 160)]
    _cell_body(c, outline)
    for fx in fingers:
        for d in (-7, 0, 7):
            c.line([(fx + d, y - 126), (fx + d, y + 8)], 3.4, "#c8362d")
    for k in range(3):
        c.line(smooth([(x - 194, y + 8 + 9 * k), (x, y + 13 + 9 * k), (x + 194, y + 8 + 9 * k)]), 3, "#c8362d", 0.75)
    _nuclear_ring(c, x, y + 92, 46)


def _anchor(c: Canvas, x: float, y: float) -> None:
    c.shape(rounded(x - 212, y + 118, x + 212, y + 168, 10), "#e6d3a6", depth=0)
    for k in range(3):
        c.line(smooth([(x - 206, y + 128 + 14 * k), (x - 70, y + 122 + 14 * k), (x + 70, y + 134 + 14 * k), (x + 206, y + 126 + 14 * k)]), 4, "#b99a55")
    _cell_body(c, rounded(x - 196, y - 158, x + 196, y + 102, 40))
    for px in (-118, 0, 118):
        for d, top in ((-34, (-66, -60)), (-14, (-24, -10)), (14, (24, -10)), (34, (66, -60))):
            c.line(smooth([(x + px + d * 0.8, y + 84), (x + px + top[0] * 0.75, y + 30), (x + px + top[0], y + top[1])]), 4.6, "#7a4fa3")
        c.solid(rounded(x + px - 42, y + 80, x + px + 42, y + 98, 8), "#4d3a70", depth=8, width=1.6)
        for d in (-26, 0, 26):
            c.line([(x + px + d, y + 98), (x + px + d, y + 126)], 5, "#4d3a70")
    _nuclear_ring(c, x, y - 82, 52)


def make_cytoskeleton_jobs(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    art = {"spindle": _division, "cleavage_ring": _cleavage, "microvilli": _fingers, "hemidesmosome": _anchor}
    for part, (x, y) in zip(spec.parts, corners):
        art[part](c, x + 318, y + 196)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q10: egg cells ---------------------------------------------------------

def _egg(c: Canvas, x: float, y: float, polar: int) -> None:
    c.solid(ellipse(x, y, 172, 172), "#e8d7ec", depth=20, shadow=6, width=2.4, edge="#a98bb3")
    c.solid(ellipse(x, y, 150, 150), "#fbf7ee", depth=0, width=1.4, edge="#c9b3d0")
    c.solid(ellipse(x - 4, y + 8, 134, 134), "#fbd9b4", depth=20, width=2.6, edge="#b97845", shade=0.2)
    rng = Random(2)
    for _ in range(46):
        a, r = rng.uniform(0, 2 * math.pi), rng.uniform(86, 126)
        c.shape(ellipse(x - 4 + r * math.cos(a), y + 8 + r * math.sin(a), 3.6, 3.6), "#e2a970", depth=2)
    for k in range(polar):
        px, py = x + 82 + 34 * k, y - 112 + 34 * k
        c.solid(ellipse(px, py, 21, 19), "#fbd9b4", depth=10, width=2, edge="#b97845")
        c.tube([(px - 6, py - 5), (px + 5, py + 5)], 7, PATERNAL, depth=4)


def _barrel(c: Canvas, x: float, y: float, height: float, spread: float) -> None:
    """The spindle of a human egg cell: broad ends, no centrioles."""
    for k in range(-4, 5):
        c.line(smooth([(x + spread * 0.42 * k / 4, y - height), (x + spread * k / 4, y), (x + spread * 0.42 * k / 4, y + height)]),
               2.4, "#6f9a86", 0.85)


def make_egg_cell_stages(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        x, y = px + 312, py + 196
        _egg(c, x, y, {"metaphase2": 1, "pronuclei": 2}.get(part, 0))
        if part == "prophase1_arrest":
            _nuclear_ring(c, x - 4, y + 8, 82)
            for cx, cy, size, turn in ((x - 28, y - 6, 70, 14), (x + 30, y + 34, 44, -28)):
                (dx, dy), = place([(16, 0)], 0, 0, turn)
                _chromosome(c, cx - dx, cy - dy, size, MATERNAL, turn, (1, PATERNAL))
                _chromosome(c, cx + dx, cy + dy, size, PATERNAL, turn, (-1, MATERNAL))
        elif part == "metaphase1":
            _barrel(c, x - 4, y + 8, 84, 82)
            for cx, size in ((x - 40, 62), (x + 34, 42)):
                _chromosome(c, cx, y - 12, size, MATERNAL, 90, (-1, PATERNAL))
                _chromosome(c, cx, y + 28, size, PATERNAL, 90, (1, MATERNAL))
        elif part == "metaphase2":
            _barrel(c, x - 4, y + 8, 76, 80)
            _chromosome(c, x - 38, y + 8, 62, MATERNAL, 90, (-1, PATERNAL))
            _chromosome(c, x + 34, y + 8, 42, PATERNAL, 90, (1, MATERNAL))
        else:
            for side, colour in ((-1, MATERNAL), (1, "#4a7fc1")):
                nx = x - 4 + side * 44
                _nuclear_ring(c, nx, y + 10, 39)
                for dx, dy, a in ((-10, -9, 20), (10, 10, -50)):
                    c.tube(place([(-15, 0), (0, 4), (15, 0)], nx + dx, y + 10 + dy, a), 7, colour, depth=4)
            c.line(smooth([(x - 190, y - 30), (x - 176, y - 46), (x - 164, y - 28), (x - 148, y - 40)]), 4, "#5d7fa8")
            c.solid(ellipse(x - 142, y - 42, 11, 8, 20), "#5d7fa8", depth=6, width=1.4)
    _letters(c, corners)
    return c.save(spec.asset_id)
