"""Synapses, the spinal cord, pupils and pulse, nerves of the head and voltage traces.

Drawn with the illustration kit from ``otk.sets._support.ganglion_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.ganglion_diagrams import PUPILS, TRACES

from .illustration import INK, Canvas, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q31: a synapse and what can go wrong ------------------------------------------------
def make_synapse_faults(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7f9fb")
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 318
        c.solid(smooth([(cx - 34, py + 22), (cx + 34, py + 22), (cx + 42, py + 60), (cx + 150, py + 92), (cx + 168, py + 156), (cx + 120, py + 184), (cx - 120, py + 184), (cx - 168, py + 156), (cx - 150, py + 92), (cx - 42, py + 60)], True, 8), "#f2cf8a", depth=20, shadow=4, width=3.2, edge="#7a5210")
        for x, y in ((-92, 116), (-46, 98), (8, 92), (62, 104), (106, 126), (-22, 134), (36, 140)):
            c.solid(ellipse(cx + x, py + y, 18, 18), "#fdf3d8", depth=4, width=2.4, edge="#a5782a")
            for a, b in ((-5, -4), (6, -3), (0, 6)):
                c.solid(ellipse(cx + x + a, py + y + b, 3.8, 3.8), "#e0602a", depth=1, width=1)
        c.solid([(px + 74, py + 296), (px + 562, py + 296), (px + 562, py + 366), (px + 74, py + 366)], "#e8a8a0", depth=12, width=3, edge="#7a2a24")
        slots = [cx - 168, cx - 84, cx, cx + 84, cx + 168]
        for k, x in enumerate(slots):
            for s in (-1, 1):
                c.solid(rounded(x + s * 15 - 10, py + 272, x + s * 15 + 10, py + 328, 7), "#4a86c8", depth=6, width=2.4, edge="#1f3f6a")
            if part == "plugged":
                c.solid(ellipse(x, py + 266, 16, 11), "#3a3f48", depth=5, width=2.2, edge="#14181e")
        dots = {"normal": [(-168, 262), (0, 262), (-62, 208), (40, 214), (112, 204)],
                "no_enzyme": [(s - cx, 262) for s in slots] + [(-196, 214), (-150, 232), (-122, 206), (-92, 228), (-58, 210), (-28, 230), (4, 208), (34, 232), (60, 212), (96, 230), (128, 206), (156, 230), (190, 214)],
                "plugged": [(-170, 214), (-110, 226), (-52, 210), (2, 226), (52, 210), (114, 224), (166, 212)], "silent": []}[part]
        for a, b in dots:
            c.solid(ellipse(cx + a, py + b, 7.4, 7.4), "#e0602a", depth=3, width=1.8, edge="#6a2408")
        if part != "no_enzyme":
            for x in (-126, 42, 126):
                pac = [(cx + x, py + 252)] + [(cx + x + 17 * math.cos(math.radians(a)), py + 252 + 17 * math.sin(math.radians(a))) for a in range(-50, -311, -15)]
                c.solid(pac, "#4aa86a", depth=5, width=2.2, edge="#1a5a30")
        if part in ("normal", "no_enzyme"):
            for x in ([slots[0], slots[2]] if part == "normal" else slots):
                c.arrow([(x, py + 290), (x, py + 354)], 6, "#fff4c8", 19)
    c.solid(ellipse(70, 857, 9, 9), "#e0602a", depth=3, width=1.8, edge="#6a2408")
    c.text(172, 857, "transmitter", 25)
    pac = [(330, 857)] + [(330 + 17 * math.cos(math.radians(a)), 857 + 17 * math.sin(math.radians(a))) for a in range(-50, -311, -15)]
    c.solid(pac, "#4aa86a", depth=5, width=2.2, edge="#1a5a30")
    c.text(410, 857, "enzyme", 25)
    c.solid(rounded(548, 836, 566, 878, 7), "#4a86c8", depth=5, width=2.2, edge="#1f3f6a")
    c.solid(rounded(576, 836, 594, 878, 7), "#4a86c8", depth=5, width=2.2, edge="#1f3f6a")
    c.text(664, 857, "receptor", 25)
    c.solid(ellipse(826, 857, 16, 11), "#3a3f48", depth=5, width=2.2, edge="#14181e")
    c.text(884, 857, "drug", 25)
    c.arrow([(1000, 857), (1052, 857)], 6, "#c89a2a", 19)
    c.text(1096, 857, "ions", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q32: the spinal cord cut across -----------------------------------------------------------
def make_spinal_cord_cut(spec) -> Path:
    c = Canvas(1200, 760)
    cx, cy = 600, 380
    for s in (-1, 1):
        back = smooth([(cx + s * 130, cy - 120), (cx + s * 260, cy - 158), (cx + s * 390, cy - 92), (cx + s * 478, cy - 8)])
        front = smooth([(cx + s * 140, cy + 116), (cx + s * 260, cy + 136), (cx + s * 380, cy + 76), (cx + s * 478, cy - 4)])
        out = smooth([(cx + s * 460, cy - 6), (cx + s * 510, cy + 22), (cx + s * 560, cy + 78)])
        for line, wide in ((back, 34), (front, 34), (out, 54)):
            c.line(line, wide + 7, "#7a5a18")
        for line, wide in ((back, 34), (front, 34), (out, 54)):
            c.line(line, wide, "#f2d48a")
        for line in (back, front):
            c.line(line, 3, "#c8a04a")
        for d in (-13, 0, 13):
            c.line([(x + d * 0.7, y - d * 0.7) for x, y in out], 3, "#c8a04a")
        c.solid(ellipse(cx + s * 300, cy - 146, 62, 43, 9 * s), "#e8a85a", depth=15, shadow=3, width=3.4, edge="#7a4a10")
        for a, b in ((-32, -6), (-10, 12), (-4, -16), (18, 0), (36, 12), (34, -14)):
            c.solid(ellipse(cx + s * 300 + a, cy - 146 + b, 10, 10), "#8f7fd0", depth=3, width=2, edge="#3a2f70")
    cord = smooth([(cx - 9, cy - 196), (cx - 110, cy - 200), (cx - 206, cy - 110), (cx - 216, cy + 20), (cx - 158, cy + 152), (cx - 60, cy + 204), (cx - 10, cy + 196), (cx, cy + 118),
                   (cx + 10, cy + 196), (cx + 60, cy + 204), (cx + 158, cy + 152), (cx + 216, cy + 20), (cx + 206, cy - 110), (cx + 110, cy - 200), (cx + 9, cy - 196), (cx, cy - 128)], True)
    c.solid(cord, "#fbf3e0", depth=20, shadow=6, width=4, edge="#7a5a18")
    for k in range(190):
        t, r = k * 2.4, 13.4 * math.sqrt(k)
        x, y = cx + r * 1.12 * math.cos(t), cy + r * math.sin(t)
        if ((x - cx) / 196) ** 2 + ((y - cy) / 178) ** 2 > 1 or abs(x - cx) < 17:
            continue
        c.solid(ellipse(x, y, 6.6, 6.6), "#fffdf4", depth=0, width=2.3, edge="#d9b45a")
        c.solid(ellipse(x, y, 2, 2), "#a5782a", depth=0, width=0.6)
    grey = [(0, -24), (42, -38), (74, -104), (104, -146), (124, -126), (104, -60), (86, -8), (118, 50), (122, 104), (82, 122), (46, 82), (30, 28)]
    wing = [(cx + x, cy + y) for x, y in grey] + [(cx, cy + 24)] + [(cx - x, cy + y) for x, y in reversed(grey[1:])]
    c.solid(smooth(wing, True), "#b8a4b0", depth=14, shadow=2, width=3.2, edge="#5a4452")
    for s in (-1, 1):
        for a, b in ((94, 92), (74, 62), (100, 60), (92, -98), (74, -62), (62, 0)):
            c.solid(ellipse(cx + s * a, cy + b, 10, 9), "#7a5a90", depth=3, width=1.8, edge="#3a2450")
    c.solid(ellipse(cx, cy - 2, 9, 11), "#ffffff", depth=0, width=2.8, edge="#5a4452")
    tips = {"white": ((cx - 150, cy + 60), (300, 660)), "grey": ((cx + 84, cy + 80), (830, 690)), "ganglion": ((cx - 300, cy - 150), (170, 90)), "nerve": ((cx + 530, cy + 44), (1090, 610))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q33: pupil and pulse ---------------------------------------------------------------------------
def make_pupil_and_pulse(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f8fa")
    for part, (px, py) in zip(spec.parts, corners):
        wide, beats = PUPILS[part]
        cx, cy = px + 318, py + 128
        lid = smooth([(cx - 176, cy + 6), (cx - 96, cy - 66), (cx, cy - 92), (cx + 96, cy - 66), (cx + 176, cy + 6)]) + smooth([(cx + 176, cy + 6), (cx + 88, cy + 66), (cx, cy + 82), (cx - 88, cy + 66), (cx - 176, cy + 6)])[1:-1]
        c.solid(lid, "#ffffff", depth=8, shadow=4, width=4.4, edge="#3a2a24")
        c.solid(ellipse(cx, cy - 4, 74, 74), "#8a5a34", depth=17, width=3.2, edge="#3a2210")
        for k in range(28):
            t = math.tau * k / 28
            c.line([(cx + 44 * math.cos(t), cy - 4 + 44 * math.sin(t)), (cx + 67 * math.cos(t), cy - 4 + 67 * math.sin(t))], 2.4, "#c8925a")
        c.solid(ellipse(cx, cy - 4, 6.8 * wide, 6.8 * wide), "#0f1216", depth=3, width=2)
        c.solid(ellipse(cx + 17, cy - 22, 8, 8), "#ffffff", depth=0, width=0.6, edge="#ffffff")
        for a in (-140, -92, -44, 4, 52, 100, 144):
            top = cy - 92 + 88 * (abs(a) / 176) ** 1.8
            c.line([(cx + a, top + 2), (cx + a * 1.12, top - 21)], 4, "#3a2a24")
        c.text(cx + 206, cy - 86, f"{wide} mm", 25)
        c.solid(rounded(px + 74, py + 240, px + 562, py + 366, 12), "#fdf3f0", depth=0, width=2.4, edge="#e0b0a4")
        for k in range(1, 16):
            c.line([(px + 74 + 30.5 * k, py + 242), (px + 74 + 30.5 * k, py + 364)], 1.4, "#f0cec4")
        for k in range(1, 4):
            c.line([(px + 76, py + 240 + 31.5 * k), (px + 560, py + 240 + 31.5 * k)], 1.4, "#f0cec4")
        step = 470 / beats
        trace = [(px + 82, py + 316)]
        for k in range(beats):
            x = px + 83 + step * (k + 0.5)
            trace += [(x - 17, py + 316), (x - 12, py + 308), (x - 8, py + 316), (x - 5, py + 322), (x, py + 256), (x + 5, py + 334), (x + 9, py + 316), (x + 15, py + 316), (x + 20, py + 305), (x + 25, py + 316)]
        c.line([*trace, (px + 554, py + 316)], 4.4, "#b0202a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q35: four nerves of the head ---------------------------------------------------------------------
def make_four_head_nerves(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8faf8")
    yellow, brown = "#f2cc4a", "#7a5a08"

    def nerve(points, wide=15):
        c.line(smooth(points), wide + 6, brown)
        c.line(smooth(points), wide, yellow)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 204
        if part in ("sight", "turn"):
            ex, ey = cx - 30, cy + 6
            nerve([(ex + 90, ey + 8), (ex + 156, ey + 22), (ex + 236, ey + 20)], 25)
            if part == "turn":
                for y0, y1 in ((-108, -46), (112, 74)):
                    muscle = smooth([(ex - 30, ey + y0 * 0.98), (ex + 60, ey + y0 * 1.12), (ex + 150, ey + y0 * 0.86), (ex + 226, ey + y1)]) + smooth([(ex + 226, ey + y1 + (17 if y0 < 0 else -17)), (ex + 146, ey + y0 * 0.6), (ex + 60, ey + y0 * 0.82), (ex - 26, ey + y0 * 0.86)])
                    c.solid(muscle, "#d9605a", depth=10, shadow=2, width=2.8, edge="#6a1a18")
            c.solid(ellipse(ex, ey, 106, 106), "#fdfbf6", depth=26, shadow=5, width=3.4, edge="#5a5048")
            if part == "sight":
                c.solid(ellipse(ex, ey, 92, 92), "#eaf4fa", depth=0, width=2, edge="#c8a89a")
                arc = [(ex + 86 * math.cos(math.radians(a)), ey + 86 * math.sin(math.radians(a))) for a in range(-112, 113, 8)]
                c.line(arc, 13, "#e0705a")
                c.solid(ellipse(ex - 64, ey, 17, 42), "#c8e2f2", depth=6, width=2.6, edge="#4a7a9a")
                for y in (-30, 0, 30):
                    c.arrow([(px + 72 + (18 if y else 0), ey + y * 1.5), (ex + 56, ey - y * 0.7)], 4.6, "#e8a020", 17)
            else:
                nerve([(ex + 236, ey - 92), (ex + 176, ey - 74), (ex + 132, ey - 84)], 9)
                nerve([(ex + 236, ey - 92), (ex + 206, ey + 4), (ex + 144, ey + 84)], 9)
                c.arrow([(ex - 128, ey + 58), (ex - 140, ey), (ex - 124, ey - 62)], 8, "#2a6fb0", 25)
            c.solid(smooth([(ex - 84, ey - 60), (ex - 126, ey - 30), (ex - 132, ey), (ex - 126, ey + 30), (ex - 84, ey + 60)]), "#cfe6f4", depth=5, width=2.8, edge="#4a7a9a")
        elif part == "face":
            head = smooth([(cx + 60, py + 28), (cx - 40, py + 26), (cx - 106, py + 72), (cx - 120, py + 132), (cx - 156, py + 192), (cx - 124, py + 208), (cx - 134, py + 240), (cx - 124, py + 262), (cx - 126, py + 304), (cx - 72, py + 326), (cx - 14, py + 318), (cx - 2, py + 370), (cx + 122, py + 370), (cx + 124, py + 270), (cx + 162, py + 172), (cx + 138, py + 74)], True)
            c.solid(head, "#f6d3b8", depth=18, shadow=4, width=3.2, edge="#8a5a3a")
            c.solid(ellipse(cx + 74, py + 206, 18, 29), "#f0bfa0", depth=5, width=2.6, edge="#8a5a3a")
            c.solid(ellipse(cx - 86, py + 146, 11, 7), "#ffffff", depth=0, width=2.6)
            c.solid(ellipse(cx - 89, py + 146, 4, 5), INK, depth=0, width=1)
            c.line(smooth([(cx - 126, py + 256), (cx - 100, py + 258), (cx - 82, py + 252)]), 3.6, "#8a4a3a")
            for ends in ([(cx - 10, py + 126), (cx - 66, py + 104)], [(cx - 20, py + 190), (cx - 82, py + 206)], [(cx - 2, py + 246), (cx - 62, py + 288)]):
                nerve([(cx + 44, py + 176), *ends], 9)
            for a in ((-40, 112, -72, 72), (-54, 200, -98, 184), (-36, 268, -90, 282)):
                nerve([(cx + a[0], py + a[1]), (cx + a[2], py + a[3])], 5)
            nerve([(cx + 44, py + 176), (cx + 104, py + 160)], 17)
            c.solid(ellipse(cx + 48, py + 175, 21, 17), "#e8b030", depth=7, width=2.8, edge=brown)
        else:
            c.solid(smooth([(px + 176, py + 66), (px + 112, py + 82), (px + 84, py + 158), (px + 104, py + 238), (px + 124, py + 320), (px + 166, py + 334), (px + 186, py + 280), (px + 206, py + 226), (px + 216, py + 116)], True), "#f3c8a8", depth=15, shadow=4, width=3.2, edge="#8a5a3a")
            c.line(smooth([(px + 188, py + 108), (px + 130, py + 106), (px + 114, py + 176), (px + 142, py + 246), (px + 154, py + 296)]), 5, "#c08a64")
            c.solid([(px + 180, py + 178), (px + 306, py + 184), (px + 306, py + 222), (px + 180, py + 220)], "#e8a888", depth=5, width=2.8, edge="#8a5a3a")
            c.solid(ellipse(px + 308, py + 203, 8, 26, 8), "#fdf3e0", depth=3, width=2.6, edge="#7a5a3a")
            c.line([(px + 314, py + 192), (px + 334, py + 180), (px + 350, py + 194), (px + 366, py + 198)], 8, "#8a7a6a")
            nerve([(px + 440, py + 236), (px + 500, py + 206), (px + 556, py + 196)], 21)
            nerve([(px + 412, py + 140), (px + 480, py + 176), (px + 540, py + 194)], 9)
            for a, b, rx, ry, t in ((394, 112, 40, 23, -62), (426, 124, 42, 21, -8), (396, 146, 41, 19, 26)):
                ring = [*ellipse(px + a, py + b, rx, ry, t)]
                c.line([*ring, ring[0]], 15, "#4a5a8a")
                c.line([*ring, ring[0]], 9, "#b8c8f0")
            c.solid(ellipse(px + 386, py + 184, 27, 24), "#b8c8f0", depth=8, width=2.8, edge="#4a5a8a")
            spiral = [(px + 420 + (56 - 0.058 * k) * math.cos(math.radians(k - 150)), py + 252 + (56 - 0.058 * k) * math.sin(math.radians(k - 150))) for k in range(0, 860, 12)]
            c.line(spiral, 25, "#4a5a8a")
            c.line(spiral, 18, "#b8c8f0")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q37: four voltage traces ----------------------------------------------------------------------------
def make_four_voltage_traces(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfcfd")
    for part, (px, py) in zip(spec.parts, corners):
        rest, far = TRACES[part]
        left, right = px + 128, px + 556
        y = lambda mv: py + 340 - (mv + 90) * 1.92
        for mv in (-80, -40, 0, 40):
            c.line([(left, y(mv)), (right, y(mv))], 1.8, "#dde4ea")
            c.text(px + 94, y(mv), str(mv).replace("-", "−"), 23)
        c.solid(rounded(left + 118, py + 344, left + (200 if part != "rod" else 300), py + 366, 5), "#f6c83a" if part == "rod" else "#9aa6b2", depth=4, width=2.2, edge="#7a5a08" if part == "rod" else "#4a5662")
        c.line([(left, py + 62), (left, py + 342)], 4, INK)
        x = lambda t: left + 4.2 * t
        if part == "impulse":
            pts = smooth([(30, rest), (36, -62), (41, -50), (45, 0), (49, far), (53, far - 14), (58, -40), (63, -78), (70, -82), (84, -72)])
        elif part == "rod":
            pts = smooth([(30, rest), (37, -58), (46, far), (60, far), (70, far + 1), (78, -52), (88, rest)])
        else:
            pts = smooth([(30, rest), (37, rest + (far - rest) * 0.7), (45, far), (56, rest + (far - rest) * 0.5), (72, rest + (far - rest) * 0.1), (86, rest)])
        c.line([(x(0), y(rest)), (x(28), y(rest)), *[(x(t), y(v)) for t, v in pts], (x(100), y(rest))], 6, "#c0303a")
    c.text(92, 857, "mV", 25)
    c.solid(rounded(330, 846, 404, 868, 5), "#f6c83a", depth=4, width=2.2, edge="#7a5a08")
    c.text(472, 857, "light on", 25)
    c.solid(rounded(690, 846, 764, 868, 5), "#9aa6b2", depth=4, width=2.2, edge="#4a5662")
    c.text(916, 857, "signal from a nerve", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
