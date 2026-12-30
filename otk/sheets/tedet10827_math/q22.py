"""ข้อ 22 — Rectangle, ring, half ellipse, arch with a round notch and cut ellipse.

``check`` cuts with many planes; r is the radius of the hole (0 for a solid cylinder)."""
from fractions import Fraction

PARAMS = {'r': 2}
ANSWER = 5
VARIANTS = [{'r': 0}]


def solve(r=2):
    # sides of the figure, number of base edges, trace of the hole
    shapes = (('straight', 2, 'none'), ('round', 0, 'whole'), ('round', 0, 'none'), ('round', 1, 'none'), ('round', 2, 'notch'), ('round', 2, 'none'), ('slanted', 1, 'none'), ('straight', 2, 'notch'), ('slanted', 2, 'none'))
    n = 0
    for side, edges, hole in shapes:
        if side == 'straight':                   # a plane along the axis: it misses the hole or meets both ends
            n += hole == 'none'
        elif side == 'round':                    # without a base edge the plane crosses the whole axis
            n += (r == 0 or edges > 0) if hole == 'none' else r > 0
    return n


def check(r=2):
    R, H = 5, 12
    made = {('straight', 2, 'none')}             # along the axis, outside the hole
    if r:
        made.add(('straight', 2, 'split'))
    for m in [Fraction(k, 4) for k in range(0, 80)]:
        for c in [Fraction(k, 2) for k in range(-200, 225)]:
            z = lambda x: m * x + c              # the height of the plane above the point x
            low, high = z(-R), z(R)
            if high <= 0 or low >= H or (m == 0 and not 0 < c < H):
                continue
            edges = (low < 0) + (high > H)
            a, b = z(-r), z(r)
            if r == 0 or b <= 0 or a >= H:
                hole = 'none'
            elif a >= 0 and b <= H:
                hole = 'whole'
            else:
                hole = 'split' if a < 0 and b > H else 'notch'
            made.add(('round', edges, hole))
    shapes = (('straight', 2, 'none'), ('round', 0, 'whole'), ('round', 0, 'none'), ('round', 1, 'none'), ('round', 2, 'notch'), ('round', 2, 'none'), ('slanted', 1, 'none'), ('straight', 2, 'notch'), ('slanted', 2, 'none'))
    return sum(s in made for s in shapes)

