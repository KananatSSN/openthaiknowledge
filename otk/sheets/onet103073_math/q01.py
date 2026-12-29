"""ข้อ 1 — (−5)^(4/5) = ⁵√((−5)⁴) = 5^(4/5) = (1/5)^(−4/5).

``check`` takes the real fifth root of −5 first."""
from fractions import Fraction

PARAMS = {'base': -5, 'up': 4, 'root': 5}
ANSWER = 5 ** 0.8
VARIANTS = [{'base': -3}, {'up': 3}, {'base': -2, 'up': 2, 'root': 3}]


def solve(base=-5, up=4, root=5):
    size = abs(base) ** float(Fraction(up, root))
    return size if up % 2 == 0 else -size


def check(base=-5, up=4, root=5):
    lo, hi = float(min(base, 0)), float(max(base, 0))             # root is odd: bisect x^root = base
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if x ** root < base else (lo, x)
    return lo ** up
