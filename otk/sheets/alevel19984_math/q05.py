"""ข้อ 5 — xᵉ = e gives ln x = 1/e, so ln(ln x) = −1.

``k`` makes the right side e to the power eᵏ; the paper has k = 1. ``check`` halves an interval for x."""
import math

PARAMS = {'k': 1}
ANSWER = -1
VARIANTS = [{'k': 2}, {'k': 3}, {'k': 0.5}]


def solve(k=1):
    return math.log(k) - 1


def check(k=1):
    lo, hi = 1.0, 20.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid ** math.e < math.e ** k else (lo, mid)
    return math.log(math.log(lo))
