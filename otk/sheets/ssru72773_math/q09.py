"""ข้อ 9 — fₙ → f, gₙ → g uniformly, f, g bounded ⇒ |fₙgₙ − fg| ≤ |fₙ||gₙ − g| + |g||fₙ − f| → 0 uniformly.

A proof item; the answer records lim sup_E |fₙgₙ − fg| for fₙ = x + 1/n and gₙ = sin x + c/n on E = [0, 1] (c = 1): 0. ``check``
takes the supremum over a grid at n = 10⁹.
"""

import math

PARAMS = {"c": 1.0}
ANSWER = 0.0
VARIANTS = [{"c": 5.0}, {"c": -2.0}, {"c": 0.0}]
TOL = 1e-6
NOTE = "A proof; recorded as the limit of the uniform error for one pair of uniformly convergent sequences."


def solve(c=1.0):
    return 0.0


def check(c=1.0):
    n = 10 ** 9
    return round(max(abs((x + 1 / n) * (math.sin(x) + c / n) - x * math.sin(x)) for x in (i / 1000 for i in range(1001))), 6)
