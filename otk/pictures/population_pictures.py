"""Couples, bacteria that meet plastic, pairs of limbs, a flock, barriers between species, genotypes.

Drawn with the illustration kit from ``otk.sets._support.population_diagrams``. Every
picture is original and schematic.
"""

from __future__ import annotations

from pathlib import Path
from random import Random

from .evolution_pictures import BONES, _bone
from .illustration import INK, LEADER, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


# ---- Q31: couples with and without hair -------------------------------------

def _portrait(c: Canvas, x: float, y: float, woman: bool, bald: bool) -> None:
    skin, hair = "#e9b48c", "#4a3226"
    edge = mix(skin, "#5a2f16", 0.5)
    shirt = "#c86a86" if woman else "#4f7fb5"
    if woman:                                              # long hair behind the head and shoulders
        c.solid(smooth([(x, y - (62 if bald else 84)), (x + 58, y - 52), (x + 70, y + 20), (x + 74, y + 92), (x + 44, y + 104),
                        (x - 44, y + 104), (x - 74, y + 92), (x - 70, y + 20), (x - 58, y - 52)], True), hair, depth=22, shadow=4)
    c.solid(smooth([(x - 104, y + 158), (x - 92, y + 104), (x - 40, y + 82), (x, y + 92), (x + 40, y + 82), (x + 92, y + 104),
                    (x + 104, y + 158)]) + [(x - 104, y + 158)], shirt, depth=22, shadow=4)
    c.solid(rounded(x - 21, y + 40, x + 21, y + 98, 16), mix(skin, "#8a4a20", 0.12), depth=10, width=0.1)
    for side in (-1, 1):
        c.solid(ellipse(x + 55 * side, y + 4, 11, 17), skin, depth=8, edge=edge)
    c.solid(smooth([(x, y - 72), (x + 42, y - 56), (x + 55, y - 8), (x + 44, y + 38), (x, y + 64), (x - 44, y + 38), (x - 55, y - 8),
                    (x - 42, y - 56)], True), skin, depth=30, edge=edge)
    if not bald:
        if woman:
            top = [(x - 60, y + 6), (x - 62, y - 46), (x - 24, y - 84), (x + 26, y - 84), (x + 62, y - 46), (x + 60, y + 6), (x + 44, y - 26),
                   (x + 8, y - 48), (x - 30, y - 36), (x - 48, y - 18)]
        else:
            top = [(x - 58, y - 4), (x - 62, y - 46), (x - 28, y - 86), (x + 30, y - 86), (x + 62, y - 46), (x + 58, y - 4), (x + 46, y - 34),
                   (x + 20, y - 46), (x - 14, y - 40), (x - 46, y - 34)]
        c.solid(smooth(top, True), hair, depth=18)
    else:
        for side in (-1, 1):                               # hair left only above the ears
            c.solid(smooth([(x + side * 50, y + 6), (x + side * 62, y - 8), (x + side * 60, y - 36), (x + side * 50, y - 44), (x + side * 46, y - 20)],
                           True), hair, depth=8, width=1.6)
        c.shape(ellipse(x - 14, y - 50, 19, 9, -14), "#ffffff", depth=6, alpha=0.5)
    for side in (-1, 1):
        c.shape(ellipse(x + 20 * side, y - 4, 5.5, 6.5), "#2a1c14", depth=0)
        c.line(smooth([(x + 10 * side, y - 19), (x + 21 * side, y - 24), (x + 32 * side, y - 18)]), 3.6, hair)
    c.line(smooth([(x - 2, y + 2), (x + 5, y + 17), (x - 3, y + 20)]), 2.6, edge)
    c.line(smooth([(x - 17, y + 34), (x, y + 41), (x + 17, y + 34)]), 4, "#a8473f")


