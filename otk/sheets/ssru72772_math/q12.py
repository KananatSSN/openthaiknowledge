"""ข้อ 12 — cos(cx) (c = 1) is uniformly continuous on R: |cos cx − cos cy| = 2|sin(c(x + y)/2)||sin(c(x − y)/2)| ≤ |c||x − y|, so δ = ε/|c|.

A proof item; the answer records the Lipschitz constant |c|. ``check`` takes the largest difference quotient over one period.
"""

import math

PARAMS = {"c": 1.0}
ANSWER = 1.0
VARIANTS = [{"c": 3.0}, {"c": -2.0}, {"c": 0.5}]
TOL = 1e-3
NOTE = "A proof; recorded as the Lipschitz constant that gives the δ of uniform continuity."


def solve(c=1.0):
    return abs(c)


def check(c=1.0):
    h, T = 1e-7, 2 * math.pi / abs(c)
    return max(abs(math.cos(c * (x + h)) - math.cos(c * x)) / h for x in (T * i / 20000 for i in range(20000)))
