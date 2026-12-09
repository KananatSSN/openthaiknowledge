"""ข้อ 1 — √(ab) ≤ a + b for a, b ≥ 0: √(ab) ≤ (a + b)/2 ≤ a + b (AM–GM), equality only at a = b = 0.

A proof item; the answer records the least value of m(a + b) − √(ab) over a, b ∈ [0, 3] (m = 1): 0 for m ≥ 1/2 (at a = b = 0), else
3(2m − 1) (at a = b = 3). ``check`` scans the grid with step 1/4.
"""

import math

PARAMS = {"m": 1.0}
ANSWER = 0.0
VARIANTS = [{"m": 0.5}, {"m": 0.25}, {"m": 2.0}]
TOL = 1e-9
NOTE = "A proof; recorded as the least value of a + b − √(ab) on a grid (0, so the inequality holds)."


def solve(m=1.0):
    return 0.0 if m >= 0.5 else 3 * (2 * m - 1)


def check(m=1.0):
    g = [i / 4 for i in range(13)]
    return min(m * (a + b) - math.sqrt(a * b) for a in g for b in g)
