"""ข้อ 40 — near 0 each cube root changes by x/12 (∛8 = 2 and −2 cancel), so the limit is 1/(1/12 + 1/12) = 6.

8 is ``k``. ``check`` evaluates the fraction near 0 from both sides."""
import math

PARAMS = {'k': 8}
ANSWER = 6
TOL = 1e-5
VARIANTS = [{'k': 27}, {'k': 1}, {'k': 64}]


def solve(k):
    return 1.5 * round(k ** (1 / 3), 12) ** 2


def check(k):
    root = lambda v: math.copysign(abs(v) ** (1 / 3), v)
    g = lambda x: x / (root(x + k) + root(x - k))
    return (g(1e-4) + g(-1e-4)) / 2
