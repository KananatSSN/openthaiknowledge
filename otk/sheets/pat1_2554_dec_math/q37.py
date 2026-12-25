"""ข้อ 37 — the n − 1 logarithms multiply to (−1)ⁿ⁻¹, so aₙ = −1. bₙ = ½(1 − 1/(n² + n + 1)) → ½. −1 + c/2 = 4 gives c = 10.

``limit`` is the 4. ``check`` multiplies the logarithms and adds the series."""
import math

PARAMS = {'limit': 4}
ANSWER = 10
TOL = 1e-5
VARIANTS = [{'limit': 0}, {'limit': 9}, {'limit': -3}]


def solve(limit):
    return 2 * (limit + 1)


def check(limit):
    def a(n):
        value = (-1) ** n
        for base in range(2, n + 1):
            value *= math.log(1 / (n + 2 - base)) / math.log(base)
        return value
    assert abs(a(40) - a(41)) < 1e-9
    b = sum(k / (k ** 4 + k * k + 1) for k in range(1, 3001))
    return (limit - a(40)) / b
