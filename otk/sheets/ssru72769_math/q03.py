"""ข้อ 3 — ln x + 1 ≤ (x² + c)/2 for x ≥ 1 (c = 1): h = (x² + c)/2 − ln x − 1 has h′ = x − 1/x ≥ 0, so by the MVT h ≥ h(1) = (c − 1)/2 = 0.

A proof item; the answer records min h on [1, ∞). ``check`` scans [1, 100].
"""

import math

PARAMS = {"c": 1.0}
ANSWER = 0.0
VARIANTS = [{"c": 3.0}, {"c": 0.0}, {"c": -1.0}]
TOL = 1e-9
NOTE = "A proof; recorded as the least value of (x² + 1)/2 − ln x − 1 on x ≥ 1 (0, so the inequality holds)."


def solve(c=1.0):
    return (c - 1) / 2


def check(c=1.0):
    return min((x * x + c) / 2 - math.log(x) - 1 for x in (1 + i / 100 for i in range(9901)))
