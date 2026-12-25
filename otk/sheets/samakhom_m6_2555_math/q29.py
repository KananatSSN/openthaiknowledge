"""ข้อ 29 — the part above y = mx is (1 − m)³/6, half of 1/6: m = 1 − 1/∛2.

``share`` is the ½ that lies above the line. ``check`` uses bisection with Simpson's rule."""
from fractions import Fraction

PARAMS = {'share': Fraction(1, 2)}
ANSWER = 1 - 2 ** (-1 / 3)
VARIANTS = [{'share': Fraction(1, 8)}, {'share': Fraction(1, 3)}, {'share': Fraction(27, 64)}]


def solve(share):
    return 1 - float(share) ** (1 / 3)


def check(share):
    def above(m):
        end = 1 - m
        gap = lambda x: x * (1 - x) - m * x
        return end / 6 * (gap(0) + 4 * gap(end / 2) + gap(end))
    lo, hi = 0.0, 1.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if above(m) > float(share) / 6 else (lo, m)
    return lo
