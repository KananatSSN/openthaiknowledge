"""ข้อ 135 — (2ˣ − 3)(3ˣ − 2) = 0: x = log₂ 3 or log₃ 2, with product 1, in [1, 2).

``check`` finds the roots by bisection; q replaces the factor 2 of the last bracket."""
from math import log

PARAMS = {'q': 2}
ANSWER = 1
VARIANTS = [{'q': 5}]


def solve(q=2):
    return log(3) / log(2) * log(q) / log(3)


def check(q=2):
    def f(x):
        return 6 ** x + 3 * q - q * 2 ** x - 3 * 3 ** x
    xs, product, found = [k / 50 + 0.0037 for k in range(-100, 200)], 1, 0
    for lo, hi in zip(xs, xs[1:]):
        if f(lo) * f(hi) < 0:
            up = f(hi) > 0
            for _ in range(80):
                x = (lo + hi) / 2
                lo, hi = (x, hi) if (f(x) < 0) == up else (lo, x)
            product *= lo
            found += 1
    assert found == 2
    return product
