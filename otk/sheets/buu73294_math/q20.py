"""ข้อ 18 — y = 2x³ − x + 1 at x = 1: the point (1, 2) and slope 6 − 1 = 5 give the tangent y = 5x − 3 and the normal y = −x/5 + 11/5
(x + 5y = 11).

The answer is ((tangent slope, intercept), (normal slope, intercept)) for y = ax³ − x + 1 at x₀. ``check`` differentiates numerically."""

from fractions import Fraction

PARAMS = {'a': 2, 'x0': 1}
ANSWER = ((5, -3), (-0.2, 2.2))
VARIANTS = [{'x0': 2}, {'a': 1}, {'a': 3, 'x0': -1}]
TOL = 1e-6


def solve(a=2, x0=1):
    y0, m = a * x0 ** 3 - x0 + 1, Fraction(3 * a * x0 * x0 - 1)
    nm = -1 / m
    fix = lambda v: int(v) if v.denominator == 1 else float(v)
    return ((fix(m), fix(y0 - m * x0)), (fix(nm), fix(y0 - nm * x0)))


def check(a=2, x0=1):
    from otk.sheets.buu73217_math._num import deriv
    f = lambda x: a * x ** 3 - x + 1
    m = deriv(f, float(x0))
    y0 = f(x0)
    return ((m, y0 - m * x0), (-1 / m, y0 + x0 / m))
