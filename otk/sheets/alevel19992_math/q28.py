"""ข้อ 28 — 168 = 2x − 48 gives 108 in each club, so 108 − 48 = 60 are only in home economics.

``check`` tries every size."""
from fractions import Fraction

PARAMS = {'both': 48, 'either': 168}
ANSWER = 60
VARIANTS = [{'both': 40}, {'either': 200}, {'both': 25, 'either': 95}]


def solve(both=48, either=168):
    return Fraction(either - both, 2)


def check(both=48, either=168):
    only, = [a for a in range(either + 1) if a + both + a == either]
    return only
