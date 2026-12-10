"""ข้อ 28 — down the sets the top-left goes 2, 4, 6, 8, the shaded cell 8, 20, 32 (+12) and the circle 5, 13, 21 (+8): A = 44 and
B = 29, A + B = 73.

The answer is A + B. ``sets`` are the first three sets (top-left, shaded, diamond, circle). ``check`` fits each cell as a linear rule
in the top-left number."""

from fractions import Fraction

PARAMS = {'sets': ((2, 8, 1, 5), (4, 20, 3, 13), (6, 32, 5, 21))}
ANSWER = 73
VARIANTS = [{'sets': ((2, 9, 1, 5), (4, 21, 3, 13), (6, 33, 5, 21))}, {'sets': ((2, 8, 1, 6), (4, 20, 3, 15), (6, 32, 5, 24))}, {'sets': ((1, 8, 1, 5), (3, 20, 3, 13), (5, 32, 5, 21))}]


def solve(sets=((2, 8, 1, 5), (4, 20, 3, 13), (6, 32, 5, 21))):
    nxt = [2 * s3 - s2 for s2, s3 in zip(sets[1], sets[2])]
    return nxt[1] + nxt[3]


def check(sets=((2, 8, 1, 5), (4, 20, 3, 13), (6, 32, 5, 21))):
    xs = [s[0] for s in sets]
    def fit(col):
        ys = [s[col] for s in sets]
        m = Fraction(ys[1] - ys[0], xs[1] - xs[0])
        c = ys[0] - m * xs[0]
        assert m * xs[2] + c == ys[2]
        return lambda x: m * x + c
    x4 = 2 * xs[2] - xs[1]
    v = fit(1)(x4) + fit(3)(x4)
    return int(v) if v.denominator == 1 else float(v)
