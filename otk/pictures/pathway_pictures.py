"""The route of a new protein, ways across a membrane, the Krebs cycle, tracers and fermentation.

Drawn with the illustration kit from ``otk.sets._support.pathway_diagrams``. Every picture
is original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from .cell_pictures import LYSOSOME, RIBOSOME, _golgi, _mitochondrion, _nucleus, _rough_er
from .illustration import INK, LEADER, Canvas, ellipse, mix, rounded, smooth
from .process_pictures import _pill

FLOW = "#54606e"
PROTEIN = "#c8362d"


def _number(c: Canvas, spec, places) -> None:
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))


# ---- Q11: where a protein is made and finished ------------------------------

def make_protein_route(spec) -> Path:
    c = Canvas(1200, 830)
    c.solid(rounded(100, 16, 1100, 812, 120), "#f0b9a0", depth=30, shadow=9, edge="#a9583a", width=3)
    c.solid(rounded(118, 34, 1082, 794, 104), "#fdf3ea", depth=26, edge="#c77f5f", width=2, shade=0.1)
    _rough_er(c, 330, 400, 176, -72, 72, 4)
    _nucleus(c, 330, 400, 148)
    _golgi(c, 742, 392, 90)
    _mitochondrion(c, 430, 706, -8, 0.95)
    # Vesicles from the ER to the Golgi body, then to the membrane and the lysosome.
    for x, y in ((632, 330), (640, 448)):
        c.solid(ellipse(x, y, 21, 21), "#8db5de", depth=13, shadow=3)
        c.shape(ellipse(x, y, 7, 7), PROTEIN, depth=5)
    for x, y in ((868, 300), (958, 264)):
        c.solid(ellipse(x, y, 26, 26), "#efb95c", depth=15, shadow=3)
        for dx, dy in ((-8, 3), (7, -7), (6, 9)):
            c.shape(ellipse(x + dx, y + dy, 6, 6), PROTEIN, depth=4)
    c.arrow([(1000, 246), (1052, 226)], 7, FLOW, 26)
    c.arrow([(806, 330), (836, 314)], 7, FLOW, 24)
    c.arrow([(806, 470), (846, 520)], 7, FLOW, 24)
    c.solid(ellipse(888, 574, 50, 46), LYSOSOME, depth=26, shadow=5)
    for dx, dy in ((-20, 6), (14, -18), (16, 16), (-6, -14), (-4, 22)):
        c.shape(ellipse(888 + dx, 574 + dy, 6, 6), "#8f2f4c", depth=3)
    # Free ribosomes on one messenger, and their finished protein on its way to the mitochondrion.
    strand = smooth([(560, 640), (640, 616), (720, 652), (800, 690), (872, 672)])
    c.line(strand, 5, "#3f8f5a")
    for t in (0.12, 0.36, 0.60, 0.84):
        x, y = strand[int(t * (len(strand) - 1))]
        c.solid(ellipse(x, y - 11, 21, 16), mix(RIBOSOME, "#ffffff", 0.35), depth=11, width=1.8)
        c.solid(ellipse(x, y + 9, 17, 10), RIBOSOME, depth=8, width=1.8)
    c.arrow([(588, 700), (528, 706)], 7, FLOW, 24)
    _number(c, spec, {"free_ribosome": ((826, 676), (990, 728)), "rough_er": ((516, 262), (640, 110)),
                      "golgi": ((752, 380), (900, 110)), "lysosome": ((900, 582), (1130, 560))})
    return c.save(spec.asset_id)


# ---- Q12: four ways across a membrane ---------------------------------------

def _drop(c: Canvas, x: float, y: float, size: float = 1.0) -> None:
    c.shape(ellipse(x, y, 11 * size, 11 * size), "#d8483c", depth=7)
    for a in (38, 142):
        c.shape(ellipse(x + 11 * size * math.cos(math.radians(a)), y + 11 * size * math.sin(math.radians(a)), 6.5 * size, 6.5 * size),
                "#eef3f7", depth=4)


def make_water_crossing(spec) -> Path:
    c = Canvas(1200, 760)
    c.shape(rounded(14, 14, 1186, 746, 34), "#e9f5fb", depth=0)
    c.shape([(14, 380), (1186, 380), *[p for p in rounded(14, 14, 1186, 746, 34) if p[1] > 390]], "#fdf0dc", depth=0)
    top, low = 300, 460
    proteins = ((470, 74), (740, 86), (1010, 92))
    for k in range(35):
        x = 32 + 33.4 * k
        if any(abs(x - px) < half - 6 for px, half in proteins):
            continue
        for way, y in ((1, top), (-1, low)):
            for side in (-6, 6):
                c.line(smooth([(x + side, y + 14 * way), (x + side * 1.4, y + 40 * way), (x + side * 0.7, y + 72 * way)]), 4, "#d5a441")
            c.solid(ellipse(x, y, 16, 16), "#5b8fc9", depth=11, width=1.8)
    # The water channel: two halves round a narrow pore, water in single file.
    for side in (-1, 1):
        c.solid(smooth([(470 + side * 15, 268), (470 + side * 62, 276), (470 + side * 72, 380), (470 + side * 62, 484), (470 + side * 15, 492),
                        (470 + side * 22, 380)], True), "#58a99a", depth=26, shadow=4, width=2.6)
    for k in range(7):
        _drop(c, 470, 262 + 38 * k, 0.8)
    # The glucose carrier, open to the outside.
    c.solid(smooth([(660, 270), (706, 262), (724, 330), (740, 398), (756, 330), (774, 262), (820, 270), (824, 380), (806, 488), (740, 498),
                    (674, 488), (656, 380)], True), "#a583c7", depth=28, shadow=4, width=2.6)
    for x, y in ((740, 330), (700, 176), (790, 140), (664, 110), (742, 72)):
        c.solid([(x + 19 * math.cos(math.radians(a)), y + 17 * math.sin(math.radians(a))) for a in range(0, 360, 60)], "#e9a83c",
                depth=11, width=1.8)
    # The pump: three sodium ions out, ATP used below.
    c.solid(smooth([(926, 300), (960, 262), (1010, 276), (1060, 262), (1094, 300), (1080, 380), (1098, 470), (1050, 500), (1010, 470),
                    (970, 500), (922, 470), (940, 380)], True), "#d98a5f", depth=30, shadow=4, width=2.6)
    for x, y in ((980, 356), (1040, 356), (1010, 402)):
        c.solid(ellipse(x, y, 20, 20), "#f2d14e", depth=12, width=1.8)
        c.text(x, y, "Na⁺", 14.5)
    c.solid(ellipse(1010, 566, 58, 32), "#f3c33c", depth=18, shadow=3)
    c.text(1010, 566, "ATP", 27)
    c.arrow([(1010, 246), (1010, 166)], 8, LEADER, 30)
    c.arrow([(740, 420), (740, 582)], 8, LEADER, 30)
    c.arrow([(470, 508), (470, 640)], 15, "#2f7fb8", 48)
    c.arrow([(200, 470), (200, 560)], 5, "#2f7fb8", 22)
    rng = Random(8)
    for k in range(16):
        _drop(c, 60 + 32 * k + rng.uniform(-8, 8), 60 + 62 * (k % 4) + rng.uniform(-10, 10) * (k % 4 < 3))
    for x, y in ((200, 372), (128, 640), (300, 690), (400, 596), (552, 676), (610, 590)):
        _drop(c, x, y)
    for i, part in enumerate(spec.parts):
        c.badge({"lipid_layer": 200, "aquaporin": 470, "glucose_carrier": 740, "sodium_pump": 1010}[part], 704, str(i + 1), 29)
    return c.save(spec.asset_id)


# ---- Q15: acids of the Krebs cycle ------------------------------------------

def _carbons(c: Canvas, x: float, y: float, count: int, colour: str) -> None:
    width = 32 * count + 34
    c.solid(rounded(x - width / 2, y - 33, x + width / 2, y + 33, 30), "#ffffff", depth=10, shadow=5, edge=mix(colour, "#1c2430", 0.2),
            width=3, shade=0.1)
    spots = [(x + 32 * (k - (count - 1) / 2), y) for k in range(count)]
    c.line(spots, 5, INK) if count > 1 else None
    for s in spots:
        c.solid(ellipse(*s, 13.5, 13.5), colour, depth=9, width=1.8)


def make_krebs_acids(spec) -> Path:
    c = Canvas(1212, 912)
    c.solid(rounded(14, 170, 1186, 886, 120), "#e08a4f", depth=26, shadow=8, edge="#96491d", width=3)
    c.solid(rounded(38, 194, 1162, 862, 100), "#fdeedd", depth=18, edge="#b8622c", width=2, shade=0.1)
    cx, cy, rx, ry = 640, 566, 330, 206

    def on(a):
        return cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))
    stops = {"oxaloacetate": -128, "citrate": -52, "ketoglutarate": 24, "succinate": 128, "fumarate": 190}
    turns = list(stops.values()) + [232]
    for a, b in zip(turns, turns[1:]):
        path = [on(a + (b - a) * (0.24 + 0.52 * t / 12)) for t in range(13)]
        c.arrow(path, 11, "#3f8f5a", 40)
    c.text(cx, cy - 18, "Krebs", 34, "#23633a")
    c.text(cx, cy + 24, "cycle", 34, "#23633a")
    # Pyruvate comes in from the cytosol, loses a carbon and joins as acetyl CoA.
    c.arrow([(300, 110), (440, 176), (520, 236)], 8, FLOW, 30)
    c.arrow(smooth([(644, 266), (760, 288), (838, 362)]), 8, FLOW, 30)
    _carbons(c, 220, 82, 3, "#5d6b7a")
    _carbons(c, 562, 262, 2, "#5d6b7a")
    c.text(562, 208, "CoA", 25, "#4d6f86")

    def leaves(start, end, words, colour):
        c.arrow([start, end], 6, colour, 24)
        c.text(end[0] + (62 if end[0] > start[0] else -62), end[1] + 2, words, 25, colour)
    leaves((452, 178), (520, 126), "CO₂", "#8a5a2b")
    leaves((962, 472), (1030, 432), "CO₂", "#8a5a2b")
    leaves((852, 744), (930, 786), "CO₂", "#8a5a2b")
    leaves((352, 676), (262, 736), "FADH₂", "#7a4fa3")
    for name, a in stops.items():
        _carbons(c, *on(a), {"oxaloacetate": 4, "citrate": 6, "ketoglutarate": 5, "succinate": 4, "fumarate": 4}[name], "#5d6b7a")
    places = {"pyruvate": (220, 82, -112), "oxaloacetate": (*on(-128), -128), "ketoglutarate": (*on(24), 142), "succinate": (*on(128), 0)}
    for i, part in enumerate(spec.parts):
        x, y, dx = places[part]
        c.badge(x + dx, y + (0 if dx else 70), str(i + 1), 29)
    return c.save(spec.asset_id)


# ---- Q16: where a labelled atom ends ----------------------------------------

def make_tracer_ends(spec) -> Path:
    c = Canvas(1200, 876)
    c.solid(rounded(110, 120, 1090, 846, 200), "#e08a4f", depth=28, shadow=9, edge="#96491d", width=3)
    c.solid(rounded(140, 150, 1060, 816, 176), "#fbe0c4", depth=12, edge="#b8622c", width=2, shade=0.1)
    c.solid(rounded(176, 268, 1024, 782, 146), "#d97b41", depth=12, width=2.4)
    c.solid(rounded(198, 290, 1002, 760, 128), "#fdf1e3", depth=16, edge="#b8622c", width=2, shade=0.08)
    # Four complexes and ATP synthase in the inner membrane.
    for k, (x, colour) in enumerate(((372, "#5a7fc0"), (482, "#6aa58a"), (592, "#b07fc4"), (702, "#4f9fb0"))):
        c.solid(rounded(x - 37, 240, x + 37, 324, 22), colour, depth=20, shadow=3, width=2.4)
        c.text(x, 282, ("I", "II", "III", "IV")[k], 25, "#ffffff")
    c.line(smooth([(410, 226), (537, 204), (660, 226)]), 4.5, "#e0b400")
    c.arrow([(646, 219), (672, 232)], 4.5, "#e0b400", 20)
    c.text(537, 186, "e⁻", 24, "#a37f00")
    c.solid(rounded(842, 246, 894, 330, 14), "#e2a93f", depth=16, shadow=3, width=2.4)
    c.solid(ellipse(868, 366, 48, 40), "#f0bd55", depth=24, shadow=3, width=2.4)
    # Fuel comes in on the left and the cycle turns below.
    for k in range(4):
        arc = [(500 + 84 * math.cos(math.radians(a)), 616 + 84 * math.sin(math.radians(a))) for a in range(-122 + 90 * k, -48 + 90 * k, 4)]
        c.arrow([*arc[:-6], arc[-1]], 13, "#3f8f5a", 34)
    c.text(500, 602, "Krebs", 23, "#23633a")
    c.text(500, 630, "cycle", 23, "#23633a")
    c.arrow([(150, 60), (150, 120), (206, 440), (262, 470)], 8, FLOW, 30)
    c.text(172, 34, "Pyruvate / fatty acid", 25, FLOW)
    c.arrow([(352, 520), (410, 566)], 8, FLOW, 28)
    c.arrow([(590, 640), (680, 668)], 8, FLOW, 28)
    c.arrow([(620, 62), (702, 100), (708, 224)], 8, "#c8362d", 30)
    c.text(572, 44, "O₂", 32, "#c8362d")
    c.arrow([(706, 334), (706, 420)], 8, "#c8362d", 30)
    c.arrow([(936, 566), (924, 486), (890, 412)], 8, "#7a4fa3", 28)
    c.text(908, 598, "ADP + Pi", 25, "#7a4fa3")
    c.arrow([(850, 408), (832, 470)], 8, "#7a4fa3", 28)
    boxes = {"water": (706, 458), "carbon_dioxide": (730, 684), "atp": (826, 508), "acetyl_coa": (308, 490)}
    for i, part in enumerate(spec.parts):
        x, y = boxes[part]
        c.solid(ellipse(x, y, 40, 40), "#ffffff", depth=12, shadow=5, width=3.4, edge="#3c4a59", shade=0.1)
        c.text(x, y, str(i + 1), 36)
    return c.save(spec.asset_id)


# ---- Q17: what fermentation keeps going -------------------------------------

def make_fermentation_map(spec) -> Path:
    c = Canvas(1200, 860)
    c.solid(rounded(14, 14, 1186, 846, 40), "#fdf5ea", depth=14, shade=0.08, edge="#dcc3a4")
    c.solid(rounded(712, 60, 1150, 800, 130), "#e08a4f", depth=24, shadow=8, edge="#96491d", width=3)
    c.solid(rounded(734, 82, 1128, 778, 112), "#fbe0c4", depth=16, edge="#b8622c", width=2, shade=0.1)
    c.arrow([(400, 142), (400, 394)], 13, FLOW, 42)
    c.arrow([(400, 470), (400, 700)], 13, FLOW, 42)
    c.arrow([(520, 432), (800, 432)], 13, FLOW, 42)
    c.arrow([(916, 474), (916, 592)], 13, FLOW, 42)
    # NAD+ and NADH go round between glycolysis and the last step of fermentation.
    down = smooth([(384, 236), (262, 262), (212, 420), (240, 540), (380, 584)])
    c.arrow(down, 9, "#7a4fa3", 32)
    back = smooth([(384, 640), (150, 610), (92, 430), (150, 238), (380, 198)])
    c.arrow(back, 9, "#2f7fb8", 32)
    for x, y, words, colour in ((214, 420, "NADH", "#7a4fa3"), (92, 420, "NAD⁺", "#2f7fb8")):
        half = 52
        c.solid(rounded(x - half, y - 24, x + half, y + 24, 20), "#ffffff", depth=8, shadow=3, edge=colour, width=2.6, shade=0.1)
        c.text(x, y, words, 23, colour)
    _pill(c, 400, 104, "Glucose", "#c0504d", 104)
    _pill(c, 400, 432, "Pyruvate", "#a8892a", 110)
    _pill(c, 400, 740, "Lactate / Ethanol", "#7f7a3c", 164)
    _pill(c, 916, 432, "Acetyl CoA", "#4d8f86", 116)
    for k in range(4):
        x = 806 + 74 * k
        c.solid(rounded(x - 30, 626, x + 30, 704, 18), ("#5a7fc0", "#6aa58a", "#b07fc4", "#4f9fb0")[k], depth=16, shadow=3, width=2.2)
    c.line([(772, 665), (1064, 665)], 4, "#e0b400")
    c.arrow([(1000, 156), (1056, 340), (1056, 560), (1034, 614)], 7, "#c8362d", 26)
    c.text(980, 134, "O₂", 32, "#c8362d")
    marks = {"glycolysis": (456, 268), "nad_return": (456, 588), "pyruvate_link": (640, 382), "electron_chain": (916, 752)}
    for i, part in enumerate(spec.parts):
        c.badge(*marks[part], str(i + 1), 30)
    return c.save(spec.asset_id)
