"""ข้อ 13 — 5ˣ·24/25 = 120√5 gives 5ˣ = 125√5, x = 3.5.

``check`` bisects."""
from math import log

PARAMS = {'e': 3}                               # the right side is 24·5ᵉ⁻²·√5
ANSWER = '2'
VARIANTS = [{'e': 6}]
_O = ((0, 2), (3, 5), (6, 8), (9, 11))


def solve(e=3):
    x = log(24 * 5 ** (e - 2) * 5 ** 0.5 * 25 / 24) / log(5)
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if a <= x <= b)


def check(e=3):
    lo, hi = -5.0, 20.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 5 ** x - 5 ** (x - 2) < 24 * 5 ** (e - 2) * 5 ** 0.5 else (lo, x)
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if a <= lo <= b)
