"""Nerve signals, the brain, quick answers, nerve effects, taste, the ear and the retina.

Drawn with the illustration kit from ``otk.sets._support.wiring_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.wiring_diagrams import RETINA, SPIKES

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

RED, BLUE, GOLD = "#d0304a", "#3f6fc0", "#e0a01a"
SKIN, SKIN_EDGE, BRAIN, BRAIN_EDGE = "#f6dcc6", "#a5805f", "#f0b4b8", "#8a4a54"


def _wire(c: Canvas, points, colour: str, wide: float = 8) -> None:
    c.line(points, wide + 4, mix(colour, "#1c2430", 0.55))
    c.line(points, wide, colour)


# ---- Q31: traces of a nerve cell ------------------------------------------------
def make_spike_traces(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8fafc")
    for part, (px, py) in zip(spec.parts, corners):
        spikes, wide = SPIKES[part]
        x0, per = px + 128, 41.0
        level = lambda mv: py + 176 - 1.35 * mv
        c.line([(x0, level(90)), (x0, py + 326), (px + 556, py + 326)], 4, INK)
        for mv in (40, 0, -70):
            c.line([(x0, level(mv)), (px + 552, level(mv))], 2, "#dde3ea")
            c.text(x0 - 34, level(mv), str(mv).replace("-", "−"), 21)
        starts = [2.0 + 2.05 * k for k in range(spikes)]
        trace = []
        for k in range(0, 1021):
            t = k / 100
            mv = -70.0
            if spikes == 0 and t > 2:
                mv += 11 * (1 - math.exp(-(t - 2) / 0.12)) * math.exp(-max(0, t - 2.4) / 0.5)
            for s in starts:
                u = t - s
                if 0 <= u < 0.45:
                    mv = -70 + 110 * (u / 0.45) ** 2.4
                elif 0.45 <= u < 0.45 + 0.75 * wide:
                    v = (u - 0.45) / (0.75 * wide)
                    mv = 40 - 122 * (v if wide == 1 else v ** 2.2)
                elif 0.45 + 0.75 * wide <= u < 2.05 + wide:
                    mv = -82 + 12 * (1 - math.exp(-(u - 0.45 - 0.75 * wide) / 0.5))
            trace.append((x0 + per * t, level(mv)))
        c.line(trace, 6.5, RED)
        c.arrow([(x0 + per * 2, py + 318), (x0 + per * 2, py + 286)], 6, INK, 19)
        c.text(px + 340, py + 353, "ms", 21)
        for ms in range(0, 11, 2):
            c.line([(x0 + per * ms, py + 326), (x0 + per * ms, py + 334)], 3, INK)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q32: parts of the brain ------------------------------------------------------
def _brain(c: Canvas, x: float, y: float, k: float) -> None:
    """Cut brain facing left, about 480 by 400 at scale 1."""
    at = lambda pts: [(x + k * a, y + k * b) for a, b in pts]
    c.solid(at(smooth([(-6, 66), (52, 62), (66, 104), (52, 156), (44, 236), (6, 236), (-6, 160), (-22, 108)], True)), "#c9a8e0", depth=20 * k, width=3.4, edge="#4a2f7a")
    c.solid(at(smooth([(-236, 20), (-222, -86), (-132, -164), (6, -184), (142, -150), (222, -58), (226, 34), (168, 74), (96, 56), (52, 40), (-10, 52), (-84, 84), (-172, 82)], True)), BRAIN, depth=44 * k, shadow=5, width=4, edge=BRAIN_EDGE)
    for pts in (((-196, -18), (-160, -56), (-112, -40), (-84, -80)), ((-150, -112), (-96, -124), (-62, -102)), ((-24, -160), (6, -128), (56, -132)),
                ((96, -132), (120, -96), (172, -88)), ((206, -20), (160, -30), (130, -6)), ((-206, 40), (-160, 24), (-124, 46)), ((60, -88), (26, -70))):
        c.line(at(smooth(list(pts))), 4.6 * k, "#b8707a")
    c.solid(at(smooth([(-104, 10), (-60, -34), (24, -46), (96, -14), (72, 6), (12, -8), (-52, 16)], True)), "#fbe6d8", depth=9 * k, width=2.6, edge=BRAIN_EDGE)
    c.solid(at(ellipse(8, 24, 50, 31)), "#e8a878", depth=14 * k, width=2.8, edge="#7a4420")
    c.solid(at(smooth([(82, 92), (128, 70), (196, 84), (212, 134), (162, 174), (98, 160)], True)), "#e89098", depth=22 * k, width=3.4, edge=BRAIN_EDGE)
    for j in range(5):
        c.line(at(smooth([(92, 104 + 11 * j), (146, 92 + 15 * j), (204, 106 + 9 * j)])), 3.2 * k, "#a5505c")
    c.solid(at(ellipse(-46, 66, 24, 19)), "#5fb088", depth=9 * k, width=2.8, edge="#1f5a3a")
    c.line(at([(-54, 82), (-66, 104)]), 8 * k, "#1f5a3a")
    c.solid(at(ellipse(-69, 110, 13, 11)), "#f0c04a", depth=5 * k, width=2.4, edge="#7a5a0a")


def make_brain_injuries(spec) -> Path:
    c = Canvas(1240, 860)
    c.solid(rounded(12, 12, 1228, 848, 30), "#f6f8fc", depth=0, width=2.2, edge="#c3ced9")
    _brain(c, 620, 370, 1.72)
    places = {"cerebrum": ((420, 210), (120, 130)), "cerebellum": ((900, 590), (1110, 730)), "brainstem": ((664, 690), (470, 786)), "hypothalamus": ((536, 484), (130, 660))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q33: where a quick answer is decided --------------------------------------------
def make_quick_answers(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7f9f4")
    for part, (px, py) in zip(spec.parts, corners):
        bx, by = px + 166, py + 104
        _brain(c, bx, by, 0.3)
        cord = [(bx + 9, by + 66), (bx + 9, py + 356)]
        c.line(cord, 32, "#8a6a2a")
        c.tube(cord, 26, "#f6e6b0", depth=8)
        ox, oy = px + 440, py + 262
        if part == "knee":                                 # bent leg and a small hammer
            for a, b in (((ox - 62, oy - 34), (ox + 38, oy - 30)), ((ox + 38, oy - 30), (ox + 44, oy + 92))):
                c.line([a, b], 52, SKIN_EDGE)
            for a, b in (((ox - 62, oy - 34), (ox + 38, oy - 30)), ((ox + 38, oy - 30), (ox + 44, oy + 92))):
                c.line([a, b], 45, SKIN)
            c.solid(ellipse(ox + 46, oy - 16, 13, 17), "#fbeee2", depth=4, width=2, edge=SKIN_EDGE)
            c.line([(ox + 124, oy - 74), (ox + 88, oy - 6)], 9, "#5a6270")
            c.solid([(ox + 66, oy - 22), (ox + 98, oy - 4), (ox + 86, oy + 18), (ox + 54, oy)], "#d0453a", depth=8, width=2.6, edge="#5a140e")
            sense, move, mid = (ox + 42, oy + 4), (ox - 34, oy - 42), None
        elif part == "hand":
            c.line([(ox - 74, oy - 20), (ox + 4, oy - 12)], 46, SKIN_EDGE)
            c.line([(ox - 74, oy - 20), (ox + 4, oy - 12)], 39, SKIN)
            for k in range(4):
                c.line([(ox + 6, oy - 30 + 13 * k), (ox + 62, oy - 32 + 15 * k)], 15, SKIN_EDGE)
                c.line([(ox + 4, oy - 30 + 13 * k), (ox + 62, oy - 32 + 15 * k)], 10, SKIN)
            for s, tone in ((1, "#f07a2a"), (0.58, "#ffd84a")):
                c.solid(smooth([(ox + 88, oy + 94), (ox + 88 - 34 * s, oy + 94 - 30 * s), (ox + 88 - 15 * s, oy + 94 - 62 * s), (ox + 88, oy + 94 - 108 * s), (ox + 88 + 20 * s, oy + 94 - 56 * s), (ox + 88 + 34 * s, oy + 94 - 28 * s)], True), tone, depth=6, width=2.2, edge="#a53a0a" if s == 1 else tone)
            sense, move, mid = (ox + 50, oy + 6), (ox - 42, oy - 26), "relay"
        elif part == "kick":
            c.line([(ox - 76, oy - 70), (ox + 8, oy + 16)], 48, SKIN_EDGE)
            c.line([(ox - 76, oy - 70), (ox + 8, oy + 16)], 41, SKIN)
            c.solid(smooth([(ox - 8, oy + 34), (ox + 18, oy - 4), (ox + 60, oy + 24), (ox + 66, oy + 48), (ox + 8, oy + 56)], True), "#3f6fc0", depth=9, shadow=2, width=2.8, edge="#1a2f5a")
            c.solid(ellipse(ox + 98, oy + 26, 28, 28), "#ffffff", depth=11, shadow=3, width=2.8, edge=INK)
            c.solid([(ox + 98 + 11 * math.cos(math.radians(72 * k - 90)), oy + 26 + 11 * math.sin(math.radians(72 * k - 90))) for k in range(5)], INK, depth=1, width=1)
            sense, move, mid = None, (ox - 40, oy - 34), "brain"
        else:
            c.solid(smooth([(ox - 86, oy), (ox - 30, oy - 46), (ox + 34, oy - 46), (ox + 88, oy), (ox + 34, oy + 42), (ox - 30, oy + 42)], True), "#ffffff", depth=10, shadow=3, width=3.4, edge=SKIN_EDGE)
            c.solid(ellipse(ox, oy - 2, 42, 42), "#6fa8c8", depth=10, width=2.8, edge="#1f4a6a")
            c.solid(ellipse(ox, oy - 2, 12, 12), "#10161f", depth=0, width=1)
            for k in range(3):
                c.arrow([(ox + 116, oy + 52 - 26 * k), (ox + 72, oy + 34 - 20 * k)], 5, GOLD, 17)
            sense, move, mid = (ox - 24, oy + 26), (ox - 24, oy - 32), "stem"
        if part == "knee":
            _wire(c, smooth([sense, (ox - 70, oy + 30), (px + 260, oy - 6), (bx + 13, oy - 2)]), BLUE)
            _wire(c, smooth([(bx + 13, oy - 14), (px + 262, oy - 50), move]), RED)
            c.solid(ellipse(bx + 9, oy - 8, 11, 11), GOLD, depth=4, width=2.2, edge="#5a3f0a")
        elif part == "hand":
            _wire(c, smooth([sense, (ox - 60, oy + 34), (px + 268, oy + 34), (bx + 12, oy + 24)]), BLUE)
            _wire(c, smooth([(bx + 12, oy - 24), (px + 262, oy - 50), move]), RED)
            _wire(c, [(bx + 9, oy + 22), (bx + 9, oy - 22)], "#5fa84a", 7)
            for dy in (24, -24):
                c.solid(ellipse(bx + 9, oy + dy, 10, 10), GOLD, depth=4, width=2.2, edge="#5a3f0a")
        elif mid == "brain":
            _wire(c, smooth([(bx + 2, by - 38), (bx + 12, by + 24), (bx + 9, by + 90), (bx + 9, oy - 50), (px + 262, oy - 66), move]), RED)
            c.solid(ellipse(bx + 2, by - 40, 12, 12), GOLD, depth=4, width=2.2, edge="#5a3f0a")
        else:
            _wire(c, smooth([sense, (ox - 80, oy + 52), (px + 290, oy + 12), (px + 244, by + 62), (bx + 14, by + 36)]), BLUE)
            _wire(c, smooth([(bx + 14, by + 28), (px + 270, by + 30), (ox - 76, oy - 82), move]), RED)
            c.solid(ellipse(bx + 12, by + 32, 11, 11), GOLD, depth=4, width=2.2, edge="#5a3f0a")
    for x, tone, words, tx in ((316, BLUE, "from the sense", 482), (660, RED, "to the muscle", 816)):
        c.line([(x, 857), (x + 44, 857)], 12, mix(tone, "#1c2430", 0.55))
        c.line([(x + 1, 857), (x + 43, 857)], 8, tone)
        c.text(tx, 857, words, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q34: what nerves do to organs ----------------------------------------------------
def make_nerve_effects(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fbf8f3")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 317, py + 208
        if part == "adrenal":
            c.solid(smooth([(cx - 96, cy + 150), (cx - 130, cy + 70), (cx - 88, cy + 10), (cx - 26, cy + 22), (cx - 10, cy + 84), (cx - 32, cy + 150)], True), "#b8504a", depth=24, shadow=4, width=3.4, edge="#4a140e")
            c.solid(smooth([(cx - 148, cy + 18), (cx - 122, cy - 58), (cx - 66, cy - 96), (cx - 12, cy - 54), (cx + 12, cy + 30), (cx - 30, cy + 4), (cx - 92, cy - 4)], True), "#f0c04a", depth=17, shadow=3, width=3.2, edge="#7a5010")
            c.solid(smooth([(cx - 108, cy - 12), (cx - 92, cy - 46), (cx - 62, cy - 62), (cx - 34, cy - 40), (cx - 26, cy - 14), (cx - 66, cy - 22)], True), "#d9705a", depth=8, width=2.4, edge="#6a2414")
            _wire(c, smooth([(cx - 226, cy - 142), (cx - 160, cy - 136), (cx - 112, cy - 98), (cx - 74, cy - 42)]), GOLD, 8)
            c.arrow([(cx + 14, cy - 46), (cx + 78, cy - 46)], 8, INK, 25)
            for k in range(11):
                x, y = cx + 112 + 42 * (k % 3) + 14 * (k // 3 % 2), cy - 112 + 42 * (k // 3)
                c.solid([(x, y - 14), (x + 14, y), (x, y + 14), (x - 14, y)], RED, depth=5, width=1.8, edge="#5a0f1c")
        elif part == "pupil":
            for x, r in ((-122, 44), (122, 15)):
                c.solid(smooth([(cx + x - 100, cy), (cx + x - 36, cy - 58), (cx + x + 36, cy - 58), (cx + x + 100, cy), (cx + x + 36, cy + 54), (cx + x - 36, cy + 54)], True), "#ffffff", depth=12, shadow=4, width=3.6, edge=SKIN_EDGE)
                c.solid(ellipse(cx + x, cy - 2, 54, 54), "#7ab088", depth=13, width=3, edge="#1f4a2a")
                for j in range(20):
                    a = math.radians(18 * j)
                    c.line([(cx + x + (r + 3) * math.cos(a), cy - 2 + (r + 3) * math.sin(a)), (cx + x + 50 * math.cos(a), cy - 2 + 50 * math.sin(a))], 2, "#3f7a50")
                c.solid(ellipse(cx + x, cy - 2, r, r), "#10161f", depth=0, width=1)
            c.arrow([(cx - 24, cy - 104), (cx + 30, cy - 104)], 9, INK, 27)
        elif part == "heart":
            x, y = cx - 120, cy - 4
            for a, b, tone in (((-26, -62), (-40, -116), "#4f7fc0"), ((10, -66), (26, -118), "#e0584f")):
                c.line([(x + a[0], y + a[1]), (x + b[0], y + b[1])], 34, INK)
                c.line([(x + a[0], y + a[1]), (x + b[0], y + b[1])], 28, tone)
            c.solid(smooth([(x - 84, y - 38), (x - 46, y - 78), (x, y - 66), (x + 52, y - 76), (x + 90, y - 30), (x + 76, y + 36), (x + 16, y + 108), (x - 50, y + 54)], True), "#d0454a", depth=36, shadow=5, width=3.8, edge="#6a1418")
            for row, beats in ((0, 5), (1, 2)):
                base = cy - 56 + 128 * row
                c.solid(rounded(cx + 6, base - 52, cx + 236, base + 38, 12), "#243040", depth=0, width=2.4, edge="#1c2430")
                step, trace = 214 / beats, [(cx + 14, base + 10)]
                for k in range(beats):
                    q = cx + 14 + step * (k + 0.5)
                    trace += [(q - 10, base + 10), (q - 3, base - 38), (q + 4, base + 26), (q + 10, base + 10)]
                c.line(trace + [(cx + 228, base + 10)], 4.4, "#6fe0a0")
            c.arrow([(cx + 121, cy + 2 - 14), (cx + 121, cy + 18)], 7, INK, 21)
        else:                                              # bag beside the liver empties into the gut
            c.solid(smooth([(cx - 224, cy - 10), (cx - 206, cy - 100), (cx - 90, cy - 146), (cx + 60, cy - 134), (cx + 146, cy - 92), (cx + 60, cy - 52), (cx - 60, cy - 26), (cx - 160, cy + 46)], True), "#a5503f", depth=32, shadow=5, width=3.8, edge="#4a1a10")
            c.line(smooth([(cx + 196, cy - 60), (cx + 160, cy + 10), (cx + 164, cy + 96), (cx + 220, cy + 148)]), 60, "#7a2f2a")
            c.tube(smooth([(cx + 196, cy - 60), (cx + 160, cy + 10), (cx + 164, cy + 96), (cx + 220, cy + 148)]), 52, "#eb9a92", depth=15)
            c.line(smooth([(cx - 34, cy + 44), (cx + 24, cy + 14), (cx + 90, cy + 34), (cx + 150, cy + 44)]), 20, "#2f5a1f")
            c.line(smooth([(cx - 34, cy + 44), (cx + 24, cy + 14), (cx + 90, cy + 34), (cx + 150, cy + 44)]), 13, "#8fc04a")
            c.solid(smooth([(cx - 26, cy + 34), (cx - 52, cy + 40), (cx - 104, cy + 82), (cx - 112, cy + 126), (cx - 66, cy + 138), (cx - 30, cy + 98), (cx - 16, cy + 54)], True), "#7fb03a", depth=17, shadow=3, width=3.2, edge="#2f5a1f")
            for a, b in (((-160, 84), (-122, 96)), ((-104, 168), (-94, 142)), ((-14, 142), (-40, 116))):
                c.arrow([(cx + a[0], cy + a[1]), (cx + b[0], cy + b[1])], 7, INK, 21)
            for x, y in ((160, 58), (150, 84), (176, 82), (162, 108)):
                c.solid(ellipse(cx + x, cy + y, 9, 9), "#8fc04a", depth=4, width=1.8, edge="#2f5a1f")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q35: from tongue to brain ----------------------------------------------------------
def make_taste_route(spec) -> Path:
    c = Canvas(1240, 900)
    c.solid(rounded(12, 12, 1228, 888, 30), "#f8f7f3", depth=0, width=2.2, edge="#c3ced9")
    c.solid(smooth([(70, 560), (110, 470), (240, 436), (400, 448), (520, 500), (560, 590), (520, 700), (380, 752), (210, 740), (100, 670)], True), "#ee8f98", depth=46, shadow=6, width=4, edge="#8a2f3a")
    c.line(smooth([(120, 566), (260, 588), (420, 594)]), 5, "#c9606c")
    c.line(smooth([(420, 470), (396, 540), (404, 640), (430, 726)]), 3, "#c9606c")
    for k in range(17):
        x, y = 134 + 46 * (k % 6) + 23 * (k // 6 % 2), 510 + 80 * (k // 6)
        c.solid(ellipse(x, y, 11, 8), "#fbc4c8", depth=4, width=1.8, edge="#b04a58")
    for x, y in ((456, 520), (484, 572), (486, 630), (458, 684)):
        c.solid(ellipse(x, y, 17, 14), "#fbc4c8", depth=5, width=2.2, edge="#b04a58")
        c.outline(ellipse(x, y, 10, 8), 2, "#b04a58")
    # one taste bud enlarged
    c.line([(145, 510), (112, 330)], 2.6, "#8a94a0")
    c.line([(157, 508), (330, 330)], 2.6, "#8a94a0")
    c.solid(ellipse(222, 226, 142, 142), "#fdf0ec", depth=0, shadow=5, width=4, edge="#8a94a0")
    for k in range(7):
        x = 222 + 24 * (k - 3)
        c.solid(smooth([(222 + 7 * (k - 3), 120), (x + 12, 196), (x + 9, 262), (222 + 14 * (k - 3), 318), (x - 11, 262), (x - 12, 196)], True), ("#f2b84a", "#8fb8e0")[k % 2], depth=9, width=2.4, edge="#5a4a2a")
        c.solid(ellipse(x, 244, 8, 10), "#6a4a8a", depth=3, width=1.4)
    c.solid(ellipse(222, 116, 34, 9), "#c9606c", depth=2, width=2, edge="#8a2f3a")
    _brain(c, 850, 300, 1.05)
    c.solid(place(ellipse(0, 0, 44, 25), 806, 226, -18), GOLD, depth=12, width=3, edge="#5a3f0a")
    _wire(c, smooth([(330, 660), (470, 790), (700, 760), (836, 640), (866, 470)]), BLUE, 11)
    _wire(c, smooth([(500, 602), (640, 640), (760, 560), (852, 440)]), "#5fa84a", 11)
    _wire(c, smooth([(872, 452), (884, 360), (862, 292), (820, 236)]), RED, 9)
    places = {"bud": ((222, 210), (430, 120)), "front": ((700, 760), (900, 806)), "back": ((640, 634), (610, 480)), "cortex": ((800, 222), (600, 90))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q36: the ear ------------------------------------------------------------------------
def make_ear_faults(spec) -> Path:
    c = Canvas(1240, 800)
    c.solid(rounded(12, 12, 1228, 788, 30), "#f7f8fb", depth=0, width=2.2, edge="#c3ced9")
    c.solid(smooth([(330, 90), (700, 70), (1090, 110), (1170, 330), (1120, 620), (760, 716), (420, 690), (300, 560), (280, 300)], True), "#f3e2c8", depth=22, shadow=4, width=3, edge="#b9996a")
    c.solid(smooth([(300, 120), (180, 90), (90, 180), (76, 330), (120, 480), (190, 640), (270, 660), (286, 560), (330, 480), (340, 300)], True), SKIN, depth=42, shadow=6, width=4, edge=SKIN_EDGE)
    c.line(smooth([(262, 170), (180, 170), (138, 260), (150, 390), (206, 500)]), 9, "#c99a78")
    c.line(smooth([(250, 250), (206, 290), (214, 370), (262, 410)]), 8, "#c99a78")
    c.solid([(236, 322), *smooth([(236, 322), (400, 330), (560, 316)])[1:], (560, 408), *smooth([(560, 408), (400, 420), (236, 404)])[1:]], "#c98a72", depth=12, width=3.2, edge="#7a4a34")
    c.solid(smooth([(566, 300), (640, 268), (756, 284), (780, 360), (752, 452), (650, 470), (566, 424)], True), "#fbeee0", depth=9, width=3.2, edge="#8a6a4a")
    for k in range(3):                                     # sound comes in
        c.outline(smooth([(330 + 58 * k, 336), (346 + 58 * k, 364), (330 + 58 * k, 392)]) + smooth([(330 + 58 * k, 392), (346 + 58 * k, 364), (330 + 58 * k, 336)]), 4, "#3f6fc0")
    c.solid(place(ellipse(0, 0, 9, 62), 566, 362, -10), "#f0a0a8", depth=6, width=3.2, edge="#8a2f3a")
    for pts, wide in ((((572, 356), (616, 330), (650, 318)), 17), (((650, 318), (676, 344), (704, 372)), 15), (((704, 372), (738, 372)), 13)):
        c.line(smooth(list(pts)) if len(pts) > 2 else list(pts), wide + 6, "#7a6a4a")
        c.tube(smooth(list(pts)) if len(pts) > 2 else list(pts), wide, "#f8f0d8", depth=5)
    c.solid(ellipse(650, 314, 17, 16), "#f8f0d8", depth=7, width=3, edge="#7a6a4a")
    c.solid(ellipse(742, 372, 9, 25), "#f8f0d8", depth=5, width=3, edge="#7a6a4a")
    for cx, cy, rx, ry, a in ((812, 214, 74, 50, -58), (880, 232, 78, 46, 16), (828, 278, 58, 38, 38)):
        ring = place(ellipse(0, 0, rx, ry), cx, cy, a)
        c.outline(ring, 30, "#2f5a7a")
        c.outline(ring, 22, "#8fc0e0")
    c.solid(ellipse(806, 346, 58, 46), "#8fc0e0", depth=18, width=3.4, edge="#2f5a7a")
    spiral = [(918 + (96 - 0.108 * t) * math.cos(math.radians(t + 185)), 424 + (86 - 0.096 * t) * math.sin(math.radians(t + 185))) for t in range(0, 811, 9)]
    c.line([(806, 372), *spiral], 48, "#5a2f7a")
    c.line([(806, 372), *spiral], 39, "#c0a0e0")
    c.line(spiral[4:], 5, "#7a4fa0")
    nerve = smooth([(948, 356), (1010, 320), (1090, 330), (1180, 300)])
    for dy in (-15, 0, 15):
        c.line([(x, y + dy * (0.5 + 0.5 * k / len(nerve))) for k, (x, y) in enumerate(nerve)], 14, "#7a5a0a")
        c.line([(x, y + dy * (0.5 + 0.5 * k / len(nerve))) for k, (x, y) in enumerate(nerve)], 9, "#ffd86a")
    places = {"drum": ((563, 396), (500, 580)), "bones": ((664, 326), (620, 150)), "cochlea": ((930, 484), (1080, 620)), "canals": ((912, 196), (1050, 120))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q37: patches of the retina --------------------------------------------------------------
def make_retina_patches(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fdf7f4")
    order = {"near": (1, 0, 1, 0, 1, 0, 1, 0, 0), "edge": (0, 0, 0, 0, 1, 0, 0, 0, 0)}
    for part, (px, py) in zip(spec.parts, corners):
        cones, rods = RETINA[part]
        c.solid(rounded(px + 80, py + 306, px + 556, py + 352, 10), "#5a3a3a", depth=6, width=2.6, edge="#2f1a1a")
        for k in range(14):
            c.solid(ellipse(px + 97 + 34 * k, py + 329, 11, 9), "#8a5a54", depth=3, width=1.4, edge="#2f1a1a")
        if not cones and not rods:                         # fibres gather and leave
            for s in (-1, 1):
                for j in range(5):
                    c.line(smooth([(px + 318 + s * 236, py + 96 + 15 * j), (px + 318 + s * 96, py + 104 + 15 * j), (px + 318 + s * (13 + 13 * (4 - j) * 0.9), py + 170 + 10 * j), (px + 318 + s * (6 + 12 * (4 - j) * 0.9), py + 366)]), 9, "#a5822a")
                    c.line(smooth([(px + 318 + s * 236, py + 96 + 15 * j), (px + 318 + s * 96, py + 104 + 15 * j), (px + 318 + s * (13 + 13 * (4 - j) * 0.9), py + 170 + 10 * j), (px + 318 + s * (6 + 12 * (4 - j) * 0.9), py + 366)]), 6, "#ffe08a")
            continue
        kinds = order.get(part, (1,) * 9)
        for j in range(3):
            c.line(smooth([(px + 80, py + 76 + 13 * j), (px + 318, py + 72 + 13 * j), (px + 556, py + 76 + 13 * j)]), 8, "#a5822a")
            c.line(smooth([(px + 80, py + 76 + 13 * j), (px + 318, py + 72 + 13 * j), (px + 556, py + 76 + 13 * j)]), 5, "#ffe08a")
        for k, cone in enumerate(kinds):
            x = px + 106 + 53 * k
            c.line([(x, py + 116), (x, py + 176)], 8, INK)
            c.line([(x, py + 116), (x, py + 176)], 4, "#cfd8e2")
            if cone:
                tone = ("#e0605a", "#5fb060", "#5a84d0")[k * 2 % 3]
                c.solid([(x - 17, py + 212), (x + 17, py + 212), (x + 4, py + 300), (x - 4, py + 300)], tone, depth=8, width=2.6, edge=mix(tone, "#1c2430", 0.6))
            else:
                tone = "#9a94b8"
                c.solid(rounded(x - 10, py + 208, x + 10, py + 302, 6), tone, depth=7, width=2.6, edge="#3f3a5a")
            for j in range(4):
                w = (14 - 3 * j) if cone else 9
                c.line([(x - w, py + 224 + 19 * j), (x + w, py + 224 + 19 * j)], 2, mix(tone, "#1c2430", 0.45))
            c.solid(ellipse(x, py + 192, 17, 20), mix(tone, "#ffffff", 0.45), depth=8, width=2.4, edge=mix(tone, "#1c2430", 0.6))
            c.solid(ellipse(x, py + 192, 8, 9), "#6a4a8a", depth=3, width=1.4)
    c.solid([(446, 840), (474, 840), (464, 874), (456, 874)], "#5fb060", depth=6, width=2.4, edge="#1f4a24")
    c.text(526, 857, "cone", 25)
    c.solid(rounded(642, 840, 658, 874, 5), "#9a94b8", depth=5, width=2.4, edge="#3f3a5a")
    c.text(700, 857, "rod", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
