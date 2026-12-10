"""ข้อ 13 — f = (3x + 5)/(x + 1) = 4 at x = 1; f′(x) = (3 − 5)/(x + 1)² = −1/2 there, so (f⁻¹)′(4) = −2.

The answer is (f⁻¹)′(y₀) for (ax + b)/(x + 1). ``check`` inverts f by bisection and differentiates numerically."""

from fractions import Fraction

PARAMS = {'a': 3, 'b': 5, 'y0': 4}
ANSWER = -2
VARIANTS = [{'y0': 5}, {'a': 2, 'b': 7}, {'b': 9, 'y0': 7}]
TOL = 1e-6


def solve(a=3, b=5, y0=4):
    x0 = Fraction(b - y0, y0 - a)
    v = 1 / (Fraction(a - b) / (x0 + 1) ** 2)
    return int(v) if v.denominator == 1 else float(v)


def check(a=3, b=5, y0=4):
    from otk.sheets.buu73217_math._num import deriv
    f = lambda x: (a * x + b) / (x + 1)
    def inv(y):
        lo, hi = -0.999999, 1e6
        if (f(lo) - y) * (f(hi) - y) > 0:
            lo, hi = -1e6, -1.000001
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if (f(lo) - y) * (f(m) - y) > 0 else (lo, m)
        return (lo + hi) / 2
    v = deriv(inv, float(y0), h=1e-3)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
