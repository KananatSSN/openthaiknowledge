"""ข้อ 20 — ช่วงการลู่เข้าของ Σ (−1)ⁿ(x − c)ⁿ/√(n² + 1) (c = −1): radius 1 (ratio test), so |x + 1| < 1. At x = c + 1 = 0
the series Σ (−1)ⁿ/√(n² + 1) converges (alternating series test); at x = c − 1 = −2 it is Σ 1/√(n² + 1), which diverges
(~ Σ 1/n). The interval is (−2, 0].

The answer is (−2, 0, False, True). ``check`` takes the radius from the coefficient ratio far out, and tests the ends:
alternating terms decreasing to 0 converge; positive terms with n·aₙ → 1 diverge.
"""

import math

from otk.sheets.buu73246_math._conv import ratio

PARAMS = {"c": -1.0}
ANSWER = (-2.0, 0.0, False, True)
VARIANTS = [{"c": 0.0}, {"c": 2.0}, {"c": -3.5}]
TOL = 1e-6


def solve(c=-1.0):
    return (c - 1, c + 1, False, True)


def check(c=-1.0):
    radius = 1 / ratio(lambda n: -0.5 * math.log(n * n + 1))

    def b(n):
        return 1 / math.sqrt(n * n + 1)

    # right end: (−1)ⁿ·1ⁿ alternates; left end: (−1)ⁿ(−1)ⁿ = 1, all positive
    right = all(b(n + 1) < b(n) for n in range(1, 500)) and b(10 ** 9) < 1e-8
    left = not (abs(10 ** 9 * b(10 ** 9) - 1) < 1e-6)
    return (c - radius, c + radius, left, right)
