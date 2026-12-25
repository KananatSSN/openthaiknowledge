"""ข้อ 10 — a = 3c² and a²/2 = 2c³ give c = 4/9 and a = 16/27: (128 + 64 + 64)/729 = 2⁸/3⁶.

``k`` is the 2 of x²/2. ``check`` finds the common tangent by bisection."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = Fraction(256, 729)
VARIANTS = [{'k': 1}, {'k': 3}, {'k': Fraction(1, 2)}]


def solve(k):
    c = Fraction(8) / (9 * k)
    a = 3 * k * c * c / 2
    return a * a / k + c ** 3 + a * c / 3


def check(k):
    k = float(k)
    f, g = (lambda x: x * x / k), (lambda x: x ** 3)

    def gap(c):                                           # least height of f above the tangent of g at c
        line = lambda x: g(c) + 3 * c * c * (x - c)
        lo, hi = -50.0, 50.0
        for _ in range(200):
            p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            lo, hi = (p, hi) if f(p) - line(p) > f(q) - line(q) else (lo, q)
        return f(lo) - line(lo), lo
    lo, hi = 0.01, 5.0
    for _ in range(60):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if gap(c)[0] > 0 else (lo, c)
    a = 1.5 * k * lo * lo
    assert abs(gap(lo)[1] - a) < 1e-4
    return f(a) + g(lo) + a * lo / 3
