"""ข้อ 4 — lim an/√(n² + 1) = a (a = 1): |n/√(n² + 1) − 1| = 1/(√(n² + 1)(√(n² + 1) + n)) < 1/n².

A proof by definition; the answer records the limit. ``check`` evaluates far out (``ssru72761_math._ana``).
"""

import math

from otk.sheets.ssru72761_math._ana import numeric_at_infinity

PARAMS = {"a": 1.0}
ANSWER = 1.0
VARIANTS = [{"a": 3.0}, {"a": -2.0}, {"a": 0.5}]
TOL = 1e-6
NOTE = "A proof by definition; recorded as the limit."


def solve(a=1.0):
    return a


def check(a=1.0):
    return numeric_at_infinity(lambda n: a * n / math.sqrt(n * n + 1))
