"""ข้อ 19 — 4^x = 2 · 2^x gives x = 1, a positive whole number that is neither prime nor composite.

``check`` bisects the equation; b is the base 4 on the right side."""
from math import log

PARAMS = {'b': 4}
ANSWER = 'ก'
VARIANTS = [{'b': 16}]


def solve(b=4):
    x, v = 0, b
    while v > 2:
        v = round(v ** 0.5)
        x += 1
    return {1: 'ก', 2: 'ก, ง'}[x]


def check(b=4):
    lo, hi = -5.0, 10.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 4 ** x * log(2) < 2 ** x * log(b) else (lo, x)
    x = round(lo)
    assert abs(x - lo) < 1e-9
    divisors = sum(x % d == 0 for d in range(1, x + 1)) if x > 0 else 0
    return ', '.join(k for k, ok in zip('กขคงจ', (x > 0, x < 0, x == 0, divisors == 2, divisors > 2)) if ok)
