"""Steps of RT-PCR, divisions in a flower, its two generations, a sunflower and food in seeds.

Drawn with the illustration kit from ``otk.sets._support.bloom_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

RNA, DNA = "#d9543f", "#3f7fc4"


# ---- Q32: measuring mRNA ----------------------------------------------------
def _strand(c: Canvas, x: float, y: float, wide: float, colour: str, tail: str = "") -> None:
    line = [(x + wide * k / 24, y + 5 * math.sin(k * 0.9)) for k in range(25)]
    c.line(line, 12, mix(colour, "#1c2430", 0.5))
    c.tube(line, 8, colour, depth=3)
    if tail:
        c.text(x + wide + 42, y, tail, 21, mix(colour, "#1c2430", 0.3))


def make_rt_pcr_steps(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 200
        if part == "extract":                              # an opened cell, its mRNA going into a tube
            c.solid(smooth([(cx - 206, cy - 10), (cx - 170, cy - 100), (cx - 90, cy - 112), (cx - 44, cy - 74), (cx - 62, cy - 34), (cx - 40, cy + 4), (cx - 62, cy + 40), (cx - 40, cy + 82), (cx - 96, cy + 112), (cx - 176, cy + 92)], True),
                    "#fbe3d2", depth=22, shadow=5, width=4.4, edge="#c9883a")
            c.solid(ellipse(cx - 138, cy - 2, 42, 42), "#b9a5dc", depth=20, width=3, edge="#5f4a94")
            for dx, dy in ((-154, -76), (-168, 58), (-78, -14), (-28, 34), (-16, -34)):
                _strand(c, cx + dx, cy + dy, 74, RNA)
            c.arrow([(cx + 66, cy), (cx + 118, cy)], 8, INK, 24)
            c.solid(smooth([(cx + 136, cy - 104), (cx + 136, cy + 50), (cx + 178, cy + 122), (cx + 220, cy + 50), (cx + 220, cy - 104)]) + [(cx + 136, cy - 104)], "#e6f0f8", depth=14, shadow=4, width=3, edge="#6f8aa3")
            c.solid(rounded(cx + 126, cy - 118, cx + 230, cy - 94, 7), "#7fa8cc", depth=7, width=2.6)
            for dy in (-34, 6, 44):
                _strand(c, cx + 148, cy + dy, 58, RNA)
        elif part == "copy_back":                          # reverse transcriptase makes DNA on mRNA
            _strand(c, cx - 206, cy - 34, 330, RNA, "AAAA")
            _strand(c, cx - 30, cy + 34, 154, DNA, "TTTT")
            for k in range(12):
                x = cx - 22 + 13 * k
                c.line([(x, cy - 24), (x, cy + 24)], 3, "#9aa7b5")
            c.solid(smooth([(cx - 116, cy - 6), (cx - 90, cy - 74), (cx - 34, cy - 84), (cx + 10, cy - 42), (cx + 4, cy + 44), (cx - 40, cy + 82), (cx - 98, cy + 66)], True), "#8cc084", depth=26, shadow=5, width=3, alpha=0.9)
            c.arrow([(cx - 130, cy + 108), (cx - 196, cy + 108)], 7, INK, 22)
        elif part == "amplify":                            # one copy, then two, four and eight
            for col, count in enumerate((1, 2, 4, 8)):
                x = cx - 214 + 118 * col
                for k in range(count):
                    y = cy + (k - (count - 1) / 2) * (38 if count < 8 else 37)
                    for dy in (-6, 6):
                        c.line([(x, y + dy), (x + 74, y + dy)], 8, mix(DNA, "#1c2430", 0.45))
                        c.line([(x, y + dy), (x + 74, y + dy)], 5, DNA)
                if col < 3:
                    c.arrow([(x + 82, cy), (x + 111, cy)], 5, INK, 16)
        else:                                              # samples run through a gel
            c.solid(rounded(cx - 176, cy - 142, cx + 176, cy + 156, 12), "#2f4a72", depth=10, shadow=5, width=3, edge="#16263f")
            for lane, strong in enumerate((1.0, 0.72, 0.42, 0.16)):
                x = cx - 120 + 80 * lane
                c.shape(rounded(x - 28, cy - 126, x + 28, cy - 113, 3), "#131f33", depth=0)
                c.shape(rounded(x - 33, cy + 28 - 13 * strong, x + 33, cy + 28 + 13 * strong, 9), "#9fd0f5", depth=0, alpha=0.4)
                c.shape(rounded(x - 28, cy + 28 - 9 * strong - 1, x + 28, cy + 28 + 9 * strong + 1, 5), "#f2faff", depth=0, alpha=0.35 + 0.65 * strong)
            c.text(cx - 214, cy - 118, "–", 40)
            c.text(cx - 214, cy + 126, "+", 40)
    for x, colour, words in ((410, RNA, "RNA"), (680, DNA, "DNA")):
        c.line([(x, 857), (x + 54, 857)], 14, mix(colour, "#1c2430", 0.5))
        c.tube([(x, 857), (x + 54, 857)], 10, colour, depth=4)
        c.text(x + 102, 857, words, 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q37: divisions in a flower ---------------------------------------------
def make_flower_divisions(spec) -> Path:
    c = Canvas(1200, 850)
    for y0, y1, fill, words in ((14, 412, "#fdf6dc", "in the anther"), (438, 836, "#eaf4e4", "in the ovule")):
        c.solid(rounded(14, y0, 1186, y1, 28), fill, depth=0, width=2.4, edge="#c3ced9")
        c.text(128, y0 + 36, words, 25, "#5a6570", italic=True)

    def cell(x, y, rx, ry, colour="#f7dc8a", edge="#a5782a"):
        c.solid(ellipse(x, y, rx, ry), colour, depth=min(rx, ry) * 0.5, shadow=4, width=3, edge=edge)

    def dot(x, y, r=11, colour="#7a4fa0"):
        c.solid(ellipse(x, y, r, r), colour, depth=r * 0.6, width=1.8)
    y = 228
    cell(118, y, 58, 58)
    dot(118, y, 21)
    c.text(118, y + 88, "2n", 27)
    for dx, dy in ((-31, -31), (31, -31), (-31, 31), (31, 31)):
        cell(400 + dx, y + dy, 29, 29)
        dot(400 + dx, y + dy, 11)
    c.text(400, y + 92, "n", 27)
    cell(682, y, 56, 56)
    dot(666, y - 14, 16)
    c.solid(place(smooth([(-26, 0), (0, -14), (26, 0), (0, 14)], True), 696, y + 24, -30), "#e8a03a", depth=8, width=2.2)
    dot(696, y + 24, 8)
    cell(930, y, 50, 50)
    tube = smooth([(966, y), (1030, y + 12), (1090, y - 8), (1150, y + 6)])
    c.line(tube, 45, "#a5782a")
    c.tube(tube, 39, "#f7dc8a", depth=12)
    c.shape(ellipse(930, y, 46, 46), "#f7dc8a", depth=16)
    dot(1130, y + 2, 10)
    for x in (1040, 1086):
        c.solid(place(smooth([(-19, 0), (0, -10), (19, 0), (0, 10)], True), x, y + (10 if x < 1060 else 0), 0), "#e8a03a", depth=6, width=2)
        dot(x, y + (10 if x < 1060 else 0), 6)
    arrows = {"four_spores": [(196, y), (320, y)], "pollen_mitosis": [(478, y), (608, y)], "sperm_mitosis": [(752, y), (866, y)]}
    y = 652
    cell(118, y, 50, 74, "#cfe6b4", "#5a7a34")
    dot(118, y, 21)
    c.text(118, y + 104, "2n", 27)
    for k in range(4):
        gone = k < 3
        cell(400, y - 100 + 64 * k, 33, 29, "#d9dde0" if gone else "#cfe6b4", "#9aa3ab" if gone else "#5a7a34")
        dot(400, y - 100 + 64 * k, 8 if gone else 12, "#aab2ba" if gone else "#7a4fa0")
    c.text(466, y + 92, "n", 27)
    c.arrow([(196, y), (330, y)], 8, "#8a97a5", 26)
    cell(860, y, 150, 128, "#cfe6b4", "#5a7a34")
    c.shape(ellipse(860, y, 132, 110), "#eef7e0", depth=10)
    for dx, dy in ((-34, 84), (0, 72), (34, 84), (-34, -84), (0, -72), (34, -84), (-14, 0), (15, 0)):
        dot(860 + dx, y + dy, 11)
    arrows["sac_mitoses"] = [(478, y + 20), (690, y + 20)]
    for i, part in enumerate(spec.parts):
        c.arrow(arrows[part], 8, INK, 26)
        (ax, ay), (bx, _) = arrows[part]
        c.badge((ax + bx) / 2 - 8, ay - 48, str(i + 1))
    return c.save(spec.asset_id)


# ---- Q38: sporophyte and gametophyte in a flower ----------------------------
def make_flower_generations(spec) -> Path:
    c = Canvas(1200, 960)
    c.solid(rounded(12, 12, 1188, 948, 30), "#f1f6ea", depth=0, width=2.2, edge="#c3ced9")
    cx = 600
    c.solid(smooth([(cx - 26, 948), (cx - 22, 880), (cx + 22, 880), (cx + 26, 948)]) + [(cx - 26, 948)], "#7fb552", depth=12, width=3, edge="#3f6e2a")
    for s in (-1, 1):                                      # petals and sepals
        c.solid(smooth([(cx + s * 40, 850), (cx + s * 190, 760), (cx + s * 350, 520), (cx + s * 420, 250), (cx + s * 360, 130), (cx + s * 270, 260), (cx + s * 200, 520), (cx + s * 110, 730)], True), "#ee9ab4", depth=44, shadow=7, width=3.4,
                edge="#a04a68")
        c.solid(smooth([(cx + s * 34, 872), (cx + s * 160, 838), (cx + s * 270, 720), (cx + s * 170, 762), (cx + s * 60, 820)], True), "#7fb552", depth=16, shadow=4, width=3, edge="#3f6e2a")
    c.solid(smooth([(cx - 74, 850), (cx, 826), (cx + 74, 850), (cx + 40, 898), (cx - 40, 898)], True), "#8fc062", depth=18, width=3, edge="#3f6e2a")
    for s in (-1, 1):                                      # stamens
        line = smooth([(cx + s * 46, 846), (cx + s * 150, 620), (cx + s * 176, 380)])
        c.line(line, 15, "#8a9a5a")
        c.tube(line, 10, "#e4ecc4", depth=4)
        for dx in (-19, 19):
            c.solid(ellipse(cx + s * 178 + dx, 330, 23, 62), "#f0c23c", depth=17, shadow=4, width=2.8, edge="#8a6410")
    pistil = [(cx - 20, 250), (cx - 23, 440), (cx - 34, 560), (cx - 104, 670), (cx - 96, 790), (cx - 44, 850), (cx + 44, 850), (cx + 96, 790), (cx + 104, 670), (cx + 34, 560), (cx + 23, 440), (cx + 20, 250)]
    c.solid(smooth(pistil) + [pistil[0]], "#a9cf7a", depth=22, shadow=6, width=3.4, edge="#3f6e2a")
    c.solid(smooth([(cx - 56, 246), (cx - 40, 208), (cx, 198), (cx + 40, 208), (cx + 56, 246), (cx, 262)], True), "#c9e09a", depth=14, width=3, edge="#3f6e2a")
    c.solid(ellipse(cx, 712, 72, 100), "#f7fae8", depth=8, width=2.6, edge="#5a7a34")
    c.solid(ellipse(cx, 712, 52, 78), "#e3c78a", depth=16, shadow=2, width=2.8, edge="#8a6a34")
    c.solid(ellipse(cx, 706, 30, 52), "#fdf3ff", depth=8, width=2.6, edge="#7a4fa0")
    for dx, dy in ((-11, -36), (11, -36), (0, -27), (-11, 36), (11, 36), (0, 29), (-7, 0), (8, 0)):
        c.solid(ellipse(cx + dx, 706 + dy, 6, 6), "#7a4fa0", depth=3, width=1.2)
    tube = smooth([(cx + 16, 196), (cx + 9, 290), (cx - 4, 440), (cx + 6, 560), (cx + 60, 640), (cx + 58, 740), (cx + 14, 792), (cx + 2, 762)])
    c.line(tube, 13, "#8a4a10")
    c.tube(tube, 9, "#f0a040", depth=4)
    c.solid(ellipse(cx + 18, 184, 20, 20), "#f0a040", depth=11, shadow=3, width=2.6, edge="#8a4a10")
    c.solid(ellipse(cx - 24, 190, 17, 17), "#f0a040", depth=10, shadow=3, width=2.4, edge="#8a4a10")
    places = {"anther": ((cx - 194, 322), (150, 330)), "pollen_tube": ((cx + 3, 480), (1050, 470)), "ovary_wall": ((cx - 86, 720), (150, 700)), "embryo_sac": ((cx + 8, 706), (1050, 780))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q39: a sunflower head --------------------------------------------------
def make_sunflower_head(spec) -> Path:
    c = Canvas(1200, 830)
    c.solid(rounded(12, 12, 1188, 818, 30), "#eef6fb", depth=0, width=2.2, edge="#c3ced9")
    cx, base = 600, 560

    def rim(t):                                            # top of the cut receptacle, t from -1 to 1
        return cx + 300 * t, base - 44 * (1 - t * t)
    c.solid(smooth([(cx - 44, 812), (cx - 40, 720), (cx - 60, 660), (cx + 60, 660), (cx + 40, 720), (cx + 44, 812)]) + [(cx - 44, 812)], "#7fb552", depth=20, width=3, edge="#3f6e2a")
    for s in (-1, 1):
        for k, (reach, lift) in enumerate(((452, -70), (430, 10))):    # ray flowers
            x, y = cx + s * 296, base + 6 + 10 * k
            c.solid(smooth([(x, y - 14), (x + s * (reach - 296) * 0.5, y + lift - 40), (cx + s * reach, y + lift - 30), (cx + s * (reach + 26), y + lift), (x + s * (reach - 296) * 0.5, y + lift * 0.5 + 16), (x, y + 12)], True), "#f7c52e",
                    depth=18, shadow=5, width=3, edge="#a5780a")
            c.line(smooth([(x + s * 20, y - 4), (x + s * 90, y + lift * 0.5 - 12), (cx + s * (reach - 6), y + lift - 10)]), 2.6, "#d99a10")
        for k in range(3):                                 # green bracts below
            x, y = cx + s * (292 - 62 * k), base + 30 + 30 * k
            c.solid(smooth([(x - s * 40, y + 26), (x + s * 10, y + 4), (x + s * 84, y + 8 + 8 * k), (x + s * 40, y + 38 + 6 * k), (x - s * 14, y + 50)], True), "#6fae4a", depth=12, shadow=3, width=2.8, edge="#2f5a1e")
    bowl = [rim(k / 20 - 1) for k in range(41)]
    c.solid(bowl + smooth([(cx + 300, base), (cx + 230, base + 86), (cx + 110, base + 134), (cx, base + 144), (cx - 110, base + 134), (cx - 230, base + 86), (cx - 300, base)]), "#e6eec4", depth=26, shadow=4, width=3.4, edge="#5a7a34")
    for k in range(23):                                    # disc flowers, older ones outside
        t = -0.93 + 1.86 * k / 22
        x, y = rim(t)
        lean, tall = 26 * t, 92 + 46 * abs(t)
        top = (x + lean, y - tall)
        c.solid(smooth([(x - 11, y - 2), (x - 12 + lean * 0.2, y - 34), (x + lean * 0.25, y - 42), (x + 12 + lean * 0.2, y - 34), (x + 11, y - 2)], True), "#f3f0e0", depth=6, width=2, edge="#7a6a3a")
        c.line([(x + lean * 0.25, y - 40), top], 14, "#6a3f10")
        c.tube([(x + lean * 0.25, y - 40), top], 10, "#c9822a", depth=4)
        if abs(t) > 0.42:                                  # open, with two stigma lobes
            c.line([(top[0], top[1]), (top[0] + lean * 0.12, top[1] - 24)], 6, "#3a2412")
            for d in (-1, 1):
                c.line(smooth([(top[0] + lean * 0.12, top[1] - 22), (top[0] + d * 6, top[1] - 34), (top[0] + d * 14, top[1] - 34)]), 4, "#f0b63c")
        else:
            c.solid(ellipse(*top, 8, 10), "#8a9a4a", depth=5, width=1.8)
    places = {"ray": ((168, 500), (110, 320)), "disc": ((rim(0.37)[0] + 4, rim(0.37)[1] - 70), (860, 180)), "bract": ((932, 612), (1090, 700)), "receptacle": ((520, 634), (320, 740))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q40: food in seeds -----------------------------------------------------
def make_seed_stores(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c)
    embryo, store = "#8cc05a", "#f7e7a8"
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 200
        if part == "bean":
            c.solid(smooth([(cx - 176, cy - 6), (cx - 120, cy - 112), (cx + 10, cy - 132), (cx + 140, cy - 100), (cx + 182, cy + 6), (cx + 124, cy + 104), (cx + 40, cy + 104), (cx, cy + 76), (cx - 50, cy + 104), (cx - 134, cy + 90)], True), "#8a4a2a",
                    depth=18, shadow=6, width=3.4)
            c.solid(smooth([(cx - 158, cy - 6), (cx - 108, cy - 96), (cx + 10, cy - 114), (cx + 128, cy - 86), (cx + 164, cy + 6), (cx + 114, cy + 86), (cx + 44, cy + 86), (cx, cy + 58), (cx - 54, cy + 86), (cx - 122, cy + 74)], True), embryo,
                    depth=36, width=2.8, edge="#3f6e2a")
            c.tube(smooth([(cx - 42, cy + 74), (cx - 14, cy + 34), (cx + 30, cy + 26)]), 22, "#b6dc86")
            for turn in (-34, 6):
                c.solid(place(smooth([(0, 0), (18, -9), (44, 0), (18, 9)], True), cx + 30, cy + 26, turn), "#c6e69a", depth=6, width=2, edge="#3f6e2a")
        elif part == "castor":
            c.solid(ellipse(cx, cy + 8, 108, 158), "#7a5a42", depth=18, shadow=6, width=3.4)
            c.solid(ellipse(cx, cy - 154, 30, 18), "#f3e3c0", depth=9, width=2.6)
            c.solid(ellipse(cx, cy + 8, 93, 142), store, depth=26, width=2.6, edge="#b99a4a")
            c.solid(smooth([(cx, cy - 92), (cx + 9, cy - 20), (cx + 8, cy + 100), (cx, cy + 122), (cx - 8, cy + 100), (cx - 9, cy - 20)], True), embryo, depth=5, width=2.4, edge="#3f6e2a")
            c.solid(ellipse(cx, cy - 98, 15, 25), embryo, depth=9, width=2.4, edge="#3f6e2a")
        elif part == "maize":
            c.solid(smooth([(cx - 118, cy - 128), (cx, cy - 150), (cx + 118, cy - 128), (cx + 122, cy - 10), (cx + 62, cy + 108), (cx + 24, cy + 160), (cx - 24, cy + 160), (cx - 62, cy + 108), (cx - 122, cy - 10)], True), "#d99a2a", depth=16, shadow=6, width=3.4,
                    edge="#7a5210")
            c.solid(smooth([(cx - 104, cy - 114), (cx, cy - 134), (cx + 104, cy - 114), (cx + 106, cy - 10), (cx + 52, cy + 100), (cx + 16, cy + 140), (cx - 16, cy + 140), (cx - 52, cy + 100), (cx - 106, cy - 10)], True), store, depth=26, width=2.6, edge="#b99a4a")
            c.solid(smooth([(cx - 6, cy - 34), (cx + 48, cy + 10), (cx + 44, cy + 86), (cx + 10, cy + 134), (cx - 20, cy + 104), (cx - 30, cy + 20)], True), embryo, depth=14, width=2.6, edge="#3f6e2a")
            c.tube([(cx + 8, cy + 14), (cx + 6, cy + 100)], 12, "#c6e69a", depth=5)
        else:
            c.solid(smooth([(cx, cy - 168), (cx + 62, cy - 90), (cx + 88, cy + 40), (cx + 58, cy + 138), (cx, cy + 162), (cx - 58, cy + 138), (cx - 88, cy + 40), (cx - 62, cy - 90)], True), "#3a3f46", depth=18, shadow=6, width=3.4)
            c.solid(smooth([(cx, cy - 146), (cx + 50, cy - 80), (cx + 72, cy + 40), (cx + 46, cy + 124), (cx, cy + 144), (cx - 46, cy + 124), (cx - 72, cy + 40), (cx - 50, cy - 80)], True), "#f2efe6", depth=8, width=2.4)
            for s in (-1, 1):
                c.solid(smooth([(cx + s * 3, cy - 96), (cx + s * 36, cy - 70), (cx + s * 60, cy + 38), (cx + s * 38, cy + 112), (cx + s * 3, cy + 128)], True), embryo, depth=18, width=2.6, edge="#3f6e2a")
            c.solid(smooth([(cx, cy - 134), (cx + 15, cy - 104), (cx, cy - 78), (cx - 15, cy - 104)], True), "#c6e69a", depth=8, width=2.2, edge="#3f6e2a")
    for x, colour, edge, words in ((330, embryo, "#3f6e2a", "embryo"), (640, store, "#b99a4a", "endosperm")):
        c.solid(rounded(x, 840, x + 50, 874, 8), colour, depth=8, width=2.4, edge=edge)
        c.text(x + (116 if words == "embryo" else 140), 857, words, 27)
    _letters(c, corners)
    return c.save(spec.asset_id)
