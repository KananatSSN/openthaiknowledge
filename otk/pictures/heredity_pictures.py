"""Children's traits, chromosomes 21, rabbits' coats, a family tree and crosses of peas.

Drawn with the illustration kit from ``otk.sets._support.heredity_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


# ---- Q23: hair and blood group ----------------------------------------------
def make_child_traits(spec) -> Path:
    from otk.sets._support.heredity_diagrams import CHILDREN
    c = Canvas(1200, 885)
    corners = _panels(c)

    def antigen(x, y, kind, angle):
        if kind == "A":
            c.solid(place([(-11, 9), (11, 9), (0, -13)], x, y, angle), "#3f7fc4", depth=5, width=2)
        else:
            c.solid(ellipse(x, y, 10, 10), "#e8b93a", depth=6, width=2)
    for part, (px, py) in zip(spec.parts, corners):
        hair, group = CHILDREN[part]
        for k in range(9):                                 # a lock of hair
            x0, line = px + 118 + 14 * k, []
            for j in range(91):
                t = j / 90
                y = py + 62 + 268 * t
                if hair == "straight":
                    x = x0 + 5 * math.sin(2 * t)
                elif hair == "wavy":
                    x = x0 + 17 * t ** 0.4 * math.sin(11 * t)
                else:
                    x, y = x0 + 21 * math.sin(34 * t), y + 11 * math.cos(34 * t)
                line.append((x, y))
            c.line(line, 8.5, "#2a1a12")
            c.tube(line, 6, "#6a4128" if k % 2 else "#54331f", depth=3)
        c.solid(rounded(px + 100, py + 44, px + 248, py + 76, 12), "#d9543f", depth=10, shadow=4, width=2.6)
        cx, cy = px + 408, py + 198                        # a red blood cell
        c.solid(ellipse(cx, cy, 98, 98), "#d9483c", depth=30, shadow=6, width=3.2)
        c.shape(ellipse(cx, cy, 50, 50), "#b93329", depth=26, light=0.1, shade=0.3)
        kinds = [k for k in "AB" if k in group]
        for k in range(12 if kinds else 0):
            a = 30 * k
            r = math.radians(a)
            antigen(cx + 113 * math.sin(r), cy - 113 * math.cos(r), kinds[k % len(kinds)], a)
    c.solid([(352, 868), (376, 868), (364, 843)], "#3f7fc4", depth=5, width=2)
    c.text(468, 857, "A antigen", 26)
    c.solid(ellipse(684, 857, 11, 11), "#e8b93a", depth=6, width=2)
    c.text(788, 857, "B antigen", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q24: chromosomes 21 ----------------------------------------------------
_OWN = {"m1": ("#d9543f", (0.3,)), "m2": ("#e8a03a", (0.55, 0.75)), "f1": ("#3f7fc4", (0.45,)), "f2": ("#3f9a8a", (0.25, 0.8))}


def _small(c: Canvas, x: float, y: float, kind: str, size: float = 1.0) -> None:
    colour, bands = _OWN[kind]
    w, top, low = 21 * size, 40 * size, 106 * size
    c.solid(rounded(x - w, y - top, x + w, y - 5 * size, w), colour, depth=14 * size, shadow=4, width=2.8)
    c.solid(rounded(x - w, y + 5 * size, x + w, y + low, w), colour, depth=14 * size, shadow=4, width=2.8)
    c.solid(ellipse(x, y, 13 * size, 9 * size), colour, depth=5, width=2.4)
    for share in bands:
        at = y + 14 * size + share * 78 * size
        c.shape(rounded(x - w + 3, at - 6 * size, x + w - 3, at + 6 * size, 3), mix(colour, "#1c2430", 0.55), depth=4)


def make_trisomy_sets(spec) -> Path:
    from otk.sets._support.heredity_diagrams import SETS_OF_21
    c = Canvas(1200, 965)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        c.solid(ellipse(px + 306, py + 198, 216, 164), "#f4eefb", depth=20, shadow=5, width=4, edge="#8f7ab8")
        kinds = SETS_OF_21[part]
        for k, kind in enumerate(kinds):
            _small(c, px + 306 + 98 * (k - (len(kinds) - 1) / 2), py + 168, kind)
    for x, words, kinds in ((190, "mother's pair", ("m1", "m2")), (760, "father's pair", ("f1", "f2"))):
        for k, kind in enumerate(kinds):
            _small(c, x + 48 * k, 868, kind, 0.62)
        c.text(x + 178, 888, words, 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q25: rabbits -----------------------------------------------------------
def make_rabbit_coats(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef5e6")
    coats = {"agouti": ("#a5713f", "#a5713f", "#4a2d18"), "chinchilla": ("#aab2ba", "#aab2ba", "#4a525a"),
             "himalayan": ("#fbf8f2", "#3a302c", "#7a6f66"), "albino": ("#fdfcfa", "#fdfcfa", "#8a827a")}
    for part, (px, py) in zip(spec.parts, corners):
        body, tips, edge = coats[part]
        x, y = px + 300, py + 214

        def fur(points, colour, depth=30, shadow=0):
            c.solid(points, colour, depth=depth, shadow=shadow, width=3, edge=edge)
        c.shape(ellipse(x, py + 338, 210, 22), "#c9dcae", depth=0)
        fur(ellipse(x + 182, y + 48, 31, 29), "#ffffff" if part != "himalayan" else tips, 16)
        fur(ellipse(x + 118, y + 114, 70, 19), tips, 10)
        fur(smooth([(x - 90, y + 6), (x - 20, y - 44), (x + 92, y - 48), (x + 176, y + 18), (x + 176, y + 92), (x + 96, y + 124), (x - 40, y + 118), (x - 104, y + 78)], True), body, 52, 6)
        c.line(smooth([(x + 44, y + 92), (x + 52, y + 32), (x + 104, y + 8), (x + 150, y + 36)]), 3.4, edge, 0.55)
        for dx in (-74, -36):
            fur(smooth([(x + dx - 15, y + 70), (x + dx + 15, y + 70), (x + dx + 15, y + 108), (x + dx + 4, y + 128), (x + dx - 30, y + 126), (x + dx - 18, y + 106)], True), tips, 11)
        for dx, turn in ((-108, 8), (-152, -12)):          # ears
            fur(place(smooth([(0, 0), (-20, -52), (-13, -116), (5, -128), (18, -108), (20, -48)], True), x + dx, y - 62, turn), tips, 14)
            c.shape(place(smooth([(0, -14), (-9, -54), (-5, -100), (4, -108), (10, -92), (10, -48)], True), x + dx, y - 62, turn), "#eeb4ae" if part != "himalayan" else "#6a5450", depth=6)
        fur(smooth([(x - 176, y - 12), (x - 166, y - 64), (x - 118, y - 84), (x - 74, y - 58), (x - 66, y - 8), (x - 96, y + 32), (x - 150, y + 32)], True), body, 30, 4)
        if part == "himalayan":
            c.shape(smooth([(x - 178, y - 10), (x - 160, y - 34), (x - 138, y - 14), (x - 144, y + 26), (x - 164, y + 24)], True), tips, depth=12)
        eye = "#c23a4a" if part in ("albino", "himalayan") else "#2a1c14"
        c.solid(ellipse(x - 126, y - 36, 10, 11), eye, depth=6, width=2, edge="#2a1c14" if part not in ("albino", "himalayan") else "#7a1f2a")
        c.shape(ellipse(x - 129, y - 40, 3, 3), "#ffffff", depth=0)
        c.solid(ellipse(x - 175, y - 6, 8, 6), "#e59a94" if part != "himalayan" else "#1f1815", depth=4, width=1.6)
        for dy in (-3, 5, 13):
            c.line([(x - 156, y + 4 + dy * 0.4), (x - 112, y + dy)], 1.6, mix(edge, "#ffffff", 0.35))
        if part in ("agouti", "chinchilla"):               # banded hairs
            for k in range(150):
                u, v = (k * 0.618) % 1, (k * 0.414 + 0.13) % 1
                hx, hy = x - 72 + 224 * u, y - 24 + 116 * v
                if ((hx - x - 36) / 128) ** 2 + ((hy - y - 38) / 74) ** 2 < 1:
                    c.line([(hx, hy), (hx + 11, hy + 4)], 2.4, "#5a371d" if part == "agouti" else "#5f6870", 0.75)
                    c.line([(hx + 11, hy + 4), (hx + 16, hy + 6)], 2.4, "#e3b67a" if part == "agouti" else "#eef1f4", 0.9)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q26: a family with haemophilia -----------------------------------------
def make_carrier_tree(spec) -> Path:
    c = Canvas(1200, 830)
    c.solid(rounded(12, 12, 1188, 818, 30), "#f8fafc", depth=0, width=2.2, edge="#c3ced9")
    s, line = 40, "#4a5663"
    people = {"I1": ("f", 0, 430, 130), "I2": ("m", 0, 640, 130),
              "wife": ("f", 0, 170, 390), "affected": ("m", 1, 350, 390), "clear_male": ("m", 0, 535, 390), "ill2": ("m", 1, 720, 390), "maybe_carrier": ("f", 0, 905, 390),
              "sure_carrier": ("f", 0, 170, 660), "boy": ("m", 0, 350, 660)}

    def link(*points):
        c.line(list(points), 5, line)
    link((430, 130), (640, 130))
    link((535, 130), (535, 262))
    link((350, 262), (905, 262))
    for x in (350, 535, 720, 905):
        link((x, 262), (x, 390))
    link((170, 390), (350, 390))
    link((260, 390), (260, 530))
    link((170, 530), (350, 530))
    for x in (170, 350):
        link((x, 530), (x, 660))
    for sex, ill, x, y in people.values():
        shape = rounded(x - s, y - s, x + s, y + s, 5) if sex == "m" else ellipse(x, y, s + 3, s + 3)
        c.solid(shape, "#4a4f58" if ill else "#ffffff", depth=12 if ill else 7, shadow=4, width=4, edge="#26323f")
    for i, part in enumerate(spec.parts):
        _, _, x, y = people[part]
        c.badge(x + 66, y + 58, str(i + 1))
    for y, words in ((130, "I"), (390, "II"), (660, "III")):
        c.text(62, y, words, 32, "#4a5a69")
    for k, (sex, ill, words) in enumerate((("f", 0, "female"), ("m", 0, "male"), ("m", 1, "haemophilia"))):
        x, y = 640 + (0, 170, 0)[k], (610, 610, 690)[k]
        shape = rounded(x - 20, y - 20, x + 20, y + 20, 3) if sex == "m" else ellipse(x, y, 21, 21)
        c.solid(shape, "#4a4f58" if ill else "#ffffff", depth=6, width=3, edge="#26323f")
        c.text(x + {"female": 80, "male": 66, "haemophilia": 116}[words], y, words, 26)
    return c.save(spec.asset_id)


# ---- Q27: crosses of peas ---------------------------------------------------
def _pea(c: Canvas, x: float, y: float, r: float, round_seed: int, yellow: int) -> None:
    colour, edge = ("#f0cf4a", "#8a6a10") if yellow else ("#7fb552", "#3a6420")
    if round_seed:
        c.solid(ellipse(x, y, r, r), colour, depth=r * 0.75, shadow=2.5, width=2.2, edge=edge)
        return
    points = [(x + r * (1 + 0.075 * math.cos(9 * a + 0.6)) * math.cos(a), y + r * (1 + 0.075 * math.cos(9 * a + 0.6)) * math.sin(a)) for a in (math.tau * k / 60 for k in range(60))]
    c.solid(points, colour, depth=r * 0.4, shadow=2.5, width=2.2, edge=edge)
    for k in range(3):
        a = 2.1 * k + 0.4
        c.line(smooth([(x + r * 0.7 * math.cos(a), y + r * 0.7 * math.sin(a)), (x + r * 0.2 * math.cos(a + 0.9), y + r * 0.2 * math.sin(a + 0.9)), (x + r * 0.55 * math.cos(a + 2), y + r * 0.55 * math.sin(a + 2))]),
               r * 0.11, edge, 0.75)


def make_pea_crosses(spec) -> Path:
    from otk.sets._support.heredity_diagrams import PEA_CROSSES
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        parents, first, later = PEA_CROSSES[part]
        cx = px + 316
        for row, pair in ((58, parents), (166, first)):
            xs = (cx - 62, cx + 62) if len(pair) == 2 else (cx,)
            for x, seed in zip(xs, pair):
                _pea(c, x, py + row, 30, *seed)
            if len(pair) == 2:
                c.text(cx, py + row, "×", 38)
        c.text(px + 122, py + 70, "P", 28, "#4a5a69")
        c.text(px + 122, py + 166, "F₁", 28, "#4a5a69")
        c.text(px + 58, py + 306, "F₂" if part != "test_cross" else "", 28, "#4a5a69")
        for low in (90, 198):
            c.arrow([(cx, py + low), (cx, py + low + 42)], 6, INK, 20)
        seeds = [seed for seed, count in later.items() for _ in range(count)]
        wide = 8 if len(seeds) > 4 else 4
        gap = 50 if wide == 8 else 78
        r = 21 if wide == 8 else 29
        for k, seed in enumerate(seeds):
            row, col = divmod(k, wide)
            count = min(wide, len(seeds) - row * wide)
            y = py + (282 + 54 * row if len(seeds) > 4 else 306)
            _pea(c, cx + gap * (col - (count - 1) / 2), y, r, *seed)
    _letters(c, corners)
    return c.save(spec.asset_id)