def make_bald_couples(spec) -> Path:
    from otk.sets._support.population_diagrams import COUPLES
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        father, mother = COUPLES[part]
        _portrait(c, px + 180, py + 176, False, father)
        _portrait(c, px + 424, py + 176, True, mother)
        for x, words in ((180, "♂"), (424, "♀")):
            c.text(px + x, py + 362, words, 34)
        c.line([(px + 286, py + 176), (px + 318, py + 176)], 5, "#8b98a6")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q35: bacteria that meet plastic ----------------------------------------

def _bottle(c: Canvas, x: float, y: float) -> None:
    c.solid(smooth([(x - 12, y - 34), (x - 13, y - 22), (x - 26, y - 6), (x - 25, y + 29), (x + 25, y + 29), (x + 26, y - 6), (x + 13, y - 22),
                    (x + 12, y - 34)], True), "#bfe3f2", depth=16, shadow=3, edge="#5c93ad", width=2.4)
    c.solid(rounded(x - 13, y - 48, x + 13, y - 34, 4), "#3f78c4", depth=6, width=1.8)
    c.solid(rounded(x - 25, y - 3, x + 25, y + 18, 3), "#ffffff", depth=3, width=1.6, edge="#5c93ad")
    c.text(x, y + 7.5, "PET", 17)


def _cell(c: Canvas, x: float, y: float, kind: str) -> None:
    box = rounded(x - 33, y - 14, x + 33, y + 14, 14)
    if kind == "dead":
        c.solid(box, "#eef1f4", depth=0, edge="#a7b2bd", width=2)
        for a in (45, 135):
            c.line(place([(-9, 0), (9, 0)], x, y, a), 3, "#a7b2bd")
        return
    c.solid(box, "#57b05f" if kind == "digests" else "#c79a62", depth=14, shadow=2, width=2)


