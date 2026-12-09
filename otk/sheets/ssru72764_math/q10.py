"""ข้อ 10 — g > 1 and f(x) → 0 (f ≠ 0) ⇒ g/|f| > 1/|f| → +∞ as x → a.

A proof item; the answer records the limit for f(x) = c(x − a) and g(x) = 1 + x² ((a, c) = (1, 2)). ``solve`` uses the bound;
``check`` evaluates closer and closer from both sides (``ssru72761_math._ana``).
"""

from otk.sheets.ssru72761_math._ana import numeric_at_point

PARAMS = {"a": 1.0, "c": 2.0}
ANSWER = "+inf"
VARIANTS = [{"a": 0.0}, {"c": -5.0}, {"a": -3.0, "c": 0.5}]
NOTE = "A proof; recorded as the limit for one choice of f and g."


def solve(a=1.0, c=2.0):
    return "+inf"


def check(a=1.0, c=2.0):
    return numeric_at_point(lambda x: (1 + x * x) / abs(c * (x - a)), a)
