"""ข้อ 1 — f, g continuous at a ⇒ f − g continuous at a (|(f − g)(x) − (f − g)(a)| ≤ |f(x) − f(a)| + |g(x) − g(a)|).

A proof item; the answer records lim (x → a) (f − g)(x) for f(x) = x² and g(x) = sin x (a = 1): f(a) − g(a) = 1 − sin 1. ``solve``
evaluates at a; ``check`` reads the limit off both sides numerically (``ssru72761_math._ana``).
"""

import math

from otk.sheets.ssru72761_math._ana import numeric_at_point

PARAMS = {"a": 1.0}
ANSWER = round(1 - math.sin(1), 6)
VARIANTS = [{"a": 0.0}, {"a": -2.0}, {"a": 3.0}]
TOL = 1e-6
NOTE = "A proof; recorded as the limit of f − g at a, which equals f(a) − g(a), for one pair f, g."


def solve(a=1.0):
    return round(a * a - math.sin(a), 6)


def check(a=1.0):
    return numeric_at_point(lambda x: x * x - math.sin(x), a)
