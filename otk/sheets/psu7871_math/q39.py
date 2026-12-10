"""ข้อ 39 — the integrand is the derivative of (2x³ − 2)/f(x), so the integral is 14/f(2) − 0/f(1) = 14.

The answer is the integral. ``p1``, ``p2`` are the maximum and minimum. ``solve`` uses the antiderivative; ``check`` integrates
numerically with the cubic that has those turning points."""

from fractions import Fraction

PARAMS = {'p1': (1, 2), 'p2': (2, 1)}
ANSWER = 14
VARIANTS = [{'p1': (1, 3)}, {'p1': (0, 5), 'p2': (1, 2)}, {'p2': (3, 1)}]


def solve(p1=(1, 2), p2=(2, 1)):
    u = lambda x: 2 * x ** 3 - 2
    v = Fraction(u(p2[0]), p2[1]) - Fraction(u(p1[0]), p1[1])
    return int(v) if v.denominator == 1 else float(v)


def check(p1=(1, 2), p2=(2, 1)):
    (x1, y1), (x2, y2) = p1, p2
    cub = lambda x: 2 * x ** 3 - 3 * (x1 + x2) * x * x + 6 * x1 * x2 * x
    A = (y1 - y2) / (cub(x1) - cub(x2))
    B = y1 - A * cub(x1)
    f = lambda x: A * cub(x) + B
    fp = lambda x: A * (6 * x * x - 6 * (x1 + x2) * x + 6 * x1 * x2)
    g = lambda x: (6 * x * x * f(x) + (2 - 2 * x ** 3) * fp(x)) / f(x) ** 2
    n = 20000
    h = (x2 - x1) / n
    s = g(x1) + g(x2) + sum((4 if i % 2 else 2) * g(x1 + i * h) for i in range(1, n))
    v = s * h / 3
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
