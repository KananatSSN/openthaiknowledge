"""ข้อ 23 — f′(1) = 7, g′(1) = 3 and f(1) = g(1) = 2: (f/g)′(1) = (7·2 − 2·3)/2² = 2.

f′ = px + q, g′ = kx², both through (1, y0). ``check`` builds f and g (integrating, with the constants from the point)
and differentiates f/g numerically."""
from fractions import Fraction

PARAMS = {'p': 2, 'q': 5, 'k': 3, 'y0': 2}
ANSWER = 2
TOL = 1e-6
VARIANTS = [{'q': 1}, {'k': 6, 'y0': 4}, {'p': -2, 'q': 3, 'k': 1, 'y0': -1}]


def solve(p=2, q=5, k=3, y0=2):
    return Fraction(p + q - k, y0)


def check(p=2, q=5, k=3, y0=2):
    f = lambda x: p * x * x / 2 + q * x + (y0 - p / 2 - q)
    g = lambda x: k * x ** 3 / 3 + (y0 - k / 3)
    assert abs(f(1) - y0) < 1e-12 and abs(g(1) - y0) < 1e-12
    h = 1e-6
    return (f(1 + h) / g(1 + h) - f(1 - h) / g(1 - h)) / (2 * h)
