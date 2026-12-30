"""ข้อ 98 — eˣ/(1 + eˣ) = 1/2 gives x = 0, so the value is −1/2.

``check`` finds x by bisection; q is the root of the denominator 4."""
from math import exp, log

PARAMS = {'q': 2}
ANSWER = -1 / 2
VARIANTS = [{'q': 3}]


def solve(q=2):
    x = -log(q - 1)
    return x ** 3 / 3 - 2 * x * x - 1 / 2


def check(q=2):
    lo, hi = -20.0, 20.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if exp(2 * x) / (1 + exp(x)) ** 2 < 1 / q ** 2 else (lo, x)
    return lo ** 3 / 3 - 2 * lo * lo - 1 / 2
