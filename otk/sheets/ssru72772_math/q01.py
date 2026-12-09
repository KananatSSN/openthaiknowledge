"""ข้อ 1 — a/(a² + c) ≤ 1/(2√c) (c = 1, so ≤ 1/2): a² + c − 2√c·a = (a − √c)² ≥ 0; equality at a = √c.

A proof item; the answer records the largest value of a/(a² + c). ``check`` scans a ∈ [0, 10] in steps of 10⁻³.
"""

import math

PARAMS = {"c": 1.0}
ANSWER = 0.5
VARIANTS = [{"c": 4.0}, {"c": 9.0}, {"c": 0.25}]
TOL = 1e-6
NOTE = "A proof; recorded as the largest value of a/(a² + 1) (1/2, so the inequality holds and is sharp)."


def solve(c=1.0):
    return 1 / (2 * math.sqrt(c))


def check(c=1.0):
    return max(a / (a * a + c) for a in (i / 1000 for i in range(10001)))
