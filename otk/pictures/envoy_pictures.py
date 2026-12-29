"""Signals from organs, formulas, growth hormone, thyroid faults and triggers.

Drawn with the illustration kit from ``otk.sets._support.envoy_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.envoy_diagrams import FAULTS, FORMULAS, GROWTH

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _cell(c: Canvas, x: float, y: float, rx: float, ry: float, tone: str, seed: int = 2) -> None:
    c.solid(blob(x, y, rx, ry, 0.05, seed), tone, depth=13, shadow=3, width=2.8, edge=_dark(tone))
    c.solid(ellipse(x, y + 4, rx * 0.34, ry * 0.36), "#8f7fc0", depth=6, width=2, edge="#4a3f7a")


def _vessel(c: Canvas, x0: float, x1: float, y: float, r: float) -> None:
    c.solid(rounded(x0, y - r, x1, y + r, r * 0.6), "#f3a9a4", depth=12, shadow=3, width=3, edge="#8a2a2a")
    c.solid(rounded(x0 + 6, y - r + 11, x1 - 6, y + r - 11, r * 0.4), "#d9484a", depth=6, width=1.8, edge="#8a2a2a")


def _dots(c: Canvas, spots, tone: str, r: float = 9) -> None:
    for x, y in spots:
        c.solid(ellipse(x, y, r, r), tone, depth=4, width=1.8, edge=_dark(tone))


# ---- Q93: signals from organs ---------------------------------------------------------
def make_signals_from_organs(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fbf8f6")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "hormone":                               # heart, blood, far arteriole
            _vessel(c, px + 78, px + 558, py + 322, 40)
            heart = smooth([(0, 62), (-52, 12), (-50, -34), (-18, -44), (2, -24), (24, -46), (54, -28), (48, 18)], True)
            c.line([(px + 172, py + 86), (px + 172, py + 58)], 24, "#8a2a2a")
            c.line([(px + 172, py + 86), (px + 172, py + 60)], 17, "#d9484a")
            c.line([(px + 146, py + 92), (px + 136, py + 66)], 20, "#2f4a8a")
            c.line([(px + 146, py + 92), (px + 137, py + 68)], 13, "#5a7fd0")
            c.solid(place(heart, px + 164, py + 136, 0, 1.12), "#d9484a", depth=24, shadow=4, width=3.2, edge="#7a1a22")
            _dots(c, [(px + 176, py + 218), (px + 160, py + 244), (px + 190, py + 250)], "#f2c230")
            _dots(c, [(px + 214 + 44 * k, py + 322 + (8 if k % 2 else -8)) for k in range(6)], "#f2c230")
            c.arrow([(px + 474, py + 276), (px + 474, py + 220)], 7, INK, 23)
            for r, tone, edge in ((62, "#f3a9a4", "#8a2a2a"), (42, "#c0333a", "#8a2a2a")):
                c.solid(ellipse(px + 474, py + 132, r, r), tone, depth=10, shadow=2, width=3, edge=edge)
            for a in (0, 90, 180, 270):
                u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
                c.arrow([(px + 474 + 12 * u, py + 132 + 12 * v), (px + 474 + 37 * u, py + 132 + 37 * v)], 5, "#ffffff", 15)
        elif part == "local":
            c.solid(rounded(px + 74, py + 92, px + 562, py + 330, 26), "#e4f1f8", depth=0, width=2.2, edge="#9fc0d4")
            _cell(c, px + 186, py + 210, 82, 88, "#f6c08a", 3)
            _cell(c, px + 456, py + 210, 82, 88, "#a8d8b4", 5)
            _dots(c, [(px + 156, py + 162), (px + 190, py + 154), (px + 222, py + 176)], "#7a4fc0")
            _dots(c, [(px + 292, py + 174), (px + 318, py + 202), (px + 294, py + 226), (px + 330, py + 238), (px + 346, py + 178)], "#7a4fc0")
            c.arrow([(px + 282, py + 284), (px + 362, py + 284)], 7, INK, 23)
        elif part == "clotting":
            liver = smooth([(px + 84, py + 112), (px + 130, py + 62), (px + 246, py + 58), (px + 316, py + 84), (px + 264, py + 122), (px + 206, py + 140), (px + 150, py + 184), (px + 96, py + 172)], True)
            c.solid(liver, "#a5523a", depth=20, shadow=4, width=3, edge="#4f1f12")
            _vessel(c, px + 78, px + 558, py + 298, 66)
            c.arrow([(px + 152, py + 194), (px + 152, py + 228)], 7, INK, 22)
            _dots(c, [(px + 122, py + 284), (px + 150, py + 312), (px + 176, py + 280)], "#4aa8a0", 10)
            c.arrow([(px + 206, py + 298), (px + 252, py + 298)], 7, "#ffffff", 21)
            for x, y in ((px + 282, py + 280), (px + 296, py + 314)):
                c.solid(place([(0, -15), (14, 10), (-14, 10)], x, y), "#f2c230", depth=4, width=2, edge="#6a4a00")
            c.arrow([(px + 324, py + 298), (px + 366, py + 298)], 7, "#ffffff", 21)
            for k in range(7):
                c.line(smooth([(px + 384 + 24 * k, py + 248), (px + 398 + 20 * k, py + 298), (px + 376 + 26 * k, py + 346)]), 4, "#fff3d6")
                c.line(smooth([(px + 378, py + 254 + 15 * k), (px + 460, py + 262 + 12 * k), (px + 544, py + 252 + 15 * k)]), 4, "#fff3d6")
            for x, y in ((416, 278), (468, 316), (514, 280)):
                c.solid(ellipse(px + x, py + y, 19, 14, 20), "#a51f2a", depth=8, width=2, edge="#5a0f18")
        else:
            c.solid(rounded(px + 74, py + 268, px + 562, py + 362, 22), "#e08a84", depth=16, shadow=3, width=3, edge="#7a2a2a")
            for k in range(11):
                c.line([(px + 104 + 43 * k, py + 278), (px + 104 + 43 * k, py + 352)], 3.4, "#a5443f")
            axon = smooth([(px + 226, py + 66), (px + 268, py + 98), (px + 304, py + 134), (px + 318, py + 170)])
            c.line(axon, 27, "#8a6a1a")
            c.line(axon, 20, "#f6d98a")
            c.solid(blob(px + 178, py + 76, 56, 38, 0.1, 4), "#f6d98a", depth=12, shadow=3, width=3, edge="#8a6a1a")
            c.solid(ellipse(px + 178, py + 76, 18, 16), "#8f7fc0", depth=5, width=2, edge="#4a3f7a")
            c.solid(smooth([(px + 290, py + 160), (px + 346, py + 160), (px + 386, py + 212), (px + 370, py + 236), (px + 264, py + 236), (px + 250, py + 212)], True), "#f6d98a", depth=12, shadow=2, width=3, edge="#8a6a1a")
            _dots(c, [(px + 288, py + 212), (px + 318, py + 200), (px + 348, py + 214)], "#3f7fd0", 8)
            _dots(c, [(px + 280, py + 252), (px + 306, py + 254), (px + 332, py + 251), (px + 358, py + 254)], "#3f7fd0", 7)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q94: skeletal formulas ---------------------------------------------------------------
ELEMENTS = {"O": "#c8232c", "N": "#2a5fc0", "I": "#7a2fa0"}


def _draw_formula(c: Canvas, formula, cx: float, cy: float, unit: float, back: str) -> None:
    xs, ys = [a[1] for a in formula.atoms], [a[2] for a in formula.atoms]
    ox, oy = cx - unit * (min(xs) + max(xs)) / 2, cy - unit * (min(ys) + max(ys)) / 2
    at = [(ox + unit * x, oy + unit * y) for _, x, y, _ in formula.atoms]
    near: dict[int, list[int]] = {k: [] for k in range(len(at))}
    for a, b, _ in formula.bonds:
        near[a].append(b)
        near[b].append(a)
    for a, b, order in formula.bonds:
        (x0, y0), (x1, y1) = at[a], at[b]
        c.line([at[a], at[b]], 4.4, INK)
        if order == 2:
            nx, ny = (y0 - y1) / unit, (x1 - x0) / unit
            others = [at[k] for k in near[a] + near[b] if k not in (a, b)]
            lean = sum((x - (x0 + x1) / 2) * nx + (y - (y0 + y1) / 2) * ny for x, y in others)
            s = 9 if lean >= 0 else -9
            trim = 0.13
            c.line([(x0 + trim * (x1 - x0) + s * nx, y0 + trim * (y1 - y0) + s * ny), (x1 - trim * (x1 - x0) + s * nx, y1 - trim * (y1 - y0) + s * ny)], 4, INK)
    for k, (element, _, _, rest) in enumerate(formula.atoms):
        if element == "C":
            continue
        x, y = at[k]
        c.shape(ellipse(x, y, 18, 18), back, depth=0)
        c.text(x, y, element, 31, ELEMENTS[element])
        if rest:
            left = sum(at[j][0] - x for j in near[k]) > 4 and not rest.startswith("H₃")
            wide = 19 * len(rest.replace("₂", "").replace("₃", "").replace("⁺", "")) + 9 * (len(rest) > 1) * (len(rest) - 1)
            c.text(x + (-1 if left else 1) * (12 + wide / 2), y - (8 if rest == "⁻" else 0), rest, 31 if rest != "⁻" else 34, ELEMENTS[element])


def make_messenger_formulas(spec) -> Path:
    c = Canvas(1200, 830)
    back = "#fbfcfd"
    corners = _panels(c, back)
    for part, (px, py) in zip(spec.parts, corners):
        _draw_formula(c, FORMULAS[part], px + 318, py + 204, {"steroid": 58, "iodine": 46, "amino": 74, "peptide": 47}[part], back)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q95: growth hormone over the years ------------------------------------------------------
def make_growth_hormone_ages(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfcfe")
    for part, (px, py) in zip(spec.parts, corners):
        x = lambda age, px=px: px + 116 + 440 * age / 50
        y = lambda level, py=py: py + 318 - 96 * level
        c.solid(rounded(x(0), y(2.75), x(18), y(0), 2), "#fdf0d2", depth=0, width=1, edge="#fdf0d2")
        c.solid(rounded(x(18), y(2.75), x(50), y(0), 2), "#e6eef8", depth=0, width=1, edge="#e6eef8")
        c.solid(rounded(x(0), y(1.2), x(50), y(0.8), 2), "#bfe0bf", depth=0, width=1, edge="#bfe0bf")
        c.line([(x(18), y(0)), (x(18), y(2.75))], 3, "#8a94a0")
        c.arrow([(x(0), y(0) + 2), (x(0), y(2.95))], 4.5, INK, 17)
        c.arrow([(x(0), y(0)), (x(0) + 456, y(0))], 4.5, INK, 17)
        ages = GROWTH[part]
        curve = smooth([(x(1), y(ages[0][1]))] + [(x(a), y(v)) for a, v in ages] + [(x(49), y(ages[-1][1]))])
        c.line(curve, 11, "#ffffff")
        c.line(curve, 7, "#c0303a")
        for age in (0, 18, 50):
            c.text(x(age) - (6 if age == 50 else 0), y(0) + 26, str(age), 25)
        c.text(px + 88, y(1.45), "GH", 26)
    for x0, tone, words, tx in ((80, "#bfe0bf", "normal GH", 204), (326, "#fdf0d2", "bones growing", 474), (612, "#e6eef8", "bones stopped", 760)):
        c.solid(rounded(x0, 843, x0 + 34, 871, 5), tone, depth=0, width=2.2, edge="#7a8694")
        c.text(tx, 857, words, 25)
    c.text(1030, 857, "age in years", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q97: faults in the thyroid loop -------------------------------------------------------------
def make_thyroid_loop_faults(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbf9f7")
    for part, (px, py) in zip(spec.parts, corners):
        t4, tsh = FAULTS[part]
        gx = px + 196
        c.line([(gx - 6, py + 30), (gx, py + 62)], 13, "#7a5a3a")
        c.line([(gx - 6, py + 30), (gx, py + 62)], 7, "#f0c8a0")
        gland = 1.3 if part == "tumour" else 0.74 if part == "failure" else 1
        c.solid(blob(gx, py + 58 + 32 * gland, 44 * gland, 31 * gland, 0.06, 3), "#e8a07a", depth=13, shadow=3, width=3, edge="#7a3a1a")
        if part == "tumour":
            c.solid(blob(gx + 20, py + 106, 23, 18, 0.14, 7), "#8a4a9a", depth=8, width=2.4, edge="#3f1f4a")
        c.arrow([(gx, py + 160), (gx, py + 212)], 15 if tsh > 1 else 4, "#2a6fb0", 34 if tsh > 1 else 17)
        big = 0.72 if part == "failure" else 1.08
        for s in (-1, 1):
            wing = [(s * a * big, b * big) for a, b in ((8, 4), (22, -44), (48, -60), (68, -22), (62, 34), (34, 52), (12, 26))]
            c.solid([(gx + a, py + 296 + b) for a, b in smooth(wing, True)], "#c8504a", depth=17, shadow=3, width=3, edge="#6a1a1a")
        c.solid(rounded(gx - 18, py + 286, gx + 18, py + 316, 9), "#c8504a", depth=8, width=2.4, edge="#6a1a1a")
        if part == "antibody":
            for x, y, turn in ((-92, 238, 130), (98, 240, -130), (-98, 322, 65), (100, 326, -65)):
                for arm in (((0, 24), (0, 0)), ((0, 0), (-14, -18)), ((0, 0), (14, -18))):
                    c.line(place(list(arm), gx + x, py + y, turn), 7.5, "#3f7a2a")
        base = py + 330
        for k, (value, tone, word) in enumerate(((t4, "#e08a2a", "T4"), (tsh, "#2a6fb0", "TSH"))):
            x = px + 402 + 108 * k
            c.solid(rounded(x - 30, base - 128 * value, x + 30, base, 6), tone, depth=11, shadow=2, width=2.6, edge=_dark(tone))
            c.text(x, base + 26, word, 26)
        c.line([(px + 346, base), (px + 562, base)], 4.5, INK)
        for k in range(9):
            c.line([(px + 348 + 24 * k, base - 128), (px + 362 + 24 * k, base - 128)], 4, "#4a5562")
    for k in range(3):
        c.line([(190 + 22 * k, 857), (204 + 22 * k, 857)], 4, "#4a5562")
    c.text(352, 857, "normal level", 25)
    for arm in (((0, 24), (0, 0)), ((0, 0), (-14, -18)), ((0, 0), (14, -18))):
        c.line(place(list(arm), 520, 855, 0, 0.8), 6.5, "#3f7a2a")
    c.text(604, 857, "antibody", 25)
    c.solid(blob(760, 857, 20, 15, 0.14, 7), "#8a4a9a", depth=7, width=2.2, edge="#3f1f4a")
    c.text(836, 857, "tumour", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q98: what triggers the release ------------------------------------------------------------------
def make_what_triggers_release(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f9fb")
    for part, (px, py) in zip(spec.parts, corners):
        left, right, mid = px + 158, px + 474, py + 186
        if part in ("sugar", "calcium"):
            _vessel(c, px + 78, px + 240, mid, 82)
            for k, (a, b) in enumerate(((-46, -34), (0, -42), (46, -30), (-30, 4), (22, 0), (-48, 40), (2, 40), (48, 34))):
                x, y = left + a, mid + b
                if part == "sugar":
                    c.solid(place([(17 * math.cos(math.radians(60 * j)), 17 * math.sin(math.radians(60 * j))) for j in range(6)], x, y, 12 * k), "#ffffff", depth=6, width=2.4, edge="#7a6a4a")
                elif k in (1, 3, 7):
                    c.solid(ellipse(x, y, 23, 23), "#f2e6b8", depth=6, width=2.4, edge="#7a6a2a")
                    c.text(x, y, "Ca", 22)
        elif part == "gland":
            c.line([(left - 8, mid - 118), (left, mid - 52)], 18, "#7a5a3a")
            c.line([(left - 8, mid - 118), (left, mid - 52)], 11, "#f0c8a0")
            c.solid(blob(left, mid, 72, 54, 0.07, 3), "#e8a07a", depth=20, shadow=4, width=3, edge="#7a3a1a")
            _dots(c, [(left - 30, mid + 4), (left + 8, mid - 14), (left + 30, mid + 14)], "#2a6fb0", 10)
            _dots(c, [(px + 252, mid - 34), (px + 288, mid - 26), (px + 326, mid - 36)], "#2a6fb0", 10)
        else:
            axon = smooth([(left, mid), (px + 240, mid + 8), (px + 330, mid - 8), (px + 372, mid)])
            for j in range(8):
                t = math.radians(45 * j + 20)
                q = [(left + 34 * math.cos(t), mid + 32 * math.sin(t)), (left + 76 * math.cos(t + 0.12), mid + 74 * math.sin(t + 0.12))]
                c.line(q, 12, "#8a6a1a")
                c.line(q, 6.5, "#f6d98a")
            c.line(axon, 19, "#8a6a1a")
            c.line(axon, 12.5, "#f6d98a")
            c.solid(ellipse(left, mid, 44, 42), "#f6d98a", depth=12, shadow=3, width=3, edge="#8a6a1a")
            c.solid(ellipse(left, mid, 17, 17), "#8f7fc0", depth=5, width=2, edge="#4a3f7a")
            c.solid(ellipse(px + 378, mid, 17, 20), "#f6d98a", depth=6, width=2.6, edge="#8a6a1a")
            bolt = [(8, -32), (-14, 4), (0, 4), (-8, 32), (16, -8), (2, -8)]
            c.solid(place(bolt, px + 292, mid - 48, 0, 0.95), "#f2c230", depth=5, shadow=2, width=2.4, edge="#7a5a00")
        if part != "nerve":
            c.arrow([(px + 254, mid + (24 if part == "gland" else 0)), (px + 372, mid + (24 if part == "gland" else 0))], 9, INK, 28)
        if part == "sugar":                                 # pancreas
            c.solid(smooth([(right - 84, mid - 16), (right - 44, mid - 50), (right + 10, mid - 32), (right + 84, mid - 42), (right + 72, mid - 6), (right + 6, mid + 16), (right - 42, mid + 50), (right - 80, mid + 34)], True), "#f2c288", depth=16, shadow=4, width=3, edge="#8a5a1a")
            for a, b in ((-52, 2), (-28, -22), (-8, 0), (24, -16), (54, -22), (-46, 28)):
                c.solid(ellipse(right + a, mid + b, 8, 7), "#d98a4a", depth=3, width=1.8, edge="#8a4a1a")
            tone = "#3f9a5a"
        elif part == "calcium":                             # parathyroids on the back of the thyroid
            for s in (-1, 1):
                wing = [(right + s * a, mid + b) for a, b in ((8, 4), (24, -54), (54, -72), (78, -26), (70, 40), (38, 62), (12, 30))]
                c.solid(smooth(wing, True), "#e6b0ac", depth=16, shadow=3, width=3, edge="#8a4a4a")
                for b in (-30, 26):
                    c.solid(ellipse(right + s * 46, mid + b, 15, 12), "#e8b83a", depth=6, width=2.4, edge="#7a5a0a")
            tone = "#a0527a"
        elif part == "gland":                               # thyroid
            for s in (-1, 1):
                wing = [(right + s * a, mid + b) for a, b in ((8, 4), (24, -54), (54, -72), (78, -26), (70, 40), (38, 62), (12, 30))]
                c.solid(smooth(wing, True), "#c8504a", depth=18, shadow=3, width=3, edge="#6a1a1a")
            c.solid(rounded(right - 20, mid - 8, right + 20, mid + 26, 10), "#c8504a", depth=8, width=2.4, edge="#6a1a1a")
            tone = "#e08a2a"
        else:                                               # adrenal gland cut open, on a kidney
            c.solid(smooth([(right - 58, mid + 128), (right - 66, mid + 74), (right - 6, mid + 40), (right + 66, mid + 74), (right + 60, mid + 128)], True), "#a5443a", depth=18, shadow=3, width=3, edge="#5a1a14")
            c.solid(smooth([(right - 70, mid + 52), (right - 52, mid - 14), (right + 2, mid - 52), (right + 56, mid - 10), (right + 72, mid + 52), (right, mid + 34)], True), "#f2cc6a", depth=12, shadow=3, width=3, edge="#8a6410")
            c.solid(smooth([(right - 40, mid + 26), (right - 28, mid - 4), (right + 2, mid - 24), (right + 32, mid - 2), (right + 42, mid + 26), (right, mid + 14)], True), "#c8503a", depth=7, width=2.4, edge="#6a1a10")
            tone = "#c03a7a"
        if part == "nerve":
            c.arrow([(right + 2, mid - 62), (right + 2, mid - 104)], 8, INK, 24)
            _dots(c, [(right - 44, mid - 122), (right - 14, mid - 130), (right + 16, mid - 122), (right + 46, mid - 130)], tone, 10)
        else:
            c.arrow([(right, mid + 78), (right, mid + 122)], 8, INK, 24)
            _dots(c, [(right - 44, mid + 146), (right - 14, mid + 154), (right + 16, mid + 146), (right + 46, mid + 154)], tone, 10)
    _letters(c, corners)
    return c.save(spec.asset_id)
