"""ข้อ 31 — a × b = (42, 14, −21) = 7(6, 2, −3), so m = 7.

``check`` uses the lengths: a ⊥ b, each of length 7; s scales b."""
from math import sqrt

PARAMS = {'s': 1}
ANSWER = 7
VARIANTS = [{'s': 2}]


def solve(s=1):
    a, b = (2, 3, 6), (3 * s, -6 * s, 2 * s)
    cross = (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
    m = cross[0] / 6
    assert cross == (6 * m, 2 * m, -3 * m)
    return m


def check(s=1):
    a, b, c = (2, 3, 6), (3 * s, -6 * s, 2 * s), (6, 2, -3)
    assert sum(x * y for x, y in zip(a, b)) == sum(x * y for x, y in zip(a, c)) == sum(x * y for x, y in zip(b, c)) == 0
    return sqrt(sum(x * x for x in a) * sum(x * x for x in b) / sum(x * x for x in c))
