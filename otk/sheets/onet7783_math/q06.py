"""ข้อ 6 — a − 3 = −8/3 gives a = 1/3, so f(−1) = 3 − 3 = 0.

``check`` halves an interval for a."""
from fractions import Fraction

PARAMS = {'less': 3, 'value': (-8, 3), 'at': -1}
ANSWER = 0
VARIANTS = [{'at': -2}, {'value': (-11, 4)}, {'less': 5, 'value': (-9, 2)}]


def solve(less=3, value=(-8, 3), at=-1):
    return (Fraction(*value) + less) ** at - less


def check(less=3, value=(-8, 3), at=-1):
    lo, hi = 0.0, 1.0
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if a - less < value[0] / value[1] else (lo, a)
    return round(lo ** at - less, 10)
