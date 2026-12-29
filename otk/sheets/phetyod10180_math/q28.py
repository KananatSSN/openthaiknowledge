"""ข้อ 28 — At x = 2: a² − 7a + 12 = 0, a = 3 or 4; at x = 1 the remainder (a − 3)² must not be 0, so a = 4.

``check`` divides for each whole a; num/den is the root that is not allowed."""
from fractions import Fraction

PARAMS = {'num': 1, 'den': 1}
ANSWER = 4
VARIANTS = [{'num': 6, 'den': 7}]


def solve(num=1, den=1):
    x = Fraction(num, den)
    return next(a for a in (3, 4) if (1 - 2 * a) * x * x + 5 * a * x + (a - 1) * (a - 8))


def check(num=1, den=1):
    r, hits = Fraction(num, den), []
    for a in range(-100, 101):
        p, q, s = 1 - 2 * a, 5 * a, (a - 1) * (a - 8)
        if (p * 2 + q) * 2 + s == 0 and (p * r + q) * r + s != 0:
            hits.append(a)
    assert len(hits) == 1
    return hits[0]
