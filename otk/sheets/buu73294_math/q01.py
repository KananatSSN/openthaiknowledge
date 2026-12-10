"""ข้อ 1 — y = x² − 4x + 5 = (x − 2)² + 1: a parabola opening up with vertex (2, 1) and y-intercept (0, 5).

A sketch; recorded as (vertex, y-intercept) for x² + bx + c. ``check`` scans for the minimum."""

PARAMS = {'b': -4.0, 'c': 5.0}
ANSWER = ((2.0, 1.0), 5.0)
VARIANTS = [{'b': 2.0}, {'c': -3.0}, {'b': 6.0, 'c': 0.0}]
TOL = 1e-6
NOTE = 'A sketch, with no printed answer; recorded as the key features that fix it.'


def solve(b=-4.0, c=5.0):
    xv = -b / 2
    return ((xv, xv * xv + b * xv + c), c)


def check(b=-4.0, c=5.0):
    y = lambda x: x * x + b * x + c
    lo, hi = -100.0, 100.0
    for _ in range(300):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (m1, hi) if y(m1) > y(m2) else (lo, m2)
    xv = (lo + hi) / 2
    return ((xv, y(xv)), y(0.0))
