"""ข้อ 25 — it factors as (√(1 + x) − √(1 − x))(1 − √(1 − x²)), which behaves like x · x²/2.

``check`` evaluates the original bracket with high-precision decimals near 0."""
from decimal import Decimal, getcontext

PARAMS = {'k': 1}
ANSWER = 0.5
TOL = 1e-6
VARIANTS = [{'k': 2}, {'k': 3}]


def solve(k=1):
    # x replaced by kx under every root
    return k ** 3 / 2


def check(k=1):
    getcontext().prec = 60
    x = Decimal(10) ** -8
    u, one = k * x, Decimal(1)
    s = one - u * u
    inside = (one + u).sqrt() - (one - u).sqrt() - ((one + u) * s).sqrt() + ((one - u) * s).sqrt()
    return float(inside / x ** 3)
