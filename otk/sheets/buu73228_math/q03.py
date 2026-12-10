"""ข้อ 2.1 — x² + 4x + 2y − 1 = 0 is y = (1 − 4x − x²)/2: a parabola opening down with vertex (−2, 5/2) and y-intercept 1/2.

A sketch; recorded as (vertex, y-intercept) of x² + bx + 2y + c = 0. ``check`` scans for the maximum."""

PARAMS = {'b': 4.0, 'c': -1.0}
ANSWER = ((-2.0, 2.5), 0.5)
VARIANTS = [{'b': 2.0}, {'c': 3.0}, {'b': -6.0, 'c': 0.0}]
TOL = 1e-6
NOTE = 'A sketch, with no printed answer; recorded as the key features that fix it.'


def solve(b=4.0, c=-1.0):
    xv = -b / 2
    return ((xv, -(xv * xv + b * xv + c) / 2), -c / 2)


def check(b=4.0, c=-1.0):
    y = lambda x: -(x * x + b * x + c) / 2
    lo, hi = -100.0, 100.0
    for _ in range(300):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (m1, hi) if y(m1) < y(m2) else (lo, m2)
    xv = (lo + hi) / 2
    return ((xv, y(xv)), y(0.0))
