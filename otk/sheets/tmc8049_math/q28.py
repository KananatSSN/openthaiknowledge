"""ข้อ 28 — f never falls, so a = f(√2) = 1 + 14 + 141 + 1414 = 1570 and b = f(√3) = 1 + 17 + 173 + 1732 = 1923: 3493.

``check`` uses whole-number square roots; q is the number under the upper root."""
from math import floor, isqrt, sqrt

PARAMS = {'q': 3}
ANSWER = 3493
VARIANTS = [{'q': 5}]


def solve(q=3):
    return sum(floor(10 ** k * sqrt(v)) for k in range(4) for v in (2, q))


def check(q=3):
    # squares of x between 2 and q in steps: smallest and largest value of f
    values = [sum(isqrt(v * 100 ** k // 1000) for k in range(4)) for v in range(2000, 1000 * q + 1)]
    return min(values) + max(values)
