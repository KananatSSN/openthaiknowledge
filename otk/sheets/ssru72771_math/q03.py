"""ข้อ 3 — c(x − 1)/x ≤ ln x for x ≥ 1 (c = 1): h = ln x − c(x − 1)/x has h′ = (x − c)/x², so for c ≤ 1 the MVT gives h ≥ h(1) = 0; for
c > 1 the least value is h(c) = ln c − c + 1 < 0.

A proof item; the answer records min h on [1, ∞). ``check`` scans [1, 100].
"""

import math

PARAMS = {"c": 1.0}
ANSWER = 0.0
VARIANTS = [{"c": 0.5}, {"c": 2.0}, {"c": 3.0}]
TOL = 1e-6
NOTE = "A proof; recorded as the least value of ln x − (x − 1)/x on x ≥ 1 (0, so the inequality holds)."


def solve(c=1.0):
    return 0.0 if c <= 1 else math.log(c) - c + 1


def check(c=1.0):
    return min(math.log(x) - c * (x - 1) / x for x in (1 + i / 1000 for i in range(99001)))
