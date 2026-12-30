"""ข้อ 29 — x = 2 is a root, and the product of the roots is −log₃ 36, so the other is −log₃ 6: the difference is log₃ 54, 57.

``check`` finds the roots by bisection and tries the primes b; p is the base 3, with 4p² for 36."""
from math import log, sqrt

PARAMS = {'p': 3}
ANSWER = 57
VARIANTS = [{'p': 5}]


def solve(p=3):
    # x² + (1 + 3L − v)x − v = 0 with L = log 2 and v = log 4p² to the base p
    L, v = log(2) / log(p), 2 + 2 * log(2) / log(p)
    return round(p ** sqrt((1 + 3 * L - v) ** 2 + 4 * v), 6) + p


def check(p=3):
    def g(x):
        return x * log(p) + x / (x + 1) * log(8) - log(4 * p * p)

    def zero(lo, hi):
        for _ in range(200):
            x = (lo + hi) / 2
            lo, hi = (x, hi) if g(x) < 0 else (lo, x)
        return lo
    d = zero(0.0, 50.0) - zero(-50.0, -1 - 1e-12)          # one root on each side of −1
    found = [round(b ** d) + b for b in (2, 3, 5, 7, 11) if abs(b ** d - round(b ** d)) < 1e-6]
    assert len(found) == 1
    return found[0]
