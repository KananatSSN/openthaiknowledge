"""ข้อ 15 — ชนิดของ (sin x) y′ − (cos x) y = k sin²x (k = 1): linear.

As M dx + N dy = 0: M = −(cos x)y − k sin²x, N = sin x. N is free of y and M is affine in y
(linear); M_y = −cos x ≠ N_x = cos x (not exact); not separable or homogeneous. The answer is
("linear",). Shared closed and numeric classifiers.
"""

from otk.sheets._shared.odes import classify, classify_numeric

PARAMS = {"k": 1.0, "a": 1.0}
ANSWER = ("linear",)
VARIANTS = [{"k": 2.0}, {"k": 0.0}, {"a": -1.0}]


def _eq(k, a):
    return [(-a, 0, 1, "cos_x"), (-k, 0, 0, "sin2_x")], [(1.0, 0, 0, "sin_x")]


def solve(k=1.0, a=1.0):
    return classify(*_eq(k, a))


def check(k=1.0, a=1.0):
    return classify_numeric(*_eq(k, a))
