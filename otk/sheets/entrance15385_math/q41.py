"""ข้อ 41 — the parabola has vertex (4, 3) and focus (4, 2); c = 1 and a = 2 give b² = 3.

``check`` adds the distances from points of each option to the two foci."""
from math import cos, hypot, pi, sin, sqrt

PARAMS = {'top': 4}                             # the line y = top
ANSWER = '3'
VARIANTS = [{'top': 5}]
_O = ((1, 2), (2, 1), (3, 4), (4, 3))           # under (x − 4)² and (y − 2)²


def solve(top=4):
    a2 = (top - 2) ** 2
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == (a2 - 1, a2)) or 'ไม่มี'


def check(top=4):
    # (4, 2) and y = 4 are the focus and directrix of the parabola
    fx, fy = 4, 2
    assert all(abs(hypot(x - fx, y - fy) - abs(4 - y)) < 1e-9 for x in (0, 2, 7) for y in (-(x * x - 8 * x + 4) / 4,))
    total = (top - 3) + (top - 1)               # the vertex (4, top) from (4, 3) and (4, 1)
    out = []
    for i, (p, q) in enumerate(_O, 1):
        pts = [(4 + sqrt(p) * cos(t * pi / 7), 2 + sqrt(q) * sin(t * pi / 7)) for t in range(14)]
        if all(abs(hypot(x - 4, y - 3) + hypot(x - 4, y - 1) - total) < 1e-9 for x, y in pts):
            out.append(str(i))
    return ', '.join(out) or 'ไม่มี'
