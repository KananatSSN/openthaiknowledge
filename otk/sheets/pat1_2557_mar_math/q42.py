"""ข้อ 42 — f′(x) = 3x² + 3x + 2 and f(x) = x³ + 1.5x² + 2x + 4: f(4) = 64 + 24 + 8 + 4 = 100.

f″(x) = p + qx, the point is ``at`` and the slope there ``slope``; the limit is taken at ``to``. ``check`` uses
f(to) = f(x₀) + f′(x₀)(to − x₀) + ∫(to − t)f″(t) dt, with Simpson's rule."""
from fractions import Fraction

PARAMS = {'second': (3, 6), 'at': (2, 22), 'slope': 20, 'to': 4}
ANSWER = 100
VARIANTS = [{'to': 0}, {'second': (2, 12)}, {'at': (1, 5), 'slope': -3}]


def solve(second, at, slope, to):
    p, q = second
    f1 = lambda x: p * x + Fraction(q * x * x, 2)
    f0 = lambda x: Fraction(p * x * x, 2) + Fraction(q * x ** 3, 6)
    c = slope - f1(at[0])
    d = at[1] - f0(at[0]) - c * at[0]
    return f0(to) + c * to + d


def check(second, at, slope, to):
    x0, y0 = at
    h = lambda t: (to - t) * (second[0] + second[1] * t)
    mid = Fraction(x0 + to, 2)
    return y0 + slope * (to - x0) + Fraction(to - x0, 6) * (h(x0) + 4 * h(mid) + h(to))
