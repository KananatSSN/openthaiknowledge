"""ข้อ 10 — |g| ≤ K near a and f(x) → ∞ ⇒ |g/f| ≤ K/f → 0.

A proof item; the answer records the limit for g(x) = K sin(1/(x − a)) and f(x) = 1/(x − a)² ((a, K) = (1, 3)): 0. ``solve`` uses the
bound; ``check`` evaluates closer and closer from both sides (``ssru72761_math._ana``).
"""

import math

from otk.sheets.ssru72761_math._ana import numeric_at_point

PARAMS = {"a": 1.0, "K": 3.0}
ANSWER = 0.0
VARIANTS = [{"a": 0.0}, {"K": 100.0}, {"a": -2.0, "K": 0.5}]
TOL = 1e-6
NOTE = "A proof; recorded as the limit for one bounded g and one f → ∞."


def solve(a=1.0, K=3.0):
    return 0.0


def check(a=1.0, K=3.0):
    return numeric_at_point(lambda x: K * math.sin(1 / (x - a)) * (x - a) ** 2, a)
