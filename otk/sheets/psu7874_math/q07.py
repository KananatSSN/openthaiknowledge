"""ข้อ 7 — the vertex (2, 2) is 1 from the directrix x = 1, so the focus is (3, 2); the line ⊥ y = −2x + 5 through it has slope ½:
2y − x − 1 = 0 (option 2).

The answer is (y-coefficient, x-coefficient, constant) with y-coefficient 2. ``check`` finds the focus as the point equidistant from
the directrix and two parabola points."""

from fractions import Fraction

PARAMS = {'directrix': 1, 'vertex': (2, 2), 'slope': -2}
ANSWER = (2, -1, -1)
VARIANTS = [{'vertex': (4, 2)}, {'slope': 2}, {'directrix': -1, 'vertex': (1, 3)}]


def solve(directrix=1, vertex=(2, 2), slope=-2):
    fx = 2 * vertex[0] - directrix
    fy = vertex[1]
    m = Fraction(-1, slope)
    # y − fy = m(x − fx) -> 2y − 2m x + (2m fx − 2fy) = 0
    out = (2, -2 * m, 2 * m * fx - 2 * fy)
    return tuple(int(v) if Fraction(v).denominator == 1 else float(v) for v in out)


def check(directrix=1, vertex=(2, 2), slope=-2):
    import math
    p = vertex[0] - directrix
    pts = [(vertex[0] + t * t / (4 * p), vertex[1] + t) for t in (1.0, 2.0)]
    lo, hi = vertex[0], vertex[0] + 10 * abs(p) + 10
    for _ in range(200):
        fx = (lo + hi) / 2
        Q = pts[0]
        lo, hi = (lo, fx) if math.dist(Q, (fx, vertex[1])) > abs(Q[0] - directrix) else (fx, hi)
    fx = round(lo, 9)
    m = -1 / slope
    out = (2, -2 * m, 2 * m * fx - 2 * vertex[1])
    return tuple(int(round(v)) if abs(v - round(v)) < 1e-6 else v for v in out)
