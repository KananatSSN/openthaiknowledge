"""ข้อ 8 — 1225 = 49·50/2 terms are blocks 1..1, …, 1..49; value v occurs 50 − v times, and the 613th smallest is 15.

The answer is the median. ``check`` sorts the list."""

from fractions import Fraction

PARAMS = {'n': 1225}
ANSWER = 15
VARIANTS = [{'n': 55}, {'n': 210}, {'n': 5050}]


def solve(n=1225):
    import math
    k = (math.isqrt(8 * n + 1) - 1) // 2
    assert k * (k + 1) // 2 == n
    def kth(i):
        c, v = 0, 0
        while c < i:
            v += 1
            c += k - v + 1
        return v
    v = Fraction(kth((n + 1) // 2) + kth(n // 2 + 1), 2)
    return int(v) if v.denominator == 1 else float(v)


def check(n=1225):
    xs, b = [], 1
    while len(xs) < n:
        xs += list(range(1, b + 1))
        b += 1
    xs = sorted(xs[:n])
    v = (xs[(n - 1) // 2] + xs[n // 2]) / 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
