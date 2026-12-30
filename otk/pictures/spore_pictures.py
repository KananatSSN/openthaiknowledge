"""Speech areas, a brain section, cells and viruses, fungi and animal body plans.

Drawn with the illustration kit from ``otk.sets._support.spore_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q34: speech and other areas on the left side of the brain --------------------------
def make_speech_areas(spec) -> Path:
    c = Canvas(1200, 820)
    edge = "#6a3a3a"
    c.solid(smooth([(700, 540), (770, 548), (764, 640), (748, 764), (676, 764), (672, 640)], True, 8), "#e8c8b0", depth=16, shadow=4, width=3.4, edge=edge)
    bell = smooth([(748, 566), (860, 536), (958, 552), (972, 620), (900, 684), (800, 676), (746, 628)], True)
    c.solid(bell, "#d9b8a0", depth=20, shadow=4, width=3.4, edge=edge)
    for k in range(5):
        c.line(smooth([(764 + 6 * k, 592 + 17 * k), (850, 566 + 22 * k), (954 - 9 * k, 578 + 20 * k)]), 3, "#a57a64")
    lobes = (("#f2b8b0", [(300, 470), (196, 420), (178, 300), (252, 172), (400, 92), (560, 76), (570, 180), (556, 290), (540, 384), (440, 426), (390, 476)]),
             ("#f6d8a0", [(560, 76), (720, 88), (860, 150), (900, 226), (850, 320), (800, 388), (680, 380), (540, 384), (556, 290), (570, 180)]),
             ("#b8cce8", [(900, 226), (980, 300), (1012, 410), (980, 504), (890, 540), (820, 500), (800, 388), (850, 320)]),
             ("#bfe0b0", [(390, 476), (440, 426), (540, 384), (680, 380), (800, 388), (820, 500), (760, 560), (600, 590), (440, 596), (360, 546)]))
    for tone, points in lobes:
        c.solid(smooth(points, True, 9), tone, depth=22, shadow=2, width=3.6, edge=edge)
    folds = ([(228, 330), (300, 300), (330, 230), (404, 214)], [(300, 196), (372, 160), (440, 172), (496, 130)], [(246, 404), (320, 380), (372, 322), (440, 330)], [(424, 270), (480, 238), (500, 180)], [(604, 128), (640, 190), (620, 260), (640, 336)],
             [(680, 130), (720, 200), (790, 210), (836, 250)], [(690, 280), (740, 300), (800, 290)], [(890, 312), (920, 370), (900, 430)], [(946, 356), (964, 420), (930, 480)], [(440, 506), (540, 462), (650, 458), (750, 462)], [(430, 552), (550, 530), (660, 526), (752, 514)])
    for f in folds:
        c.line(smooth(f), 4, mix(edge, "#ffffff", 0.35))
    spots = {"front": ((372, 392), (50, 36), -20, "#d9404a"), "side": ((730, 432), (60, 32), 6, "#2f9a4a"), "back": ((952, 446), (34, 52), 14, "#2f6ac0"), "top": ((594, 226), (25, 96), 5, "#e08a1a")}
    for (x, y), (rx, ry), t, tone in spots.values():
        c.solid(ellipse(x, y, rx, ry, t), tone, depth=9, shadow=1, width=3, edge=_dark(tone))
    c.arrow([(180, 716), (78, 716)], 8, INK, 26)
    c.text(132, 756, "front", 28)
    tips = {"front": ((362, 396), (120, 540)), "side": ((716, 436), (520, 710)), "back": ((956, 446), (1110, 600)), "top": ((596, 200), (760, 44))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q36: the brain cut down the middle ---------------------------------------------------------
def make_brain_midline(spec) -> Path:
    c = Canvas(1200, 840)
    edge = "#6a3a3a"
    big = smooth([(250, 470), (170, 400), (160, 270), (250, 140), (420, 66), (620, 52), (820, 92), (970, 200), (1010, 340), (960, 450), (860, 486), (760, 448), (640, 430), (500, 452), (390, 500)], True, 9)
    c.solid(big, "#f2bcb0", depth=26, shadow=6, width=4, edge=edge)
    for f in ([(214, 330), (280, 300), (300, 230), (366, 204)], [(270, 180), (350, 170), (400, 116)], [(450, 130), (500, 170), (570, 124)], [(640, 110), (680, 168), (756, 146)], [(800, 140), (820, 210), (890, 226)], [(900, 280), (870, 330), (930, 376)], [(230, 420), (300, 400), (326, 350)], [(840, 400), (890, 420), (930, 410)]):
        c.line(smooth(f), 4.4, "#b0746c")
    c.solid(smooth([(372, 372), (366, 290), (460, 232), (610, 214), (750, 254), (806, 338), (784, 372), (742, 318), (610, 268), (470, 286), (412, 336), (410, 370)], True, 8), "#fdf0e2", depth=10, width=3, edge="#a5745a")
    c.solid(smooth([(452, 350), (520, 306), (620, 302), (704, 344), (700, 392), (600, 400), (500, 396)], True), "#fbe6d8", depth=4, width=2.4, edge="#b08a7a")
    stem = smooth([(612, 410), (700, 402), (742, 452), (752, 560), (736, 640), (730, 800), (654, 800), (650, 660), (590, 604), (584, 520), (622, 470)], True, 8)
    c.solid(stem, "#ecd0b4", depth=20, shadow=3, width=3.6, edge=edge)
    c.solid(smooth([(652, 660), (650, 720), (656, 772), (730, 772), (732, 700), (736, 646), (700, 636)], True, 8), "#e0903a", depth=14, width=3, edge="#6a3a08")
    bell = smooth([(762, 520), (850, 500), (950, 530), (984, 600), (940, 676), (850, 694), (772, 640), (748, 580)], True)
    c.solid(bell, "#d8b498", depth=18, shadow=4, width=3.6, edge=edge)
    c.line([(772, 588), (846, 594), (920, 596)], 9, "#fdf6ea")
    for a, b in (((830, 592), (870, 534)), ((850, 594), (930, 556)), ((840, 596), (880, 660)), ((880, 596), (948, 640)), ((806, 590), (816, 538)), ((808, 592), (826, 652))):
        c.line([a, b], 6, "#fdf6ea")
    c.solid(ellipse(590, 356, 66, 40, -6), "#a8b8dc", depth=12, width=3, edge="#3a4a7a")
    c.solid(smooth([(500, 396), (560, 398), (606, 414), (596, 452), (548, 476), (506, 456), (488, 424)], True), "#d9484a", depth=11, width=3, edge="#6a1218")
    c.line([(540, 470), (532, 506)], 13, "#6a1218")
    c.line([(540, 470), (532, 506)], 7, "#e88a7a")
    c.solid(ellipse(524, 530, 36, 26, 8), "#8a62c0", depth=10, shadow=2, width=3, edge="#3a1f6a")
    c.arrow([(180, 760), (78, 760)], 8, INK, 26)
    c.text(132, 800, "front", 28)
    tips = {"hypothalamus": ((530, 430), (300, 610)), "medulla": ((694, 720), (890, 780)), "cerebellum": ((950, 606), (1110, 690)), "pituitary": ((520, 536), (430, 740))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q38: cells and viruses --------------------------------------------------------------------------
def make_cells_and_viruses(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7f9fb")
    dna, rna = "#2f6ac0", "#d9484a"
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 206
        if part == "bacterium":
            c.line(smooth([(cx + 160, cy), (cx + 186, cy - 30), (cx + 210, cy + 26), (cx + 240, cy - 14)]), 6, "#5a8a3a")
            for k in range(11):
                for s in (-1, 1):
                    x = cx - 130 + 26 * k
                    c.line([(x, cy + s * 82), (x + 5 * s, cy + s * 106)], 3.4, "#5a8a3a")
            c.solid(rounded(cx - 176, cy - 88, cx + 176, cy + 88, 86), "#8fc46a", depth=17, shadow=4, width=3.4, edge="#2f5a1a")
            c.solid(rounded(cx - 160, cy - 72, cx + 160, cy + 72, 70), "#eaf6d8", depth=6, width=2.6, edge="#5a8a3a")
            loop = smooth([(cx - 92, cy - 10), (cx - 60, cy - 40), (cx - 26, cy + 8), (cx + 6, cy - 38), (cx + 40, cy - 6), (cx + 84, cy - 30), (cx + 96, cy + 16), (cx + 50, cy + 22), (cx + 18, cy + 40), (cx - 16, cy + 24), (cx - 58, cy + 40)], True)
            c.line([*loop, loop[0]], 7, dna)
            for k in range(26):
                x, y = cx - 138 + 11 * k, cy + 52 * math.sin(k * 1.9 + 0.6)
                if abs(y - cy) > 34:
                    c.solid(ellipse(x, y, 4.6, 4.6), "#7a5a90", depth=1, width=1.2)
        elif part == "phage":
            head = [(cx, cy - 172), (cx + 74, cy - 130), (cx + 74, cy - 46), (cx, cy - 4), (cx - 74, cy - 46), (cx - 74, cy - 130)]
            for s in (-1, 1):
                for a, b, d in ((70, 54, 128), (104, 74, 166)):
                    c.line([(cx + s * 16, cy + 122), (cx + s * a, cy + b), (cx + s * d, cy + 168)], 7, "#5a4a7a")
            c.solid(rounded(cx - 18, cy + 4, cx + 18, cy + 122, 5), "#b8a0dc", depth=8, width=2.8, edge="#4a3470")
            for k in range(7):
                c.line([(cx - 17, cy + 20 + 15 * k), (cx + 17, cy + 20 + 15 * k)], 2.6, "#4a3470")
            c.solid(rounded(cx - 32, cy - 8, cx + 32, cy + 8, 5), "#8a70b8", depth=5, width=2.6, edge="#4a3470")
            c.solid(rounded(cx - 36, cy + 118, cx + 36, cy + 138, 5), "#8a70b8", depth=5, width=2.6, edge="#4a3470")
            c.solid(head, "#d8c8f0", depth=14, shadow=4, width=3.4, edge="#4a3470")
            coil = smooth([(cx - 46, cy - 122), (cx + 46, cy - 128), (cx + 50, cy - 106), (cx - 48, cy - 100), (cx - 50, cy - 80), (cx + 48, cy - 84), (cx + 46, cy - 62), (cx - 40, cy - 56), (cx - 10, cy - 34), (cx + 14, cy - 30)])
            c.line(coil, 7, dna)
        elif part == "flu":
            for k in range(28):
                t = math.tau * k / 28
                a, b = (cx + 126 * math.cos(t), cy + 126 * math.sin(t)), (cx + 158 * math.cos(t), cy + 158 * math.sin(t))
                c.line([a, b], 6, "#7a5a18" if k % 3 else "#2f7a4a")
                c.solid(ellipse(*b, 9, 9), "#f0b83a" if k % 3 else "#5ab87a", depth=3, width=2, edge="#7a5a18" if k % 3 else "#1a5a30")
            c.solid(ellipse(cx, cy, 130, 130), "#f6cf90", depth=17, shadow=4, width=3.4, edge="#7a4a10")
            c.solid(ellipse(cx, cy, 112, 112), "#fdf6e6", depth=4, width=3, edge="#c08a3a")
            for k in range(8):
                x, y = cx + (-70 + 46.7 * (k % 4)), cy + (-36 if k < 4 else 38)
                wave = [(x + 9 * math.sin(j * 1.1), y - 29 + 4.2 * j) for j in range(15)]
                c.line(smooth(wave), 5.4, rna)
        else:
            c.solid(smooth([(cx - 164, cy + 24), (cx - 122, cy - 84), (cx - 10, cy - 124), (cx + 92, cy - 84), (cx + 120, cy - 42), (cx + 168, cy - 82), (cx + 222, cy - 56), (cx + 224, cy + 2), (cx + 170, cy + 26), (cx + 124, cy + 20), (cx + 96, cy + 92), (cx - 10, cy + 132), (cx - 120, cy + 106)], True), "#f0c07a", depth=22, shadow=5, width=3.6, edge="#7a4a10")
            c.solid(ellipse(cx + 28, cy + 40, 58, 48), "#cfe6f4", depth=10, width=2.8, edge="#4a7a9a")
            c.solid(ellipse(cx - 58, cy - 20, 62, 58), "#f0eafa", depth=8, width=3.8, edge="#5a4a90")
            c.line(smooth([(cx - 96, cy - 26), (cx - 74, cy - 52), (cx - 60, cy - 14), (cx - 36, cy - 48), (cx - 22, cy - 10), (cx - 52, cy + 14), (cx - 86, cy + 8)]), 7, dna)
            for a, b, t in ((56, -56, 20), (-90, 76, -20), (168, -30, 10)):
                c.solid(ellipse(cx + a, cy + b, 25, 13, t), "#e0705a", depth=6, width=2.4, edge="#6a1f14")
                c.line(place(smooth([(-16, 0), (-8, -7), (0, 6), (8, -7), (16, 0)]), cx + a, cy + b, t), 2.6, "#6a1f14")
    c.line([(420, 857), (480, 857)], 8, dna)
    c.text(526, 857, "DNA", 25)
    c.line([(660, 857), (720, 857)], 8, rna)
    c.text(766, 857, "RNA", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q39: how fungi make spores ----------------------------------------------------------------------------
def make_spore_makers(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#faf8f3")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 206
        if part == "mould":
            for s in (-1, 1):
                hypha = smooth([(cx + s * 236, cy + 142), (cx + s * 220, cy + 30), (cx + s * 150, cy - 4), (cx + s * 40, cy)])
                c.line(hypha, 43, "#4a5a6a")
                c.line(hypha, 35, "#dbe6ee")
                for k in range(8, len(hypha) - 9, 5):
                    x, y = hypha[k]
                    c.solid(ellipse(x + 7 * (-1) ** k, y + 6 * (-1) ** (k // 5), 5, 5), "#6a7ab0", depth=1, width=1.4, edge="#2f3a6a")
                c.line([(cx + s * 98, cy - 24), (cx + s * 98, cy + 20)], 5, "#4a5a6a")
            star = [(cx + (84 if k % 2 else 70) * math.cos(math.tau * k / 36), cy + (84 if k % 2 else 70) * math.sin(math.tau * k / 36)) for k in range(36)]
            c.solid(star, "#4a3a34", depth=22, shadow=5, width=3, edge="#1a1210")
            for a, b in ((-22, -16), (16, -24), (26, 14), (-10, 22), (2, -2)):
                c.solid(ellipse(cx + a, cy + b, 9, 9), "#b89ad8", depth=2, width=1.8, edge="#1a1210")
        elif part == "mushroom":
            c.solid(smooth([(px + 172, py + 214), (px + 160, py + 340), (px + 178, py + 366), (px + 224, py + 366), (px + 240, py + 340), (px + 228, py + 214)], True, 6), "#f6ead4", depth=12, shadow=3, width=3, edge="#8a6a40")
            c.solid(smooth([(px + 78, py + 208), (px + 110, py + 118), (px + 200, py + 80), (px + 290, py + 118), (px + 322, py + 208), (px + 200, py + 222)], True, 7), "#c8643a", depth=20, shadow=3, width=3.2, edge="#5a2410")
            for k in range(13):
                x = px + 100 + 16.6 * k
                c.line([(x, py + 212), (px + 200 + (x - px - 200) * 0.88, py + 230)], 3, "#5a2410")
            c.line([(px + 300, py + 226), (px + 372, py + 188)], 3, INK)
            bx = px + 462
            c.solid(smooth([(bx - 28, py + 366), (bx - 30, py + 270), (bx - 46, py + 200), (bx - 34, py + 164), (bx + 34, py + 164), (bx + 46, py + 200), (bx + 30, py + 270), (bx + 28, py + 366)], True, 7), "#f2dcb0", depth=14, shadow=4, width=3.2, edge="#7a5420")
            for a, h in ((-54, 118), (-18, 88), (20, 88), (56, 118)):
                c.line(smooth([(bx + a * 0.55, py + 168), (bx + a * 0.8, py + 146), (bx + a, py + h + 16)]), 7, "#7a5420")
                c.solid(ellipse(bx + a, py + h, 15, 19), "#8a4a2a", depth=6, width=2.4, edge="#3a1a08")
        elif part == "cup":
            c.solid(smooth([(px + 78, py + 176), (px + 102, py + 276), (px + 160, py + 322), (px + 176, py + 366), (px + 228, py + 366), (px + 244, py + 322), (px + 302, py + 276), (px + 326, py + 176)], True, 7), "#d9482a", depth=20, shadow=4, width=3.2, edge="#6a1808")
            c.solid(ellipse(px + 202, py + 176, 124, 43), "#f28a5a", depth=8, width=3, edge="#6a1808")
            c.line([(px + 290, py + 178), (px + 390, py + 148)], 3, INK)
            bx = px + 462
            for a in (-62, 62):
                c.solid(rounded(bx + a - 9, py + 96, bx + a + 9, py + 366, 9), "#f0d8b0", depth=5, width=2.4, edge="#8a6430")
            c.solid(smooth([(bx - 17, py + 368), (bx - 32, py + 300), (bx - 34, py + 90), (bx, py + 50), (bx + 34, py + 90), (bx + 32, py + 300), (bx + 17, py + 368)], True, 8), "#fdf3dc", depth=10, shadow=3, width=3.2, edge="#7a5420")
            for k in range(8):
                c.solid(ellipse(bx, py + 88 + 32 * k, 21, 12.6, -24), "#c86a3a", depth=5, width=2.2, edge="#5a2408")
        else:
            for a, b in ((-86, 326), (-50, 352), (0, 360), (54, 350), (92, 322)):
                c.line(smooth([(cx - 104, py + 252), (cx - 104 + a * 0.6, py + 304), (cx - 104 + a, py + b)]), 6, "#5a7a8a")
            c.solid(ellipse(cx - 104, py + 186, 92, 84), "#cfe2ea", depth=20, shadow=4, width=3.4, edge="#3a5a6a")
            for a, b in ((-46, -26), (-10, -46), (32, -30), (-34, 18), (6, -4), (46, 10), (10, 40)):
                c.solid(ellipse(cx - 104 + a, py + 186 + b, 15, 15), "#7aa8c0", depth=5, width=2.2, edge="#2a4a5a")
            c.solid(rounded(cx - 26, py + 158, cx + 8, py + 192, 8), "#cfe2ea", depth=3, width=3, edge="#3a5a6a")
            for x, y, t in ((70, 160, -10), (142, 102, -28), (150, 214, 12), (92, 276, 32)):
                c.line(place(smooth([(-14, 0), (-36, -10), (-54, 9), (-74, -4)]), cx + x + 20, py + y, t), 4.4, "#2a4a5a")
                c.solid(ellipse(cx + x + 20, py + y, 20, 16, t), "#7aa8c0", depth=6, shadow=1, width=2.6, edge="#2a4a5a")
                c.solid(ellipse(cx + x + 25, py + y, 6, 6), "#2f4a8a", depth=1, width=1.4)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q40: four body plans ------------------------------------------------------------------------------------
def make_four_body_plans(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f5f9fa")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 210
        if part == "crab":
            tone, edge = "#e0603a", "#6a1f0a"
            for s in (-1, 1):
                for root, kx, ky, fx, fy in ((-2, 178, -36, 232, 14), (20, 194, 2, 236, 66), (42, 184, 48, 214, 116), (58, 156, 88, 178, 152)):
                    knee, foot = (cx + s * kx, cy + ky), (cx + s * fx, cy + fy)
                    c.line([(cx + s * 100, cy + root), knee], 17, edge)
                    c.line([(cx + s * 100, cy + root), knee], 11, tone)
                    c.line([knee, foot], 12, edge)
                    c.line([knee, foot], 6.6, tone)
                    c.solid(ellipse(*knee, 8, 8), "#f08a5a", depth=3, width=2.2, edge=edge)
                arm = [(cx + s * 88, cy - 46), (cx + s * 152, cy - 82), (cx + s * 132, cy - 126)]
                c.line(arm, 25, edge)
                c.line(arm, 18, tone)
                c.solid(ellipse(*arm[1], 13, 13), "#f08a5a", depth=4, width=2.4, edge=edge)
                claw = [(0, 26), (-36, 2), (-34, -44), (-10, -66), (-14, -30), (2, -16), (12, -34), (22, -62), (38, -36), (32, 4)]
                c.solid(smooth([(cx + s * (126 + x), cy - 126 + y) for x, y in claw], True, 7), tone, depth=11, shadow=2, width=2.8, edge=edge)
                c.line([(cx + s * 26, cy - 64), (cx + s * 32, cy - 94)], 6, edge)
                c.solid(ellipse(cx + s * 32, cy - 98, 10, 10), "#1f1a18", depth=4, width=2)
            c.solid(smooth([(cx - 66, cy - 68), (cx + 66, cy - 68), (cx + 134, cy - 26), (cx + 118, cy + 34), (cx + 60, cy + 82), (cx - 60, cy + 82), (cx - 118, cy + 34), (cx - 134, cy - 26)], True), tone, depth=28, shadow=5, width=3.4, edge=edge)
            c.line(smooth([(cx - 54, cy - 8), (cx - 22, cy + 16), (cx, cy + 6), (cx + 22, cy + 16), (cx + 54, cy - 8)]), 4, "#a53a1a")
        elif part == "snail":
            c.solid(smooth([(px + 84, py + 344), (px + 180, py + 306), (px + 300, py + 296), (px + 410, py + 268), (px + 452, py + 194), (px + 506, py + 178), (px + 548, py + 212), (px + 532, py + 286), (px + 480, py + 344), (px + 300, py + 356)], True, 8), "#d9b48a", depth=18, shadow=4, width=3.2, edge="#6a4420")
            for a, h in ((490, 116), (530, 130)):
                c.line(smooth([(px + a - 4, py + 192), (px + a, py + 156), (px + a + 10, py + h)]), 7, "#6a4420")
                c.solid(ellipse(px + a + 10, py + h, 9, 9), "#3a2a1a", depth=3, width=1.8)
            ox, oy = px + 276, py + 200
            c.solid(ellipse(ox, oy, 126, 116), "#c8864a", depth=26, shadow=5, width=3.4, edge="#5a2f10")
            spiral = [(ox + (112 - 0.112 * k) * math.cos(math.radians(k + 60)), oy + (102 - 0.102 * k) * math.sin(math.radians(k + 60))) for k in range(0, 960, 12)]
            c.line(spiral, 7, "#5a2f10")
            c.line([(x + 5, y + 5) for x, y in spiral], 3, "#f0c08a")
        elif part == "worm":
            body = smooth([(px + 104, py + 300), (px + 150, py + 206), (px + 236, py + 164), (px + 316, py + 214), (px + 382, py + 288), (px + 462, py + 276), (px + 512, py + 196), (px + 530, py + 118)])
            c.line(body, 59, "#7a2f34")
            c.line(body, 51, "#d98a84")
            n = len(body)
            for k in range(2, n - 1, 2):
                (x0, y0), (x1, y1) = body[k - 1], body[k + 1] if k + 1 < n else body[k]
                size = math.hypot(x1 - x0, y1 - y0) or 1
                u, v = (y1 - y0) / size, -(x1 - x0) / size
                x, y = body[k]
                c.line([(x - 25 * u, y - 25 * v), (x + 25 * u, y + 25 * v)], 2.8, "#a5504e")
                if k % 4 == 0:
                    c.line([(x - 28 * u, y - 28 * v), (x - 38 * u, y - 38 * v)], 2.6, "#3a1a1a")
            k = int(n * 0.72)
            c.line(body[k:k + 5], 58, "#c06a60")
        else:
            arms = []
            for k in range(10):
                r, t = (168 if k % 2 == 0 else 66), math.radians(-90 + 36 * k)
                arms.append((cx + r * math.cos(t), cy + 8 + r * math.sin(t)))
            c.solid(smooth(arms, True, 9), "#e8883a", depth=24, shadow=5, width=3.6, edge="#7a3408")
            for k in range(5):
                t = math.radians(-90 + 72 * k)
                for j in range(1, 7):
                    for s in (-1, 1):
                        r, w = 18 + 21 * j, s * (15 - 1.4 * j)
                        x, y = cx + r * math.cos(t) - w * math.sin(t), cy + 8 + r * math.sin(t) + w * math.cos(t)
                        c.solid(ellipse(x, y, 5.4, 5.4), "#fbe0b0", depth=2, width=1.8, edge="#a5541a")
            c.solid(ellipse(cx, cy + 8, 11, 11), "#fbe0b0", depth=3, width=2.2, edge="#a5541a")
    _letters(c, corners)
    return c.save(spec.asset_id)
