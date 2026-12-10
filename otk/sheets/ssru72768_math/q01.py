"""ข้อ 1 — (a² + 2)/√(a² + 1) = u + 1/u ≥ 2 with u = √(a² + 1) ≥ 1 (AM–GM; equality at a = 0).

A proof item; the answer records the least value of (a² + 1 + c)/√(a² + 1) = u + c/u over u ≥ 1 (c = 1): 2√c when c ≥ 1, else 1 + c.
``check`` scans a ∈ [0, 10] in steps of 10⁻³.
"""

import math

PARAMS = {"c": 1.0}
ANSWER = 2.0
VARIANTS = [{"c": 0.5}, {"c": 4.0}, {"c": 9.0}]
TOL = 1e-6
NOTE = "A proof; recorded as the least value of the left side (2, so the inequality holds and is sharp)."


def solve(c=1.0):
    return 2 * math.sqrt(c) if c >= 1 else 1 + c


def check(c=1.0):
    return min((a * a + 1 + c) / math.sqrt(a * a + 1) for a in (i / 1000 for i in range(10001)))
