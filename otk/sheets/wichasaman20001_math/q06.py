"""ข้อ 6 — log(|x − 2|^(x − 5)) = 0 means |x − 2|^(x − 5) = 1: the exponent is 0 (x = 5) or the base is 1 (x = 1, 3); the
sum is 9. (x = 2 would make the base 0.)

The answer is the sum of the solutions of log(|x − p|^(x − q)) = 0. ``check`` finds the sign changes of
(x − q)·ln|x − p| and bisects."""

import math

PARAMS = {'p': 2, 'q': 5}
ANSWER = 9
TOL = 1e-8
VARIANTS = [{'q': 7}, {'p': -1, 'q': 4}, {'p': 0, 'q': 3}]


def solve(p=2, q=5):
    xs = {p - 1, p + 1}
    if q != p:
        xs.add(q)
    return sum(xs)


def check(p=2, q=5):
    g = lambda x: (x - q) * math.log(abs(x - p))
    roots, x, step = [], -50.0 + 1e-4, 0.0007
    while x < 50:
        if abs(x - p) > 1e-6 and abs(x + step - p) > 1e-6 and g(x) * g(x + step) < 0:
            lo, hi = x, x + step
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if g(lo) * g(mid) <= 0 else (mid, hi)
            roots.append(lo)
        x += step
    return sum(roots)
