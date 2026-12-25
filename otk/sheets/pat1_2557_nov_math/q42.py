"""ข้อ 42 — with t = 1 + a: g⁻¹(t) = f⁻¹((t − 5)/2), so (t − 5)/2 = 2t + 5, t = −5, a = −6 and a² = 36.

g(x) = m f(x) + c. g⁻¹ needs f to reach every value used, which the stem does not say. ``check`` takes the particular function
f(x) = x³ + x and inverts numerically."""
from fractions import Fraction

PARAMS = {'m': 2, 'c': 5}
ANSWER = 36
TOL = 1e-6
VARIANTS = [{'c': 3}, {'m': 3, 'c': 4}, {'m': 5, 'c': -8}]


def solve(m, c):
    return (Fraction(c, 1 - m) - 1) ** 2


def check(m, c):
    f = lambda x: x ** 3 + x
    g = lambda x: m * f(x) + c

    def inverse(h, t):
        lo, hi = -50.0, 50.0
        for _ in range(80):
            x = (lo + hi) / 2
            lo, hi = (x, hi) if h(x) < t else (lo, x)
        return lo
    gap = lambda a: f(inverse(g, 1 + a)) - g(inverse(f, 1 + a))
    lo, hi = -40.0, 40.0
    for _ in range(60):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if gap(a) > 0 else (lo, a)
    return lo * lo
