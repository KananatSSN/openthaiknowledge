"""ข้อ 23 — continuity gives g(1) = 1 + 2 = 3; (f∘g)′(1) = f′(3)·g′(1) = 29·g′(1) = 58, so g′(1) = 2.

Right piece x³ + px, value ``target``. ``check`` uses a linear g through (1, g(1)) and bisects the slope on a
numerical derivative of f∘g."""
from fractions import Fraction

PARAMS = {'p': 2, 'target': 58}
ANSWER = 2
TOL = 1e-6
VARIANTS = [{'p': 1}, {'target': 29}, {'p': 5}]


def solve(p=2, target=58):
    g1 = 1 + p
    if g1 <= 1:
        return None
    return Fraction(target, 3 * g1 * g1 + p)


def check(p=2, target=58):
    g1 = 1 + p

    def deriv(s):
        g = lambda x: g1 + s * (x - 1)
        f = lambda x: x ** 3 + p * x if x > 1 else g(x)
        h = 1e-6
        return (f(g(1 + h)) - f(g(1 - h))) / (2 * h) - target
    lo, hi = 0.0, 100.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if deriv(mid) < 0 else (lo, mid)
    return (lo + hi) / 2
