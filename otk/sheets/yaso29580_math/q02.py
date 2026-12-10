"""ข้อ 1.2 — (m − 1)/2 − (m − 3)/3 ≥ 1 gives m ≥ 3 (x = 3); (3m + 2)/4 − 1 ≤ (m − 2)/2 gives m ≤ −2 (y = −2); (x − y)² = 25.

The answer is (x − y)² for right sides r₁ = 1 and r₂ = 1. ``check`` scans m."""

from fractions import Fraction

PARAMS = {'r1': 1, 'r2': 1}
ANSWER = 25
VARIANTS = [{'r1': 2}, {'r2': 3}, {'r1': 4, 'r2': 2}]


def solve(r1=1, r2=1):
    x = 6 * Fraction(r1) - 3            # 3(m - 1) - 2(m - 3) >= 6 r1
    y = (4 * Fraction(r2) - 2 - 4) * 1   # 3m + 2 - 4 r2 <= 2m - 4  ->  m <= 4 r2 - 6
    y = 4 * Fraction(r2) - 6
    v = (x - y) ** 2
    return int(v) if v.denominator == 1 else float(v)


def check(r1=1, r2=1):
    ms = [Fraction(i, 4) for i in range(-400, 401)]
    x = min(m for m in ms if (m - 1) / 2 - (m - 3) / 3 >= r1)
    y = max(m for m in ms if (3 * m + 2) / 4 - r2 <= (m - 2) / 2)
    v = (x - y) ** 2
    return int(v) if v.denominator == 1 else float(v)
