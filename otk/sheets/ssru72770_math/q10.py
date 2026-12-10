"""ข้อ 10 — f ≤ g and f(x) → ∞ as x → a ⇒ g(x) ≥ f(x) > M near a, so g → ∞.

A proof item; the answer records lim g for f(x) = 1/(x − a)² and g = f + |sin(1/(x − a))| (a = 1). ``solve`` uses the comparison;
``check`` evaluates closer and closer from both sides (``ssru72761_math._ana``).
"""

import math

from otk.sheets.ssru72761_math._ana import numeric_at_point

PARAMS = {"a": 1.0}
ANSWER = "+inf"
VARIANTS = [{"a": 0.0}, {"a": -2.0}, {"a": 3.5}]
NOTE = "A proof; recorded as the limit for one pair f ≤ g."


def solve(a=1.0):
    return "+inf"


def check(a=1.0):
    return numeric_at_point(lambda x: 1 / (x - a) ** 2 + abs(math.sin(1 / (x - a))), a)
