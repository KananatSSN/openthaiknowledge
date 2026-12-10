"""ข้อ 22 — the figure shows each parabola passing through the other's vertex: f (vertex (0, 0)) passes
(1, 4) and g (vertex (1, 4)) passes (0, 0), and the shaded region lies between them on [0, 1]. So f = 4x²,
g = 4 − 4(x − 1)² and the area is ∫₀¹ (8x − 8x²) dx = 4/3.

The answer is the area between f (vertex (0, 0)) and g (vertex (h, k)) through each other's vertex.
``solve`` integrates exactly; ``check`` uses Simpson's rule on the curves themselves."""

from fractions import Fraction

PARAMS = {'h': 1, 'k': 4}
ANSWER = Fraction(4, 3)
TOL = 1e-9
VARIANTS = [{'k': 9}, {'h': 2}, {'h': 3, 'k': 6}]


def solve(h=1, k=4):
    # f = (k/h²)x², g = k − (k/h²)(x − h)²; g − f = (2k/h)x − (2k/h²)x²
    return Fraction(2 * k, h) * Fraction(h * h, 2) - Fraction(2 * k, h * h) * Fraction(h ** 3, 3)


def check(h=1, k=4):
    a = k / h ** 2
    f = lambda x: a * x * x
    g = lambda x: k - a * (x - h) ** 2
    assert abs(f(h) - k) < 1e-12 and abs(g(0)) < 1e-12
    n, step = 2000, h / 2000
    d = lambda x: g(x) - f(x)
    s = d(0) + d(h) + sum((4 if i % 2 else 2) * d(i * step) for i in range(1, n))
    return s * step / 3
