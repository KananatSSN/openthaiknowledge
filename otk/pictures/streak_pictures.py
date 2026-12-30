"""A chick at the streak stage, marked fish, survival, logistic growth and salt licks.

Drawn with the illustration kit from ``otk.sets._support.streak_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.streak_diagrams import CATCHES, LICKS, LOGISTIC, SURVIVAL

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q71: a chick embryo cut across at the streak ----------------------------------------
def make_primitive_streak(spec) -> Path:
    c = Canvas(1200, 680)
    blue, red, gold = "#8ab8e6", "#e8705a", "#f2cc52"
    c.solid([(50, 440), (170, 432), (330, 520), (600, 548), (870, 520), (1030, 432), (1150, 440), (1150, 640), (50, 640)], "#fbe8a0", depth=8, shadow=0, width=3, edge="#a5842a")
    for k in range(60):
        x, y = 74 + (k * 173) % 1050, 566 + (k * 37) % 62
        c.solid(ellipse(x, y, 11, 9), "#f8d86a", depth=3, width=1.6, edge="#c09a2a")

    def sheet(path, tall, tone, step):
        """A row of block-shaped cells along ``path``."""
        run, last = 0.0, path[0]
        for q in path[1:]:
            run += math.hypot(q[0] - last[0], q[1] - last[1])
            if run >= step:
                a = math.degrees(math.atan2(q[1] - last[1], q[0] - last[0]))
                c.solid(place(rounded(-step / 2 + 1, -tall / 2, step / 2 - 1, tall / 2, 5), *q, a), tone, depth=4, width=2.2, edge=_dark(tone))
                c.solid(ellipse(*q, 5, 6), mix(tone, "#1c2430", 0.55), depth=0, width=0.8)
                run = 0.0
            last = q
    dense = lambda pts: [((1 - t) * p[0] + t * q[0], (1 - t) * p[1] + t * q[1]) for p, q in zip(pts, pts[1:]) for t in (0, 0.25, 0.5, 0.75)]
    sheet(dense(smooth([(70, 400), (260, 450), (440, 476), (600, 486), (760, 476), (940, 450), (1130, 400)])), 24, gold, 34)
    for s in (-1, 1):
        for k in range(24):
            r = 40 + 14.6 * k
            c.solid(blob(600 + s * r, 356 + 30 * math.sin(k * 2.1) + 0.05 * r, 17, 13, 0.16, k + 3), red, depth=5, shadow=1, width=2.2, edge="#6a1f14")
    for a, b in ((-22, 316), (20, 322), (0, 350), (-34, 356), (32, 360), (-4, 386), (-12, 420), (18, 412)):
        c.solid(blob(600 + a, b, 17, 14, 0.16, abs(a) + 2), red, depth=5, shadow=1, width=2.2, edge="#6a1f14")
    sheet(dense(smooth([(70, 288), (260, 262), (430, 232), (530, 206), (572, 222), (590, 276)])), 58, blue, 21)
    sheet(dense(smooth([(1130, 288), (940, 262), (770, 232), (670, 206), (628, 222), (610, 276)])), 58, blue, 21)
    for s in (-1, 1):
        c.arrow([(600 + s * 128, 138), (600 + s * 44, 138), (600 + s * 18, 196)], 7, INK, 24)
    tips = {"groove": ((600, 262), (600, 70)), "middle": ((816, 372), (1110, 180)), "top": ((262, 262), (140, 110)), "floor": ((330, 462), (150, 560))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q72: marked fish caught again ------------------------------------------------------------
def make_mark_and_recapture(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef7fb")
    for part, (px, py) in zip(spec.parts, corners):
        marked, caught, again = CATCHES[part]
        c.text(px + 326, py + 40, f"marked first: {marked}", 28)
        hoop = ellipse(px + 318, py + 104, 226, 27)
        net = smooth([(px + 92, py + 104), (px + 118, py + 256), (px + 208, py + 362), (px + 318, py + 374), (px + 428, py + 362), (px + 518, py + 256), (px + 544, py + 104)])
        c.solid([*net, *smooth([(px + 544, py + 104), (px + 440, py + 127), (px + 318, py + 131), (px + 196, py + 127), (px + 92, py + 104)])[1:-1]], "#d9ecf4", depth=8, shadow=4, width=3, edge="#6a8a9a")
        for k in range(1, 14):
            x = 92 + 452 * k / 14
            low = 362 - 200 * abs((x - 318) / 226) ** 3
            c.line(smooth([(px + x, py + 128), (px + 318 + (x - 318) * 0.94, py + (128 + low) / 2), (px + 318 + (x - 318) * 0.82, py + low)]), 1.3, "#a8c4d0")
        c.line([*hoop, hoop[0]], 9, "#8a5a2a")
        spots = [(174, 174), (296, 168), (418, 172), (490, 224), (228, 232), (350, 228), (290, 288), (418, 284), (176, 288) if caught > 9 else (232, 338), (346, 338)]
        for k, (a, b) in enumerate(spots[:caught]):
            s = 1 if k % 2 else -1
            x, y = px + a, py + b
            tone = "#8aa8c4"
            c.solid([(x - s * 30, y), (x - s * 52, y - 17), (x - s * 46, y), (x - s * 52, y + 17)], tone, depth=4, width=2.4, edge="#2a4460")
            c.solid(smooth([(x + s * 42, y), (x + s * 14, y - 20), (x - s * 32, y - 5), (x - s * 32, y + 5), (x + s * 14, y + 20)], True), tone, depth=10, shadow=1, width=2.6, edge="#2a4460")
            c.solid(ellipse(x + s * 26, y - 4, 4, 4), INK, depth=0, width=0.8)
            if k in {2: (1, 6), 3: (1, 5, 6), 4: (1, 3, 6, 8)}[again]:
                c.solid(ellipse(x - s * 2, y, 9.6, 9.6), "#e03a3a", depth=3, width=2.2, edge="#6a0f14")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q73: survival curves -----------------------------------------------------------------------------
def make_three_survival_curves(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfcfd")
    for part, (px, py) in zip(spec.parts, corners):
        left, right, base = px + 142, px + 548, py + 326
        y = lambda n: base - 84 * math.log10(max(n, 1))
        x = lambda share: left + (right - left - 16) * share
        for n in (1, 10, 100, 1000):
            c.line([(left, y(n)), (right, y(n))], 1.8, "#dde4ea")
            c.text(px + 104, y(n), str(n), 23)
        for share, name in ((0, "0"), (0.5, "50"), (1, "100")):
            c.line([(x(share), base), (x(share), base + 9)], 3, INK)
            c.text(x(share), base + 30, name, 23)
        a, b, d = SURVIVAL[part]
        marks = [(0, 1000), (0.25, a), (0.5, b), (0.75, d), (1, 1)]
        if part == "steady":
            pts = [(x(0), y(1000)), (x(1), y(1))]
        elif part == "early":
            pts = smooth([(x(0), y(1000)), (x(0.035), y(160)), (x(0.1), y(32)), (x(0.25), y(a)), (x(0.5), y(b)), (x(0.75), y(d)), (x(1), y(1))])
        elif part == "stage":
            pts = smooth([(x(0), y(1000)), (x(0.25), y(a)), (x(0.38), y(760)), (x(0.45), y(160)), (x(0.52), y(b)), (x(0.75), y(d)), (x(0.88), y(34)), (x(0.96), y(8)), (x(1), y(1))])
        else:
            pts = smooth([(x(s), y(n)) for s, n in marks[:4]] + [(x(0.88), y(220)), (x(0.96), y(20)), (x(1), y(1))])
        c.line(pts, 6.4, "#2a7ab8")
        c.arrow([(left, base + 2), (left, py + 44)], 4, INK, 16)
        c.line([(left - 2, base), (right, base)], 4, INK)
    c.text(230, 857, "up: living of 1000 born", 25)
    c.text(850, 857, "across: age (% of longest life)", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q74: places on a logistic curve --------------------------------------------------------------------
def make_logistic_places(spec) -> Path:
    c = Canvas(1200, 780)
    left, base, top = 150, 650, 170
    size = lambda t: 100 / (1 + math.exp(-(t - 45) / 9.5))
    x, y = (lambda t: left + 9.6 * t), (lambda n: base - (base - top) * n / 100)
    pts = [(x(t / 2), y(size(t / 2))) for t in range(0, 201)]
    c.solid([(left, base), *pts, (x(100), base)], "#dcefe0", depth=0, width=1, edge="#dcefe0")
    for k in range(38):
        c.line([(left + 26 * k, y(100)), (left + 26 * k + 14, y(100))], 4, "#c0502a")
    for k in range(26):
        if left + 26 * k < x(45) - 6:
            c.line([(left + 26 * k, y(50)), (left + 26 * k + 14, y(50))], 3, "#8a96a2")
    c.line(pts, 8, "#2f8a5a")
    c.arrow([(left, base + 3), (left, 78)], 5, INK, 21)
    c.arrow([(left - 3, base), (1150, base)], 5, INK, 21)
    c.text(96, y(100), "K", 34, "#c0502a")
    c.text(90, y(50), "K/2", 30, "#5a6672")
    c.text(290, 50, "number of animals", 28)
    c.text(1090, 694, "time", 28)
    c.text(960, y(100) - 34, "carrying capacity", 26, "#c0502a")
    when = lambda n: 45 - 9.5 * math.log(100 / min(n, 99.4) - 1)
    tips = {"start": (470 - 170, 470), "half": (760, 440), "slowing": (880, 330), "full": (1100, 330)}
    for k, part in enumerate(spec.parts):
        t = when(LOGISTIC[part])
        c.label((x(t), y(size(t))), tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q75: a herd before and after a change -------------------------------------------------------------------
def make_salt_lick_changes(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fafbf7")
    for part, (px, py) in zip(spec.parts, corners):
        before, after, low = LICKS[part]
        left, right, base = px + 118, px + 550, py + 346
        y = lambda n: base - 1.62 * n
        x = lambda t: left + (right - left - 14) * t / 100
        for n in (50, 100, 150):
            c.line([(left, y(n)), (right, y(n))], 1.6, "#e2e6de")
            c.text(px + 88, y(n), str(n), 23)
        change = 40
        for k in range(17):
            t = 6 * k
            n = before if t < change else after
            c.line([(x(t), y(n)), (x(min(t + 3.4, 100)), y(n))], 4.4, "#c0502a")
        wave = lambda t: 3 * math.sin(t * 0.72) + 1.6 * math.sin(t * 1.7)
        pts = []
        for t in range(0, 101):
            gone = max(t - change, 0)
            if part == "storm":
                n = 100 if t < change else 100 / (1 + (100 / low - 1) * math.exp(-max(gone - 1, 0) / 8.5))
            else:
                n = after + (before - after) * math.exp(-gone / 13) if t >= change else before
            pts.append((x(t), y(n + (wave(t) if not (part == "storm" and 0 < gone < 14) else 0))))
        c.line(pts, 6, "#3a6ab0")
        if part != "same":
            c.arrow([(x(change), py + 42), (x(change), py + 78)], 7, INK, 20)
        c.arrow([(left, base + 2), (left, py + 40)], 4, INK, 16)
        c.line([(left - 2, base), (right, base)], 4, INK)
    c.line([(52, 857), (106, 857)], 7, "#3a6ab0")
    c.text(210, 857, "animals alive", 25)
    for x0 in (374, 398, 422):
        c.line([(x0, 857), (x0 + 13, 857)], 5, "#c0502a")
    c.text(566, 857, "carrying capacity", 25)
    c.arrow([(738, 838), (738, 876)], 7, INK, 20)
    c.text(824, 857, "a change", 25)
    c.text(1040, 857, "across: time", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
