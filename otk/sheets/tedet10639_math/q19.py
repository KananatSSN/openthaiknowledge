"""ข้อ 19 — x = 2z and y = 6z: p = 1/3 and q = −2.

``check`` tries whole numbers; s is the 13."""
from fractions import Fraction

PARAMS = {'s': 13}
ANSWER = 5
VARIANTS = [{'s': 23}]


def solve(s=13):
    return (s - 3 * Fraction(4, 12) - 2) / 2


def check(s=13):
    out = set()
    for z in range(1, 5):
        for x in range(1, 20):
            if x + z == 3 * z:
                y = 3 * x
                p = Fraction(3 * x - 2 * y + 10 * z, -4 * x + 3 * y + 2 * z)
                r = Fraction(x - y + 6 * z, 3 * x - 2 * y + 5 * z)
                out |= {k for k in range(1, 100) if 3 * p + 2 * k - r == s}
    return out.pop() if len(out) == 1 else None

