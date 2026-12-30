"""ข้อ 19 — 45/72 < 2n/72 < 47/72 gives 2n = 46 and n = 23.

``check`` compares exact fractions; top is the 47."""
from fractions import Fraction

PARAMS = {'top': 47}
ANSWER = 23
VARIANTS = [{'top': 49}]


def solve(top=47):
    found = tuple(v // 2 for v in range(46, top) if v % 2 == 0)
    return found[0] if len(found) == 1 else found


def check(top=47):
    found = tuple(n for n in range(100) if Fraction(15, 24) < Fraction(n, 36) < Fraction(top, 72))
    return found[0] if len(found) == 1 else found

