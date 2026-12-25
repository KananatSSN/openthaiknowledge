"""ข้อ 8 — g(2) = √2 and g(−8) = −√8, so the sum is −√2 and f⁻¹ gives (1 − √2)/3.

``a`` and ``b`` are the 2 and 8. ``check`` inverts the functions by bisection."""
import math

PARAMS = {'a': 2, 'b': 8}
ANSWER = (1 - math.sqrt(2)) / 3
VARIANTS = [{'a': 9}, {'b': 2}, {'a': 1, 'b': 25}]


def solve(a, b):
    return (math.sqrt(a) - math.sqrt(b) + 1) / 3


def check(a, b):
    def back(f, y):
        lo, hi = -100.0, 100.0
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(m) < y else (lo, m)
        return lo
    ginv = lambda x: x * x if x >= 0 else -x * x
    return back(lambda x: 3 * x - 1, back(ginv, a) + back(ginv, -b))
