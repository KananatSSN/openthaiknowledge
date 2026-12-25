"""ข้อ 13 — f is its own inverse, so (f⁻¹ ∘ f⁻¹)(1) = 1; and f(k) = 1 for k = f(1) = −2: choice f(−2).

f(x) = (ax + c)/(x − a). The answer is k. ``check`` solves each linear equation f(u) = y from two trial values."""
from fractions import Fraction

PARAMS = {'a': 5, 'c': 3, 'x': 1}
ANSWER = -2
VARIANTS = [{'x': 2}, {'a': 3, 'c': 1}, {'a': -2, 'c': 7, 'x': 4}]


def solve(a, c, x):
    return Fraction(a * x + c, x - a)


def check(a, c, x):
    f = lambda t: Fraction(a * t + c) / (t - a)

    def back(y):
        g = lambda u: a * u + c - y * (u - a)
        u = Fraction(g(0)) / (g(0) - g(1))
        assert f(u) == y
        return u
    return back(back(back(x)))
