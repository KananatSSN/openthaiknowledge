"""Where a nephron takes things back, thirst, ions in the kidney, a replication fork, translation.

Drawn with the illustration kit from ``otk.sets._support.tubule_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


# ---- Q45: where a nephron takes things back ---------------------------------
def make_reabsorption_maps(spec) -> Path:
    from otk.sets._support.tubule_diagrams import TAKEN_BACK
    c = Canvas(1200, 885)
    corners = _panels(c, "#fdf8f3")
    plain, hot = "#e3e7ea", "#f0902a"
    for part, (px, py) in zip(spec.parts, corners):
        def at(points, px=px, py=py):
            return [(px + x, py + y) for x, y in points]
        c.line(at([(66, 208), (562, 208)]), 2.4, "#d9b9a5")
        stretches = {
            "proximal": smooth(at([(150, 104), (204, 60), (246, 104), (204, 146), (256, 174), (286, 196)])),
            "descending": smooth(at([(286, 196), (296, 270), (298, 326), (322, 358), (346, 326)])),
            "ascending": smooth(at([(346, 326), (346, 250), (346, 160)])),
            "distal": smooth(at([(346, 160), (344, 96), (388, 62), (418, 100), (384, 136), (438, 160), (488, 126)])),
            "collecting": at([(502, 48), (502, 358)]),
        }
        wide = {"descending": 17, "collecting": 34}
        for name, line in stretches.items():
            w = wide.get(name, 26)
            c.line(line, w + 7, "#5a4a44")
        for name, line in stretches.items():
            w = wide.get(name, 26)
            c.tube(line, w, hot if name in TAKEN_BACK[part] else plain, depth=w * 0.34)
        c.solid(ellipse(px + 118, py + 118, 46, 46), "#e3e7ea", depth=12, shadow=2, width=3, edge="#5a4a44")
        for k in range(5):
            a = k * 1.26
            c.line([(px + 114 + 16 * math.cos(a) + 13 * math.cos(math.radians(t)), py + 118 + 16 * math.sin(a) + 13 * math.sin(math.radians(t))) for t in range(0, 361, 20)], 5, "#c0302a")
        c.line(at([(40 + 32, 92), (96, 106)]), 9, "#c0302a")
    c.solid(rounded(430, 844, 486, 870, 12), hot, depth=7, width=2.4, edge="#5a4a44")
    c.text(618, 857, "taken back here", 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q46: keeping water in --------------------------------------------------
def make_thirst_loop(spec) -> Path:
    c = Canvas(1240, 900)
    c.solid(rounded(12, 12, 1228, 888, 30), "#f3f7fa", depth=0, width=2.2, edge="#c3ced9")
    skin, edge = "#f6dcc8", "#a5745a"
    head = [(270, 640), *smooth([(270, 640), (258, 540), (180, 460), (146, 320), (196, 160), (340, 80), (500, 100), (592, 200), (606, 300), (662, 386), (616, 412), (618, 452), (596, 470), (606, 506), (566, 556), (482, 560), (462, 640)])[1:]]
    c.solid(head, skin, depth=0, shadow=5, width=3.4, edge=edge)
    c.solid(smooth([(206, 330), (206, 220), (296, 136), (430, 126), (528, 196), (538, 290), (480, 336), (396, 346), (330, 380), (250, 384)], True), "#f3c4bd", depth=26, width=3, edge="#8a4a4a")
    for pts in ([(256, 240), (300, 256), (300, 210)], [(360, 150), (360, 200), (410, 200)], [(470, 180), (440, 220), (490, 246)], [(240, 320), (290, 316), (310, 350)]):
        c.line(smooth(pts), 4.4, "#c98a84")
    c.solid(ellipse(556, 296, 12, 15), "#3a2a1c", depth=3, width=1.6)
    c.solid(smooth([(388, 300), (426, 296), (444, 326), (424, 352), (394, 346)], True), "#8fa8dc", depth=10, width=2.8, edge="#3a4f8a")
    c.line([(420, 350), (430, 376)], 9, "#3a4f8a")
    c.solid(ellipse(420, 392, 17, 15), "#d98a5a", depth=7, width=2.4, edge="#7a3a14")
    c.solid(ellipse(443, 394, 15, 14), "#e8b48a", depth=6, width=2.4, edge="#7a3a14")
    c.solid(place([(-46, -52), (46, -52), (34, 54), (-34, 54)], 716, 470, 34), "#dcecf5", depth=6, shadow=3, width=3, edge="#5a8aa5")
    c.solid(place([(-38, -18), (42, -30), (32, 48), (-32, 48)], 716, 470, 34), "#6fb8e0", depth=6, width=1.6, edge="#3f8ab8")
    # blood carries the hormone from the brain to the kidney
    blood = smooth([(420, 420), (420, 540), (400, 690), (520, 770), (700, 772), (850, 750)])
    c.line(blood, 47, "#7a1f1c")
    c.tube(blood, 39, "#d9564a", depth=14)
    for k in range(8, len(blood) - 6, 7):
        x, y = blood[k]
        c.solid(ellipse(x, y, 7, 7), "#fff2c4", depth=2, width=2, edge="#8a6414")
    c.arrow([(560, 716), (680, 720)], 7, INK, 22)
    # one collecting duct with water leaving it
    c.solid(rounded(880, 130, 1120, 850, 26), "#fbeee2", depth=0, shadow=3, width=2.6, edge="#b98a5a")
    c.solid([(962, 132), (1034, 132), (1034, 848), (962, 848)], "#f5d98a", depth=0, width=0.1, edge="#f5d98a")
    for k in range(9):
        for x in (934, 1034):
            c.solid(rounded(x, 146 + 78 * k, x + 28, 218 + 78 * k, 6), "#f2b8a0", depth=6, width=2.2, edge="#8a4a30")
            c.solid(ellipse(x + 14, 182 + 78 * k, 7, 9), "#8a6fc0", depth=3, width=1.4, edge="#4a2f7a")
    for k in range(4):
        y = 300 + 130 * k
        c.arrow([(988, y), (902, y)], 8, "#2f8fd0", 24)
        c.arrow([(1008, y + 60), (1096, y + 60)], 8, "#2f8fd0", 24)
    c.solid(ellipse(300, 820, 7, 7), "#fff2c4", depth=2, width=2, edge="#8a6414")
    c.text(350, 820, "ADH", 27)
    c.arrow([(430, 820), (484, 820)], 7, "#2f8fd0", 20)
    c.text(542, 820, "water", 27)
    places = {"sensor": ((412, 324), (90, 200)), "release": ((446, 396), (90, 470)), "drink": ((716, 480), (800, 250)), "duct": ((1048, 416), (1176, 330))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q47: ions across a tubule cell -----------------------------------------
def make_tubule_ions(spec) -> Path:
    from otk.sets._support.tubule_diagrams import ION_TRAFFIC
    c = Canvas(1200, 885)
    corners = _panels(c)
    tones = {"H⁺": "#d0342a", "NH₄⁺": "#8a4fb0", "HCO₃⁻": "#2f7fb8"}

    def ion(x, y, words):
        half = {"H⁺": 25, "NH₄⁺": 38, "HCO₃⁻": 45}[words]
        c.solid(rounded(x - half, y - 21, x + half, y + 21, 20), tones[words], depth=8, shadow=1, width=2.2)
        c.text(x, y, words, 24, "#ffffff")
    for part, (px, py) in zip(spec.parts, corners):
        out, back = ION_TRAFFIC[part]
        c.solid(rounded(px + 24, py + 76, px + 204, py + 370, 18), "#fbf0c4", depth=0, width=2, edge="#c9b06a")
        c.solid(rounded(px + 414, py + 24, px + 556, py + 370, 18), "#f7c4bc", depth=0, width=2, edge="#b8605a")
        for k in range(3):
            c.solid(rounded(px + 216, py + 24 + 118 * k, px + 402, py + 136 + 118 * k, 14), "#f2d9c4" if part != "failed" else "#d9d6d2", depth=12, width=2.8, edge="#8a5a3a" if part != "failed" else "#6a6a6a")
            c.solid(ellipse(px + 309, py + 80 + 118 * k + (30 if k == 1 else 0), 17, 15), "#8a6fc0" if part != "failed" else "#8a8a8a", depth=6, width=2, edge="#4a2f7a" if part != "failed" else "#5a5a5a")
        if out:
            for k in (0, 1):
                ion(px + 112, py + 150 + 150 * k, out)
                ion(px + 486, py + 116 + 150 * k, back)
            y = py + 190
            c.arrow([(px + 296, y), (px + 176, y)], 9, tones[out], 28)
            c.arrow([(px + 322, y), (px + 444, y)], 9, tones[back], 28)
        else:
            for x, y in ((470, 66), (514, 118), (460, 160), (510, 212), (464, 262), (512, 316)):
                ion(px + x, py + y, "H⁺")
            c.line([(px + 270, py + 156), (px + 348, py + 234)], 13, "#c0202a")
            c.line([(px + 348, py + 156), (px + 270, py + 234)], 13, "#c0202a")
    for x, tone, side, words, gap in ((370, "#fbf0c4", "#c9b06a", "urine", 74), (600, "#f2d9c4", "#8a5a3a", "tubule cell", 114), (880, "#f7c4bc", "#b8605a", "blood", 76)):
        c.solid(rounded(x - 22, 843, x + 22, 871, 7), tone, depth=4, width=2.2, edge=side)
        c.text(x + gap, 857, words, 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q48: workers at a replication fork -------------------------------------
def make_fork_workers(spec) -> Path:
    c = Canvas(1240, 820)
    c.solid(rounded(12, 12, 1228, 808, 30), "#f6f9fb", depth=0, width=2.2, edge="#c3ced9")
    old, new, primer = "#2f5f9a", "#e8902a", "#4fae5a"

    def strand(points, colour, wide=13):
        c.line(points, wide + 5, mix(colour, "#101418", 0.45))
        c.line(points, wide, colour)
    top = smooth([(1180, 392), (960, 392), (820, 350), (640, 230), (420, 206), (90, 206)])
    low = smooth([(1180, 436), (960, 436), (820, 478), (640, 600), (420, 624), (90, 624)])
    for k in range(9):                                     # rungs still paired ahead of the fork
        x = 968 + 25 * k
        c.line([(x, 392), (x, 436)], 5, "#9ab0c4")
    lead = smooth([(792, 392), (640, 288), (430, 262), (104, 262)])

    def height(line, x):
        near = sorted(line, key=lambda q: abs(q[0] - x))[:2]
        (xa, ya), (xb, yb) = near
        return ya + (yb - ya) * (x - xa) / (xb - xa) if xa != xb else ya
    for x in range(116, 740, 24):                          # bases paired behind the fork
        c.line([(x, height(top, x)), (x, height(lead, x))], 5, "#9ab0c4")
    for x in range(652, 740, 24):
        c.line([(x, height(low, x)), (x, 538 - (x - 640) * 0.77)], 5, "#9ab0c4")
    pieces = ((104, 330), (356, 566))
    for x0, x1 in pieces:
        for x in range(x0 + 12, x1, 24):
            c.line([(x, 568), (x, height(low, x))], 5, "#9ab0c4")
    strand(top, old)
    strand(low, old)
    strand(lead, new)
    strand([(104, 568), (330, 568)], new)
    strand([(356, 568), (520, 566)], new)
    strand([(520, 566), (584, 560)], primer)
    strand(smooth([(640, 538), (690, 502), (738, 462)]), primer)
    c.text(76, 176, "3′", 28)
    c.text(76, 300, "5′", 28)
    c.text(76, 538, "3′", 28)
    c.text(76, 664, "5′", 28)
    c.solid([(966 + 62 * math.cos(math.radians(60 * k)), 414 + 62 * math.sin(math.radians(60 * k))) for k in range(6)], "#c9a0e0", depth=20, shadow=5, width=3.4, edge="#5a2f7a")
    c.arrow([(1050, 330), (1150, 330)], 9, "#5a2f7a", 26)
    c.solid(smooth([(700, 282), (770, 296), (838, 352), (842, 416), (790, 432), (722, 380), (680, 326)], True), "#8fd0c4", depth=22, shadow=5, width=3.2, edge="#1f5a50")
    c.arrow([(800, 372), (848, 404)], 7, "#1f5a50", 20)
    c.solid(ellipse(343, 570, 41, 35), "#f2a0a8", depth=15, shadow=4, width=3, edge="#7a1f2a")
    c.line([(332, 562), (354, 562)], 5, "#7a1f2a")
    c.line([(332, 577), (354, 577)], 5, "#7a1f2a")
    places = {"helicase": ((966, 414), (1040, 600)), "polymerase": ((760, 356), (720, 110)), "primer": ((690, 502), (830, 700)), "ligase": ((343, 590), (250, 736))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q49: from template to protein ------------------------------------------
def make_message_to_protein(spec) -> Path:
    c = Canvas(1240, 900)
    c.solid(rounded(12, 12, 1228, 888, 30), "#f8f8f4", depth=0, width=2.2, edge="#c3ced9")
    tones = {"A": "#4fae5a", "U": "#e8902a", "T": "#d0342a", "G": "#5a5fc0", "C": "#2f9fc0"}
    pair = {"A": "U", "U": "A", "G": "C", "C": "G"}
    message = "AUGCCUGUUUCCGGA"
    x0, step = 236, 53

    def base(x, y, letter, up):
        c.solid([(x - 19, y), (x + 19, y), (x + 19, y + (-38 if up else 38)), (x - 19, y + (-38 if up else 38))], tones[letter], depth=5, width=1.8)
        c.text(x, y + (-19 if up else 19), letter, 24, "#ffffff")
    c.line([(200, 96), (1050, 96)], 15, "#2f3f6a")         # template strand of DNA
    for k, letter in enumerate(message):
        t = {"A": "T", "U": "A", "G": "C", "C": "G"}[letter]
        base(x0 + step * k, 104, t, False)
    c.text(160, 96, "3′", 28)
    c.text(1096, 96, "5′", 28)
    c.arrow([(620, 176), (620, 246)], 10, INK, 30)
    y = 700
    cx = x0 + step * 7                                     # two sites of the ribosome
    c.solid(smooth([(cx - 176, 540), (cx - 116, 402), (cx + 50, 372), (cx + 206, 408), (cx + 262, 540), (cx + 236, 640), (cx + 40, 668), (cx - 150, 646)], True), "#dfe8c4", depth=34, shadow=6, width=3.4, edge="#5a7a2a")
    c.solid(smooth([(cx - 166, 722), (cx + 40, 700), (cx + 252, 720), (cx + 232, 800), (cx + 40, 828), (cx - 146, 802)], True), "#cddb9f", depth=22, shadow=4, width=3.4, edge="#5a7a2a")
    c.line([(200, y + 8), (1050, y + 8)], 15, "#7a3a2a")
    for k, letter in enumerate(message):
        base(x0 + step * k, y, letter, True)
    c.text(160, y + 8, "5′", 28)
    c.text(1096, y + 8, "3′", 28)
    for site, tone in ((2, "#8fb8e0"), (3, "#8fb8e0")):    # tRNAs in place
        mid = x0 + step * (3 * site + 1)
        for j in range(3):
            base(mid + step * (j - 1), 660, pair[message[3 * site + j]], True)
        c.solid([(mid - 68, 620), (mid + 68, 620), (mid + 68, 592), (mid + 24, 566), (mid + 17, 470), (mid - 17, 470), (mid - 24, 566), (mid - 68, 592)], tone, depth=12, shadow=2, width=2.8, edge="#1f4a74")
    held = x0 + step * 7
    chain = [(held, 440), (held - 60, 398), (held - 128, 372), (held + step * 3, 440)]
    c.line([chain[2], chain[1], chain[0]], 9, INK)
    for (x, yy), tone in zip(chain, ("#f2b84a", "#e0786a", "#8fcf8a", "#c9a0e0")):
        c.solid(ellipse(x, yy, 33, 30), tone, depth=13, shadow=3, width=2.8)
    c.arrow([(cx + 310, 800), (cx + 420, 800)], 9, "#5a7a2a", 26)
    places = {"template": ((330, 96), (120, 200)), "codon": ((x0 + step, 690), (130, 590)), "anticodon": ((x0 + step * 10, 640), (1130, 560)), "ribosome": ((cx + 200, 500), (1040, 340))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)
