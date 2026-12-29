"""ข้อ 50 — Dividing out: 3/(3x − 1) + 3/(3x − 5) = 1/(x + 1) + 1/(x − 3), whose midpoint x = 1 solves it.

Poles 1/3, 5/3 and −1, 3 are both centred on 1. Written with m = 1, p = 2/3, q = 2; the answer is x.
``check`` clears denominators on a grid of the printed form shifted to centre m."""
from fractions import Fraction

PARAMS = {'m': 1}
ANSWER = 1
VARIANTS = [{'m': 4}, {'m': -3}, {'m': 10}]


def solve(m=1):
    # 2t/(t² − p²) = 2t/(t² − q²) with t = x − m and p ≠ q forces t = 0
    return m


def check(m=1):
    def gap(x):
        t = x - m + 1                            # the printed equation is the case m = 1
        return (Fraction(3 * t + 5, 3 * t - 1) + Fraction(2 * t - 8, t - 3) + Fraction(3 * t + 1, 3 * t - 5)
                - Fraction(4 * t + 6, t + 1))

    roots = [x for x in range(-40, 41) if x - m + 1 not in (3, -1) and gap(x) == 0]
    assert len(roots) == 1
    return roots[0]
