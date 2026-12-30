"""The kidney's sieve, pores in the duct wall, acid and base on scales and the salt-saving chain.

Drawn with the illustration kit from ``otk.sets._support.renal_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.renal_diagrams import BLOODS, DUCTS, PARTICLES

from .illustration import Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _drop(c, x, y, k=1.0):
    c.solid(smooth([(x, y - 14 * k), (x + 9 * k, y + 3 * k), (x, y + 12 * k), (x - 9 * k, y + 3 * k)], True), "#6ab4e8", depth=3, shadow=1, width=1.8, edge="#1f5a80")


# ---- Q42: what slips through the kidney's sieve ----------------------------------------------------
def make_sieve_in_the_kidney(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfaf8")
    for part, (px, py) in zip(spec.parts, corners):
        size, charge, share = PARTICLES[part]
        left, right = px + 80, px + 560
        c.solid([(left, py + 74), (right, py + 74), (right, py + 196), (left, py + 196)], "#fbdcd8", depth=0, width=0.8, edge="#fbdcd8")
        c.solid([(left, py + 226), (right, py + 226), (right, py + 368), (left, py + 368)], "#fbf4d4", depth=0, width=0.8, edge="#fbf4d4")
        # wall cells with windows, then the jelly layer, then the feet
        for k in range(6):
            x = left + 6 + 80 * k
            c.solid(rounded(x, py + 180, min(x + 56, right - 2), py + 200, 9), "#e88078", depth=5, width=2.2, edge="#6a1f1a")
        c.solid([(left, py + 204), (right, py + 204), (right, py + 218), (left, py + 218)], "#a89ad0", depth=2, width=1.6, edge="#4a3a7a")
        for k in range(8):
            x = left + 6 + 60 * k
            c.solid(rounded(x, py + 222, x + 42, py + 250, 12), "#f0c04a", depth=6, width=2.4, edge="#7a5008")
            c.text(x + 21, py + 236, "−", 21, "#7a2a10")
        r = 7 if size < 1 else 15
        tone = {1: "#e0604a", 0: "#8ac06a", -1: "#4a86d8"}[charge]

        def particle(x, y, r=r, tone=tone, charge=charge):
            c.solid(ellipse(x, y, r, r), tone, depth=5, shadow=1, width=2.2, edge=_dark(tone))
            if charge:
                c.text(x, y, "+" if charge > 0 else "−", 22, "#ffffff")
        for k in range(10):
            down = k * 7 % 10 < share
            x = left + 58 + 41 * k
            if down:
                particle(x, py + 292 + 22 * (k % 3))
                c.line([(x, py + 150), (x, py + 176)], 2.4, "#8a8a8a")
            else:
                particle(x, py + 102 + 24 * (k % 2) + 8)
        c.text(px + 250, py + 48, "blood side", 23)
        c.arrow([(px + 420, py + 48), (px + 512, py + 48)], 4.4, "#c0302a", 17)
    c.solid(rounded(56, 848, 106, 866, 8), "#e88078", depth=4, width=2.2, edge="#6a1f1a")
    c.text(226, 857, "capillary wall", 25)
    c.solid(rounded(350, 851, 400, 863, 2), "#a89ad0", depth=2, width=1.6, edge="#4a3a7a")
    c.text(494, 857, "jelly layer", 25)
    c.solid(rounded(592, 844, 634, 870, 11), "#f0c04a", depth=5, width=2.2, edge="#7a5008")
    c.text(613, 857, "−", 20, "#7a2a10")
    c.text(774, 857, "feet of wall cells", 25)
    c.solid(rounded(920, 844, 962, 870, 4), "#fbf4d4", depth=1, width=2, edge="#b8a050")
    c.text(1070, 857, "filtered fluid", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q43: water channels in the wall of the collecting duct ------------------------------------------------
def make_pores_in_the_duct_wall(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8fafb")

    def pore(x, y, turn=0.0, k=1.0):
        for s in (-1, 1):
            c.solid(place(rounded(-17, 7 * s - 5, 17, 7 * s + 5, 5), x, y, turn, k), "#2f9a8a", depth=3, shadow=1, width=2, edge="#0c4038")
    for part, (px, py) in zip(spec.parts, corners):
        hormone, pores, salty = DUCTS[part]
        c.solid([(px + 82, py + 44), (px + 208, py + 44), (px + 208, py + 368), (px + 82, py + 368)], "#fbf0b4", depth=0, width=1.4, edge="#d0bc60")
        c.solid([(px + 430, py + 44), (px + 558, py + 44), (px + 558, py + 368), (px + 430, py + 368)], "#f8dcd4", depth=0, width=1.4, edge="#d8a898")
        c.solid(rounded(px + 206, py + 42, px + 432, py + 370, 18), "#cfe4f0", depth=13, shadow=2, width=3.6, edge="#2f5a78")
        c.solid(ellipse(px + 330, py + 316, 46, 34), "#8aa8d0", depth=9, width=2.6, edge="#24406a")
        c.text(px + 144, py + 344, "urine", 23)
        spots = [(206, 96), (206, 160), (206, 224), (206, 288)] if pores else [(270, 96), (322, 128), (264, 176), (316, 212)]
        for a, b in spots:
            if pores:
                pore(px + a, py + b)
            else:
                c.solid(ellipse(px + a, py + b, 25, 23), "#f4fafc", depth=4, width=2.2, edge="#2f5a78")
                pore(px + a, py + b, 0, 0.78)
        # receptors on the blood side, the hormone, and the salt of the tissue
        for b in (92, 158, 224):
            c.solid([(px + 420, py + b - 17), (px + 446, py + b - 17), (px + 434, py + b), (px + 446, py + b + 17), (px + 420, py + b + 17)], "#e0a03a" if part != "deaf" else "#b0b4b8", depth=4, shadow=1, width=2.4, edge="#6a4208" if part != "deaf" else "#4a5056")
            if part == "deaf":
                c.line([(px + 416, py + b - 22), (px + 450, py + b + 22)], 4, "#c0202a")
            if hormone:
                c.solid(place([(-10, 0), (0, -10), (10, 0), (0, 10)], px + (462 if part == "deaf" else 451), py + b), "#8a3ab8", depth=4, shadow=1, width=2.2, edge="#3a0f54")
        if hormone:
            for a, b in ((496, 74), (528, 124), (500, 190)):
                c.solid(place([(-10, 0), (0, -10), (10, 0), (0, 10)], px + a, py + b), "#8a3ab8", depth=4, shadow=1, width=2.2, edge="#3a0f54")
        for k in range(16 if salty else 3):
            a, b = 450 + 96 * (k * 0.7549 % 1), 246 + 112 * (k * 0.5698 % 1)
            c.solid(place([(-6, -6), (6, -6), (6, 6), (-6, 6)], px + a, py + b, 20 * k), "#ffffff", depth=2, width=1.8, edge="#6a5a5a")
        wet = 3 if part == "thirsty" else 10
        for k in range(wet):
            a, b = 100 + 88 * (k * 0.7549 % 1), 66 + 236 * (k * 0.5698 % 1)
            _drop(c, px + a, py + b, 0.9)
        if part == "thirsty":
            for b in (96, 160, 224):
                c.arrow([(px + 232, py + b), (px + 388, py + b)], 6, "#2f86c8", 22)
    pore(60, 857)
    c.text(190, 857, "water channel", 25)
    c.solid(place([(-11, 0), (0, -11), (11, 0), (0, 11)], 320, 857), "#8a3ab8", depth=4, width=2.2, edge="#3a0f54")
    c.text(406, 857, "hormone", 25)
    c.solid([(500, 842), (524, 842), (514, 857), (524, 872), (500, 872)], "#e0a03a", depth=4, width=2.4, edge="#6a4208")
    c.text(596, 857, "receptor", 25)
    _drop(c, 706, 858)
    c.text(768, 857, "water", 25)
    c.solid(rounded(852, 850, 866, 864, 2), "#ffffff", depth=2, width=1.8, edge="#6a5a5a")
    c.text(1006, 857, "salt of the tissue", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q44: hydrogencarbonate against carbon dioxide ---------------------------------------------------------------
def make_acid_base_scales(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fafafc")
    for part, (px, py) in zip(spec.parts, corners):
        gas, base = BLOODS[part]
        ph = 6.1 + math.log10(base / (0.03 * gas))
        x, y = px + 318, py + 122
        tilt = max(-16, min(16, (ph - 7.4) * 58))           # the acid side sinks when the blood is acid
        c.solid([(x - 11, y), (x + 11, y), (x + 17, py + 346), (x - 17, py + 346)], "#c8a05a", depth=8, shadow=2, width=2.8, edge="#5a3f10")
        c.solid(smooth([(x - 92, py + 368), (x - 74, py + 346), (x, py + 336), (x + 74, py + 346), (x + 92, py + 368)]), "#c8a05a", depth=9, shadow=3, width=2.8, edge="#5a3f10")
        beam = place([(-160, -7), (160, -7), (160, 7), (-160, 7)], x, y, tilt)
        c.solid(beam, "#e0bc74", depth=5, shadow=2, width=2.8, edge="#5a3f10")
        for s, count, tone, ion in ((-1, gas, "#7a8494", "CO₂"), (1, base, "#4a9ad0", "HCO₃⁻")):
            ex, ey = place([(152 * s, 0)], x, y, tilt)[0]
            for a in (-62, 62):
                c.line([(ex, ey), (ex + a, ey + 128)], 2.6, "#5a3f10")
            c.solid(smooth([(ex - 76, ey + 128), (ex - 46, ey + 150), (ex, ey + 158), (ex + 46, ey + 150), (ex + 76, ey + 128)]), "#f0d8a4", depth=7, shadow=2, width=2.8, edge="#5a3f10")
            n = round(count / (10 if s < 0 else 6))
            for k in range(n):
                row = 0 if k < 4 else 1
                in_row = min(4, n) if row == 0 else n - 4
                kx = ex + 27 * (k - (0 if row == 0 else 4) - (in_row - 1) / 2)
                c.solid(ellipse(kx, ey + 117 - 25 * row, 13, 13), tone, depth=5, shadow=1, width=2.2, edge=_dark(tone))
            c.text(ex, ey + 184, ion, 24)
        c.solid(ellipse(x, y, 13, 13), "#8a6a2a", depth=4, width=2.6, edge="#3f2a08")
        c.text(x, py + 56, f"pH {ph:.2f}", 28)
    c.solid(ellipse(330, 857, 13, 13), "#7a8494", depth=4, width=2.2, edge=_dark("#7a8494"))
    c.text(478, 857, "10 mmHg of CO₂", 25)
    c.solid(ellipse(650, 857, 13, 13), "#4a9ad0", depth=4, width=2.2, edge=_dark("#4a9ad0"))
    c.text(808, 857, "6 mmol/L of HCO₃⁻", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q47: the chain that saves salt when pressure falls ----------------------------------------------------------------
def make_salt_saving_chain(spec) -> Path:
    c = Canvas(1200, 830)
    c.solid(rounded(40, 40, 1160, 740, 30), "#fbf8f4", depth=5, shadow=4, width=1.8, edge="#d8d0c4")
    # liver
    c.solid(smooth([(90, 170), (150, 96), (290, 80), (420, 116), (440, 158), (330, 196), (230, 262), (130, 270)], True), "#b8543a", depth=24, shadow=6, width=4, edge="#4a1a0c")
    c.line(smooth([(276, 92), (262, 150), (274, 226)]), 4, "#7a2f1c")
    # kidney
    c.solid(smooth([(180, 420), (270, 400), (340, 470), (346, 580), (290, 676), (196, 680), (150, 616), (196, 560), (150, 490)], True), "#c8604f", depth=25, shadow=6, width=4, edge="#4a140c")
    for a, b in ((290, 470), (312, 530), (300, 594), (262, 642)):
        c.solid(place([(-25, 19), (0, -23), (25, 19)], a - 26, b + 6, 90 if b < 600 else 130), "#e89a84", depth=5, width=2.2, edge="#6a2418")
    c.line(smooth([(186, 556), (150, 552), (110, 560)]), 19, "#7a1518")
    c.line(smooth([(186, 556), (150, 552), (110, 560)]), 13, "#d9443f")
    # adrenal gland on a second kidney
    c.solid(smooth([(1034, 330), (960, 316), (900, 370), (890, 440), (1000, 470), (1094, 440), (1092, 370)], True), "#c8604f", depth=20, shadow=5, width=3.6, edge="#4a140c")
    c.solid(smooth([(906, 366), (920, 280), (986, 226), (1048, 262), (1078, 352), (990, 322)], True), "#f0c04a", depth=17, shadow=5, width=3.8, edge="#7a4a08")
    # blood vessel, narrow in the middle
    c.solid(smooth([(520, 560), (640, 566), (720, 596), (800, 566), (1100, 560)]) + smooth([(1100, 690), (800, 684), (720, 654), (640, 684), (520, 690)]), "#d9443f", depth=15, shadow=5, width=4, edge="#5a0f10")
    c.solid(smooth([(522, 586), (640, 592), (720, 616), (800, 592), (1098, 586)]) + smooth([(1098, 664), (800, 658), (720, 634), (640, 658), (522, 664)]), "#fbd0c8", depth=5, width=2.4, edge="#5a0f10")
    # messengers
    c.arrow(smooth([(448, 170), (540, 190), (610, 250)]), 6, "#8a5a3a", 23)
    c.arrow(smooth([(360, 520), (470, 460), (560, 356)]), 6, "#3f7a4a", 23)
    c.solid(rounded(516, 262, 738, 338, 34), "#dceef8", depth=9, shadow=3, width=3, edge="#2f5a78")
    c.text(627, 300, "angiotensin", 27)
    c.arrow(smooth([(748, 296), (820, 280), (896, 284)]), 6, "#2f6fa8", 23)
    c.arrow(smooth([(660, 348), (690, 440), (716, 550)]), 6, "#2f6fa8", 23)
    c.arrow(smooth([(890, 416), (700, 480), (490, 540), (366, 586)]), 6, "#b8860a", 23)
    c.text(470, 210, "raw protein", 23)
    c.text(400, 446, "renin", 23)
    c.text(560, 470, "save sodium", 23, "#7a5808")
    c.arrow([(960, 625), (1056, 625)], 6, "#8a1a1a", 22)
    c.text(600, 788, "what the body does when blood pressure falls", 27)
    tips = {"liver": ((190, 190), (90, 340)), "kidney": ((222, 470), (90, 450)), "adrenal": ((1000, 264), (1090, 160)), "vessel": ((800, 576), (860, 500))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)
