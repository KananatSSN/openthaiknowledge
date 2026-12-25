"""ข้อ 19 — the best corner is x + 2y = 6 with 2x + y = 8: (10/3, 4/3), P = 10 + 8/3 = 38/3.

P = ``p``x + ``q``y. ``check`` goes along the top edge for each x."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'p': 3, 'q': 2}
ANSWER = Fraction(38, 3)
VARIANTS = [{'p': 1, 'q': 4}, {'p': 5}, {'p': -1, 'q': 1}]


def solve(p, q):
    rows = ((1, 2, 6), (2, 1, 8), (-1, 1, 1), (-1, 0, 0), (0, -1, 0), (0, 1, 2))
    best = None
    for (a, b, e), (c, d, f) in combinations(rows, 2):
        det = a * d - b * c
        if det:
            x, y = Fraction(e * d - b * f, det), Fraction(a * f - e * c, det)
            if all(u * x + v * y <= w for u, v, w in rows):
                value = p * x + q * y
                best = value if best is None else max(best, value)
    return best


def check(p, q):
    best = None
    for k in range(0, 241):                               # x in 60ths up to 4, which holds every corner
        x = Fraction(k, 60)
        for y in (0, min((6 - x) / 2, 8 - 2 * x, x + 1, 2)):
            best = p * x + q * y if best is None else max(best, p * x + q * y)
    return best
