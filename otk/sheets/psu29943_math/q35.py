"""ข้อ 35 — Thai grade 4 is 55%; English grade 3 is 85.5/360 = 23.75%, so English grade 4 is 56.25%. Every count is whole only if
the class is a multiple of 80; with 80 pupils at least 44 + 45 − 80 = 9 have grade 4 in both.

The answer is the least overlap. ``solve`` finds the least class; ``check`` tries every class size up to 2000."""

from fractions import Fraction

PARAMS = {'thai': (10, 15, 5, 15), 'eng': (5, 10, 5), 'eng3_deg': Fraction(171, 2)}
ANSWER = 9
VARIANTS = [{'eng3_deg': 72}, {'thai': (10, 10, 5, 15)}, {'eng': (5, 5, 5)}]


def solve(thai=(10, 15, 5, 15), eng=(5, 10, 5), eng3_deg=Fraction(171, 2)):
    from math import lcm
    pcts = [Fraction(p) for p in thai] + [Fraction(p) for p in eng] + [Fraction(eng3_deg) * 100 / 360]
    t4 = 100 - sum(Fraction(p) for p in thai)
    e4 = 100 - sum(Fraction(p) for p in eng) - Fraction(eng3_deg) * 100 / 360
    pcts += [t4, e4]
    n = 1
    for p in pcts:
        n = lcm(n, (p / 100).denominator)
    return max(0, int(t4 * n / 100 + e4 * n / 100 - n))


def check(thai=(10, 15, 5, 15), eng=(5, 10, 5), eng3_deg=Fraction(171, 2)):
    best = None
    t4 = 100 - sum(Fraction(p) for p in thai)
    e3 = Fraction(eng3_deg) * 100 / 360
    e4 = 100 - sum(Fraction(p) for p in eng) - e3
    for n in range(1, 2001):
        counts = [Fraction(p) * n / 100 for p in list(thai) + list(eng) + [e3, t4, e4]]
        if all(c.denominator == 1 for c in counts):
            v = max(0, int(t4 * n / 100 + e4 * n / 100 - n))
            best = v if best is None else min(best, v)
    return best
