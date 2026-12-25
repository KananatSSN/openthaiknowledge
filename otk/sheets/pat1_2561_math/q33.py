"""ข้อ 33 — (x + 1)|x − 1| = 2x has the positive roots 1 + √2 and √2 − 1, whose product is 1.

The right side is log₃(2kx); the roots are ±k + √(k² + 1). The answer is the product of the roots.
``check`` solves the logarithmic equation as printed by bisection on each side of x = 1."""
import math

PARAMS = {'k': 1}
ANSWER = 1
TOL = 1e-8
VARIANTS = [{'k': 2}, {'k': 0.75}, {'k': 5}]


def solve(k):
    r = math.sqrt(k * k + 1)
    return (r + k) * (r - k)


def check(k):
    lg = lambda v, b: math.log(v) / math.log(b)
    g = lambda x: 2 * lg(math.sqrt(x + 1), 3) + lg((x - 1) ** 2, 9) - lg(2 * k * x, 3)
    product = 1.0
    for a, b in ((1e-9, 1 - 1e-12), (1 + 1e-12, 1e3)):
        assert g(a) * g(b) < 0
        for _ in range(200):
            m = (a + b) / 2
            a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
        product *= a
    return product
