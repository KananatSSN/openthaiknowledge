"""An insect's nerves, the retina, a tree of vertebrates, a reflex and the hearing cells.

Drawn with the illustration kit from ``otk.sets._support.sense_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import LEADER, Canvas, ellipse, mix, rounded, smooth

NERVE = "#e0a21e"


# ---- Q81: the nerves of an insect -------------------------------------------

def make_insect_nerves(spec) -> Path:
    c = Canvas(1200, 760)
    shell, dark = "#a9c77f", "#5a7a3c"
    y = 330
    # Legs behind, then the body: head on the left, thorax, long abdomen.
    for x, knee, foot, wide in ((380, (330, 500), (270, 650), 15), (470, (440, 520), (410, 668), 15), (570, (705, 520), (650, 668), 23)):
        c.tube(smooth([(x, y + 50), knee], steps=4), wide, mix(shell, dark, 0.3), depth=9)
        c.tube([knee, foot], wide * 0.55, mix(shell, dark, 0.45), depth=6)
        c.tube([foot, (foot[0] - 48, foot[1] + 12)], wide * 0.45, mix(shell, dark, 0.45), depth=4)
    for bend in (0, 34):
        c.tube(smooth([(206, 232), (150, 150 + bend), (60, 96 + bend * 1.6)]), 6, dark, depth=3)
    c.solid(smooth([(520, 250), (700, 196), (1000, 250), (1128, 300), (980, 330), (640, 330), (520, 300)], True), "#d7e6bd", depth=14, shadow=3, width=2.4, edge=dark)
    c.solid(smooth([(560, 262), (700, 246), (900, 262), (1040, 300), (1096, 346), (1030, 392), (880, 428), (700, 436), (560, 420)], True), shell, depth=44, shadow=6, width=2.8,
            edge=dark)
    for k in range(6):
        x = 640 + 72 * k
        c.line(smooth([(x, 256 + 5 * k), (x + 13, 340), (x, 432 - 9 * k)]), 2.6, dark, 0.8)
    c.solid(smooth([(300, 230), (420, 214), (560, 240), (590, 330), (566, 424), (430, 440), (306, 416), (282, 320)], True), shell, depth=44, shadow=5, width=2.8, edge=dark)
    c.solid(smooth([(196, 214), (270, 206), (312, 270), (306, 370), (258, 424), (196, 410), (160, 320)], True), shell, depth=36, shadow=5, width=2.8, edge=dark)
    c.solid(ellipse(208, 262, 20, 30, -10), "#3c4a34", depth=14, width=2)
    # A window along the underside: brain over the gut, a double cord with a ganglion in each segment.
    c.shape(smooth([(186, 306), (262, 296), (420, 330), (700, 344), (1000, 330), (1050, 350), (1000, 392), (700, 420), (420, 420), (262, 404), (200, 380)], True),
            "#f7fbef", depth=0, alpha=0.92)
    c.tube(smooth([(196, 356), (300, 340), (500, 346), (760, 352), (1040, 344)]), 13, "#e8b9a6", depth=7)
    cord = smooth([(262, 392), (400, 396), (560, 400), (760, 394), (990, 372)])
    c.line([(248, 326), (240, 360), (262, 392)], 8, NERVE)
    c.line([(268, 326), (276, 360), (262, 392)], 8, NERVE)
    for off in (-5, 5):
        c.line([(px, py + off) for px, py in cord], 5, NERVE)
    for x, gy, r in ((262, 392, 11), (372, 396, 14), (462, 399, 14), (556, 400, 15), (664, 398, 10), (736, 395, 10), (808, 390, 10), (880, 384, 10), (952, 377, 11)):
        c.solid(ellipse(x, gy, r * 1.25, r), NERVE, depth=r * 0.7, shadow=1, width=2, edge="#8a5f0c")
    for x, foot in ((372, (338, 482)), (462, (445, 498)), (556, (684, 498))):
        c.line([(x, 398), foot], 5, NERVE)
    c.solid(smooth([(222, 318), (240, 292), (262, 304), (284, 292), (300, 318), (280, 338), (244, 338)], True), "#f0c04a", depth=14, shadow=2, width=2.4, edge="#8a5f0c")
    tips = {"brain": ((258, 316), (330, 110)), "nerve_cord": ((700, 397), (800, 560)), "ganglion": ((880, 384), (980, 540)), "leg_nerve": ((348, 457), (180, 540))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q82: cells of the retina -----------------------------------------------

def make_retina_cells(spec) -> Path:
    c = Canvas(1200, 860)
    x0, x1 = 60, 960
    c.shape(rounded(x0, 40, x1, 820, 18), "#fdf4ea", depth=0, shadow=6)
    c.shape([(x0, 760), (x1, 760), (x1, 802), (x0, 802)], "#f3dfae", depth=0)
    # From the back of the eye (top) to the front: pigment cells, rods and cones, bipolar, ganglion cells.
    for k in range(10):
        left = x0 + 90 * k
        c.solid(rounded(left + 2, 58, left + 88, 136, 10), "#8a6a52", depth=14, width=2.4, edge="#4a3222")
        c.solid(ellipse(left + 45, 84, 17, 12), "#d9c2a8", depth=6, width=1.4)
        for j in range(9):
            c.shape(ellipse(left + 14 + 8 * j, 116 + (6 if j % 2 else 0), 4, 5), "#3a2416", depth=0)
    cones = (2, 6, 10)
    pitch = 68
    for k in range(13):
        x = x0 + 44 + pitch * k
        cone = k in cones
        if cone:
            c.solid(smooth([(x - 9, 176), (x + 9, 176), (x + 22, 268), (x - 22, 268)], True), "#e07a5a", depth=12, width=2.2)
            for j in range(4):
                c.line([(x - 9 - 2.6 * j, 200 + 18 * j), (x + 9 + 2.6 * j, 200 + 18 * j)], 2, "#8a3a22")
            c.solid(rounded(x - 19, 272, x + 19, 326, 14), "#efa58c", depth=10, width=2)
        else:
            c.solid(rounded(x - 11, 150, x + 11, 270, 10), "#7f9fd0", depth=9, width=2.2)
            for j in range(8):
                c.line([(x - 8, 164 + 13 * j), (x + 8, 164 + 13 * j)], 2, "#3f5f94")
            c.solid(rounded(x - 11, 274, x + 11, 326, 9), "#a9c1e4", depth=7, width=2)
        colour = "#efa58c" if cone else "#a9c1e4"
        c.line([(x, 326), (x, 446)], 6, mix(colour, "#40506a", 0.3))
        c.solid(ellipse(x, 364, 19, 23), colour, depth=11, width=2)
        c.solid(ellipse(x, 364, 10, 12), "#6b479e", depth=6, width=1.2)
        c.solid(ellipse(x, 446, 11, 7), colour, depth=4, width=1.6)
    bipolar = [x0 + 74 + 150 * k for k in range(6)]
    for x in bipolar:
        for dx in (-34, 0, 34):
            if x0 < x + dx < x1 - 10:
                c.line(smooth([(x + dx, 458), (x + dx * 0.4, 486), (x, 508)]), 4.4, "#4f9a78")
        c.line([(x, 508), (x, 626)], 6, "#4f9a78")
        c.solid(ellipse(x, 536, 20, 27), "#8fd0b0", depth=13, shadow=1, width=2.2)
        c.solid(ellipse(x, 536, 10, 13), "#6b479e", depth=6, width=1.2)
        for dx in (-20, 20):
            c.line(smooth([(x, 606), (x + dx * 0.6, 622), (x + dx, 636)]), 4, "#4f9a78")
    for k in range(4):
        x = x0 + 146 + 228 * k
        for dx in (-68, -26, 26, 68):
            c.line(smooth([(x, 690), (x + dx * 0.6, 664), (x + dx, 642)]), 4.6, "#c08a24")
        c.line(smooth([(x, 700), (x + 6, 748), (x + 60, 780), (x1 - 4, 782)]), 5, "#c08a24")
        c.solid(ellipse(x, 700, 35, 28), "#f0cf7a", depth=18, shadow=2, width=2.4)
        c.solid(ellipse(x, 700, 14, 12), "#6b479e", depth=7, width=1.4)
    for off in (0, 44, 88):
        c.arrow([(1010 + off, 812), (1010 + off, 700)], 7, "#f0b92e", 28)
    c.text(1054, 668, "light", 28, "#a87410")
    rod_x, cone_x = x0 + 44 + pitch * 12, x0 + 44 + pitch * 10
    tips = {"rod": ((rod_x, 236), (1080, 190)), "cone": ((cone_x + 8, 244), (1080, 310)), "bipolar": ((bipolar[-1] + 6, 552), (1080, 520)), "pigment_cell": ((920, 100), (1080, 80))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q83: a tree of vertebrates ---------------------------------------------

def make_animal_branches(spec) -> Path:
    from otk.sets._support.sense_diagrams import TREE
    c = Canvas(1200, 840)
    rows = {name: 84 + 112 * k for k, (name, _) in enumerate(TREE)}
    tip = 850
    names = {"lamprey": "Lamprey", "ray_finned_fish": "Ray-finned fish", "bird": "Bird"}
    # Branch points from the root outwards: (x, what splits off, what goes on).
    bird_croc = (rows["bird"] + rows["crocodile"]) / 2
    amniote = (rows["mammal"] + bird_croc) / 2
    ys = [amniote]
    for name in ("frog", "ray_finned_fish", "shark", "lamprey"):
        ys.append((rows[name] + ys[-1]) / 2)
    xs = (560, 440, 320, 200, 90)                          # amniote, limbs, bone, jaws, root
    wide, shade = 13, "#5b7f9e"

    def branch(points, colour=shade):
        c.line(points, wide + 5, mix(colour, "#101820", 0.45))
        c.tube(points, wide, colour, depth=7)
    branch([(680, bird_croc), (680, rows["bird"]), (tip, rows["bird"])])
    branch([(680, bird_croc), (680, rows["crocodile"]), (tip, rows["crocodile"])])
    branch([(xs[0], amniote), (xs[0], bird_croc), (680, bird_croc)])
    branch([(xs[0], amniote), (xs[0], rows["mammal"]), (tip, rows["mammal"])])
    for k, name in enumerate(("frog", "ray_finned_fish", "shark", "lamprey"), 1):
        branch([(xs[k], ys[k]), (xs[k], rows[name]), (tip, rows[name])])
        branch([(xs[k], ys[k]), (xs[k], ys[k - 1]), (xs[k - 1], ys[k - 1])])
    branch([(30, ys[4]), (xs[4], ys[4])])
    marks = (((145, ys[3]), "jaws", 154), ((260, ys[2]), "bony skeleton", 214), ((380, ys[1]), "four limbs", 358), ((500, ys[0]), "amniotic egg", 460),
             ((770, rows["bird"]), "feathers", 770), ((700, rows["mammal"]), "hair", 700))
    for (x, y), words, middle in marks:
        c.solid(rounded(x - 7, y - 22, x + 7, y + 22, 4), "#e0843a", depth=6, shadow=1, width=2)
        c.text(middle, y + 42, words, 23, "#a8541a")
    for name, y in rows.items():
        c.solid(ellipse(tip, y, 12, 12), "#2f4f6a", depth=7, width=2)
        if name in names:
            c.text(tip + 40 + 7.9 * len(names[name]), y, names[name], 28)
        else:
            c.badge(tip + 62, y, str(spec.parts.index(name) + 1), 31)
    return c.save(spec.asset_id)


# ---- Q84: a reflex ----------------------------------------------------------

def _neuron_body(c: Canvas, x, y, r, colour, arms=6, turn=0.0) -> None:
    for k in range(arms):
        a = turn + 2 * math.pi * k / arms
        c.line(smooth([(x, y), (x + r * 1.5 * math.cos(a), y + r * 1.5 * math.sin(a)), (x + r * 2.1 * math.cos(a + 0.2), y + r * 2.1 * math.sin(a + 0.2))]), 5, colour)
    c.solid(ellipse(x, y, r, r), colour, depth=r * 0.7, shadow=1, width=2.2)
    c.solid(ellipse(x, y, r * 0.42, r * 0.42), "#ffffff", depth=3, width=1.4)


def make_reflex_arc(spec) -> Path:
    c = Canvas(1200, 820)
    blue, green, red = "#3f7fc4", "#3f9a5a", "#c0483a"
    # Spinal cord cut across, with its roots and one ganglion.
    c.solid(ellipse(860, 270, 290, 226), "#f3e6cf", depth=46, shadow=7, width=3, edge="#a88f66")
    c.line([(860, 50), (860, 170)], 5, "#a88f66")
    c.line([(860, 380), (860, 490)], 9, "#a88f66")
    c.solid(smooth([(860, 232), (826, 222), (770, 130), (736, 122), (742, 176), (772, 250), (766, 306), (720, 356), (724, 404), (778, 402), (824, 330), (860, 312),
                    (896, 330), (942, 402), (996, 404), (1000, 356), (954, 306), (948, 250), (978, 176), (984, 122), (950, 130), (894, 222)], True), "#d9a9a0", depth=20,
            width=2.4, edge="#9c5f56")
    c.solid(ellipse(860, 272, 9, 9), "#ffffff", depth=2, width=2)
    for path in ([(756, 140), (640, 92), (540, 110), (440, 190), (360, 300)], [(742, 392), (640, 420), (540, 370), (440, 290), (360, 316)]):
        c.line(smooth(path), 33, "#a88f66")
        c.tube(smooth(path), 28, "#f7ecd6", depth=12)
    c.solid(ellipse(560, 106, 60, 42, -12), "#f7ecd6", depth=20, shadow=2, width=2.6, edge="#a88f66")
    c.line(smooth([(376, 306), (300, 396), (250, 520), (236, 600)]), 47, "#a88f66")
    c.tube(smooth([(376, 306), (300, 396), (250, 520), (236, 600)]), 41, "#f7ecd6", depth=16)
    # A finger on a hot plate, and the muscle that pulls it away.
    c.solid(rounded(30, 742, 420, 800, 12), "#8a94a0", depth=16, shadow=5, width=2.6)
    c.solid(rounded(46, 730, 404, 752, 8), "#e0593a", depth=9, width=2.2)
    for k in range(4):
        x = 316 + 26 * k
        c.line(smooth([(x, 714), (x + 8, 694), (x - 4, 672), (x + 5, 650)]), 5, "#e0793a", 0.85)
    c.solid(smooth([(300, 590), (262, 560), (190, 566), (120, 616), (96, 680), (112, 726), (150, 722), (196, 690), (280, 660)], True), "#f0c3a0", depth=30, shadow=4, width=2.8,
            edge="#a87450")
    c.solid(smooth([(100, 690), (118, 676), (134, 700), (120, 724), (104, 720)], True), "#fbe6d8", depth=5, width=1.6, edge="#a87450")
    c.line(smooth([(392, 306), (392, 400), (462, 492), (530, 536)]), 27, "#a88f66")
    c.tube(smooth([(392, 306), (392, 400), (462, 492), (530, 536)]), 22, "#f7ecd6", depth=9)
    muscle = smooth([(430, 560), (520, 500), (660, 516), (752, 580), (664, 640), (524, 652)], True)
    c.solid(muscle, "#cf5a4c", depth=38, shadow=5, width=2.8, edge="#7d2a20")
    for k in range(7):
        off = -51 + 17 * k
        c.line(smooth([(452, 566 + off * 0.18), (590, 576 + off), (730, 580 + off * 0.12)]), 2.6, "#8a3226", 0.7)
    c.tube([(430, 562), (380, 600)], 17, "#efe3d0", depth=7)
    c.tube([(750, 580), (800, 580)], 17, "#efe3d0", depth=7)
    # Three neurones, one after another.
    c.line(smooth([(134, 700), (180, 640), (244, 560), (286, 420), (366, 296), (450, 178), (560, 96), (640, 84), (746, 136), (772, 172)]), 6.5, blue)
    c.line([(560, 96), (560, 116)], 6, blue)
    c.solid(ellipse(560, 126, 17, 15), blue, depth=9, width=2)
    c.line(smooth([(784, 200), (806, 262), (790, 330), (782, 352)]), 6, green)
    _neuron_body(c, 794, 222, 13, green, 5, 0.4)
    c.line(smooth([(752, 376), (640, 424), (540, 376), (440, 298), (392, 320), (400, 420), (470, 500), (540, 540)]), 6.5, red)
    _neuron_body(c, 760, 372, 17, red, 6, 0.3)
    for dx, dy in ((0, 0), (26, 26), (38, -4)):
        c.line([(540, 540), (556 + dx, 552 + dy)], 5, red)
        c.solid(ellipse(558 + dx, 554 + dy, 7, 5), red, depth=3, width=1.4)
    for (ax, ay), (bx, by), colour in (((258, 510), (270, 466), blue), ((652, 419), (606, 414), red)):
        c.arrow([(ax, ay), (bx, by)], 4, colour, 26)
    tips = {"sensory": ((436, 196), (330, 110)), "relay": ((806, 238), (1010, 236)), "motor": ((600, 409), (600, 300)), "effector": ((660, 590), (860, 640))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q85: cells that hear ---------------------------------------------------

def make_hearing_cells(spec) -> Path:
    c = Canvas(1200, 760)
    c.shape(rounded(16, 16, 1184, 744, 26), "#e6f1f8", depth=0)
    c.text(980, 70, "fluid of the cochlea", 26, "#3f6f94")
    # The strip that shakes, and the bony shelf the nerve runs in.
    c.solid(smooth([(16, 380), (150, 400), (250, 470), (300, 540), (220, 600), (110, 610), (16, 600)]) + [(16, 380)], "#e9dcc0", depth=26, width=2.6, edge="#a08a5a")
    c.solid(smooth([(270, 536), (560, 560), (860, 552), (1140, 524), (1150, 552), (860, 590), (560, 598), (270, 576)], True), "#c98a5a", depth=12, shadow=3, width=2.6, edge="#7a4a22")
    for k in range(29):
        x = 306 + 28 * k
        c.line([(x, 562 - 0.00012 * (x - 640) ** 2), (x, 584 - 0.00012 * (x - 640) ** 2)], 2, "#7a4a22", 0.6)
    # Supporting cells, one inner and three outer hair cells.
    for x0, x1, lean in ((330, 412, 14), (520, 560, 20), (640, 690, 0), (770, 820, 0), (900, 1010, -34)):
        c.solid(smooth([(x0, 556), (x0 + lean, 376), (x1 + lean * 0.6, 372), (x1, 558)], True), "#f3d9bd", depth=16, width=2.2, edge="#b98a5a")
    c.solid(smooth([(520, 556), (560, 372), (600, 372), (646, 558), (606, 556), (582, 430), (556, 556)], True), "#e9b98a", depth=12, width=2.4, edge="#a8703a")
    hairs = ((452, 1), (706, 0), (790, 0), (874, 0))
    for x, inner in hairs:
        wide = 34 if inner else 25
        low = 512 if inner else 500
        c.solid(smooth([(x - wide * 0.8, 368), (x + wide * 0.8, 368), (x + wide, 440), (x + wide * 0.7, low), (x - wide * 0.7, low), (x - wide, 440)], True), "#e98a9a", depth=20,
                shadow=2, width=2.6, edge="#97405a")
        c.solid(ellipse(x, 462, 12, 15), "#6b479e", depth=8, width=1.6)
        for k in range(4):
            c.tube([(x - 14 + 9.5 * k, 362), (x - 14 + 9.5 * k, 340 - 7 * k)], 6, "#8a3a54", depth=3)
    # The lid above, touching the longest hairs.
    c.solid(smooth([(90, 392), (180, 300), (330, 262), (560, 250), (800, 258), (960, 292), (930, 324), (780, 316), (560, 314), (400, 322), (260, 352), (150, 412)], True), "#b9a5dc",
            depth=26, shadow=5, width=2.8, edge="#6a549c")
    # Nerve fibres from under the hair cells.
    for x, inner in hairs:
        c.line(smooth([(x, 508), (x - 20, 534), (430 if x > 460 else 410, 546), (310, 540), (200, 512), (100, 500), (30, 498)]), 6, NERVE)
        c.solid(ellipse(x, 510, 10, 6), NERVE, depth=4, width=1.4)
    c.arrow([(600, 700), (600, 622)], 8, LEADER, 30)
    c.arrow([(600, 640), (600, 706)], 8, LEADER, 30)
    c.text(716, 670, "vibration", 27)
    tips = {"hair_cell": ((722, 420), (1070, 400)), "tectorial": ((620, 278), (620, 130)), "basilar": ((1050, 550), (1090, 650)), "nerve": ((150, 506), (150, 680))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    return c.save(spec.asset_id)
