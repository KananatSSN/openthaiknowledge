"""ข้อ 15 — ชนิดของ x²y′ − xy = k x² (k = 1), ตามรูป −(xy + k x²) dx + x² dy = 0.

y′ = y/x + k is linear in y and also a function of y/x: both linear and homogeneous hold, so as
printed two options are correct. The answer is ("homogeneous", "linear"). Shared classifiers.
"""

from otk.sheets._shared.odes import classify, classify_numeric

PARAMS = {"k": 1.0, "m": 1.0}
ANSWER = ("homogeneous", "linear")
VARIANTS = [{"k": 2.0}, {"k": 0.0}, {"m": 2.0}]
NOTE = "As printed both 'homogeneous' and 'linear' are correct (y′ = y/x + 1); the key leaves the item blank."


def _eq(k, m):
    return [(-m, 1, 1, "poly"), (-k, 2, 0, "poly")], [(1.0, 2, 0, "poly")]


def solve(k=1.0, m=1.0):
    return classify(*_eq(k, m))


def check(k=1.0, m=1.0):
    return classify_numeric(*_eq(k, m))
