"""ข้อ 33 — y′ = 1/(x + 1)² = 1/4 at x = 1, so the normal has slope −4: 8x + 2y − 9 = 0.

``check`` takes the slope numerically; a is the x-coordinate of the point."""
from fractions import Fraction
from math import gcd

PARAMS = {'a': 1}
ANSWER = '8x + 2y − 9 = 0'
VARIANTS = [{'a': 2}]


def solve(a=1):
    # (a + 1)³x + (a + 1)y = a(a + 1)³ + a
    p, q, r = (a + 1) ** 3, a + 1, a * (a + 1) ** 3 + a
    g = gcd(p, q, r)
    return f'{p // g}x + {q // g}y − {r // g} = 0'


def check(a=1):
    def f(x):
        return x / (x + 1)
    h = 1e-5
    slope = -1 / Fraction((f(a + h) - f(a - h)) / (2 * h)).limit_denominator(1000)
    y0 = Fraction(a, a + 1)
    # −slope·x + y − (y0 − slope·a) = 0, cleared of fractions
    c = y0 - slope * a
    m = c.denominator
    assert slope.denominator == 1
    return f'{-slope * m}x + {m}y − {c * m} = 0'
