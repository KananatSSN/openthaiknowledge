"""ข้อ 68 — Both sides vanish at the midpoint x = 10 (11 + 9 = 12 + 8), the only solution, so 2 < x ≤ 10.

1/(x − m − p) + 1/(x − m + p) = 1/(x − m − q) + 1/(x − m + q); the answer is the value of x.
``check`` clears denominators at whole numbers."""
from fractions import Fraction

PARAMS = {'m': 10, 'p': 1, 'q': 2}
ANSWER = 10
VARIANTS = [{'m': 4}, {'q': 5}, {'m': 21, 'p': 3, 'q': 4}]


def solve(m=10, p=1, q=2):
    # 2t/(t² − p²) = 2t/(t² − q²) with t = x − m forces t = 0 because p ≠ q
    return m


def check(m=10, p=1, q=2):
    def side(x, d):
        return Fraction(1, x - m - d) + Fraction(1, x - m + d)

    poles = {m - p, m + p, m - q, m + q}
    roots = [x for x in range(-60, 61) if x not in poles and side(x, p) == side(x, q)]
    assert len(roots) == 1
    return roots[0]
