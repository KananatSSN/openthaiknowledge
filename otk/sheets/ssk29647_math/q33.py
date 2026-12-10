"""ข้อ 1.33 — (a − 2b)² = ab is k² − 5k + 4 = 0, so k = 1 or 4: the sum is 5.

The answer is the sum of the k. ``check`` tries ratios a/b on a grid."""

from fractions import Fraction

PARAMS = {'m': 2}
ANSWER = 5
VARIANTS = [{'m': 6}, {'m': 12}, {'m': 20}]


def solve(m=2):
    # k² − (2m + 1)k + m² = 0
    return 2 * m + 1


def check(m=2):
    ks = set()
    for a in range(-200, 201):
        for b in range(1, 60):
            if (a - m * b) ** 2 == a * b:
                ks.add(Fraction(a, b))
    v = sum(ks)
    return int(v) if v.denominator == 1 else float(v)
