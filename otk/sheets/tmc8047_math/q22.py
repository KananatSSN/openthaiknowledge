"""ข้อ 22 — m = k∛d/p² with k = 5/6, so ∛d = (2/147) · 49 · 6/5 = 4/5 and d = 64/125.

``check`` puts the options in; m is the second value of m."""
from fractions import Fraction

PARAMS = {'m': Fraction(2, 147)}
ANSWER = Fraction(64, 125)
VARIANTS = [{'m': Fraction(5, 294)}]


def solve(m=Fraction(2, 147)):
    k = Fraction(1, 10) * 25 / 3
    return (m * 49 / k) ** 3


def check(m=Fraction(2, 147)):
    for q in range(1, 30):
        for n in range(1, 60):
            root = Fraction(n, q)
            # m · p²/∛d is the same in both cases
            if m * 49 * 3 == Fraction(1, 10) * 25 * root:
                return root ** 3

