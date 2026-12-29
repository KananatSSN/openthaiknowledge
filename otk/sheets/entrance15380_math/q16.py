"""ข้อ 16 — g⁻¹(2) = −1 and f⁻¹(−1) = −1; the others are 2, 1 and −1/2.

``check`` finds the inverses by trying fractions."""
from fractions import Fraction as F

PARAMS = {'x': 2}
ANSWER = '2'
VARIANTS = [{'x': F(-1, 2)}]
_SAID = (-2, -1, -1, -2)


def solve(x=2):
    x = F(x)
    values = (x / (x - 1), 1 - x, F(1), 1 / x + 1 / (1 - x))
    return ', '.join(str(i) for i, (v, s) in enumerate(zip(values, _SAID), 1) if v == s) or 'ไม่มี'


def check(x=2):
    def f(t):
        return 1 / F(t)

    def g(t):
        return (F(t) - 1) / F(t)
    grid = [F(p, q) for q in range(1, 13) for p in range(-60, 61) if p]

    def undo(h, y):
        return next(t for t in grid if h(t) == y)
    values = (f(g(x)), undo(f, undo(g, x)), f(x) + g(x), undo(f, x) + undo(g, x))
    return ', '.join(str(i) for i, (v, s) in enumerate(zip(values, _SAID), 1) if v == s) or 'ไม่มี'
