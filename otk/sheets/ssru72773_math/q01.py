"""ข้อ 1 — arctan x ≤ cx for x ≥ 0 (c = 1): h = cx − arctan x has h(0) = 0 and h′ = c − 1/(1 + x²) ≥ 0 for c ≥ 1, so by the MVT h ≥ 0;
for 0 < c < 1 the least value is at x* = √(1/c − 1).

A proof item; the answer records min h on [0, ∞). ``check`` scans [0, 100] in steps of 10⁻³.
"""

import math

PARAMS = {"c": 1.0}
ANSWER = 0.0
VARIANTS = [{"c": 2.0}, {"c": 0.5}, {"c": 0.2}]
TOL = 1e-6
NOTE = "A proof; recorded as the least value of x − arctan x on x ≥ 0 (0, so the inequality holds)."


def solve(c=1.0):
    if c >= 1:
        return 0.0
    x = math.sqrt(1 / c - 1)
    return c * x - math.atan(x)


def check(c=1.0):
    return min(c * x - math.atan(x) for x in (i / 1000 for i in range(100001)))
