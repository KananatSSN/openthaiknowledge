"""Chloroplast, light, pigment, sugar and sun-leaf plates, drawn with the illustration kit.

The specs are in ``otk.sets._support.photosynthesis_diagrams``. Every picture is original.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.photosynthesis_diagrams import absorbed, light_rate

from .illustration import INK, Canvas, Point, ellipse, mix, rounded, smooth
from .plant_pictures import _sun
from .tissue_pictures import leaf_section

FLOW = "#54606e"
RED = "#b3263a"


def _envelope(c: Canvas, x: float, y: float, rx: float, ry: float) -> None:
    """A chloroplast's two membranes and its stroma."""
    def egg(px, py):
        return [(x + math.copysign(abs(math.cos(a)) ** 0.75, math.cos(a)) * px,
                 y + math.copysign(abs(math.sin(a)) ** 0.75, math.sin(a)) * py)
                for a in (2 * math.pi * k / 120 for k in range(120))]
    c.solid(egg(rx, ry), "#5fa24a", depth=26, shadow=8, edge="#2f6326", width=3)
    c.solid(egg(rx - 15, ry - 15), "#e2f2cc", depth=16, light=0.2, shade=0.1, edge="#4d8a3b", width=3)


def _granum(c: Canvas, x: float, y: float, count: int, half: float = 74, step: float = 27) -> None:
    for k in reversed(range(count)):
        yy = y + (k - (count - 1) / 2) * step
        c.solid(rounded(x - half, yy - 11, x + half, yy + 11, 11), "#3f8f3f", depth=10, shadow=2, edge="#1f5524")
        c.shape(rounded(x - half + 9, yy - 4, x + half - 9, yy + 4, 4), "#9fd17e", depth=3)


def _cycle(c: Canvas, x: float, y: float, r: float) -> None:
    for start, stop in ((-116, -18), (4, 102), (124, 222)):
        _arc(c, x, y, r, start, stop)
    c.text(x, y - 17, "Calvin", 27, "#8a4a14")
    c.text(x, y + 17, "cycle", 27, "#8a4a14")


def _arc(c: Canvas, x: float, y: float, r: float, start: int, stop: int) -> None:
    arc = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a)))
           for a in range(start, stop + 1, 4)]
    c.arrow([*arc[:-6], arc[-1]], 0.15 * r, "#c9762b", 0.42 * r)


# ---- Q76: what goes into and out of a chloroplast ---------------------------

def make_chloroplast_flows(spec) -> Path:
    c = Canvas(1200, 860)
    _envelope(c, 600, 430, 520, 262)
    for k in range(3):                      # membranes joining the stacks
        c.tube([(230, 368 + 54 * k), (520, 368 + 54 * k)], 11, "#5fae55", depth=6)
    _granum(c, 292, 430, 7)
    _granum(c, 462, 430, 7)
    _cycle(c, 860, 430, 106)
    _sun(c, 90, 90, 42)
    for off in (0, 34, 68):
        path = [(136 + 1.5 * off, 116 + 0.2 * off), (196 + 1.5 * off, 262 + 0.2 * off)]
        c.line(path, 9, "#ffffff", 0.8)
        c.arrow(path, 5, "#e0a21e", 22)
    c.text(222, 72, "Light", 28)
    ways = {"water": ([(460, 56), (460, 312)], (518, 90)), "oxygen": ([(376, 548), (376, 806)], (434, 772)),
            "carriers": (smooth([(556, 372), (646, 318), (738, 352)]), (658, 252)),
            "sugar": ([(860, 556), (860, 806)], (918, 772))}
    c.line([(860, 56), (860, 262)], 18, "#ffffff", 0.85)
    c.arrow([(860, 56), (860, 294)], 10, FLOW, 36)
    c.text(926, 84, "CO₂", 31)
    c.arrow(smooth([(764, 494), (650, 544), (556, 490)]), 6, "#8b98a6", 26)
    for i, part in enumerate(spec.parts):
        path, at = ways[part]
        c.line(path[:-1] if len(path) > 2 else [path[0], (path[1][0], path[1][1] - 34)], 19, "#ffffff", 0.85)
        c.arrow(path, 10, RED, 38)
        c.badge(*at, str(i + 1), 31)
    return c.save(spec.asset_id)


