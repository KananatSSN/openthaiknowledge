"""Work and molecules of the cell membrane, doors of a mitochondrion, sugar chains and ways across.

Drawn with the illustration kit from ``otk.sets._support.border_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

HEAD, HEAD_EDGE, TAIL = "#f0a04a", "#8a4f14", "#c98a3a"
VIOLET, VIOLET_EDGE = "#8f74c8", "#43307a"
RED, BLUE, GREEN = "#d0304a", "#2f7fb8", "#3f9a5a"


def _sheet(c: Canvas, x0: float, x1: float, y: float, gaps=(), r: float = 10) -> None:
    """A double layer of lipids from x0 to x1, left open at the gaps (centre, half width)."""
    count = int((x1 - x0) // (2 * r + 1))
    step = (x1 - x0) / count
    for k in range(count):
        x = x0 + step * (k + 0.5)
        if any(abs(x - g) < half for g, half in gaps):
            continue
        for s in (-1, 1):
            for d in (-0.35, 0.35):
                c.line([(x + d * r, y + s * r * 2.6), (x + d * r, y + s * 3)], 2.6, TAIL)
            c.solid(ellipse(x, y + s * r * 3.2, r, r), HEAD, depth=r * 0.5, width=1.8, edge=HEAD_EDGE)


def _pore(c: Canvas, x: float, y: float, half: float = 40, colour: str = VIOLET, edge: str = VIOLET_EDGE, tall: float = 56) -> None:
    """Two halves of a channel with a clear way between them."""
    for s in (-1, 1):
        c.solid(smooth([(x + s * 13, y - tall), (x + s * half, y - tall + 6), (x + s * (half + 5), y), (x + s * half, y + tall - 6), (x + s * 13, y + tall), (x + s * 10, y)], True), colour, depth=11, shadow=2, width=2.8, edge=edge)


def _dot(c: Canvas, x: float, y: float, colour: str = RED, r: float = 11) -> None:
    c.solid(ellipse(x, y, r, r), colour, depth=r * 0.5, width=1.8, edge=mix(colour, "#1c2430", 0.55))


def _sugar_hex(c: Canvas, x: float, y: float, r: float = 16, colour: str = "#f2c230", turn: float = 0) -> None:
    c.solid([(x + r * math.cos(math.radians(60 * k + turn)), y + r * math.sin(math.radians(60 * k + turn))) for k in range(6)], colour, depth=r * 0.4, width=2, edge="#7a5a0a")


# ---- Q1: what a membrane does -----------------------------------------------
def make_surface_duties(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f3f8fc")
    for part, (px, py) in zip(spec.parts, corners):
        cx, y = px + 312, py + 206
        if part == "junction":                             # two membranes held by tubes
            for s in (-1, 1):
                _sheet(c, px + 82, px + 552, y + s * 56, gaps=((cx - 130, 40), (cx, 40), (cx + 130, 40)))
            for k in range(-1, 2):
                x = cx + 130 * k
                for s in (-1, 1):
                    c.solid(rounded(x + s * 21 - 11, y - 106, x + s * 21 + 11, y + 106, 10), VIOLET, depth=9, shadow=2, width=2.6, edge=VIOLET_EDGE)
            c.arrow([(cx, y - 138), (cx, y + 146)], 7, RED, 23)
            for x, dy in ((cx - 130, -136), (cx - 130, 20), (cx + 130, 132), (cx + 130, -30)):
                _dot(c, x, y + dy, RED, 9)
            continue
        if part == "barrier":
            _sheet(c, px + 82, px + 552, y)
            for x, d in ((-160, 0), (0, 12), (160, 0)):
                bounce = cx + x
                c.arrow([(bounce - 44, y - 122 + d), (bounce, y - 50), (bounce + 48, y - 118 + d)], 7, INK, 21)
                _sugar_hex(c, bounce - 58, y - 134 + d, 17, "#7fb8e0")
            for x, dy in ((-190, 92), (-92, 120), (12, 86), (104, 124), (196, 92)):
                _dot(c, cx + x, y + dy, GREEN, 13)
        elif part == "gate":
            _sheet(c, px + 82, px + 552, y, gaps=((cx - 116, 46), (cx + 116, 46)))
            _pore(c, cx - 116, y)
            _pore(c, cx + 116, y, colour="#5fb08a", edge="#1f5a44")
            c.arrow([(cx - 116, y - 128), (cx - 116, y + 132)], 7, RED, 23)
            c.arrow([(cx + 116, y + 128), (cx + 116, y - 132)], 7, BLUE, 23)
            for dx, dy in ((-46, -104), (38, -126), (52, -84), (-40, 104)):
                _dot(c, cx - 116 + dx, y + dy, RED)
            for dx, dy in ((-44, 102), (42, 122), (50, 84), (42, -104)):
                _dot(c, cx + 116 + dx, y + dy, "#3f8fd0")
        else:                                              # receptor, then a chain of messengers
            _sheet(c, px + 82, px + 552, y, gaps=((cx - 90, 44),))
            x = cx - 90
            c.solid([(x - 38, y - 84), (x - 14, y - 84), (x, y - 62), (x + 14, y - 84), (x + 38, y - 84), (x + 30, y + 54), (x - 30, y + 54)], VIOLET, depth=14, shadow=2, width=3, edge=VIOLET_EDGE)
            c.solid([(x, y - 122), (x + 24, y - 96), (x, y - 68), (x - 24, y - 96)], RED, depth=9, width=2.4, edge="#5a0f1c")
            for dx, dy in ((92, -112), (170, -92), (-94, -120)):
                c.solid([(x + dx, y + dy - 18), (x + dx + 17, y + dy), (x + dx, y + dy + 18), (x + dx - 17, y + dy)], RED, depth=7, width=2, edge="#5a0f1c")
            for a, b in (((x + 34, y + 84), (x + 92, y + 98)), ((x + 154, y + 104), (x + 208, y + 104))):
                c.arrow([a, b], 7, INK, 21)
            for dx, dy, tone in ((0, 88, "#f0c23a"), (124, 104, "#6fb8d8"), (244, 104, "#7fc07a")):
                c.solid(ellipse(x + dx, y + dy, 28, 24), tone, depth=11, shadow=2, width=2.6, edge=mix(tone, "#1c2430", 0.6))
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q2: molecules of a membrane --------------------------------------------
def make_membrane_molecules(spec) -> Path:
    c = Canvas(1240, 780)
    c.solid(rounded(12, 12, 1228, 768, 30), "#f3f8fc", depth=0, width=2.2, edge="#c3ced9")
    y, r = 430, 19
    count = 28
    skip = {8, 9, 10, 19, 20, 21}
    for k in range(count):
        x = 71 + 40.6 * k
        if k in skip:
            continue
        for s in (-1, 1):
            for d in (-7, 7):
                c.line(smooth([(x + d, y + s * 70), (x + d + 3, y + s * 48), (x + d - 3, y + s * 26), (x + d, y + s * 6)]), 4.6, TAIL)
            c.solid(ellipse(x, y + s * 86, r, r), HEAD, depth=9, width=2.4, edge=HEAD_EDGE)
    for x, s in ((254, -1), (742, 1), (1106, -1)):         # rings between the tails
        x += 0.3
        for k, (dx, dy) in enumerate(((0, 52), (0, 33), (0, 14))):
            c.solid([(x + dx + 12 * math.cos(math.radians(60 * j + 30)), y + s * dy + 12 * math.sin(math.radians(60 * j + 30))) for j in range(6)], "#5fb878", depth=4, width=2.4, edge="#1f5a30")
        c.solid(ellipse(x, y + s * 68, 6, 6), RED, depth=2, width=1.6, edge="#5a0f1c")
    gx = 71 + 40.6 * 9                                     # protein carrying a branched sugar chain
    c.solid(smooth([(gx - 46, y - 128), (gx, y - 146), (gx + 48, y - 122), (gx + 42, y - 40), (gx + 52, y + 40), (gx + 40, y + 122), (gx - 12, y + 138), (gx - 50, y + 112), (gx - 40, y + 30), (gx - 52, y - 40)], True), "#e07a8f", depth=32, shadow=4, width=3.6, edge="#7a2438")
    chain = [(gx, y - 160), (gx, y - 194), (gx - 28, y - 218), (gx - 56, y - 242), (gx + 28, y - 218), (gx + 56, y - 242), (gx + 56, y - 276), (gx - 56, y - 276)]
    for a, b in ((0, 1), (1, 2), (2, 3), (1, 4), (4, 5), (5, 6), (3, 7)):
        c.line([chain[a], chain[b]], 5, "#7a5a0a")
    for k, q in enumerate(chain):
        _sugar_hex(c, *q, 16, "#f2c230" if k < 4 else "#7fc0e0", 30)
    px = 71 + 40.6 * 20                                    # channel with ions
    for s in (-1, 1):
        c.solid(smooth([(px + s * 17, y - 124), (px + s * 52, y - 116), (px + s * 58, y), (px + s * 52, y + 116), (px + s * 17, y + 124), (px + s * 13, y)], True), VIOLET, depth=18, shadow=4, width=3.6, edge=VIOLET_EDGE)
    for dx, dy in ((0, -170), (-44, -196), (40, -210), (4, -62), (-3, 32), (2, 158), (42, 184), (-34, 200)):
        _dot(c, px + dx, y + dy, "#3f8fd0", 10)
    places = {"phospholipid": ((71 + 40.6 * 14, 516), (640, 660)), "glycoprotein": ((gx + 14, 470), (gx + 60, 670)),
              "cholesterol": ((254, 397), (150, 230)), "channel": ((px + 38, 400), (px + 176, 230))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q5: doors of a mitochondrion -------------------------------------------
def _tag(c: Canvas, x: float, y: float, words: str, colour: str, half: float) -> None:
    c.solid(rounded(x - half, y - 23, x + half, y + 23, 22), colour, depth=8, shadow=2, width=2.4)
    c.text(x, y, words, 23)


def make_mitochondrion_doors(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fff5ec")
    for part, (px, py) in zip(spec.parts, corners):
        cx, y = px + 312, py + 206
        c.solid(rounded(px + 74, y + 34, px + 562, py + 379, 16), "#fbdcc0", depth=0, width=0.1, edge="#fbdcc0")
        door = {"oxygen": ()}.get(part, ((cx, 46),))
        _sheet(c, px + 82, px + 554, y, gaps=door)
        if part == "electrons":                            # carrier takes electrons, NADH stays outside
            c.solid(ellipse(cx, y, 52, 58), "#5fb08a", depth=22, shadow=2, width=3, edge="#1f5a44")
            _tag(c, cx - 152, y - 112, "NADH", "#f6c6d4", 52)
            _tag(c, cx + 156, y - 112, "NAD⁺", "#e3e7ec", 52)
            c.arrow(smooth([(cx - 92, y - 112), (cx - 10, y - 92), (cx + 94, y - 112)]), 6, INK, 20)
            c.arrow([(cx, y - 88), (cx, y + 92)], 7, "#e0901a", 23)
            for dy in (-64, -8):
                for s in (-1, 1):
                    c.solid(ellipse(cx + s * 21, y + dy, 14, 14), "#ffe27a", depth=4, width=2, edge="#7a5a0a")
                    c.text(cx + s * 21, y + dy - 1, "e⁻", 15)
            _tag(c, cx - 152, y + 116, "NAD⁺", "#e3e7ec", 52)
            _tag(c, cx + 156, y + 116, "NADH", "#f6c6d4", 52)
            c.arrow(smooth([(cx - 92, y + 116), (cx, y + 128), (cx + 94, y + 116)]), 6, INK, 20)
        elif part == "oxygen":
            for x in (-120, 0, 120):
                c.arrow([(cx + x, y - 84), (cx + x, y + 92)], 7, BLUE, 23)
            for x, dy in ((-120, -118), (0, -118), (120, -118), (-176, -84), (60, -88), (182, -92), (-120, 124), (0, 124), (120, 124)):
                for s in (-1, 1):
                    _dot(c, cx + x + s * 9, y + dy, "#6fb8e8", 13)
        elif part == "pyruvate":
            _pore(c, cx, y)
            c.arrow([(cx, y - 84), (cx, y + 90)], 7, INK, 23)
            for x, dy in ((0, -118), (-150, -106), (150, -110), (0, 124)):
                c.line([(cx + x - 30, y + dy), (cx + x + 30, y + dy)], 6, INK)
                for k in range(-1, 2):
                    _dot(c, cx + x + 30 * k, y + dy, "#5a6270", 14)
        else:                                              # one in for one out
            c.solid(ellipse(cx, y, 58, 58), VIOLET, depth=22, shadow=2, width=3, edge=VIOLET_EDGE)
            c.arrow(smooth([(cx - 88, y - 104), (cx - 26, y - 40), (cx - 26, y + 40), (cx - 84, y + 104)]), 7, INK, 22)
            c.arrow(smooth([(cx + 88, y + 104), (cx + 26, y + 40), (cx + 26, y - 40), (cx + 84, y - 104)]), 7, RED, 22)
            for x, dy, words, tone in ((-146, -112, "ADP", "#d9e4ee"), (-146, 116, "ADP", "#d9e4ee"), (146, 116, "ATP", "#ffd76a"), (146, -112, "ATP", "#ffd76a")):
                _tag(c, cx + x, y + dy, words, tone, 44)
    c.solid(rounded(414, 844, 446, 870, 6), "#fbdcc0", depth=3, width=2, edge="#b98a5a")
    c.text(666, 857, "inside of the mitochondrion", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q9: where long sugars are found ----------------------------------------
def make_sugar_chain_places(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6f8ee")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 200
        if part == "pectin":                               # layer that glues four plant cells
            c.solid(rounded(px + 82, py + 34, px + 552, py + 360, 26), "#f0a04a", depth=10, shadow=4, width=3, edge="#8a4f14")
            for s in (-1, 1):
                for t in (-1, 1):
                    x, y = px + 317 + s * 117, py + 197 + t * 81
                    c.solid(rounded(x - 102, y - 66, x + 102, y + 66, 22), "#cfe3b0", depth=0, width=2.6, edge="#4f7a2a")
                    c.solid(rounded(x - 90, y - 54, x + 90, y + 54, 16), "#eef6dc", depth=12, width=2, edge="#7a9a4a")
                    c.solid(ellipse(x + 34, y + 8, 22, 20), "#b9a0d0", depth=9, width=2, edge="#5a3f7a")
            c.arrow([(px + 317, py + 108), (px + 317, py + 172)], 7, INK, 22)
        elif part == "cellulose":                          # crossed straight fibres
            for tilt, tone in ((-24, "#b9d38a"), (24, "#8fba5a")):
                for k in range(-4, 5):
                    t = math.radians(tilt)
                    reach = 214 if abs(k) < 3 else 214 - 38 * (abs(k) - 2)
                    ends = [(cx + s * reach * math.cos(t) - 30 * k * math.sin(t) * 0.86, cy + s * reach * math.sin(t) * 0.62 + 27 * k) for s in (-1, 1)]
                    c.line(ends, 17, "#3f5a1a")
                    c.tube(ends, 12, tone, depth=5)
        elif part == "chitin":                             # crab
            for s in (-1, 1):
                for k in range(3):
                    c.line(smooth([(cx + s * 90, cy + 26 + 22 * k), (cx + s * (160 + 6 * k), cy + 16 + 38 * k), (cx + s * (176 - 6 * k), cy + 84 + 28 * k)]), 15, "#7a1f10")
                    c.line(smooth([(cx + s * 90, cy + 26 + 22 * k), (cx + s * (160 + 6 * k), cy + 16 + 38 * k), (cx + s * (176 - 6 * k), cy + 84 + 28 * k)]), 9, "#e0583a")
                c.line(smooth([(cx + s * 96, cy - 6), (cx + s * 168, cy - 30), (cx + s * 160, cy - 78)]), 26, "#7a1f10")
                c.line(smooth([(cx + s * 96, cy - 6), (cx + s * 168, cy - 30), (cx + s * 160, cy - 78)]), 19, "#e0583a")
                c.solid(place([(0, 0), *smooth([(0, 0), (-36, -26), (-34, -72), (-6, -88)])[1:], (-4, -52), (14, -84), *smooth([(14, -84), (36, -52), (26, -14), (0, 0)])[1:-1]], cx + s * 158, cy - 66, s * 8), "#e8694a", depth=13, shadow=2, width=2.8, edge="#7a1f10")
                c.line([(cx + s * 28, cy - 58), (cx + s * 34, cy - 88)], 7, "#7a1f10")
                c.solid(ellipse(cx + s * 34, cy - 92, 11, 11), "#1c2430", depth=3, width=1.6)
            c.solid(smooth([(cx - 134, cy + 4), (cx - 96, cy - 50), (cx, cy - 68), (cx + 96, cy - 50), (cx + 134, cy + 4), (cx + 84, cy + 70), (cx, cy + 90), (cx - 84, cy + 70)], True), "#e8694a", depth=34, shadow=5, width=3.6, edge="#7a1f10")
            for x, dy, r in ((-58, -8, 11), (56, -10, 11), (0, 22, 13), (-34, 48, 8), (36, 46, 8)):
                c.solid(ellipse(cx + x, cy + dy, r, r * 0.8), "#f2a084", depth=3, width=1.4, edge="#a53a20")
        else:                                              # grains, and the branching chain inside one
            for x, y, rx, ry in ((-176, -74, 56, 44), (-188, 66, 48, 58), (-98, 4, 44, 36)):
                c.solid(ellipse(cx + x, cy + y, rx, ry), "#e4dcf0", depth=18, shadow=3, width=2.8, edge="#5a4a7a")
                for share in (0.68, 0.36):
                    c.outline(ellipse(cx + x - 6, cy + y + 4, rx * share, ry * share), 2, "#9a8aba")
            chains = [[(cx - 20 + 30 * k, cy + 4) for k in range(8)]]
            chains.append([(cx + 40 + 24 * k, cy + 4 - 26 * k) for k in range(1, 6)])
            chains.append([(cx + 70 + 24 * k, cy + 4 + 26 * k) for k in range(1, 6)])
            chains.append([(cx + 112 + 30 * k, cy - 74) for k in range(1, 4)])
            chains.append([(cx + 118 + 30 * k, cy + 56) for k in range(1, 4)])
            for start, chain in zip((None, (cx + 40, cy + 4), (cx + 70, cy + 4), (cx + 112, cy - 74), (cx + 118, cy + 56)), chains):
                c.line(([start] if start else []) + chain, 5, "#7a5a0a")
            for chain in chains:
                for q in chain:
                    _sugar_hex(c, *q, 13)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q10: ways across a membrane --------------------------------------------
def make_crossing_ways(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f3f8fc")
    for part, (px, py) in zip(spec.parts, corners):
        cx, y = px + 312, py + (112 if part == "golgi" else 206)
        if part == "golgi":
            _sheet(c, px + 82, px + 552, y, gaps=((cx + 110, 46),))
            _pore(c, cx + 110, y, tall=52)
            for k in range(4):                             # stack that sends the vesicle
                w = 118 - 12 * abs(k - 1.4)
                c.solid(smooth([(cx - 150 - w, py + 262 + 27 * k - 10), (cx - 150, py + 276 + 27 * k - 10), (cx - 150 + w, py + 262 + 27 * k - 10), (cx - 150 + w + 5, py + 276 + 27 * k - 10), (cx - 150, py + 294 + 27 * k - 10), (cx - 150 - w - 5, py + 276 + 27 * k - 10)], True), "#f2b8c8", depth=8, shadow=2, width=2.6, edge="#8a3a54")
            for x, yy, r in ((8, 266, 32), (72, 214, 32)):
                c.solid(ellipse(cx + x, py + yy, r, r), "#f7d3dd", depth=11, shadow=2, width=4, edge="#8a3a54")
                for s in (-1, 1):
                    c.solid(rounded(cx + x + s * 9 - 6, py + yy - 15, cx + x + s * 9 + 6, py + yy + 15, 6), VIOLET, depth=4, width=2, edge=VIOLET_EDGE)
            c.arrow([(cx + 124, py + 224), (cx + 162, py + 184)], 7, INK, 22)
            continue
        if part == "lipid":
            _sheet(c, px + 82, px + 552, y)
            for x in (-130, 0, 130):
                c.arrow([(cx + x, y - 90), (cx + x, y + 94)], 7, "#c98a10", 23)
            for x, dy in ((-130, -122), (0, -122), (130, -122), (-66, -96), (66, -98), (196, -94), (-130, 126), (130, 126)):
                c.solid(ellipse(cx + x, y + dy, 19, 15), "#f7d84a", depth=8, width=2.2, edge="#8a6a10")
        elif part == "carrier":
            _sheet(c, px + 82, px + 552, y, gaps=((cx, 60),))
            for s in (-1, 1):                              # open to the outside
                c.solid(smooth([(cx + s * 34, y - 64), (cx + s * 62, y - 52), (cx + s * 58, y), (cx + s * 50, y + 58), (cx + s * 4, y + 62), (cx + s * 3, y + 32), (cx + s * 22, y)], True), "#5fb08a", depth=13, shadow=2, width=3, edge="#1f5a44")
            _sugar_hex(c, cx, y - 16, 17)
            for x, dy in ((-190, -104), (-128, -130), (-74, -98), (-8, -118), (54, -134), (108, -100), (170, -128), (212, -96), (-60, 112), (92, 124)):
                _sugar_hex(c, cx + x, y + dy, 17)
            c.arrow([(cx, y + 74), (cx, y + 134)], 7, INK, 23)
        else:
            _sheet(c, px + 82, px + 552, y, gaps=((cx, 46),))
            _pore(c, cx, y, colour="#6fa8dc", edge="#1f4a7a")
            for x, dy in ((0, -128), (0, -84), (0, -36), (0, 14), (0, 62), (0, 112), (-120, -112), (-60, -92), (76, -118), (150, -94), (-96, 106), (92, 116)):
                for s in (-1, 1):
                    c.solid(ellipse(cx + x + s * 9, y + dy + 8, 6, 6), "#ffffff", depth=2, width=1.6, edge="#5a7a9a")
                c.solid(ellipse(cx + x, y + dy, 10, 10), "#e0453a", depth=5, width=1.8, edge="#6a140e")
            c.arrow([(cx + 196, y - 74), (cx + 196, y + 84)], 8, BLUE, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
