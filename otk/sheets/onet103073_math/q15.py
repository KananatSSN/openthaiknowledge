"""ข้อ 15 — (2x − 7)(x + 2) ≤ 0 gives the integers −2 to 3, whose sum is 3.

``check`` tests every integer."""
import math

PARAMS = {'a': 2, 'b': -3, 'c': -14}
ANSWER = 3
VARIANTS = [{'c': -9}, {'b': 5, 'c': -12}, {'a': 1, 'b': -4, 'c': -5}]


def solve(a=2, b=-3, c=-14):
    d = math.sqrt(b * b - 4 * a * c)
    lo, hi = math.ceil((-b - d) / (2 * a) - 1e-12), math.floor((-b + d) / (2 * a) + 1e-12)
    return (lo + hi) * (hi - lo + 1) // 2


def check(a=2, b=-3, c=-14):
    return sum(x for x in range(-200, 201) if a * x * x + b * x + c <= 0)
