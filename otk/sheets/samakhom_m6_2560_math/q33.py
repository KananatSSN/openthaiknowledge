"""ข้อ 33 — (ln a)·x = 1, so aˣ = e: x = e and a = e^(1/e).

``m`` is the 1. The answer is (x, a). ``check`` puts a = x^(1/x) in the first equation and uses bisection."""
import math

PARAMS = {'m': 1}
ANSWER = (math.e, math.e ** (1 / math.e))
VARIANTS = [{'m': 2}, {'m': 0.5}, {'m': 3}]


def solve(m):
    x = math.exp(m)
    return x, math.exp(m / x)


def check(m):
    lo, hi = 1.0, 100.0
    for _ in range(200):
        x = (lo + hi) / 2
        a = x ** (1 / x)
        lo, hi = (x, hi) if math.log(a) * a ** x < m else (lo, x)
    return lo, lo ** (1 / lo)
