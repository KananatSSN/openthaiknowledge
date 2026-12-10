"""ข้อ 10 — {xₙ} bounded by M and yₙ → 0 ⇒ |xₙyₙ| ≤ M|yₙ| → 0.

A proof item; the answer records lim xₙyₙ for xₙ = M sin n and yₙ = 1/nᵖ (M = 5, p = 1): 0. ``solve`` uses the bound;
``check`` evaluates far out.
"""

import math

PARAMS = {"M": 5.0, "p": 1.0}
ANSWER = 0.0
VARIANTS = [{"M": 100.0}, {"p": 0.5}, {"M": 1.0, "p": 2.0}]
TOL = 1e-3
NOTE = "A proof; recorded as the limit of xₙyₙ for a bounded oscillating xₙ and a null yₙ."


def solve(M=5.0, p=1.0):
    return 0.0


def check(M=5.0, p=1.0):
    return max(abs(M * math.sin(n) / n ** p) for n in (10 ** 8, 10 ** 8 + 1, 10 ** 8 + 2))
