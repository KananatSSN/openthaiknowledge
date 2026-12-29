"""ข้อ 13 — the product is |(x − 1)² − 1|, below 50 when |x − 1| ≤ 7.

``check`` tests every whole number."""
from math import isqrt

PARAMS = {'top': 50}
ANSWER = 15
VARIANTS = [{'top': 20}, {'top': 100}]


def solve(top=50):
    return 2 * isqrt(top) + 1


def check(top=50):
    return sum(abs(abs(x - 1) - 1) * abs(abs(x - 1) + 1) < top for x in range(-200, 201))
