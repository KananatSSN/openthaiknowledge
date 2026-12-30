"""The milk reflex, balloon arms, muscle tissues, a body with high sugar and a nephron.

Drawn with the illustration kit from ``otk.sets._support.letdown_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.letdown_diagrams import ARMS

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q21: milk on request --------------------------------------------------------------------------------
def make_milk_on_request(spec) -> Path:
    c = Canvas(1200, 860)
    c.solid(rounded(30, 30, 1170, 830, 24), "#fbf7f2", depth=0, width=2.4, edge="#d8ccc0")
    # hypothalamus and pituitary
    c.solid(smooth([(330, 70), (780, 70), (776, 150), (690, 204), (600, 226), (552, 226), (440, 200), (340, 150)], True), "#f4b8b0", depth=14, shadow=4, width=3.6, edge="#8a4038")
    c.text(446, 116, "hypothalamus", 27)
    c.solid([(552, 216), (546, 306), (620, 306), (606, 216)], "#f4b8b0", depth=6, width=3.2, edge="#8a4038")
    c.solid(smooth([(560, 292), (500, 292), (456, 340), (470, 412), (530, 440), (570, 420), (576, 356)], True), "#e8943a", depth=14, shadow=4, width=3.6, edge="#7a3c08")
    c.solid(smooth([(596, 290), (584, 356), (592, 424), (640, 442), (690, 404), (688, 332), (646, 292)], True), "#7ac0ac", depth=14, shadow=4, width=3.6, edge="#144a3c")
    c.text(372, 380, "front lobe", 25, "#8a4a10")
    for k, (a, b) in enumerate(((560, 160), (600, 146), (642, 160))):
        c.line(smooth([(a, b), (570 + 10 * k, 230), (592 + 12 * k, 320), (610 + 22 * k, 384)]), 9, "#9a7a10")
        c.line(smooth([(a, b), (570 + 10 * k, 230), (592 + 12 * k, 320), (610 + 22 * k, 384)]), 5, "#f8e070")
        c.solid(ellipse(a, b, 17, 15), "#f8e070", depth=5, width=2.4, edge="#7a6010")
        c.solid(ellipse(610 + 22 * k, 388, 8, 8), "#f8e070", depth=2, width=2, edge="#7a6010")
        for t in (0.25, 0.5, 0.75):
            c.solid(ellipse(570 + 10 * k + 40 * t, 230 + 154 * t, 5, 5), "#7a3ac0", depth=2, width=1.4, edge="#321a5c")
    # vessel from the back lobe down to the breast
    vessel = smooth([(640, 400), (764, 420), (830, 520), (786, 640), (640, 690), (520, 674)])
    c.line(vessel, 50, "#7a1a22")
    c.line(vessel, 42, "#f0a0a0")
    for k in range(10, len(vessel) - 6, 7):
        x, y = vessel[k]
        c.solid(ellipse(x + (6 if k % 2 else -6), y + (5 if k % 3 else -7), 7, 7), "#7a3ac0", depth=3, width=1.6, edge="#321a5c")
    c.arrow([(622, 690), (560, 683)], 9, "#7a1a22", 28)
    # the milk gland cut open, wrapped in muscle
    x, y = 400, 640
    for k in range(3):
        a = [(x + 150 * math.cos(math.radians(t)), y + 122 * math.sin(math.radians(t))) for t in range(-150 + 112 * k, -52 + 112 * k, 6)]
        c.line(a, 25, "#8a1a22")
        c.line(a, 18, "#e0505a")
    for k in range(13):
        t = math.radians(360 / 13 * k + 180)
        if k == 0:
            continue
        c.solid(place(rounded(-23, -26, 23, 26, 9), x + 108 * math.cos(t), y + 84 * math.sin(t), math.degrees(t)), "#f4b0b8", depth=7, width=2.6, edge="#8a3a48")
        c.solid(ellipse(x + 112 * math.cos(t), y + 87 * math.sin(t), 8, 8), "#8a4a8a", depth=3, width=1.8, edge="#3a1c3a")
    c.solid(smooth([(x + 74, y), (x + 40, y - 52), (x - 20, y - 54), (x - 70, y - 26), (x - 210, y - 20), (x - 210, y + 20), (x - 70, y + 26), (x - 20, y + 54), (x + 40, y + 52)], True), "#fffdf0", depth=5, width=2.8, edge="#a08a68")
    c.arrow([(x - 80, y), (x - 196, y)], 9, "#c8b070", 28)
    # nipple skin with a nerve up to the brain
    c.solid(smooth([(92, 560), (150, 576), (190, 612), (190, 668), (150, 704), (92, 720), (74, 640)], True), "#e8b8a0", depth=12, shadow=3, width=3.2, edge="#8a5038")
    c.text(134, 750, "milk out", 23)
    nerve = smooth([(150, 590), (170, 440), (230, 260), (340, 150)])
    c.line(nerve, 13, "#7a6010")
    c.line(nerve, 8, "#f8d840")
    c.arrow([nerve[-8], (352, 144)], 8, "#7a6010", 28)
    c.solid(ellipse(150, 590, 10, 10), "#f8d840", depth=3, width=2.4, edge="#7a6010")
    c.solid(ellipse(890, 116, 8, 8), "#7a3ac0", depth=3, width=1.6, edge="#321a5c")
    c.text(1000, 116, "oxytocin", 25)
    c.line([(868, 168), (912, 168)], 13, "#7a6010")
    c.line([(868, 168), (912, 168)], 8, "#f8d840")
    c.text(984, 168, "nerve", 25)
    c.line([(868, 220), (912, 220)], 24, "#7a1a22")
    c.line([(868, 220), (912, 220)], 18, "#f0a0a0")
    c.text(1024, 220, "blood vessel", 25)
    tips = {"nerve": ((190, 356), (96, 300)), "axon": ((604, 276), (760, 290)), "blood": ((818, 560), (960, 590)), "squeeze": ((x - 8, y + 122), (560, 780))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q23: balloon arms ---------------------------------------------------------------------------------------
def make_balloon_arm_models(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c)
    wood, wood_edge = "#d8a868", "#6a4218"
    for part, (px, py) in zip(spec.parts, corners):
        up_short, low_short, bent = ARMS[part]
        shoulder, elbow = (px + 158, py + 76), (px + 208, py + 288)
        wrist = (px + 456, py + 156) if bent else (px + 512, py + 346)
        if not bent:
            shoulder, elbow = (px + 96, py + 120), (px + 296, py + 200)
            wrist = (px + 520, py + 262)

        def balloon(a, b, short, tone):
            far = math.hypot(b[0] - a[0], b[1] - a[1])
            turn = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
            mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
            c.line([a, b], 5, "#5a6474")
            half, fat = (far * 0.31, 36) if short else (far * 0.42, 14)
            shape = smooth([(-half, 0), (-half * 0.72, -fat * 0.72), (0, -fat), (half * 0.72, -fat * 0.72), (half, 0), (half * 0.72, fat * 0.72), (0, fat), (-half * 0.72, fat * 0.72)], True)
            c.solid(place(shape, *mid, turn), tone, depth=13, shadow=3, width=3, edge=_dark(tone))
        ux, uy = elbow[0] - shoulder[0], elbow[1] - shoulder[1]
        n = math.hypot(ux, uy)
        ux, uy = ux / n, uy / n
        nx, ny = uy, -ux
        fx, fy = wrist[0] - elbow[0], wrist[1] - elbow[1]
        m = math.hypot(fx, fy)
        fx, fy = fx / m, fy / m
        front = ((shoulder[0] + ux * 14 + nx * 34, shoulder[1] + uy * 14 + ny * 34), (elbow[0] + fx * 66, elbow[1] + fy * 66 - 4))
        back = ((shoulder[0] + ux * 14 - nx * 34, shoulder[1] + uy * 14 - ny * 34), (elbow[0] - fx * 40, elbow[1] - fy * 40 + 3))
        for a, b in ((shoulder, elbow), ((elbow[0] - fx * 48, elbow[1] - fy * 48), wrist)):
            c.line([a, b], 35, wood_edge)
            c.line([a, b], 28, wood)
        balloon(*front, up_short, "#e0505a")
        balloon(*back, low_short, "#4a86d0")
        for x, y in (shoulder, elbow):
            c.solid(ellipse(x, y, 12, 12), "#c8ced8", depth=6, width=2.6, edge="#4a5462")
        for a, b in (front, back):
            for x, y in (a, b):
                c.solid(ellipse(x, y, 6.5, 6.5), "#4a5462", depth=2, width=1.6, edge="#1c2430")
    c.solid(ellipse(262, 857, 38, 14), "#e0505a", depth=6, width=2.6, edge=_dark("#e0505a"))
    c.text(376, 857, "biceps", 25)
    c.solid(ellipse(716, 857, 38, 14), "#4a86d0", depth=6, width=2.6, edge=_dark("#4a86d0"))
    c.text(832, 857, "triceps", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q24: tissues ----------------------------------------------------------------------------------------------
def make_three_muscles_and_a_tendon(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fdf4f4")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "skeletal":
            for k in range(4):
                y = py + 112 + 78 * k
                c.solid(rounded(px + 34, y - 33, px + 546, y + 33, 8), "#e88a8a", depth=11, shadow=1, width=2.8, edge="#7a1f28")
                for j in range(42):
                    x = px + 44 + 12 * j
                    c.line([(x, y - 29), (x, y + 29)], 3.4, "#b0404a")
                for j in range(5):
                    c.solid(ellipse(px + 82 + 100 * j + 30 * (k % 2), y + (24 if (j + k) % 2 else -24), 20, 7), "#6a3a8a", depth=3, width=1.8, edge="#321a4c")
        elif part == "smooth":
            for row in range(7):
                for k in range(-1, 4):
                    x, y = px + 90 + 186 * k + 93 * (row % 2), py + 82 + 46 * row
                    if x - 108 < px + 8 or x + 108 > px + 568:
                        continue
                    c.solid(smooth([(x - 106, y), (x - 44, y - 16), (x, y - 21), (x + 44, y - 16), (x + 106, y), (x + 44, y + 16), (x, y + 21), (x - 44, y + 16)], True), "#eeaaa8", depth=9, shadow=1, width=2.6, edge="#8a3a40")
                    c.solid(ellipse(x, y, 22, 8), "#6a3a8a", depth=4, width=1.8, edge="#321a4c")
        elif part == "heart":
            rows = [py + 120, py + 206, py + 292]
            for k in range(2):
                for x in (170 + 60 * k, 390 + 60 * k):
                    c.line(smooth([(px + x - 46, rows[k] + 10), (px + x, (rows[k] + rows[k + 1]) / 2), (px + x + 46, rows[k + 1] - 10)]), 46, "#7a1f28")
                    c.line(smooth([(px + x - 46, rows[k] + 10), (px + x, (rows[k] + rows[k + 1]) / 2), (px + x + 46, rows[k + 1] - 10)]), 40, "#e07a78")
            for k, y in enumerate(rows):
                c.solid(rounded(px + 40, y - 29, px + 540, y + 29, 10), "#e07a78", depth=10, width=2.8, edge="#7a1f28")
                for j in range(38):
                    c.line([(px + 52 + 13 * j, y - 25), (px + 52 + 13 * j, y + 25)], 2.6, "#b8505a")
                for j in range(3):
                    x = px + 176 + 156 * j - 50 * (k % 2)
                    c.line([(x, y - 28), (x, y - 10), (x + 10, y - 10), (x + 10, y + 10), (x, y + 10), (x, y + 28)], 6, "#4a0f18")
                for j in range(3):
                    c.solid(ellipse(px + 112 + 156 * j + 60 * (k % 2), y, 19, 12), "#6a3a8a", depth=4, width=1.8, edge="#321a4c")
        else:
            for k in range(12):
                y = py + 74 + 26 * k
                path = [(px + 34 + 32 * j, y + 6 * math.sin(j * 0.9 + 0.2 * k)) for j in range(17)]
                c.line(smooth(path), 21, "#a89468")
                c.line(smooth(path), 17, "#f2e6c4")
            for a, b in ((150, 113), (360, 139), (470, 217), (220, 243), (110, 321), (400, 321), (300, 191)):
                c.solid(ellipse(px + a, py + b, 27, 5.4), "#6a5a8a", depth=3, width=1.8, edge="#32284c")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q29: where high sugar hurts --------------------------------------------------------------------------------------
def make_where_high_sugar_hurts(spec) -> Path:
    c = Canvas(1200, 960)
    c.solid(rounded(30, 30, 1170, 930, 24), "#eef4f9", depth=0, width=2.4, edge="#c4ccd8")
    x = 600
    skin, edge = "#f4dcc6", "#a8785a"
    half = [(0, 56), (58, 70), (88, 130), (82, 200), (52, 250), (46, 292), (120, 322), (206, 352), (238, 430), (252, 560), (262, 700), (226, 706), (204, 580), (184, 470), (180, 600), (194, 740), (204, 900), (0, 900)]
    body = smooth([(x + a, b) for a, b in half[:-1]]) + [(x - a, b) for a, b in reversed(half[:-1])]
    right = smooth([(a, b) for a, b in half[:-1]])
    body = [(x + a, b) for a, b in right] + [(x - a, b) for a, b in reversed(right)]
    c.solid(body, skin, depth=14, shadow=5, width=3.6, edge=edge)
    # brain
    c.solid(smooth([(x - 62, 146), (x - 50, 96), (x, 76), (x + 50, 96), (x + 62, 146), (x + 36, 178), (x, 184), (x - 36, 178)], True), "#f0a8a4", depth=11, width=3, edge="#8a4038")
    for path in ([(x - 40, 110), (x - 20, 124), (x - 38, 146)], [(x, 82), (x - 4, 116), (x + 6, 146)], [(x + 40, 108), (x + 22, 126), (x + 40, 150)]):
        c.line(smooth(path), 3.4, "#a85a50")
    # great vessel with its branch to the kidneys
    c.line([(x + 8, 372), (x + 8, 800)], 32, "#7a141c")
    c.line([(x + 8, 372), (x + 8, 800)], 25, "#e0505a")
    c.line(smooth([(x + 8, 384), (x + 60, 350), (x + 130, 380), (x + 205, 470), (x + 226, 620)]), 17, "#7a141c")
    c.line(smooth([(x + 8, 384), (x + 60, 350), (x + 130, 380), (x + 205, 470), (x + 226, 620)]), 12, "#e0505a")
    c.solid(smooth([(x + 10, 446), (x - 44, 392), (x - 44, 350), (x - 12, 338), (x + 10, 356), (x + 34, 338), (x + 64, 350), (x + 62, 392)], True), "#c0303c", depth=14, shadow=2, width=3.2, edge="#5a0f14")
    for s in (-1, 1):
        c.line([(x + 8, 640), (x + s * 92, 640)], 13, "#7a141c")
        c.line([(x + 8, 640), (x + s * 92, 640)], 9, "#e0505a")
        c.solid(smooth([(x + s * 104, 580), (x + s * 138, 602), (x + s * 142, 650), (x + s * 120, 694), (x + s * 92, 690), (x + s * 96, 656), (x + s * 84, 638), (x + s * 96, 620), (x + s * 82, 596)], True), "#b8483c", depth=13, shadow=2, width=3, edge="#4a1410")
        c.line(smooth([(x + s * 92, 650), (x + s * 62, 710), (x + s * 38, 800)]), 7, "#d8a830")
    c.solid(smooth([(x - 52, 812), (x, 790), (x + 52, 812), (x + 44, 868), (x, 884), (x - 44, 868)], True), "#f8e07a", depth=12, width=3, edge="#8a6a10")
    # pancreas lies across the vessel
    c.solid(smooth([(x - 104, 528), (x - 64, 500), (x, 520), (x + 70, 508), (x + 126, 498), (x + 118, 524), (x + 60, 546), (x - 10, 554), (x - 70, 572), (x - 104, 560)], True), "#f0c070", depth=11, shadow=2, width=3, edge="#7a5a10")
    for a, b in ((-70, 538), (-24, 536), (26, 530), (76, 522)):
        c.solid(ellipse(x + a, b, 9, 8), "#4a78d0", depth=3, width=1.8, edge="#1c3560")

    def lens(x1, y1, tip):
        c.line([tip, (x1, y1)], 2.4, "#7a8694")
        c.solid(ellipse(x1, y1, 96, 96), "#ffffff", depth=3, shadow=4, width=4, edge="#4a5a70")
    lens(200, 330, (x - 4, 480))
    c.solid(ellipse(200, 330, 78, 78), "#c0303c", depth=8, width=3, edge="#5a0f14")
    c.solid(ellipse(200, 330, 58, 58), "#f8d8d4", depth=2, width=2, edge="#8a3a30")
    c.solid(smooth([(146, 344), (160, 300), (182, 316), (206, 338), (214, 372), (184, 386), (156, 374)], True), "#f0d060", depth=6, width=2.4, edge="#8a6a10")
    lens(1000, 700, (x + 118, 650))
    c.tube(smooth([(912, 676), (970, 676), (1030, 676), (1088, 676)]), 5, "#b8786a")
    c.solid([(910, 672), (1090, 672), (1090, 738), (910, 738)], "#f8f0c0", depth=2, width=3, edge="#a86a54")
    for k in range(7):
        c.solid([(928 + 24 * k + 9 * math.cos(math.radians(60 * j)), 690 + 28 * (k % 2) + 9 * math.sin(math.radians(60 * j))) for j in range(6)], "#ffffff", depth=2, width=2, edge="#5a4a2a")
    c.text(1000, 640, "sugar in the", 20)
    c.text(1000, 762, "tubule", 20)
    c.solid(ellipse(996, 176, 86, 66), "#ffffff", depth=4, shadow=3, width=3, edge="#4a5a70")
    for a, b, r in ((900, 176, 11), (868, 166, 7)):
        c.solid(ellipse(a, b, r, r), "#ffffff", depth=2, width=2.6, edge="#4a5a70")
    c.solid([(966, 140), (1026, 140), (1018, 216), (974, 216)], "#eaf4fb", depth=3, width=3, edge="#7a94a8")
    c.solid([(969, 160), (1023, 160), (1017, 212), (975, 212)], "#8ac4ec", depth=4, width=2, edge="#3f7aa0")
    tips = {"brain": ((x - 40, 140), (430, 110)), "vessel": ((150, 330), (74, 448)), "kidney": ((x + 126, 668), (850, 850)), "pancreas": ((x - 84, 548), (300, 620))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q30: a nephron with its vessels -------------------------------------------------------------------------------------
def make_nephron_with_its_vessels(spec) -> Path:
    c = Canvas(1200, 1000)
    c.solid(rounded(30, 30, 1170, 970, 24), "#fdf2ea", depth=0, width=2.4, edge="#d8c4b0")
    low = sorted(((a, b) for a, b in rounded(32, 32, 1168, 968, 23) if b > 500), key=lambda p: -math.atan2(p[1] - 500, p[0] - 600))
    c.shape([(32, 420), *low, (1168, 420)], "#f8dfd0", depth=0)
    c.text(1088, 384, "cortex", 24, "#8a5a44")
    c.text(1080, 458, "medulla", 24, "#8a5a44")
    duct, d_edge = "#f0cc70", "#7a5a10"

    def pipe(points, wide, tone, edge):
        c.line(points, wide, edge)
        c.line(points, wide - 7, tone)
        c.line([(a - wide * 0.12, b - wide * 0.12) for a, b in points], wide * 0.16, mix(tone, "#ffffff", 0.6))
    # collecting duct
    pipe([(990, 120), (990, 940)], 62, duct, d_edge)
    # vessels round the loop
    red, red_edge = "#e0707a", "#7a141c"
    for path in ([(300, 330), (396, 430), (470, 520), (482, 700), (520, 860), (600, 900), (690, 850), (720, 700), (716, 520), (640, 380)],
                 [(478, 600), (560, 560), (640, 600), (718, 570)], [(484, 740), (570, 790), (640, 730), (720, 690)], [(476, 520), (560, 480), (650, 500), (716, 520)]):
        pipe(smooth(path), 17, red, red_edge)
    # tubule: first coil, loop, second coil
    first = smooth([(382, 236), (440, 196), (500, 150), (556, 176), (520, 236), (462, 260), (478, 318), (548, 306), (610, 262), (640, 318), (580, 366), (548, 420), (546, 500)])
    tube = ((first, 46), (smooth([(546, 490), (546, 640), (552, 780), (600, 838), (648, 780), (654, 700)]), 25), ([(654, 710), (654, 600), (654, 440)], 46),
            (smooth([(654, 450), (662, 370), (720, 320), (714, 240), (770, 196), (820, 240), (780, 310), (836, 352), (888, 290), (900, 200), (984, 180)]), 38))
    # all the outlines first, so the pieces join without a seam
    for points, wide in tube:
        c.line(points, wide, d_edge)
    for points, wide in tube:
        c.line(points, wide - 7, duct)
    for points, wide in tube:
        c.line([(a - wide * 0.12, b - wide * 0.12) for a, b in points[2:-2] or points], wide * 0.16, mix(duct, "#ffffff", 0.6))
    # capsule and knot of vessels
    pipe(smooth([(60, 150), (150, 170), (236, 206)]), 34, "#d8404c", red_edge)
    pipe(smooth([(240, 268), (180, 330), (240, 372), (306, 336)]), 24, "#d8404c", red_edge)
    c.solid(ellipse(300, 236, 94, 90), duct, depth=10, shadow=3, width=3.4, edge=d_edge)
    c.solid(ellipse(296, 236, 76, 72), "#fdf6dc", depth=4, width=2.6, edge=d_edge)
    knot = [(232, 210), (270, 178), (320, 184), (348, 220), (318, 246), (274, 222), (252, 250), (290, 290), (340, 274), (322, 226), (280, 250), (238, 262)]
    pipe(smooth(knot), 23, "#d8404c", red_edge)
    c.arrow([(76, 116), (156, 134)], 6, red_edge, 22)
    c.text(120, 82, "blood in", 24, red_edge)
    c.arrow([(1050, 880), (1050, 944)], 7, INK, 24)
    c.text(1102, 900, "urine", 23)
    tips = {"collecting": ((990, 640), (1096, 620)), "thick": ((656, 560), (820, 560)), "first": ((520, 160), (560, 80)), "knot": ((286, 180), (330, 84))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)
