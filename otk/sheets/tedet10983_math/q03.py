"""ข้อ 3 — 9 A + B = 49.

``check`` tries A and B; n is the 69."""
from fractions import Fraction

PARAMS = {'n': 69}
ANSWER = 9
VARIANTS = [{'n': 78}]


def solve(n=69):
    return sum(divmod(n - 2 - 18, 9))


def check(n=69):
    found = [a + b for a in range(1, 20) for b in range(1, 9) if Fraction(9 * a + 2, 9) + Fraction(18 + b, 9) == Fraction(n, 9)]
    assert len(found) == 1
    return found[0]

