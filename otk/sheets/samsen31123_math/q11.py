"""ข้อ 11 — 504 in the ratio 3 : 4 is 216 and 288; with a absent from each, (216 − a) : (288 − a) = 3 : 5 gives a = 108: 216 absent.

The answer is the total absent. ``check`` tries every a."""

from fractions import Fraction

PARAMS = {'n': 504, 'r1': (3, 4), 'r2': (3, 5)}
ANSWER = 216
VARIANTS = [{'n': 700}, {'r2': (2, 3)}, {'r1': (2, 3), 'r2': (1, 2), 'n': 600}]


def solve(n=504, r1=(3, 4), r2=(3, 5)):
    lo, hi = Fraction(n * r1[0], sum(r1)), Fraction(n * r1[1], sum(r1))
    a = (r2[1] * lo - r2[0] * hi) / (r2[1] - r2[0])
    v = 2 * a
    return int(v) if v.denominator == 1 else float(v)


def check(n=504, r1=(3, 4), r2=(3, 5)):
    lo, hi = n * r1[0] // sum(r1), n * r1[1] // sum(r1)
    for a in range(0, lo):
        if (lo - a) * r2[1] == (hi - a) * r2[0]:
            return 2 * a
    return None
