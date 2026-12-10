"""ข้อ 17 — with n rounds each, hits are 5n/6 + 4n/5 + 2n/3 = 69n/30 = 897, so n = 390: 325, 312 and 260 hits, 65 apart.

The answer is the gap. Each archer equally many rounds of shots. ``check`` tries n."""

from fractions import Fraction

PARAMS = {'rates': ((5, 6), (4, 5), (2, 3)), 'hits': 897}
ANSWER = 65
VARIANTS = [{'hits': 1794}, {'rates': ((5, 6), (3, 5), (2, 3)), 'hits': 630}, {'hits': 69}]
NOTE = 'Read as each archer shooting the same number of times.'


def solve(rates=((5, 6), (4, 5), (2, 3)), hits=897):
    per = sum(Fraction(*r) for r in rates)
    n = hits / per
    h = [n * Fraction(*r) for r in rates]
    v = max(h) - min(h)
    return int(v) if v.denominator == 1 else float(v)


def check(rates=((5, 6), (4, 5), (2, 3)), hits=897):
    for n in range(1, 10 ** 5):
        h = [Fraction(n * a, b) for a, b in rates]
        if sum(h) == hits and all(x.denominator == 1 for x in h):
            return int(max(h) - min(h))
    return None
