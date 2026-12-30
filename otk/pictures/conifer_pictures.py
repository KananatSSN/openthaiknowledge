"""Signs of four plant groups, a plant key, an animal tree, a twig and stems and roots cut across.

Drawn with the illustration kit from ``otk.sets._support.conifer_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels
from .zoospore_pictures import jellyfish

LEAF, LEAF_EDGE = "#6ab04a", "#245a14"


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _leaf(c, x, y, far, wide, turn, tone=LEAF):
    c.solid(place(smooth([(0, 0), (far * 0.3, -wide / 2), (far * 0.7, -wide * 0.36), (far, 0), (far * 0.7, wide * 0.36), (far * 0.3, wide / 2)], True), x, y, turn), tone, depth=5, shadow=1, width=2.2, edge=LEAF_EDGE)
    c.line(place([(far * 0.04, 0), (far * 0.92, 0)], x, y, turn), 2, LEAF_EDGE)


def moss(c, x, y, k=1.0):
    for a, h in ((-46, 60), (0, 84), (46, 56)):
        for j in range(int(h / 9)):
            for s in (-1, 1):
                _leaf(c, x + a * k, y - 9 * j * k, 27 * k, 9 * k, -90 + s * 56)
    for a, h, far in ((0, 84, 70), (46, 56, 60)):
        c.line([(x + a * k, y - h * k), (x + a * k, y - (h + far) * k)], 4 * k, "#a0522a")
        c.solid(place(ellipse(0, 0, 21 * k, 11 * k), x + a * k + 9 * k, y - (h + far + 4) * k, -28), "#c87a3a", depth=5, shadow=1, width=2.2, edge="#5a2a0a")
    for a in (-52, -30, -8, 14, 36, 56):
        c.line(smooth([(x + a * k, y), (x + (a + 5) * k, y + 14 * k), (x + (a - 3) * k, y + 28 * k)]), 2.6, "#8a5a34")


def whisk(c, x, y, k=1.0):
    def fork(a, b, far, turn, left):
        tip = place([(far * k, 0)], a, b, turn)[0]
        c.line([(a, b), tip], (3 + 1.5 * left) * k + 3, LEAF_EDGE)
        c.line([(a, b), tip], (3 + 1.5 * left) * k, "#9ac45a")
        if left:
            for s in (-1, 1):
                fork(*tip, far * 0.78, turn + s * 21, left - 1)
        c.solid(ellipse((a + tip[0]) / 2 + 6 * k, (b + tip[1]) / 2, 6 * k, 6 * k), "#f0d040", depth=2, width=1.6, edge="#8a6a10")
    fork(x - 6 * k, y, 62, -100, 3)
    fork(x + 10 * k, y, 54, -70, 2)


def pine(c, x, y, k=1.0):
    c.line([(x, y), (x, y - 172 * k)], 17 * k, "#5a3418")
    c.line([(x, y), (x, y - 172 * k)], 11 * k, "#a8743c")
    for j, w in enumerate((92, 76, 58, 38)):
        b = y - (28 + 42 * j) * k
        c.solid([(x, b - 62 * k), (x + w * 0.55 * k, b - 20 * k), (x + w * k, b + 6 * k), (x + w * 0.5 * k, b + 0 * k), (x, b + 11 * k), (x - w * 0.5 * k, b), (x - w * k, b + 6 * k), (x - w * 0.55 * k, b - 20 * k)], "#3a8a4a", depth=8 * k, shadow=2, width=2.4, edge="#143c1c")
    for a, b in ((-46, -28), (40, -66), (-20, -106)):
        c.solid(ellipse(x + a * k, y + b * k, 9 * k, 14 * k), "#a86a34", depth=4, width=2, edge="#4a2a0c")


def bloom(c, x, y, k=1.0):
    c.line(smooth([(x, y), (x + 4 * k, y - 60 * k), (x, y - 122 * k)]), 8 * k, LEAF_EDGE)
    _leaf(c, x + 2 * k, y - 34 * k, 78 * k, 30 * k, -28)
    _leaf(c, x + 2 * k, y - 56 * k, 78 * k, 30 * k, 208)
    for j in range(6):
        c.solid(place(ellipse(33 * k, 0, 27 * k, 16 * k), x, y - 142 * k, 60 * j), "#f07aa8", depth=5, shadow=1, width=2.2, edge="#8a2a54")
    c.solid(ellipse(x, y - 142 * k, 16 * k, 16 * k), "#f8d040", depth=5, width=2.2, edge="#8a6a10")


# ---- Q44: signs of four plant groups ----------------------------------------------------------------------
def make_four_plant_signs(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f4f8f0")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "cone":
            x, y = px + 210, py + 204
            for row in range(7):
                b = y + 116 - 37 * row
                w = (48, 74, 84, 82, 70, 52, 30)[row]
                n = 3 if row in (0, 6) else 4
                for j in range(n):
                    a = x - w + 2 * w * (j + 0.5) / n
                    c.solid(place(smooth([(0, 24), (-25, 8), (-21, -15), (0, -25), (21, -15), (25, 8)], True), a, b, (a - x) * 0.22), "#b0743c", depth=8, shadow=1, width=2.6, edge="#4a2a0c")
            c.line([(x, y + 140), (x, y + 176)], 15, "#5a3418")
            c.line([(px + 284, py + 170), (px + 364, py + 100)], 2.4, "#7a8694")
            c.line([(px + 284, py + 190), (px + 364, py + 306)], 2.4, "#7a8694")
            c.solid(ellipse(px + 442, py + 204, 114, 114), "#ffffff", depth=3, shadow=3, width=4, edge="#7a8694")
            c.solid(smooth([(px + 442, py + 290), (px + 392, py + 250), (px + 374, py + 190), (px + 402, py + 134), (px + 442, py + 122), (px + 482, py + 134), (px + 510, py + 190), (px + 492, py + 250)], True), "#c8905a", depth=11, width=3, edge="#4a2a0c")
            for s in (-1, 1):
                c.solid(smooth([(px + 442 + s * 6, py + 232), (px + 442 + s * 8, py + 160), (px + 442 + s * 28, py + 138), (px + 442 + s * 46, py + 170), (px + 442 + s * 36, py + 232)], True), "#f4dcb0", depth=4, width=2.2, edge="#8a6a34")
                c.solid(ellipse(px + 442 + s * 23, py + 236, 16, 21), "#6a3a18", depth=6, width=2.4, edge="#2a1406")
        elif part == "frond":
            path = smooth([(px + 90, py + 318), (px + 220, py + 236), (px + 350, py + 168), (px + 486, py + 118)])
            c.line(path, 9, LEAF_EDGE)
            n = len(path)
            for k in range(4, n - 1, 4):
                a, b = path[k]
                far = 128 * (1 - 0.72 * k / n)
                turn = math.degrees(math.atan2(path[k + 1][1] - b, path[k + 1][0] - a)) if k + 1 < n else -20
                for s in (-1, 1):
                    _leaf(c, a, b, far, 37 * (1 - 0.4 * k / n), turn + s * 74)
                    for j in range(3):
                        for q in (-1, 1):
                            p = place([(far * (0.28 + 0.2 * j), q * 7 * (1 - 0.4 * k / n))], a, b, turn + s * 74)[0]
                            c.solid(ellipse(*p, 5, 5), "#a8602a", depth=2, width=1.4, edge="#4a2208")
        elif part == "fruit":
            x, y = px + 320, py + 214
            c.line(smooth([(x, y - 96), (x - 8, y - 140), (x - 34, y - 170)]), 10, "#5a3418")
            _leaf(c, x - 20, y - 152, 140, 60, 158)
            c.solid(smooth([(x, y - 98), (x + 66, y - 128), (x + 136, y - 76), (x + 146, y + 10), (x + 98, y + 110), (x + 30, y + 146), (x, y + 136), (x - 30, y + 146), (x - 98, y + 110), (x - 146, y + 10), (x - 136, y - 76), (x - 66, y - 128)], True), "#d8404a", depth=16, shadow=5, width=3.4, edge="#5a0f14")
            c.solid(smooth([(x, y - 78), (x + 62, y - 108), (x + 120, y - 64), (x + 128, y + 8), (x + 86, y + 96), (x + 28, y + 128), (x, y + 118), (x - 28, y + 128), (x - 86, y + 96), (x - 128, y + 8), (x - 120, y - 64), (x - 62, y - 108)], True), "#fbf4d4", depth=5, width=2, edge="#c8a86a")
            for s in (-1, 1):
                c.solid(smooth([(x + s * 6, y - 40), (x + s * 48, y - 24), (x + s * 54, y + 24), (x + s * 34, y + 58), (x + s * 6, y + 66)], True), "#f0dca0", depth=3, width=2.2, edge="#a8843c")
                c.solid(place(smooth([(0, -28), (15, 4), (0, 22), (-15, 4)], True), x + s * 28, y + 12, s * 10), "#5a3010", depth=6, width=2.2, edge="#2a1406")
        else:
            c.solid(rounded(px + 70, py + 324, px + 540, py + 376, 22), "#9a8a7a", depth=9, width=2.8, edge="#4a4238")
            moss(c, px + 210, py + 318, 1.35)
            moss(c, px + 400, py + 318, 1.35)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q45: a walk through the key ----------------------------------------------------------------------------
def make_walk_through_the_key(spec) -> Path:
    c = Canvas(1200, 960)
    c.solid(rounded(30, 30, 1170, 930, 24), "#fafbf7", depth=0, width=2.4, edge="#ccd4c0")
    draws = {"moss": moss, "whisk": whisk, "pine": pine, "bloom": bloom}
    stops = {"moss": (190, 300), "whisk": (440, 516), "pine": (690, 716), "bloom": (1010, 716)}
    asks = [(400, 96, "water pipes?", 250), (650, 300, "pipes in roots and leaves?", 420), (850, 510, "cones?", 170)]
    # paths first
    for (x, y, _, _), (yes, no) in zip(asks, (((650, 270), (190, 270)), ((850, 480), (440, 480)), ((690, 690), (1010, 690)))):
        for (a, b), word in ((yes, "yes"), (no, "no")):
            c.arrow([(x, y), (x, y + 66), (a, y + 66), (a, b)], 6, "#7a8694", 23)
            c.solid(rounded((x + a) / 2 - 34, y + 48, (x + a) / 2 + 34, y + 84, 14), "#ffffff", depth=0, width=2, edge="#7a8694")
            c.text((x + a) / 2, y + 66, word, 23, "#2a7a3a" if word == "yes" else "#b03a2a")
    for x, y, words, wide in asks:
        c.solid(rounded(x - wide / 2, y - 32, x + wide / 2, y + 32, 16), "#e4f0fa", depth=4, shadow=3, width=3, edge="#3a5a7a")
        c.text(x, y, words, 26)
    for k, part in enumerate(spec.parts):
        x, y = stops[part]
        c.solid(rounded(x - 118, y - 24, x + 118, y + 204, 18), "#ffffff", depth=3, shadow=3, width=2.8, edge="#8aa07a")
        draws[part](c, x + (0 if part != "whisk" else 2), y + 184 - (18 if part == "moss" else 0), {"moss": 1.0, "pine": 0.85}.get(part, 0.95))
        c.badge(x - 92, y + 4, str(k + 1))
    return c.save(spec.asset_id)


# ---- Q48: an animal tree -----------------------------------------------------------------------------------------
def make_animal_tree_with_numbers(spec) -> Path:
    c = Canvas(1200, 900)
    c.solid(rounded(30, 30, 1170, 870, 24), "#f8fafb", depth=0, width=2.4, edge="#c4ccd8")
    at = {"jelly": 152, "snail": 370, "beetle": 588, "star": 806}
    top, bone = 330, "#4a5a70"
    x_v = 1030
    # joints: (left x, right x, height)
    joints = {"pair": ((at["snail"] + at["beetle"]) / 2, 480), "ours": ((at["star"] + x_v) / 2, 480)}
    three = ((joints["pair"][0] + joints["ours"][0]) / 2, 620)
    root = ((at["jelly"] + three[0]) / 2, 760)

    def fork(joint, ends):
        x, y = joint
        for a, b in ends:
            c.line([(x, y), (a, y), (a, b)], 9, bone)
        c.solid(ellipse(x, y, 11, 11), "#ffffff", depth=2, width=4, edge=bone)
    fork(joints["pair"], ((at["snail"], top), (at["beetle"], top)))
    fork(joints["ours"], ((at["star"], top), (x_v, top)))
    fork(three, ((joints["pair"][0], 491), (joints["ours"][0], 491)))
    fork(root, ((at["jelly"], top), (three[0], 631)))
    c.line([(root[0], 771), (root[0], 830)], 9, bone)
    for x in (*at.values(), x_v):
        c.solid(rounded(x - 104, 116, x + 104, 334, 20), "#ffffff", depth=3, shadow=3, width=2.8, edge="#a0acb8")
    jellyfish(c, at["jelly"], 214, 0.62)
    # snail
    x, y = at["snail"], 246
    c.solid(smooth([(x - 84, y + 44), (x - 66, y + 24), (x - 58, y - 14), (x - 40, y - 20), (x - 30, y + 14), (x + 40, y + 28), (x + 84, y + 44), (x + 40, y + 56), (x - 50, y + 56)], True), "#e8c088", depth=7, width=2.8, edge="#7a5424")
    for s in (-52, -40):
        c.line([(x + s, y - 16), (x + s - 8, y - 46)], 4, "#7a5424")
        c.solid(ellipse(x + s - 8, y - 48, 5, 5), "#3a2410", depth=1, width=1, edge="#3a2410")
    c.solid(ellipse(x + 18, y - 14, 58, 54), "#c87a4a", depth=14, shadow=2, width=3, edge="#5a2c10")
    c.line([(x + 18 + (50 - 2.3 * k) * math.cos(0.42 * k + 0.6), y - 12 + (46 - 2.1 * k) * math.sin(0.42 * k + 0.6)) for k in range(21)], 4, "#5a2c10")
    # beetle
    x, y = at["beetle"], 240
    for s in (-1, 1):
        for a, b, d in ((-30, -26, -50), (4, 2, 4), (38, 40, 66)):
            c.line([(x + s * 30, y + a), (x + s * 58, y + b - 8), (x + s * 72, y + d + 6)], 6, "#143c30")
        c.line(smooth([(x + s * 10, y - 72), (x + s * 24, y - 92), (x + s * 44, y - 92)]), 3.4, "#143c30")
    c.solid(ellipse(x, y - 62, 21, 17), "#2a8a6a", depth=5, width=2.6, edge="#143c30")
    c.solid(smooth([(x - 34, y - 28), (x - 26, y - 50), (x, y - 55), (x + 26, y - 50), (x + 34, y - 28), (x, y - 22)], True), "#2a8a6a", depth=5, width=2.6, edge="#143c30")
    c.solid(ellipse(x, y + 22, 45, 56), "#3aa880", depth=12, shadow=2, width=2.8, edge="#143c30")
    c.line([(x, y - 32), (x, y + 76)], 3, "#143c30")
    # sea star
    x, y = at["star"], 228
    pts = [(x + (84 if k % 2 == 0 else 32) * math.cos(math.radians(36 * k - 90)), y + (84 if k % 2 == 0 else 32) * math.sin(math.radians(36 * k - 90))) for k in range(10)]
    c.solid(smooth(pts, True), "#f0985a", depth=10, shadow=3, width=2.8, edge="#8a3a10")
    for k in range(5):
        for j in range(4):
            t = math.radians(72 * k - 90)
            c.solid(ellipse(x + (14 + 15 * j) * math.cos(t), y + (14 + 15 * j) * math.sin(t), 4, 4), "#fbe4c8", depth=2, width=1.2, edge="#8a3a10")
    # a frog stands for the backboned animals
    x, y = x_v, 246
    for s in (-1, 1):
        c.solid(smooth([(x + s * 26, y + 6), (x + s * 74, y + 2), (x + s * 84, y + 34), (x + s * 50, y + 50), (x + s * 26, y + 44)], True), "#5aa04a", depth=6, width=2.6, edge="#1c4a14")
        c.line([(x + s * 58, y + 48), (x + s * 88, y + 58)], 8, "#1c4a14")
        c.line([(x + s * 24, y + 40), (x + s * 32, y + 62)], 10, "#1c4a14")
    c.solid(smooth([(x, y - 66), (x + 44, y - 52), (x + 54, y - 12), (x + 40, y + 44), (x, y + 58), (x - 40, y + 44), (x - 54, y - 12), (x - 44, y - 52)], True), "#6ab85a", depth=13, shadow=2, width=2.8, edge="#1c4a14")
    for s in (-1, 1):
        c.solid(ellipse(x + s * 29, y - 62, 17, 17), "#fbf4c8", depth=4, width=2.6, edge="#1c4a14")
        c.shape(ellipse(x + s * 29, y - 62, 7, 9), "#14181e", depth=0)
    c.line(smooth([(x - 34, y - 18), (x, y - 6), (x + 34, y - 18)]), 3.6, "#1c4a14")
    c.text(x_v, 76, "backboned animals", 23)
    for k, part in enumerate(spec.parts):
        c.badge(at[part], 76, str(k + 1))
    return c.save(spec.asset_id)


# ---- Q49: a twig cut lengthways ------------------------------------------------------------------------------------
def make_twig_cut_lengthways(spec) -> Path:
    c = Canvas(1200, 960)
    c.solid(rounded(30, 30, 1170, 930, 24), "#f4f9fc", depth=0, width=2.4, edge="#c4d4dc")
    x = 560

    def layer(half_top, half_low, y0, tone, edge, width=2.6):
        c.solid([*smooth([(x - 14, y0), (x - half_top, y0 + 70), (x - (half_top * 0.5 + half_low * 0.5), 560), (x - half_low, 900)]),
                 *reversed(smooth([(x + 14, y0), (x + half_top, y0 + 70), (x + (half_top * 0.5 + half_low * 0.5), 560), (x + half_low, 900)]))], tone, depth=6, width=width, edge=edge)
    # young leaves wrap the tip
    for s in (-1, 1):
        c.solid(smooth([(x + s * 58, 262), (x + s * 118, 200), (x + s * 104, 110), (x + s * 30, 62), (x + s * 52, 130), (x + s * 42, 206)], True), LEAF, depth=9, shadow=2, width=3, edge=LEAF_EDGE)
        _leaf(c, x + s * 90, 330, 250, 84, -24 if s > 0 else 204)
    layer(82, 206, 178, "#8a5a34", "#3a2210", 3.6)
    layer(77, 186, 186, "#e07a3a", "#7a3408")
    layer(72, 172, 192, "#b8dc9a", "#3a6a24")
    layer(54, 134, 210, "#f0a0b0", "#8a2a44")
    layer(40, 104, 226, "#38a860", "#0f4a24")
    layer(33, 88, 236, "#d8b078", "#6a4418")
    layer(15, 26, 250, "#fbf2dc", "#a08a54")
    for k in range(5):
        for s in (-1, 1):
            t = 0.28 + 0.15 * k
            c.line(smooth([(x + s * (15 + 19 * t), 330), (x + s * (20 + 48 * t), 600), (x + s * (28 + 62 * t), 896)]), 2.2, "#8a5a24")
    c.solid(smooth([(x, 146), (x + 34, 166), (x + 44, 214), (x + 20, 240), (x - 20, 240), (x - 44, 214), (x - 34, 166)], True), "#38a860", depth=8, width=2.8, edge="#0f4a24")
    for a, b in ((-20, 180), (0, 168), (20, 180), (-26, 204), (-9, 196), (9, 196), (26, 204), (-14, 220), (4, 220), (20, 222)):
        c.solid(ellipse(x + a, b, 7, 7), "#c8f0c8", depth=2, width=1.6, edge="#0f4a24")
    rows = (("bark", "#8a5a34"), ("food pipes", "#f0a0b0"), ("dividing cells", "#38a860"), ("pith", "#fbf2dc"))
    for k, (word, tone) in enumerate(rows):
        c.solid(rounded(910, 690 + 48 * k, 950, 720 + 48 * k, 7), tone, depth=4, width=2.4, edge=_dark(tone))
        c.text(1050, 705 + 48 * k, word, 24)
    tips = {"tip": ((x + 6, 188), (x + 210, 110)), "cambium": ((x + 91, 770), (850, 600)), "wood": ((x - 52, 720), (230, 660)), "cork_maker": ((x - 175, 820), (220, 840))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q50: stems and roots cut across --------------------------------------------------------------------------------------
def make_stems_and_roots_cut_across(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8faf4")
    water, food = "#d8505a", "#4a86d0"

    def bundle(x, y, turn, k=1.0):
        c.solid(place(smooth([(-19, 0), (-9, -25), (12, -21), (21, 0), (12, 21), (-9, 25)], True), x, y, turn, k), "#fbf4dc", depth=4, width=2, edge="#7a6a34")
        for a, b, r in ((-9, -9, 7), (-9, 8, 7), (-15, 0, 4)):
            u, v = place([(a, b)], x, y, turn, k)[0]
            c.solid(ellipse(u, v, r * k, r * k), water, depth=2, width=1.6, edge=_dark(water))
        for a, b in ((8, -9), (13, 0), (8, 9), (3, 0)):
            u, v = place([(a, b)], x, y, turn, k)[0]
            c.solid(ellipse(u, v, 4.6 * k, 4.6 * k), food, depth=1, width=1.4, edge=_dark(food))
    for part, (px, py) in zip(spec.parts, corners):
        x, y = px + 306, py + 200
        stem = part in ("ring", "scatter")
        tone, edge = ("#cfe8b0", "#3a6a1c") if stem else ("#f4e8cc", "#8a6a34")
        if not stem:
            for k in range(30):
                t = math.radians(12 * k + 4)
                c.line([(x + 156 * math.cos(t), y + 156 * math.sin(t)), (x + (176 + 5 * (k % 3)) * math.cos(t), y + (176 + 5 * (k % 3)) * math.sin(t))], 5.4, "#c8ac78")
        c.solid(ellipse(x, y, 165, 165), tone, depth=13, shadow=4, width=4, edge=edge)
        c.outline(ellipse(x, y, 152, 152), 2.2, edge)
        if part == "ring":
            for k in range(10):
                t = 36 * k
                bundle(x + 108 * math.cos(math.radians(t)), y + 108 * math.sin(math.radians(t)), t, 1.15)
            c.outline(ellipse(x, y, 66, 66), 1.6, "#8ab06a")
        elif part == "scatter":
            for r, n, off in ((132, 17, 0), (97, 12, 12), (61, 8, 4), (24, 3, 30)):
                for k in range(n):
                    t = 360 / n * k + off
                    bundle(x + r * math.cos(math.radians(t)), y + r * math.sin(math.radians(t)), t, 0.62)
        else:
            big = 88 if part == "circle" else 70
            c.solid(ellipse(x, y, big, big), "#fbf2d4", depth=4, width=4, edge="#c8803a")
            if part == "star":
                pts = [(x + (56 if k % 2 == 0 else 19) * math.cos(math.radians(45 * k)), y + (56 if k % 2 == 0 else 19) * math.sin(math.radians(45 * k))) for k in range(8)]
                c.solid(smooth(pts, True), water, depth=5, width=2.6, edge=_dark(water))
                for r in (0, 20, 38):
                    for k in range(4 if r else 1):
                        c.solid(ellipse(x + r * math.cos(math.radians(90 * k)), y + r * math.sin(math.radians(90 * k)), 8 - r * 0.07, 8 - r * 0.07), "#f8c8c8", depth=2, width=1.6, edge=_dark(water))
                for k in range(4):
                    t = math.radians(90 * k + 45)
                    c.solid(blob(x + 40 * math.cos(t), y + 40 * math.sin(t), 15, 15, 0.06, k), food, depth=4, width=2, edge=_dark(food))
            else:
                for k in range(12):
                    t = math.radians(30 * k)
                    c.solid(ellipse(x + 52 * math.cos(t), y + 52 * math.sin(t), 13, 13), water, depth=3, width=2, edge=_dark(water))
                    c.solid(ellipse(x + 72 * math.cos(t), y + 72 * math.sin(t), 6.6, 6.6), water, depth=2, width=1.6, edge=_dark(water))
                    u = math.radians(30 * k + 15)
                    c.solid(ellipse(x + 70 * math.cos(u), y + 70 * math.sin(u), 8.4, 8.4), food, depth=2, width=1.6, edge=_dark(food))
    for a, tone, word, off in ((330, water, "water pipes", 104), (690, food, "food pipes", 96)):
        c.solid(ellipse(a, 857, 14, 14), tone, depth=4, width=2.2, edge=_dark(tone))
        c.text(a + off, 857, word, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
