"""ข้อ 5 — f ∘ g needs x ≥ 0, and g(f(x)) = |x + 1| + 1 never goes below 1: [0, 1).

``check`` samples both on a fine grid."""
from math import sqrt

PARAMS = {'c': 1}                               # g(x) = √x + c
ANSWER = '[0, 1)'
VARIANTS = [{'c': 2}, {'c': 4}]


def solve(c=1):
    return f'[0, {c})'


def check(c=1):
    low = min(sqrt((k / 100 + 1) ** 2) + c for k in range(-1000, 1001))
    xs = [k / 100 for k in range(-1000, 1001)]
    good = [x for x in xs if x >= 0 and x < low - 1e-12]
    return f'[{good[0]:g}, {good[-1] + 0.01:g})'
