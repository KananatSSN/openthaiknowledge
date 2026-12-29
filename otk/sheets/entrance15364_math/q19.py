"""ข้อ 19 — the centre has 2b + a − 3 = 7 and b − 3a + 2 = 7√2 in size, each distance being 7/√5.

The rays meet at (1, 1); the circle above them has 2b = 10 − a and b = 3a − 2 + 7√2, so a = 2 − 2√2 and a + b = 6 − √2.
``check`` moves the centre until it is the right distance from both rays."""
from math import hypot, sqrt

PARAMS = {'r5': 7}                      # r = r5/√5
ANSWER = 4.585786437626905
VARIANTS = [{'r5': 3}, {'r5': 5}]


def solve(r5=7):
    # a + 2b = 3 + r5 and −3a + b = −2 + r5·√2
    a = (3 + r5 - 2 * (r5 * sqrt(2) - 2)) / 7
    b = (3 + r5 - a) / 2
    return a + b


def check(r5=7):
    # along the bisector of the two rays from (1, 1)
    u, v = (-2 / sqrt(5), 1 / sqrt(5)), (1 / sqrt(10), 3 / sqrt(10))
    w = u[0] + v[0], u[1] + v[1]
    size = hypot(*w)
    w = w[0] / size, w[1] / size
    step = r5 / sqrt(5) / abs(u[0] * w[1] - u[1] * w[0])
    a, b = 1 + step * w[0], 1 + step * w[1]
    assert abs(abs(v[0] * (b - 1) - v[1] * (a - 1)) - r5 / sqrt(5)) < 1e-9
    assert u[0] * (a - 1) + u[1] * (b - 1) > 0 and v[0] * (a - 1) + v[1] * (b - 1) > 0
    return a + b
