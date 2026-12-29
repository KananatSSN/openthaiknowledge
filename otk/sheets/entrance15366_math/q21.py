"""ข้อ 21 — with t = (3/2)ˣ: 4t² − 13t + 9 = 0, t = 1 or 9/4, x = 0 or 2.

``check`` tests whole numbers in the equation and counts sign changes."""
from fractions import Fraction as F

PARAMS = {'a': 4, 'c': 9}
ANSWER = '3'
VARIANTS = [{'a': 9, 'c': 4}]
_I = ((-4, 0), (-3, 1), (-2, 2), (1, 3))


def _pick(roots):
    return ', '.join(str(i) for i, (p, q) in enumerate(_I, 1) if all(p <= x <= q for x in roots))


def solve(a=4, c=9):
    # a + c = 13 always gives t = 1; the other root is c/a
    other = next(n for n in range(-10, 11) if F(3, 2) ** n == F(c, a))
    return _pick([0, other])


def check(a=4, c=9):
    def f(x):
        return a * 9.0 ** x + c * 4.0 ** x - 13 * 6.0 ** x
    roots = [n for n in range(-6, 7) if abs(f(n)) < 1e-9]
    turns = sum(f(k / 10 + 0.05) * f(k / 10 + 0.15) < 0 for k in range(-60, 60))
    assert turns == len(roots)
    return _pick(roots)
