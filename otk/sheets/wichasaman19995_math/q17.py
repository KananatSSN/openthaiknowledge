"""ข้อ 17 — dividing by 9ˣ and putting t = (2/3)ˣ gives 12t² − 35t + 18 = 0, t = 9/4 or 2/3, so x = −2 or 1
and the sum is −1 (= log_{2/3} of the product 18/12).

The answer is the sum of the solutions of a·4ˣ + b·9ˣ = c·6ˣ. ``check`` scans x for sign changes and bisects."""

import math

PARAMS = {'a': 12, 'b': 18, 'c': 35}
ANSWER = -1
TOL = 1e-8
VARIANTS = [{'a': 6, 'b': 6, 'c': 13}, {'a': 2, 'b': 1, 'c': 3}, {'a': 1, 'b': 6, 'c': 5}]


def solve(a=12, b=18, c=35):
    assert c * c - 4 * a * b > 0
    return math.log(b / a) / math.log(2 / 3)


def check(a=12, b=18, c=35):
    f = lambda x: a * 4 ** x + b * 9 ** x - c * 6 ** x
    roots, step = [], 0.001
    x = -20.0
    while x < 20:
        if f(x) == 0 or f(x) * f(x + step) < 0:
            lo, hi = x, x + step
            for _ in range(100):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if f(lo) * f(mid) <= 0 else (mid, hi)
            roots.append(lo)
        x += step
    return sum(roots)
