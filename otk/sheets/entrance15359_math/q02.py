"""ข้อ 2 — 12ˣ − a·3ˣ − b·4ˣ + ab = (3ˣ − b)(4ˣ − a), so 3ˣ = b or 4ˣ = a.

``check`` finds the sign changes of the left side and halves each interval."""
from math import log

PARAMS = {'a': 2, 'b': 9}
ANSWER = 2.5
VARIANTS = [{'a': 8, 'b': 3}, {'a': 32, 'b': 27}]


def solve(a=2, b=9):
    return log(b) / log(3) + log(a) / log(4)


def check(a=2, b=9):
    def f(x):
        return 12 ** x - a * 3 ** x - b * 4 ** x + a * b
    total, step = 0, 0.0137
    x = -3.0
    while x < 6:
        if f(x) * f(x + step) < 0:
            lo, hi = x, x + step
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
            total += lo
        x += step
    return total
