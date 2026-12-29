"""ข้อ 7 — f(u) = 3u − 8, so g(x) = x − 2 and g⁻¹(f(x)) = 3x − 6.

``check`` looks values up instead of making formulas."""
from fractions import Fraction as F

PARAMS = {'c': -14}
ANSWER = '3x - 6'
VARIANTS = [{'c': -11}, {'c': -20}]


def solve(c=-14):
    # g(x) = x + (c + 8)/3
    return f'3x - {8 + F(c + 8, 3)}'


def check(c=-14):
    def f(u):                                   # f(x/3 + 2) = x − 2 with x = 3(u − 2)
        return 3 * (u - 2) - 2

    def there(x):                               # the y with g(y) = f(x): f(g(y)) = 3y + c
        return F(f(f(x)) - c, 3)
    shift = {3 * x - there(F(x)) for x in range(-5, 6)}
    out, = shift
    return f'3x - {out}'
