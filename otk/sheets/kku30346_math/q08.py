"""ข้อ 8 — P(1) = 7, P(−2) = 1, P(−3) = 3 give a + b + c = 6, 4a − 2b + c = 9, 9a − 3b + c = 30: a = 5, b = 4, c = −3 and abc = −60.

The answer is abc. ``solve`` eliminates exactly; ``check`` searches whole a, b."""

from fractions import Fraction

PARAMS = {'rems': ((1, 7), (-2, 1), (-3, 3))}
ANSWER = -60
VARIANTS = [{'rems': ((1, 3), (-2, 3), (-3, -9))}, {'rems': ((1, 6), (-2, -18), (-3, -46))}, {'rems': ((1, 1), (2, 8), (3, 27))}]


def solve(rems=((1, 7), (-2, 1), (-3, 3))):
    rows = [[Fraction(x * x), Fraction(x), Fraction(1), Fraction(r - x ** 3)] for x, r in rems]
    for i in range(3):
        p = next(k for k in range(i, 3) if rows[k][i] != 0)
        rows[i], rows[p] = rows[p], rows[i]
        for k in range(3):
            if k != i:
                f = rows[k][i] / rows[i][i]
                rows[k] = [u - f * v for u, v in zip(rows[k], rows[i])]
    a, b, c = (rows[i][3] / rows[i][i] for i in range(3))
    v = a * b * c
    return int(v) if v.denominator == 1 else float(v)


def check(rems=((1, 7), (-2, 1), (-3, 3))):
    for a in range(-60, 61):
        for b in range(-60, 61):
            c = rems[0][1] - rems[0][0] ** 3 - a * rems[0][0] ** 2 - b * rems[0][0]
            if all(x ** 3 + a * x * x + b * x + c == r for x, r in rems):
                return a * b * c
    return None
