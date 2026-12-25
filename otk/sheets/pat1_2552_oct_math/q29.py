"""ข้อ 29 — f⁻¹(2) = 8 and x/(1 + x) = 2 gives x = −2: 8 − 2 = 6.

2 is ``y``. ``check`` tries x in twelfths for both."""
from fractions import Fraction

PARAMS = {'y': 2}
ANSWER = 6
VARIANTS = [{'y': 3}, {'y': -1}, {'y': Fraction(1, 2)}]


def solve(y):
    return y ** 3 + Fraction(y) / (1 - y)


def check(y):
    lo, hi = -100.0, 100.0
    root = lambda v: abs(v) ** (1 / 3) * (1 if v >= 0 else -1)
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if root(m) < y else (lo, m)
    X = (Fraction(k, 12) for k in range(-240, 241) if k != -12)
    return lo + next(x for x in X if x / (1 + x) == y)