def make_pet_bacteria(spec) -> Path:
    from otk.sets._support.population_diagrams import PET_STORIES
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        for k, (able, unable, dead) in enumerate(PET_STORIES[part]):
            x = px + 102 + 186 * k
            c.solid(rounded(x - 80, py + 124, x + 80, py + 370, 20), "#fffaf0", depth=0, edge="#d6c39c", width=2.2)
            kinds = ["digests"] * able + ["cannot"] * unable + ["dead"] * dead
            order = Random(35).sample(range(10), 10)
            for slot, kind in zip(order, kinds):
                _cell(c, x - 38 + 76 * (slot % 2), py + 155 + 46 * (slot // 2), kind)
        for k in (0, 1):
            x = px + 195 + 186 * k
            c.arrow([(x - 30, py + 104), (x + 30, py + 104)], 7, LEADER, 26)
        if part != "no_plastic":
            _bottle(c, px + 195, py + 52)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q37: pairs of limbs ----------------------------------------------------

def _arm(c: Canvas, x: float, y: float, ape: bool) -> None:
    skin = "#6b5144" if ape else "#f2c9a8"
    long = 1.0 if ape else 0.95
    wide = 1.1 if ape else 1.0

    def at(points):
        return [(x + a * wide, y + 160 - (160 - b) * long) for a, b in points]
    edge = mix(skin, "#2a160a", 0.45)
    for a, low in ((-27, 140), (-9, 152), (9, 154), (27, 144)):      # four fingers and a thumb behind the palm
        c.solid(at(rounded(a - 9.5, 84, a + 9.5, low, 9)), skin, depth=9, shadow=2, edge=edge)
    c.solid(at(place(rounded(-4, -10, 56, 10, 10), 28, 86, -24)), skin, depth=9, shadow=2, edge=edge)
    c.solid(at(smooth([(-32, -150), (32, -150), (36, -40), (28, 40), (38, 70), (37, 98), (20, 106), (-20, 106), (-37, 98), (-38, 70), (-28, 40),
                       (-36, -40)], True)), skin, depth=24, shadow=4, edge=edge)

    def bone(a, b, width, name):
        (ax, ay), (bx, by) = at([a, b])
        _bone(c, (ax, ay), (bx, by), width, BONES[name])
    bone((0, -138), (0, -46), 17, "upper")
    bone((-11, -32), (-11, 44), 11, "ulna")
    bone((11, -32), (11, 44), 11, "radius")
    for a, b in ((-16, 58), (0, 57), (16, 59), (-9, 70), (9, 71)):
        c.solid(ellipse(*at([(a, b)])[0], 8.5, 7), BONES["wrist"], depth=6, width=1.4)
    for k, a in enumerate((-24, -8, 8, 24)):
        bone((a * 0.8, 80), (a * 1.08, 103), 7, "digits")
        bone((a * 1.1, 108), (a * 1.12, 132 + (8 if k in (1, 2) else 0)), 6, "digits")
    bone((30, 84), (48, 76), 7, "digits")
    bone((53, 74), (71, 66), 6, "digits")


def _bat_wing(c: Canvas, x: float, y: float) -> None:
    shoulder, elbow, wrist = (x - 104, y + 72), (x - 72, y - 16), (x + 4, y - 84)
    tips = [(x + 122, y - 66), (x + 112, y + 30), (x + 50, y + 96), (x - 24, y + 122)]
    edge = [shoulder, elbow, wrist]
    for a, b in zip(tips, tips[1:]):
        edge += [a, ((a[0] + b[0]) / 2 - 13, (a[1] + b[1]) / 2 - 14)]
    edge += [tips[-1], (x - 72, y + 96)]
    c.solid(edge, "#a98a94", depth=20, shadow=5, edge="#5c414b", width=2.6, alpha=0.95)
    for tip in tips:
        mid = ((wrist[0] + tip[0]) / 2 + 5, (wrist[1] + tip[1]) / 2 - 4)
        _bone(c, wrist, mid, 6, BONES["digits"])
        _bone(c, mid, tip, 5, BONES["digits"])
    _bone(c, wrist, (wrist[0] - 6, wrist[1] - 34), 6, BONES["digits"])
    _bone(c, shoulder, elbow, 14, BONES["upper"])
    _bone(c, elbow, wrist, 10, BONES["radius"])
    _bone(c, (elbow[0] + 12, elbow[1] + 4), (elbow[0] + 48, elbow[1] - 26), 6, BONES["ulna"])
    c.solid(ellipse(*wrist, 9, 8), BONES["wrist"], depth=6, width=1.4)


def _bird_wing(c: Canvas, x: float, y: float) -> None:
    shoulder, elbow, wrist, tip = (x - 104, y + 26), (x - 58, y - 44), (x + 22, y - 74), (x + 96, y - 60)
    for k in range(13):
        s = k / 12
        bx, by = (elbow[0] + (tip[0] - elbow[0]) * s, elbow[1] + (tip[1] - elbow[1]) * s - 16 * s * (1 - s))
        long = 112 - 22 * s
        c.solid(place(smooth([(0, -11), (long * 0.7, -13), (long, 0), (long * 0.7, 13), (0, 11)], True), bx, by, 104 - 58 * s),
                "#9fb6cc" if k % 2 else "#b7c9da", depth=10, width=1.6, edge="#5f7488")
    c.solid(smooth([(x - 118, y + 34), (x - 70, y - 62), (x + 20, y - 96), (x + 106, y - 74), (x + 104, y - 44), (x + 20, y - 48), (x - 40, y - 18),
                    (x - 84, y + 48)], True), "#d3deE8", depth=16, edge="#5f7488")
    _bone(c, shoulder, elbow, 13, BONES["upper"])
    _bone(c, (elbow[0] + 5, elbow[1] - 7), (wrist[0] - 5, wrist[1] - 5), 8, BONES["radius"])
    _bone(c, (elbow[0] + 9, elbow[1] + 8), (wrist[0] - 3, wrist[1] + 8), 9, BONES["ulna"])
    c.solid(ellipse(wrist[0] + 4, wrist[1], 9, 8), BONES["wrist"], depth=6, width=1.4)
    _bone(c, (wrist[0] + 14, wrist[1]), tip, 9, BONES["digits"])


def _butterfly_wing(c: Canvas, x: float, y: float) -> None:
    root = (x - 92, y + 44)
    fore = smooth([root, (x - 40, y - 60), (x + 40, y - 122), (x + 104, y - 118), (x + 96, y - 40), (x + 48, y + 26), (x - 20, y + 44)], True)
    hind = smooth([root, (x - 10, y + 34), (x + 58, y + 40), (x + 74, y + 92), (x + 22, y + 132), (x - 44, y + 108)], True)
    for shape, colour in ((hind, "#f0b53c"), (fore, "#ee8a2e")):
        c.solid(shape, colour, depth=20, shadow=4, edge="#3a2414", width=8)
    for ends in ((-10, -78), (52, -108), (92, -92), (88, -40), (42, 14)):
        c.line(smooth([root, (x + ends[0] * 0.3 - 40, y + ends[1] * 0.45 + 6), (x + ends[0], y + ends[1])]), 3.4, "#3a2414")
    for ends in ((50, 56), (56, 96), (14, 122), (-34, 100)):
        c.line(smooth([root, (x + ends[0] * 0.3 - 42, y + ends[1] * 0.5 + 24), (x + ends[0], y + ends[1])]), 3.4, "#3a2414")
    for a, b, r in ((76, -96, 7), (86, -72, 6), (80, -48, 6), (50, 72, 6), (40, 98, 6)):
        c.shape(ellipse(x + a, y + b, r, r), "#fff6e4", depth=3)


def make_limb_pairs(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    draw = {"arm": ("Human", lambda x, y: _arm(c, x, y, False)), "ape": ("Chimpanzee", lambda x, y: _arm(c, x, y, True)),
            "bat": ("Bat", lambda x, y: _bat_wing(c, x, y)), "bird": ("Bird", lambda x, y: _bird_wing(c, x - 24, y)),
            "butterfly": ("Butterfly", lambda x, y: _butterfly_wing(c, x, y))}
    for part, (px, py) in zip(spec.parts, corners):
        for x, name in zip((px + 184, px + 424), part.split("_")):
            words, art = draw[name]
            art(x, py + 178)
            c.text(x, py + 366, words, 24)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q38: a flock of a hundred sheep ----------------------------------------

def _sheep(c: Canvas, x: float, y: float, black: bool) -> None:
    wool, face = ("#4a4a52", "#26262b") if black else ("#f7f3ea", "#d9b48e")
    edge = "#1c1c20" if black else "#8f8878"
    for dx in (-13, -5, 7, 15):
        c.line([(x + dx, y + 10), (x + dx, y + 27)], 4, "#26262b" if black else "#8a6a4a")
    for dx, dy, r in ((-14, 0, 13), (13, 0, 13), (0, -8, 14), (0, 6, 14), (-9, -7, 11), (9, -7, 11)):
        c.solid(ellipse(x + dx, y + dy, r, r), wool, depth=9, width=1.6, edge=edge)
    c.shape(ellipse(x, y, 20, 11), wool, depth=4)
    c.solid(ellipse(x - 27, y - 5, 8, 11, 18), face, depth=6, width=1.5, edge=edge)
    c.shape(ellipse(x - 29, y - 8, 1.8, 1.8), "#f7f3ea" if black else "#26262b", depth=0)


def make_sheep_flock(spec) -> Path:
    c = Canvas(1200, 560)
    c.solid(rounded(14, 14, 1186, 546, 34), "#cfe6b4", depth=0, edge="#9dbf78", width=2.4)
    black = set(Random(3800 + spec.black).sample(range(100), spec.black))
    for k in range(100):
        _sheep(c, 82 + 55 * (k % 20), 78 + 100 * (k // 20), k in black)
    return c.save(spec.asset_id)


# ---- Q39: what keeps two plants apart ---------------------------------------

LEAF, STALK = "#5f9e48", "#6f9f4a"


def _flower(c: Canvas, x: float, y: float, colour: str, opened: bool = True, size: float = 1.0) -> None:
    if opened:
        for k in range(6):
            c.solid(place(smooth([(4, -8), (40, -20), (58, 0), (40, 20), (4, 8)], True), x, y, 60 * k - 90, size), colour, depth=14 * size, width=1.8)
        c.solid(ellipse(x, y, 15 * size, 15 * size), "#f2c230", depth=8, width=1.6)
    else:
        c.solid(place(smooth([(0, -44), (17, -14), (13, 16), (-13, 16), (-17, -14)], True), x, y, 0, size), colour, depth=12 * size, width=1.8)
        c.solid(place(smooth([(-17, -4), (0, 6), (17, -4), (13, 22), (-13, 22)], True), x, y, 0, size), LEAF, depth=8, width=1.6)


def _stem(c: Canvas, x: float, top: float, low: float) -> None:
    c.tube([(x, top), (x, low)], 9, STALK, depth=5)
    for side, up in ((-1, 0.55), (1, 0.35)):
        y = low + (top - low) * up
        c.solid(smooth([(x, y), (x + side * 26, y - 24), (x + side * 56, y - 20), (x + side * 34, y + 2)], True), LEAF, depth=9, width=1.6)


def _short_tube(c: Canvas, px: float, py: float) -> None:
    x = px + 300
    c.solid(smooth([(x - 16, py + 96), (x - 15, py + 230), (x - 58, py + 280), (x - 54, py + 350), (x, py + 370), (x + 54, py + 350),
                    (x + 58, py + 280), (x + 15, py + 230), (x + 16, py + 96)], True), "#9cc77a", depth=22, shadow=4)
    c.solid(smooth([(x - 46, py + 88), (x - 30, py + 62), (x, py + 72), (x + 30, py + 62), (x + 46, py + 88), (x + 16, py + 106), (x - 16, py + 106)],
                   True), "#7fae5a", depth=14)
    c.solid(ellipse(x, py + 312, 36, 36), "#f3f7dc", depth=14)
    c.solid(ellipse(x, py + 312, 22, 25), "#fffbe8", depth=8, width=1.8)
    c.solid(ellipse(x, py + 322, 7, 7), "#c9443c", depth=4, width=1.4)
    for dx in (-26, 4, 30):
        c.solid(ellipse(x + dx, py + 58 + (4 if dx == 4 else 0), 13, 13), "#e59a2f", depth=8, width=1.8)
    c.line(smooth([(x + 4, py + 74), (x - 3, py + 110), (x + 3, py + 150)]), 8, "#e59a2f")
    c.shape(ellipse(x + 3, py + 152, 7, 7), "#b8641a", depth=3)


def _seasons(c: Canvas, px: float, py: float) -> None:
    for k, (left, right) in enumerate(((True, False), (False, True))):
        x = px + 166 + 256 * k
        c.solid(rounded(x - 118, py + 80, x + 118, py + 374, 20), "#fffaf0", depth=0, edge="#d6c39c", width=2.2)
        c.text(x, py + 48, ("Mar", "Aug")[k], 27)
        for dx, colour, opened in ((-56, "#d9648f", left), (56, "#8a6fd0", right)):
            _stem(c, x + dx, py + 200, py + 366)
            _flower(c, x + dx, py + (170 if opened else 178), colour, opened, 0.84)


def _dead_embryo(c: Canvas, px: float, py: float) -> None:
    for k, dx in enumerate((160, 418)):
        x, y = px + dx, py + 216
        c.solid(smooth([(x, y - 108), (x + 74, y - 42), (x + 78, y + 46), (x, y + 108), (x - 78, y + 46), (x - 74, y - 42)], True), "#a9713f", depth=24,
                shadow=5, width=2.6)
        c.solid(smooth([(x, y - 88), (x + 58, y - 34), (x + 62, y + 40), (x, y + 88), (x - 62, y + 40), (x - 58, y - 34)], True), "#f6ecd2", depth=14)
        if k == 0:
            c.solid(ellipse(x, y + 12, 22, 25), "#8cc46a", depth=12)
            c.tube([(x, y + 34), (x, y + 74)], 12, "#8cc46a", depth=7)
        else:
            c.solid(smooth([(x - 12, y + 4), (x + 4, y - 6), (x + 14, y + 10), (x + 2, y + 22), (x - 14, y + 20)], True), "#7a5a3a", depth=6)
            c.line([(x + 2, y + 22), (x - 5, y + 48)], 5, "#7a5a3a")
    c.arrow([(px + 256, py + 216), (px + 322, py + 216)], 9, LEADER, 32)


def _sterile(c: Canvas, px: float, py: float) -> None:
    x = px + 176
    c.tube([(x, py + 130), (x, py + 366)], 11, STALK, depth=6)
    for side, y in ((-1, 330), (1, 300), (-1, 258), (1, 232)):
        c.solid(smooth([(x, py + y), (x + side * 38, py + y - 34), (x + side * 88, py + y - 30), (x + side * 52, py + y + 4)], True), LEAF, depth=12, width=1.8)
    _flower(c, x, py + 104, "#b56ab8", True, 1.12)
    c.arrow([(px + 288, py + 212), (px + 344, py + 212)], 9, LEADER, 32)
    x = px + 460
    c.solid(smooth([(x, py + 84), (x + 46, py + 140), (x + 46, py + 280), (x, py + 344), (x - 46, py + 280), (x - 46, py + 140)], True), "#a9b86a", depth=22,
            shadow=5)
    c.solid(smooth([(x, py + 112), (x + 29, py + 152), (x + 29, py + 272), (x, py + 316), (x - 29, py + 272), (x - 29, py + 152)], True), "#f3f4dc", depth=12)
    for k in range(5):
        for side in (-1, 1):
            c.solid(ellipse(x + 11 * side, py + 158 + 28 * k, 4, 5), "#b9a98a", depth=2, width=1.2)
    c.line([(x, py + 84), (x, py + 58)], 8, STALK)


def make_species_barriers(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    draw = {"short_tube": _short_tube, "other_season": _seasons, "embryo_dies": _dead_embryo, "sterile_hybrid": _sterile}
    for part, (px, py) in zip(spec.parts, corners):
        draw[part](c, px, py)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q40: genotypes in four populations -------------------------------------

def make_genotype_bars(spec) -> Path:
    from otk.sets._support.population_diagrams import GENOTYPES
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        x0, y0 = px + 128, py + 330
        for value in (20, 40, 60):
            y = y0 - 4.0 * value
            c.line([(x0, y), (px + 548, y)], 1.8, "#cdd6de")
            c.text(x0 - 30, y, str(value), 23)
        c.text(x0 - 30, y0, "0", 23)
        c.text(x0 - 30, y0 - 282, "%", 24)
        for k, (value, name, colour) in enumerate(zip(GENOTYPES[part], ("TT", "Tt", "tt"), ("#2f7d4f", "#7fb866", "#d9b46a"))):
            x = x0 + 80 + 134 * k
            c.solid([(x - 42, y0 - 4.0 * value), (x + 42, y0 - 4.0 * value), (x + 42, y0), (x - 42, y0)], colour, depth=14, width=2)
            c.text(x, y0 - 4.0 * value - 19, str(value), 25)
            c.text(x, y0 + 28, name, 28)
        c.line([(x0, y0 - 262), (x0, y0), (px + 548, y0)], 3.6, INK)
    _letters(c, corners)
    return c.save(spec.asset_id)
