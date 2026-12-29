"""ข้อ 19 — The third corner is (5/2, 1) ± (√3/2)(4, 3): (5.96, 3.60) and (−0.96, −1.60).

``check`` turns one side by 60° each way."""
from math import cos, pi, sin, sqrt

PARAMS = {'q': (4, -1)}                         # the second corner; the first is (1, 3)
ANSWER = '2'
VARIANTS = [{'q': (9, 3)}]
_O = ({1, 2}, {1, 3}, {1, 4}, {1}, {4})


def _quadrant(x, y):
    return (1 if y > 0 else 4) if x > 0 else (2 if y > 0 else 3)


def solve(q=(4, -1)):
    d, h = (q[0] - 1, q[1] - 3), sqrt(3) / 2
    m = ((1 + q[0]) / 2, (3 + q[1]) / 2)
    return str(_O.index({_quadrant(m[0] - s * h * d[1], m[1] + s * h * d[0]) for s in (1, -1)}) + 1)


def check(q=(4, -1)):
    d = (q[0] - 1, q[1] - 3)
    c, w = cos(pi / 3), set()
    for t in (sin(pi / 3), -sin(pi / 3)):
        w.add(_quadrant(1 + c * d[0] - t * d[1], 3 + t * d[0] + c * d[1]))
    return str(_O.index(w) + 1)