# ---- Q77: light curves ------------------------------------------------------

def make_light_curves(spec) -> Path:
    c = Canvas(1200, 800)
    x0, x1, top, foot = 130, 1050, 70, 700
    low, high = -5, 45

    def at(light: float, rate: float) -> Point:
        return x0 + (x1 - x0) * light / 2000, foot - (foot - top) * (rate - low) / (high - low)
    for rate in range(0, 46, 10):
        y = at(0, rate)[1]
        c.line([(x0, y), (x1, y)], 1.4 if rate else 3, "#cfd8e1" if rate else "#7d8a99")
        c.text(x0 - 36, y, str(rate), 26)
    for light in range(0, 2001, 500):
        x = at(light, 0)[0]
        c.line([(x, top), (x, foot)], 1.4, "#cfd8e1")
        c.text(x, foot + 32, f"{light:,}", 26)
    c.arrow([(x0, foot), (x0, 40)], 4, INK, 24)
    c.arrow([(x0 - 2, foot), (x1 + 60, foot)], 4, INK, 24)
    c.text(x0 + 235, 26, "CO₂ uptake (µmol m⁻² s⁻¹)", 26)
    c.text((x0 + x1) / 2, foot + 74, "light (µmol m⁻² s⁻¹)", 26)
    for i, (name, colour) in enumerate(zip(spec.parts, ("#b3263a", "#2f7fa8", "#c9762b", "#5c3f86"))):
        path = [at(light, light_rate(name, light)) for light in (*range(0, 200, 5), *range(200, 2001, 20))]
        c.line(path, 11, "#ffffff", 0.9)
        c.line(path, 6.5, colour)
        c.badge(x1 + 44, path[-1][1], str(i + 1), 28)
    return c.save(spec.asset_id)


# ---- Q78: pigments and light ------------------------------------------------

def _hue(wave: float) -> str:
    """A screen colour near a wavelength."""
    stops = ((400, "#5a2a9a"), (440, "#2f3fd0"), (480, "#1f8fe0"), (510, "#25b36a"), (550, "#7cc92c"),
             (580, "#f0d020"), (610, "#f08a1c"), (650, "#dd2f1f"), (700, "#8f1414"))
    for (a, first), (b, second) in zip(stops, stops[1:]):
        if a <= wave <= b:
            return mix(first, second, (wave - a) / (b - a))
    return stops[-1][1]


def make_pigment_spectra(spec) -> Path:
    c = Canvas(1200, 800)
    x0, x1, top, foot = 110, 1140, 70, 660

    def at(wave: float, share: float) -> Point:
        return x0 + (x1 - x0) * (wave - 400) / 300, foot - (foot - top) * share / 1.1
    for wave in range(400, 700, 2):
        (a, _), (b, _) = at(wave, 0), at(wave + 2, 0)
        c.shape([(a, foot + 2), (b + 1, foot + 2), (b + 1, foot + 36), (a, foot + 36)], _hue(wave), depth=0)
    for wave in range(400, 701, 50):
        x = at(wave, 0)[0]
        c.line([(x, top), (x, foot)], 1.4, "#cfd8e1")
        c.text(x, foot + 62, str(wave), 26)
    c.arrow([(x0, foot), (x0, 40)], 4, INK, 24)
    c.line([(x0, foot), (x1, foot)], 4, INK)
    c.text(x0 + 252, 24, "relative absorption or rate", 26)
    c.text((x0 + x1) / 2, foot + 106, "wavelength (nm)", 27)
    marks = {"chlorophyll_a": (430, (62, -14)), "chlorophyll_b": (453, (62, -14)), "carotenoid": (497, (60, 4)),
             "action": (560, (0, -58))}
    colours = dict(zip(marks, ("#1f7f5c", "#c9a21e", "#e0702a", "#3a4654")))
    for name in ("action", "carotenoid", "chlorophyll_b", "chlorophyll_a"):
        path = [at(wave, absorbed(name, wave)) for wave in range(400, 701, 2)]
        c.line(path, 11, "#ffffff", 0.9)
        c.line(path, 6.5, colours[name])
    c.line([(x0, foot), (x1, foot)], 4, INK)
    for i, part in enumerate(spec.parts):
        wave, (dx, dy) = marks[part]
        x, y = at(wave, absorbed(part, wave))
        c.label((x, y), (x + dx, y + dy), str(i + 1))
    return c.save(spec.asset_id)


