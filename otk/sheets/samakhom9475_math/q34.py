"""ข้อ 34 — f′ = (x² + 1)^(−3/2) > 0; g′ changes from − to + at x = 1, a minimum: only statement 1.

``check`` samples both functions; s is a factor in front of g."""
from math import sqrt

PARAMS = {'s': 1}
ANSWER = '1'
VARIANTS = [{'s': -1}]


def solve(s=1):
    return '1' if s > 0 else '1, 2'


def check(s=1):
    fs = [k / 20 / sqrt((k / 20) ** 2 + 1) for k in range(-400, 401)]
    gs = [s * (2 / sqrt(x) - 3 / x ** (1 / 3)) for x in (k / 100 for k in range(5, 3000))]
    top = any(a < b > c for a, b, c in zip(gs, gs[1:], gs[2:]))
    return ', '.join(k for k, ok in (('1', all(a < b for a, b in zip(fs, fs[1:]))), ('2', top)) if ok)
