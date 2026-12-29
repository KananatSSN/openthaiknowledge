"""ข้อ 17 — f(x) = 3x − 4 and g(x) = x² + 2, adding to x² + 3x − 2.

``check`` compares values with each option."""
from fractions import Fraction as F

PARAMS = {'c': 2}
ANSWER = '1'
VARIANTS = [{'c': 8}]
_O = ((3, -2), (-3, 2), (3, 0), (-3, 0))


def solve(c=2):
    pair = (3, F(c + 4, 3) - 4)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == pair) or 'ไม่มี'


def check(c=2):
    def f(t):
        return next(F(k, 3) for k in range(-2000, 2001) if (F(k, 3) + 4) / 3 == t)

    def g(x):
        return (3 * x * x + c + 4) / F(3)       # f⁻¹ of (f ∘ g)(x)
    xs = (F(-2), F(0), F(1), F(5))
    return ', '.join(str(i) for i, (m, k) in enumerate(_O, 1) if all(f(x) + g(x) == x * x + m * x + k for x in xs)) or 'ไม่มี'
