"""ข้อ 5 — x² − 5x + 1 = 0; the polynomial is (x² − 5x + 1)(x² − 5x − 11) + 67.

``solve`` divides; ``check`` puts both roots in."""
from math import sqrt

PARAMS = {'c': 56}
ANSWER = 67
VARIANTS = [{'c': 60}]


def solve(c=56):
    p = [1, -10, 15, 50, c]
    for i in range(3):
        q = p[i]
        p[i + 1] += 5 * q
        p[i + 2] -= q
    assert p[3] == 0
    return p[4]


def check(c=56):
    v = [x ** 4 - 10 * x ** 3 + 15 * x * x + 50 * x + c for x in ((10 + sqrt(84)) / 4, (10 - sqrt(84)) / 4)]
    assert abs(v[0] - v[1]) < 1e-9
    return v[0]
