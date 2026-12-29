"""Food tests, places where food is split, kinds of reaction, breathing, clotting and blood loss.

Drawn with the illustration kit from ``otk.sets._support.upkeep_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.upkeep_diagrams import DRIVES, FOODS

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

RED, OXYGEN, WHITE = "#d0304a", "#e0453a", "#ffffff"


def _ball(c: Canvas, x: float, y: float, r: float, colour: str) -> None:
    c.solid(ellipse(x, y, r, r), colour, depth=r * 0.5, width=1.8, edge=mix(colour, "#1c2430", 0.6))


def _hex(c: Canvas, x: float, y: float, r: float, colour: str = "#f2c230", edge: str = "#7a5a0a") -> None:
    c.solid([(x + r * math.cos(math.radians(60 * k)), y + r * math.sin(math.radians(60 * k))) for k in range(6)], colour, depth=r * 0.4, shadow=1, width=2, edge=edge)


def _water(c: Canvas, x: float, y: float, r: float = 13) -> None:
    for s in (-1, 1):
        _ball(c, x + s * r * 0.95, y + r * 0.8, r * 0.62, WHITE)
    _ball(c, x, y, r, OXYGEN)


# ---- Q15: food tests ---------------------------------------------------------
def make_food_test_tubes(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7f9fb")
    for part, (px, py) in zip(spec.parts, corners):
        iodine, biuret, spot = FOODS[part]
        for x, tone in ((px + 160, "#2b2f6a" if iodine else "#e0962e"), (px + 292, "#8a4fb0" if biuret else "#7fc0ea")):
            tube = [(x - 36, py + 70), *[(x - 36 + 0, py + 262)], *[(x + 36 * math.cos(math.radians(180 - 12 * k)), py + 262 + 40 * math.sin(math.radians(12 * k))) for k in range(16)], (x + 36, py + 70)]
            c.solid(tube, "#eef4f9", depth=6, shadow=4, width=4, edge="#7a8fa4")
            fill = [(x - 32, py + 146), (x - 32, py + 262), *[(x + 32 * math.cos(math.radians(180 - 12 * k)), py + 262 + 35 * math.sin(math.radians(12 * k))) for k in range(16)], (x + 32, py + 146)]
            c.solid(fill, tone, depth=15, width=1.6)
            c.solid(ellipse(x, py + 146, 32, 8), mix(tone, "#ffffff", 0.35), depth=2, width=1.6)
            c.solid(rounded(x - 43, py + 62, x + 43, py + 77, 7), "#dfe8f0", depth=4, width=3, edge="#7a8fa4")
        c.solid([(px + 380, py + 92), (px + 540, py + 78), (px + 552, py + 288), (px + 388, py + 300)], "#efe6d2", depth=5, shadow=4, width=2.8, edge="#a5946a")
        if spot:
            c.solid(blob(px + 466, py + 190, 50, 46, 0.06, 3), "#fffef4", depth=0, width=2.4, edge="#c9b98a")
            c.solid(blob(px + 466, py + 190, 36, 33, 0.06, 5), "#ffffff", depth=0, width=0.6, edge="#efe6d2")
        for x, words in ((160, "iodine"), (292, "biuret"), (466, "paper")):
            c.text(px + x, py + 346, words, 25)
    c.solid(blob(424, 857, 17, 15, 0.06, 3), "#fffef4", depth=0, width=2.4, edge="#c9b98a")
    c.text(650, 857, "spot that lets light through", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q16: where food is split -------------------------------------------------
def _beads(c: Canvas, x: float, y: float, count: int, r: float = 14) -> None:
    c.line([(x, y), (x + (count - 1) * 2.1 * r, y)], 5, INK)
    for k in range(count):
        _hex(c, x + 2.1 * r * k, y, r)


def make_sugar_splitters(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fdf7f2")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "mouth":                                # head cut open: tongue, teeth, glands
            c.solid(smooth([(px + 112, py + 344), (px + 122, py + 276), (px + 92, py + 236), (px + 74, py + 196), (px + 100, py + 146), (px + 102, py + 96), (px + 170, py + 44), (px + 262, py + 52), (px + 306, py + 128), (px + 292, py + 220), (px + 258, py + 272), (px + 264, py + 344)]) + [(px + 264, py + 344)], "#f4cfb4", depth=22, shadow=4, width=3.4, edge="#8a5a3a")
            c.solid(smooth([(px + 88, py + 204), (px + 146, py + 178), (px + 208, py + 194), (px + 224, py + 232), (px + 158, py + 246), (px + 100, py + 226)], True), "#a53a44", depth=0, width=2.6, edge="#5a1a20")
            c.solid(smooth([(px + 112, py + 226), (px + 156, py + 206), (px + 206, py + 214), (px + 214, py + 238), (px + 156, py + 242)], True), "#e8808a", depth=9, width=2.2, edge="#8a2f3a")
            for x, y in ((240, 178), (176, 266)):
                c.solid(blob(px + x, py + y, 23, 17, 0.12, 6), "#f2c23a", depth=8, width=2.4, edge="#7a5a0a")
            c.arrow([(px + 330, py + 196), (px + 372, py + 196)], 7, INK, 22)
            _beads(c, px + 400, py + 132, 5)
            c.arrow([(px + 458, py + 164), (px + 458, py + 216)], 7, INK, 22)
            _beads(c, px + 386, py + 250, 2)
            _beads(c, px + 486, py + 250, 2)
            continue
        if part == "stomach":
            c.solid(smooth([(px + 150, py + 44), (px + 192, py + 44), (px + 200, py + 100), (px + 262, py + 86), (px + 300, py + 150), (px + 282, py + 258), (px + 206, py + 312), (px + 126, py + 292), (px + 78, py + 268), (px + 84, py + 236), (px + 142, py + 238), (px + 166, py + 190), (px + 158, py + 120)], True), "#eb9a92", depth=30, shadow=5, width=3.6, edge="#7a2f2a")
            c.solid(smooth([(px + 196, py + 176), (px + 280, py + 168), (px + 262, py + 246), (px + 200, py + 286), (px + 128, py + 268), (px + 178, py + 234)], True), "#f7dc9a", depth=8, width=2.2, edge="#a5742a")
            c.arrow([(px + 322, py + 196), (px + 364, py + 196)], 7, INK, 22)
            tones = ("#6fc09a", "#e88a9a", "#8fb8e8", "#f0b24a", "#b98ae0", "#6fc09a", "#e88a9a")
            chain = [(px + 384 + 26 * k, py + 124 + (12 if k % 2 else -12)) for k in range(7)]
            c.line(chain, 5, INK)
            for q, tone in zip(chain, tones):
                _ball(c, *q, 14, tone)
            c.arrow([(px + 466, py + 166), (px + 466, py + 218)], 7, INK, 22)
            for k in (0, 1, 2, 3.5, 4.5, 6, 7):
                q = (px + 372 + 25 * k, py + 254)
                if k in (1, 2, 4.5, 7):
                    c.line([(q[0] - 25, q[1]), q], 5, INK)
            for j, k in enumerate((0, 1, 2, 3.5, 4.5, 6, 7)):
                _ball(c, px + 372 + 25 * k, py + 254, 12, tones[j])
            continue
        if part == "pancreas":                             # gland with a duct into the gut
            c.line(smooth([(px + 118, py + 92), (px + 96, py + 190), (px + 130, py + 292), (px + 216, py + 312)]), 58, "#7a2f2a")
            c.tube(smooth([(px + 118, py + 92), (px + 96, py + 190), (px + 130, py + 292), (px + 216, py + 312)]), 50, "#eb9a92", depth=15)
            c.solid(smooth([(px + 132, py + 178), (px + 178, py + 152), (px + 250, py + 170), (px + 330, py + 128), (px + 342, py + 150), (px + 268, py + 214), (px + 188, py + 222), (px + 140, py + 218)], True), "#f0cf7a", depth=18, shadow=4, width=3, edge="#8a6a1a")
            c.line(smooth([(px + 316, py + 148), (px + 250, py + 190), (px + 176, py + 194), (px + 108, py + 206)]), 8, "#8a6a1a")
            c.line(smooth([(px + 316, py + 148), (px + 250, py + 190), (px + 176, py + 194), (px + 108, py + 206)]), 4, "#fff3c4")
            _beads(c, px + 396, py + 132, 5)
            c.arrow([(px + 454, py + 164), (px + 454, py + 216)], 7, INK, 22)
            _beads(c, px + 382, py + 250, 2)
            _beads(c, px + 482, py + 250, 2)
            continue
        c.solid(rounded(px + 74, py + 296, px + 334, py + 350, 12), "#d9776f", depth=9, width=3, edge="#7a2f2a")
        for k in range(3):                                 # finger with its own fringe
            x = px + 120 + 84 * k
            finger = [(x - 30, py + 302), (x - 30, py + 118), *[(x - 30 * math.cos(math.radians(15 * j)), py + 118 - 34 * math.sin(math.radians(15 * j))) for j in range(1, 12)], (x + 30, py + 118), (x + 30, py + 302)]
            for j in range(12):
                for s in (-1, 1):
                    c.line([(x + s * 28, py + 122 + 15 * j), (x + s * 39, py + 122 + 15 * j)], 3.4, "#8a3f3a")
            for j in range(1, 12):
                a = math.radians(15 * j)
                c.line([(x - 28 * math.cos(a), py + 118 - 32 * math.sin(a)), (x - 40 * math.cos(a), py + 118 - 44 * math.sin(a))], 3.4, "#8a3f3a")
            c.solid(finger, "#f2b0a6", depth=15, shadow=2, width=2.8, edge="#8a3f3a")
            c.line(smooth([(x - 9, py + 300), (x - 9, py + 128), (x + 9, py + 128), (x + 9, py + 300)]), 6, RED)
        c.arrow([(px + 352, py + 196), (px + 392, py + 196)], 7, INK, 22)
        c.line([(px + 446, py + 126), (px + 494, py + 126)], 6, INK)
        _hex(c, px + 446, py + 126, 21)
        c.solid([(px + 494 + 21 * math.cos(math.radians(72 * j - 90)), py + 126 + 21 * math.sin(math.radians(72 * j - 90))) for j in range(5)], "#e88a5a", depth=8, width=2, edge="#7a3a10")
        c.arrow([(px + 470, py + 164), (px + 470, py + 216)], 7, INK, 22)
        _hex(c, px + 434, py + 252, 21)
        c.solid([(px + 508 + 21 * math.cos(math.radians(72 * j - 90)), py + 252 + 21 * math.sin(math.radians(72 * j - 90))) for j in range(5)], "#e88a5a", depth=8, width=2, edge="#7a3a10")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q17: kinds of reaction ----------------------------------------------------
def make_reaction_kinds(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6f8fc")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 317, py + 200
        if part in ("hydrolysis", "condensation"):
            joined, apart = (-104, 104) if part == "hydrolysis" else (104, -104)
            y = cy + joined
            c.line([(cx - 48, y), (cx + 48, y)], 9, INK)
            for s, tone in ((-1, "#6fc09a"), (1, "#f0b24a")):
                c.solid(ellipse(cx + s * 62, y, 42, 36), tone, depth=17, shadow=3, width=3, edge=mix(tone, "#1c2430", 0.6))
                c.solid(ellipse(cx + s * 112, cy + apart, 42, 36), tone, depth=17, shadow=3, width=3, edge=mix(tone, "#1c2430", 0.6))
            c.arrow([(cx, cy - 48), (cx, cy + 52)], 9, INK, 27)
            if part == "hydrolysis":
                _water(c, cx + 172, cy - 40, 22)
                c.arrow(smooth([(cx + 134, cy - 30), (cx + 74, cy - 14), (cx + 16, cy + 2)]), 7, "#2f7fb8", 23)
            else:
                c.arrow(smooth([(cx + 12, cy - 12), (cx + 72, cy - 4), (cx + 128, cy + 18)]), 7, "#2f7fb8", 23)
                _water(c, cx + 172, cy + 26, 22)
        elif part == "combustion":
            for k, (dx, rx, ry, tone) in enumerate(((0, 74, 128, "#f07a2a"), (0, 48, 88, "#f8b83a"), (0, 24, 48, "#fff0a0"))):
                bottom = cy + 72
                c.solid(smooth([(cx + dx, bottom), (cx - rx * 0.86, bottom - ry * 0.24), (cx - rx * 0.8, bottom - ry * 0.72), (cx - rx * 0.3, bottom - ry * 1.05), (cx - rx * 0.06, bottom - ry * 1.62), (cx + rx * 0.42, bottom - ry * 1.02), (cx + rx * 0.86, bottom - ry * 0.62), (cx + rx * 0.8, bottom - ry * 0.2)], True), tone, depth=8, shadow=3 if k == 0 else 0, width=2.4, edge="#a53a0a" if k == 0 else tone)
            for s, y0 in ((-1, 0), (1, 0)):
                c.line([(cx - 104, cy + 108 + s * 14), (cx + 104, cy + 108 - s * 14)], 30, "#4a2a14")
                c.tube([(cx - 104, cy + 108 + s * 14), (cx + 104, cy + 108 - s * 14)], 24, "#9a6a3a", depth=8)
            for dy in (-46, 16):
                for t in (-1, 1):
                    _ball(c, cx - 188 + t * 14, cy + dy, 19, OXYGEN)
                c.arrow([(cx - 146, cy + dy), (cx - 88, cy + dy)], 7, INK, 22)
            for dx, dy in ((168, -106), (194, -28)):
                for t in (-1, 1):
                    _ball(c, cx + dx + t * 25, cy + dy, 16, OXYGEN)
                _ball(c, cx + dx, cy + dy, 19, "#5a6270")
        else:
            for s, tone, sign in ((-1, "#8fb8e8", "+"), (1, "#e88a9a", "−")):
                c.solid(ellipse(cx + s * 128, cy + 26, 76, 76), tone, depth=30, shadow=5, width=3.4, edge=mix(tone, "#1c2430", 0.6))
                c.text(cx + s * 128, cy + 24, sign, 62)
            c.arrow(smooth([(cx - 108, cy - 72), (cx, cy - 126), (cx + 102, cy - 76)]), 8, INK, 25)
            for dx, dy in ((-44, -112), (12, -122)):
                c.solid(ellipse(cx + dx, cy + dy, 21, 21), "#ffe27a", depth=7, shadow=2, width=2.4, edge="#7a5a0a")
                c.text(cx + dx, cy + dy - 1, "e⁻", 22)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q18: what drives breathing -------------------------------------------------
def make_breath_sensors(spec) -> Path:
    c = Canvas(1240, 1000)
    c.solid(rounded(12, 12, 1228, 988, 30), "#f5f8fb", depth=0, width=2.2, edge="#c3ced9")
    skin, edge = "#f6dcc6", "#a5805f"
    body = smooth([(360, 960), (340, 760), (330, 640), (400, 560), (520, 528), (546, 470), (536, 420), (470, 388), (440, 320), (420, 280), (450, 240), (452, 170), (520, 82), (650, 60), (770, 110), (806, 220), (772, 330), (716, 400), (706, 480), (730, 530), (850, 562), (916, 640), (906, 760), (886, 960)])
    c.solid(body + [(360, 960)], skin, depth=20, shadow=4, width=3.6, edge=edge)
    c.solid(smooth([(492, 210), (520, 124), (610, 86), (712, 108), (768, 190), (752, 258), (690, 276), (600, 262), (520, 258)], True), "#f0b4b8", depth=26, width=3.2, edge="#8a4a54")
    for pts in (((530, 190), (580, 160), (620, 186), (670, 156)), ((560, 232), (610, 214), (650, 236)), ((690, 150), (720, 190), (700, 226)), ((590, 124), (630, 132), (660, 116))):
        c.line(smooth(list(pts)), 4, "#b06a74")
    c.solid(smooth([(682, 270), (742, 262), (754, 300), (716, 326), (680, 306)], True), "#e09aa0", depth=11, width=2.8, edge="#8a4a54")
    for k in range(3):
        c.line(smooth([(692, 282 + 12 * k), (716, 276 + 12 * k), (742, 280 + 11 * k)]), 2.6, "#a55a64")
    c.solid(smooth([(616, 262), (664, 258), (682, 292), (662, 322), (618, 314), (606, 286)], True), "#b79ad8", depth=12, width=3, edge="#4a2f7a")
    c.solid(smooth([(622, 318), (660, 324), (658, 372), (648, 408), (628, 408), (620, 364)], True), "#7fb87a", depth=12, width=3, edge="#2f5a2a")
    c.line([(638, 408), (642, 560)], 16, "#8a6a3a")
    c.line([(638, 408), (642, 560)], 11, "#f2e0a8")
    for s, x in ((-1, 0), (1, 0)):                         # lungs
        c.solid(smooth([(622 + s * 42, 600), (622 + s * 98, 588), (622 + s * 180, 672), (622 + s * 206, 812), (622 + s * 150, 838), (622 + s * 66, 806), (622 + s * 46, 720)], True), "#f0a5ae", depth=30, shadow=3, width=3.2, edge="#8a4550")
    windpipe = [(588, 474), (592, 580)]
    for end in ((536, 668), (672, 668)):
        c.line(smooth([windpipe[1], ((windpipe[1][0] + end[0]) / 2, 604), end]), 24, "#6a7a88")
    c.line(windpipe, 32, "#6a7a88")
    for end in ((536, 668), (672, 668)):
        c.tube(smooth([windpipe[1], ((windpipe[1][0] + end[0]) / 2, 604), end]), 18, "#e4eaf0", depth=5)
    c.tube(windpipe, 26, "#e4eaf0", depth=8)
    for k in range(6):
        c.line([(577, 484 + 17 * k), (600, 484 + 17 * k)], 3, "#8a9aa8")
    c.solid(smooth([(592, 706), (632, 690), (676, 712), (684, 768), (642, 812), (598, 772)], True), "#d0454a", depth=24, shadow=3, width=3.2, edge="#6a1418")
    c.line(smooth([(634, 700), (628, 652), (664, 630), (694, 652)]), 25, "#6a1418")
    c.tube(smooth([(634, 700), (628, 652), (664, 630), (694, 652)]), 19, "#e0584f", depth=7)
    c.line(smooth([(664, 636), (674, 540), (682, 470)]), 18, "#6a1418")
    c.tube(smooth([(664, 636), (674, 540), (682, 470)]), 12, "#e0584f", depth=5)
    for x, y in ((704, 398), (668, 402)):
        c.line(smooth([(682, 474), ((x + 682) / 2, 436), (x, y)]), 13, "#6a1418")
        c.line(smooth([(682, 474), ((x + 682) / 2, 436), (x, y)]), 8, "#e0584f")
    c.solid(ellipse(684, 466, 13, 13), "#f8c83a", depth=6, width=2.6, edge="#7a5a0a")
    c.line(smooth([(404, 872), (500, 830), (620, 846), (742, 830), (846, 872)]), 27, "#6a2420")
    c.tube(smooth([(404, 872), (500, 830), (620, 846), (742, 830), (846, 872)]), 20, "#c8645a", depth=8)
    places = {"pons": ((634, 292), (330, 250)), "medulla": ((640, 362), (330, 370)), "carotid": ((684, 466), (930, 420)), "diaphragm": ((800, 850), (1010, 800))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q19: how a cut closes -----------------------------------------------------
def _red_cell(c: Canvas, x: float, y: float, r: float = 21, turn: float = 0) -> None:
    c.solid(ellipse(x, y, r, r * 0.72, turn), "#d8404a", depth=8, width=2, edge="#6a141c")
    c.solid(ellipse(x, y, r * 0.46, r * 0.3, turn), "#b02a36", depth=0, width=0.6, edge="#b02a36")


def _platelet(c: Canvas, x: float, y: float, r: float = 12, turn: float = 0) -> None:
    pts = [(r * (1.25 if k % 2 else 0.72) * math.cos(math.radians(36 * k)), r * (1.25 if k % 2 else 0.72) * math.sin(math.radians(36 * k))) for k in range(10)]
    c.solid(place(pts, x, y, turn), "#b98ae0", depth=5, width=1.8, edge="#4a2f7a")


def make_clot_steps(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fdf5f3")
    for part, (px, py) in zip(spec.parts, corners):
        x0, x1, cx = px + 74, px + 562, px + 318
        half = 62 if part == "narrow" else 104
        y = py + 206
        c.solid([(x0, y - half), (x1, y - half), (x1, y + half), (x0, y + half)], "#fbd9d4", depth=0, width=0.1, edge="#fbd9d4")
        for s in (-1, 1):
            broken = s == -1 and part != "mend"
            pieces = ((x0, cx - 52), (cx + 52, x1)) if broken else ((x0, x1),)
            for a, b in pieces:
                yy = y + s * (half + 17)
                c.solid(rounded(a, yy - 17, b, yy + 17, 8), "#e8a090", depth=9, shadow=2, width=2.6, edge="#8a3f34")
                count = int((b - a) // 54)
                for k in range(count):
                    c.solid(ellipse(a + (b - a) * (k + 0.5) / count, yy, 10, 5), "#8a3f6a", depth=2, width=1.2)
        rows = ((-34, 34) if part == "narrow" else (-62, 0, 62))
        for r, dy in enumerate(rows):
            for k in range(6):
                x = x0 + 44 + 82 * k + (34 if r % 2 else 0)
                if x > x1 - 28 or (part in ("plug", "net") and abs(x - cx) < 86 and dy < 40):
                    continue
                _red_cell(c, x, y + dy, 21, 20 * ((k + r) % 3 - 1))
        if part == "narrow":
            for s in (-1, 1):
                for x in (cx - 164, cx + 164):
                    c.arrow([(x, y + s * 172), (x, y + s * 110)], 8, INK, 25)
            _red_cell(c, cx, y - 116, 19, 30)
            _red_cell(c, cx + 22, y - 156, 19, -20)
        elif part in ("plug", "net"):
            for k in range(23):
                r, j = divmod(k, 6)
                _platelet(c, cx - 62 + 25 * j + (12 if r % 2 else 0), y - 124 + 25 * r, 13, 23 * k)
            if part == "net":
                for k in range(8):
                    a, b = cx - 96 + 25 * k, cx - 70 + 22 * ((k * 3) % 8)
                    c.line(smooth([(a, y - 146), ((a + b) / 2 + 10, y - 82), (b, y - 18)]), 4.6, "#c98a10")
                for dy in (-128, -92, -54, -24):
                    c.line(smooth([(cx - 98, y + dy), (cx - 30, y + dy + 11), (cx + 34, y + dy - 7), (cx + 98, y + dy + 5)]), 4.6, "#c98a10")
                for dx, dy in ((-34, -108), (38, -70), (-22, -38)):
                    _red_cell(c, cx + dx, y + dy, 18, 15)
        else:
            for k in range(4):
                c.solid(ellipse(cx - 60 + 40 * k, y - half - 17, 19, 15), "#f2c0a8", depth=6, width=2.2, edge="#8a3f34")
                c.solid(ellipse(cx - 60 + 40 * k, y - half - 17, 8, 6), "#8a3f6a", depth=2, width=1.2)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q20: heart and vessels ----------------------------------------------------
def make_heart_and_vessel(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fcf6f6")
    for part, (px, py) in zip(spec.parts, corners):
        fast, narrow = DRIVES[part]
        x, y = px + 196, py + 142                           # heart
        for a, b, tone in (((-22, -56), (-34, -104), "#4f7fc0"), ((8, -60), (22, -106), "#e0584f")):
            c.line([(x + a[0], y + a[1]), (x + b[0], y + b[1])], 30, INK)
            c.line([(x + a[0], y + a[1]), (x + b[0], y + b[1])], 24, tone)
        c.solid(smooth([(x - 74, y - 34), (x - 40, y - 68), (x, y - 58), (x + 46, y - 66), (x + 78, y - 26), (x + 66, y + 30), (x + 14, y + 92), (x - 44, y + 46)], True), "#d0454a", depth=32, shadow=5, width=3.6, edge="#6a1418")
        c.line(smooth([(x + 10, y - 50), (x - 4, y + 4), (x + 12, y + 60)]), 4, "#8a1f28")
        vx, vy = px + 446, py + 142                        # vessel cut across
        inner = 26 if narrow else 66
        c.solid(ellipse(vx, vy, 92, 92), "#e8918a", depth=18, shadow=4, width=3.6, edge="#7a2f2a")
        for k in range(20):
            a = math.radians(18 * k)
            r = (inner + 92) / 2
            c.solid(place(ellipse(0, 0, 12, 4.5), vx + r * math.cos(a), vy + r * math.sin(a), 18 * k + 90), "#a53f44", depth=1, width=1)
        c.solid(ellipse(vx, vy, inner, inner), "#fbdcd8", depth=0, width=3, edge="#7a2f2a")
        for dx, dy in (((0, 0),) if narrow else ((-26, -16), (22, -28), (30, 20), (-12, 28))):
            _red_cell(c, vx + dx, vy + dy, 17, 20)
        base = py + 318                                    # heart trace
        c.solid(rounded(px + 74, py + 256, px + 552, py + 366, 14), "#243040", depth=0, width=2.4, edge="#1c2430")
        beats = 6 if fast else 2
        step = 454 / beats
        trace = [(px + 86, base)]
        for k in range(beats):
            q = px + 86 + step * (k + 0.5)
            trace += [(q - 15, base), (q - 9, base + 7), (q, base - 44), (q + 8, base + 20), (q + 14, base)]
            if not fast:
                trace += [(q + 46, base), (q + 60, base - 12), (q + 76, base)]
        c.line(trace + [(px + 540, base)], 4.6, "#6fe0a0")
    _letters(c, corners)
    return c.save(spec.asset_id)
