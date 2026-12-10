"""ข้อ 16 — y = 3x² + 1 at x = 1: the point (1, 4) and slope 6 give the tangent y = 6x − 2 and the normal y = −x/6 + 25/6.

The answer is ((tangent slope, intercept), (normal slope, intercept)) for y = ax² + c at x₀. ``check`` differentiates numerically."""

from fractions import Fraction

PARAMS = {'a': 3, 'c': 1, 'x0': 1}
ANSWER = ((6, -2), (-0.16666666666666666, 4.166666666666667))
VARIANTS = [{'x0': 2}, {'a': 1, 'c': 0}, {'a': 2, 'c': -3, 'x0': -1}]
TOL = 1e-6


def solve(a=3, c=1, x0=1):
    y0, m = a * x0 * x0 + c, Fraction(2 * a * x0)
    t = (m, y0 - m * x0)
    nm = -1 / m
    nrm = (nm, y0 - nm * x0)
    fix = lambda v: int(v) if v.denominator == 1 else float(v)
    return (tuple(map(fix, t)), tuple(map(fix, nrm)))


def check(a=3, c=1, x0=1):
    from otk.sheets.buu73217_math._num import deriv
    f = lambda x: a * x * x + c
    m = deriv(f, float(x0))
    y0 = f(x0)
    return ((m, y0 - m * x0), (-1 / m, y0 + x0 / m))