# ---- Q79: where the sugar goes ----------------------------------------------

def make_sugar_route(spec) -> Path:
    c = Canvas(1200, 880)
    c.solid(rounded(16, 16, 960, 864, 50), "#94b872", depth=18, shadow=6, edge="#5a7a3c", width=3)
    c.solid(rounded(38, 38, 938, 842, 36), "#f3f8e8", depth=14, light=0.2, shade=0.08, edge="#7fa35c")
    _envelope(c, 350, 480, 290, 330)
    _granum(c, 170, 620, 5, 48, 22)
    _granum(c, 288, 712, 4, 48, 22)
    centre, r = (280, 400), 118
    _arc(c, *centre, r, 184, 304)
    _arc(c, *centre, r, 64, 126)
    c.arrow([(402, 374), (402, 450)], 0.15 * r, "#c9762b", 0.36 * r)
    c.text(centre[0], centre[1], "Calvin", 25, "#8a4a14")
    c.solid(rounded(1040, 16, 1168, 864, 24), "#86b29a", depth=22, shadow=5, edge="#3d6a53", width=3)
    c.shape(rounded(1056, 30, 1152, 850, 16), "#e8f5ee", depth=26, light=0.2, shade=0.2)
    c.text(1104, 120, "Phloem", 20)
    c.text(350, 92, "Chloroplast", 28, "#2f6326")
    c.text(800, 92, "Cytosol", 28, "#5a7a3c")

    def pill(x, y, words):
        c.solid(rounded(x - 58, y - 30, x + 58, y + 30, 24), "#c9762b", depth=18, shadow=4)
        c.text(x, y, words, 27, "#ffffff")
    c.arrow([(168, 160), (222, 288)], 8, FLOW, 30)
    c.text(148, 134, "CO₂", 29)
    pill(168, 456, "RuBP")
    spots = {"pga": (402, 336), "g3p": (402, 484), "starch": (490, 690), "sucrose": (790, 484)}
    c.arrow([(420, 526), (466, 634)], 8, FLOW, 30)
    c.arrow([(462, 484), (724, 484)], 8, FLOW, 30)
    c.arrow([(856, 484), (1092, 484)], 8, FLOW, 30)
    c.arrow([(1104, 540), (1104, 760)], 8, "#3d6a53", 30)
    for part, (x, y) in spots.items():
        if part == "starch":
            c.solid(ellipse(x, y, 74, 52, -12), "#fdfdf8", depth=26, shadow=5, edge="#8f9bb0", width=3)
            for share in (0.82, 0.64):
                c.outline(ellipse(x - 6, y + 2, 74 * share, 52 * share, -12), 2, "#c3cbd8")
        else:
            c.solid(rounded(x - 60, y - 36, x + 60, y + 36, 28), "#e3e9f0", depth=18, shadow=5, edge="#7d8c9b")
        c.badge(x, y, str(spec.parts.index(part) + 1), 27)
    return c.save(spec.asset_id)


# ---- Q80: a leaf from the sun and one from the shade ------------------------

def make_leaf_pair(spec) -> Path:
    c = Canvas(1200, 700)
    for letter, part, x in zip("AB", spec.parts, (20, 612)):
        c.solid(rounded(x, 14, x + 568, 686, 24), "#f6f9fb", depth=0, edge="#c3ced9", width=2)
        layers, spongy = ((118, 96), 180) if part == "sun" else ((62,), 92)
        height = 54 + sum(layers) + spongy
        leaf_section(c, x + 92, x + 540, 350 - height / 2, layers, spongy, 80)
        c.badge(x + 44, 58, letter)
    c.line([(1030, 652), (1130, 652)], 5, INK)
    c.text(1080, 630, "100 µm", 23)
    c.line([(438, 652), (538, 652)], 5, INK)
    c.text(488, 630, "100 µm", 23)
    return c.save(spec.asset_id)
