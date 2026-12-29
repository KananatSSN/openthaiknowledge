"""Blocked synapses, sources of brain chemicals, nervous systems, messengers and cone cells.

Drawn with the illustration kit from ``otk.sets._support.relay_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .origin_pictures import _brain
from .process_pictures import _letters, _panels

NERVE, NERVE_EDGE = "#f3d27a", "#8a6414"


# ---- Q31: nerve endings on muscle -------------------------------------------
def make_synapse_blocks(spec) -> Path:
    from otk.sets._support.relay_diagrams import SYNAPSES
    c = Canvas(1200, 885)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        released, free, cleared = SYNAPSES[part]
        cx = px + 312
        c.solid([*smooth([(cx - 34, py + 14), (cx - 38, py + 60), (cx - 130, py + 96), (cx - 164, py + 150), (cx - 146, py + 196)]), *smooth([(cx + 146, py + 196), (cx + 164, py + 150), (cx + 130, py + 96), (cx + 38, py + 60), (cx + 34, py + 14)])], NERVE, depth=24, shadow=3, width=3.2, edge=NERVE_EDGE)
        c.solid(rounded(px + 70, py + 282, px + 558, py + 372, 16), "#e08a80", depth=16, width=3, edge="#7a2a24")
        for k in range(12):
            x = px + 92 + 38 * k
            c.line([(x, py + 322), (x, py + 362)], 4, "#b85a50")
        for k, dx in enumerate((-112, -56, 0, 56, 112)):   # vesicles; open ones empty into the gap
            low = released and k % 2 == 0
            x, y = cx + dx, py + (174 if low else 146 - 16 * (k % 2))
            c.solid(ellipse(x, y, 21, 21), "#fff6dc", depth=5, width=2.4, edge=NERVE_EDGE)
            for a in (0, 2.1, 4.2):
                c.solid(ellipse(x + 9 * math.cos(a), y + 9 * math.sin(a), 5, 5), "#2f7fb8", depth=2, width=1)
            if low:
                c.solid([(x - 11, py + 184), (x + 11, py + 184), (x + 11, py + 200), (x - 11, py + 200)], "#fff6dc", depth=0, width=0.1, edge="#fff6dc")
        if part == "botulinum":
            for dx in (-112, -28, 56, 128):
                c.line([(cx + dx - 11, py + 182), (cx + dx + 11, py + 204)], 6, "#c0202a")
                c.line([(cx + dx + 11, py + 182), (cx + dx - 11, py + 204)], 6, "#c0202a")
        count = 0 if not released else (9 if cleared else 26)
        for k in range(count):
            x, y = cx - 146 + 292 * ((k * 0.7549 + 0.2) % 1), py + 212 + 40 * ((k * 0.5698) % 1)
            c.solid(ellipse(x, y, 5.4, 5.4), "#2f7fb8", depth=2, width=1.2)
        for k, dx in enumerate((-120, -60, 0, 60, 120)):   # receptors
            x = cx + dx
            for s in (-1, 1):
                c.solid(smooth([(x + s * 5, py + 268), (x + s * 17, py + 262), (x + s * 18, py + 306), (x + s * 5, py + 302)], True), "#7a6fc0", depth=5, width=2, edge="#3a2f7a")
            if not free:
                c.solid(place([(-13, -9), (13, -9), (7, 8), (-7, 8)], x, py + 262), "#39424e", depth=4, width=1.8)
        for dx in (-90, 90):                               # the enzyme that clears it away
            x, y = cx + dx, py + 268
            c.solid([(x, y), *[(x + 14 * math.cos(math.radians(t)), y + 14 * math.sin(math.radians(t))) for t in range(-50, -311, -20)]], "#4fae6a", depth=4, width=1.8, edge="#1f5a30")
            if not cleared:
                c.line([(x - 13, y - 13), (x + 13, y + 13)], 5, "#c0202a")
                c.line([(x + 13, y - 13), (x - 13, y + 13)], 5, "#c0202a")
    c.solid(ellipse(150, 857, 8, 8), "#2f7fb8", depth=3, width=1.4)
    c.text(276, 857, "acetylcholine", 26)
    for s in (-1, 1):
        c.solid(rounded(480 + s * 11 - 7, 842, 480 + s * 11 + 7, 872, 6), "#7a6fc0", depth=5, width=2, edge="#3a2f7a")
    c.text(576, 857, "receptor", 26)
    c.solid([(750, 857), *[(750 + 15 * math.cos(math.radians(t)), 857 + 15 * math.sin(math.radians(t))) for t in range(-50, -311, -20)]], "#4fae6a", depth=4, width=1.8, edge="#1f5a30")
    c.text(914, 857, "breakdown enzyme", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q32: where brain chemicals come from -----------------------------------
def make_transmitter_sources(spec) -> Path:
    c = Canvas(1240, 900)
    _brain(c)
    c.solid(ellipse(760, 474, 19, 15), "#c0504a", depth=8, width=2.4, edge="#5a1414")
    c.solid(place(ellipse(0, 0, 31, 12), 690, 540, -24), "#2f3440", depth=7, width=2, edge="#101418")
    for k in range(4):
        c.solid(ellipse(724 + 1.5 * k, 604 + 27 * k, 9, 11), "#d9822a", depth=4, width=1.8, edge="#6a3a0a")
    places = {"substantia_nigra": ((690, 540), (1130, 470)), "raphe": ((728, 658), (930, 820)), "pineal": ((760, 474), (1090, 130)), "pituitary": ((536, 606), (250, 730))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q33: nervous systems ---------------------------------------------------
def make_nerve_plans(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef6f8")
    wire, node = "#d9480f", "#ffd43b"

    def ganglion(x, y, r=11.0):
        c.solid(ellipse(x, y, r, r), node, depth=r * 0.4, width=2.4, edge="#8a3a00")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 200
        if part == "hydra":
            body = [(cx - 46, py + 360), (cx + 46, py + 360), *smooth([(cx + 30, py + 330), (cx + 42, py + 240), (cx + 38, py + 156), (cx, py + 130), (cx - 38, py + 156), (cx - 42, py + 240), (cx - 30, py + 330)])]
            arms = [smooth([(cx + s * a, py + 160), (cx + s * b, py + e), (cx + s * d, py + f)]) for s in (-1, 1) for a, b, e, d, f in ((34, 110, 120, 176, 160), (22, 70, 66, 118, 40))]
            for arm in arms:
                c.line(arm, 24, "#3f7a4a")
                c.tube(arm, 18, "#a8d8a0", depth=6)
            c.solid(body, "#a8d8a0", depth=20, shadow=3, width=3, edge="#3f7a4a")
            for arm in arms:
                c.line(arm, 3, wire)
            spots = [(x, y) for y in range(168, 346, 34) for x in ((-24, 0, 24) if (y // 34) % 2 else (-13, 13))]
            for i, (x, y) in enumerate(spots):
                for u, v in spots[i + 1:]:
                    if 0 < math.hypot(x - u, y - v) < 40:
                        c.line([(cx + x, py + y), (cx + u, py + v)], 3, wire)
            for x, y in spots:
                c.solid(ellipse(cx + x, py + y, 4.4, 4.4), wire, depth=0, width=1)
        elif part == "starfish":
            tips = []
            for k in range(5):
                a = math.radians(72 * k - 90)
                for t in (-9, 0, 9):
                    tips.append((cx + (176 if t == 0 else 166) * math.cos(a + math.radians(t * 0.7)), cy + 12 + (176 if t == 0 else 166) * math.sin(a + math.radians(t * 0.7))))
                tips.append((cx + 70 * math.cos(a + math.radians(36)), cy + 12 + 70 * math.sin(a + math.radians(36))))
            c.solid(smooth(tips, True, 6), "#f0a56a", depth=22, shadow=4, width=3.2, edge="#8a4414")
            c.line([(cx + 33 * math.cos(math.radians(t)), cy + 12 + 33 * math.sin(math.radians(t))) for t in range(0, 361, 10)], 7, wire)
            for k in range(5):
                a = math.radians(72 * k - 90)
                c.line([(cx + 33 * math.cos(a), cy + 12 + 33 * math.sin(a)), (cx + 154 * math.cos(a), cy + 12 + 154 * math.sin(a))], 5.4, wire)
        elif part == "planaria":
            body = smooth([(px + 90, cy), (px + 118, cy - 44), (px + 150, cy - 86), (px + 176, cy - 54), (px + 330, cy - 62), (px + 500, cy - 30), (px + 552, cy), (px + 500, cy + 30), (px + 330, cy + 62), (px + 176, cy + 54), (px + 150, cy + 86), (px + 118, cy + 44)], True)
            c.solid(body, "#b9a58a", depth=20, shadow=4, width=3.2, edge="#5a4630")
            for s in (-1, 1):
                c.solid(ellipse(px + 134, cy + s * 46, 11, 9), "#ffffff", depth=0, width=1.8)
                c.solid(ellipse(px + 137, cy + s * 43, 5, 6), "#1c2430", depth=0, width=1)
                c.line(smooth([(px + 150, cy + s * 14), (px + 210, cy + s * 34), (px + 340, cy + s * 38), (px + 516, cy + s * 9)]), 5.4, wire)
            for k in range(8):
                x = px + 206 + 38 * k
                half = 33 - 2.4 * max(0, k - 3) * 1.7
                c.line([(x, cy - half), (x, cy + half)], 3.4, wire)
            for s in (-1, 1):
                ganglion(px + 150, cy + s * 15, 16)
        else:                                              # an ant seen from the side
            for x, reach in ((276, -40), (306, 6), (336, 54)):
                c.line([(px + x, cy + 26), (px + x + reach * 0.6, cy + 80), (px + x + reach, cy + 146)], 8, "#5a2f1c")
            c.line([(px + 146, cy - 32), (px + 104, cy - 92), (px + 66, cy - 78)], 6, "#5a2f1c")
            for x, y, rx, ry in ((456, 4, 108, 62), (308, 0, 66, 40), (178, -2, 56, 50)):
                c.solid(ellipse(px + x, cy + y, rx, ry), "#c98a5a", depth=22, shadow=3, width=3.2, edge="#5a2f1c")
            c.solid(ellipse(px + 160, cy - 16, 12, 15), "#1c2430", depth=4, width=1.6)
            line = smooth([(px + 188, cy - 24), (px + 178, cy + 18), (px + 238, cy + 20), (px + 308, cy + 26), (px + 384, cy + 26), (px + 456, cy + 42), (px + 536, cy + 26)])
            c.line(line, 5.4, wire)
            ganglion(px + 190, cy - 26, 16)
            ganglion(px + 182, cy + 18, 11)
            for x, y in ((276, 23), (308, 26), (340, 27), (400, 30), (438, 40), (476, 41), (514, 34)):
                ganglion(px + x, cy + y, 9.5)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q34: ways a message travels --------------------------------------------
def make_messenger_routes(spec) -> Path:
    from otk.sets._support.relay_diagrams import MESSENGERS
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbf9f4")
    for part, (px, py) in zip(spec.parts, corners):
        neuron, blood, place_ = MESSENGERS[part]
        colour = {"transmitter": "#2f7fb8", "steroid": "#c0482a", "neurohormone": "#8a4fb0", "local": "#3f8f4a"}[part]
        sx, tx, y = px + 150, px + 498, py + 144
        if neuron:                                         # cell body, axon and swollen ending
            end = px + (396 if not blood else 262)
            axon = smooth([(sx, y), ((sx + end) / 2, y - 8), (end, y)])
            for a in (110, 150, 190, 230, 268):
                q = (sx + 74 * math.cos(math.radians(a)), y + 74 * math.sin(math.radians(a)))
                c.line([(sx, y), q], 13, NERVE_EDGE)
                c.line([(sx, y), q], 8, NERVE)
            c.line(axon, 19, NERVE_EDGE)
            c.line(axon, 13, NERVE)
            c.solid(ellipse(sx, y, 45, 41), NERVE, depth=16, shadow=2, width=3, edge=NERVE_EDGE)
            c.solid(ellipse(end, y, 27, 37), NERVE, depth=12, width=3, edge=NERVE_EDGE)
            source = (end + 27, y)
            for k in range(5):
                c.solid(ellipse(end - 7 + 13 * (k % 2), y - 22 + 11 * k, 5.4, 5.4), colour, depth=2, width=1.2)
        else:
            for dx, dy in ((-34, -34), (30, -36), (-38, 30), (32, 32)):
                c.solid(ellipse(sx + dx, y + dy, 40, 37), "#f2c4a0", depth=14, shadow=2, width=2.8, edge="#8a5a2a")
                c.solid(ellipse(sx + dx, y + dy, 14, 13), "#8a6fc0", depth=5, width=1.8, edge="#4a2f7a")
            for k in range(8):
                a = k * math.pi / 4 + 0.35
                c.solid(ellipse(sx + 58 * math.cos(a), y + 56 * math.sin(a), 5.4, 5.4), colour, depth=2, width=1.2)
            source = (sx + 72, y)
        c.solid(ellipse(tx, y, 64, 78), "#cfe3ee", depth=20, shadow=3, width=3, edge="#3f6a84")
        c.solid(ellipse(tx + 12, y + 6, 27, 30), "#8fb0cc", depth=9, width=2.2, edge="#3f5a74")
        if blood:
            c.solid(rounded(px + 60, py + 284, px + 562, py + 364, 38), "#d9564a", depth=22, shadow=2, width=3.2, edge="#7a1f1c")
            for k in range(5):
                c.solid(ellipse(px + 112 + 96 * k, py + 340 - 9 * (k % 2), 22, 14), "#b8342a", depth=7, width=1.8, edge="#7a1f1c")
            for k in range(8):
                c.solid(ellipse(px + 146 + 46 * k, py + 306 + 9 * (k % 3), 5.4, 5.4), "#ffffff", depth=0, width=2.6, edge=colour)
            c.arrow(smooth([(source[0] - (0 if neuron else 30), y + (12 if neuron else 74)), (source[0] + (16 if neuron else -10), y + 90), (source[0] + 40, py + 292)]), 7, INK, 22)
            c.arrow(smooth([(tx - 56, py + 288), (tx - 26, py + 256), (tx - 16, y + 86)]), 7, INK, 22)
        else:
            reach = tx - 64 - 24
            for k in range(6):
                c.solid(ellipse(source[0] + 10 + (reach - source[0]) * ((k * 0.618) % 1), y - 32 + 13 * k, 5.4, 5.4), colour, depth=2, width=1.2)
            if reach - source[0] > 60:
                c.arrow([(source[0] + 20, y), (reach - 6, y)], 7, INK, 22)
        if place_ == "membrane":
            for dy in (-34, 0, 34):
                qx = tx - 64 * math.sqrt(max(0, 1 - (dy / 78) ** 2))
                c.line([(qx - 17, y + dy - 9), (qx - 5, y + dy), (qx - 17, y + dy + 9)], 6, "#3a2f7a")
                c.line([(qx - 5, y + dy), (qx + 13, y + dy)], 6, "#3a2f7a")
        else:
            c.line([(tx - 26, y - 5), (tx - 14, y + 4), (tx - 26, y + 13)], 6, "#3a2f7a")
            c.line([(tx - 14, y + 4), (tx + 2, y + 4)], 6, "#3a2f7a")
            c.solid(ellipse(tx - 28, y + 4, 5.4, 5.4), colour, depth=2, width=1.2)
    c.line([(400, 848), (412, 857), (400, 866)], 6, "#3a2f7a")
    c.line([(412, 857), (432, 857)], 6, "#3a2f7a")
    c.text(506, 857, "receptor", 26)
    c.solid(rounded(640, 844, 696, 870, 12), "#d9564a", depth=6, width=2.2, edge="#7a1f1c")
    c.text(750, 857, "blood", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q35: what rods and cones absorb ----------------------------------------
def make_cone_spectra(spec) -> Path:
    from otk.sets._support.relay_diagrams import CONES
    c = Canvas(1240, 800)
    c.solid(rounded(12, 12, 1228, 788, 30), "#fbfcfd", depth=0, width=2.2, edge="#c3ced9")
    x0, x1, y0, y1 = 130, 1170, 170, 610

    def at(nm, share):
        return x0 + (x1 - x0) * (nm - 380) / 320, y1 - (y1 - y0) * share
    for nm in range(400, 701, 50):
        c.line([at(nm, 0), at(nm, 1.02)], 2, "#e0e6ec")
        c.text(at(nm, 0)[0], 696, str(nm), 27)
    c.line([(x0, y0 - 14), (x0, y1), (x1, y1)], 4.4, INK)
    stops = ((380, "#6a2a9a"), (430, "#3a3fd0"), (470, "#2a8fe0"), (510, "#2fb06a"), (560, "#a5d02a"), (585, "#f5d02a"), (620, "#f0802a"), (660, "#d02a2a"), (700, "#8a1414"))
    for k in range(160):                                   # colours of light under the axis
        nm = 380 + 2 * k
        for (a, p), (b, q) in zip(stops, stops[1:]):
            if a <= nm <= b:
                x = at(nm, 0)[0]
                c.solid([(x, y1 + 18), (x + 8, y1 + 18), (x + 8, y1 + 54), (x, y1 + 54)], mix(p, q, (nm - a) / (b - a)), depth=0, width=0.1, edge=mix(p, q, (nm - a) / (b - a)))
    c.text(650, 744, "wavelength (nm)", 29)
    colours = {"blue": "#2f5fd0", "rod": "#5a6470", "green": "#2f8f3a", "red": "#d0342a"}
    for part, peak in CONES.items():
        curve = [at(nm, math.exp(-((nm - peak) / (33 if part == "blue" else 47)) ** 2)) for nm in range(380, 701, 2)]
        if part == "rod":
            for k in range(0, len(curve) - 6, 9):
                c.line(curve[k:k + 6], 7, colours[part])
        else:
            c.line(curve, 7, colours[part])
    for i, part in enumerate(spec.parts):
        x = at(CONES[part], 1)[0]
        c.badge(x + {"green": -8, "red": 14}.get(part, 0), 116, str(i + 1))
        c.line([(x + {"green": -8, "red": 14}.get(part, 0), 146), (x, y0 - 6)], 3, colours[part])
    return c.save(spec.asset_id)
