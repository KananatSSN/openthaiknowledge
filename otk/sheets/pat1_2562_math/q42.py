"""ข้อ 42 — continuity gives c = 4; 15a + 4b = 41 and 2a + 3b = 3 give a = 3, b = −1. f(3) + f(−1) + f(4) = 28 + 0 + 48 = 76.

``s`` = f′(3) + f(3), ``area`` = ∫₀¹ f. ``check`` searches a and b in sixths, using Simpson's rule and a symmetric
difference (both exact for a quadratic)."""
from fractions import Fraction

PARAMS = {'s': 45, 'area': Fraction(9, 2)}
ANSWER = 76
VARIANTS = [{'s': 23, 'area': Fraction(29, 6)}, {'s': 38, 'area': Fraction(31, 6)}, {'s': -7, 'area': Fraction(25, 6)}]


def value(a, b, x):
    return a * x * x + b * x + 4 if x >= 0 else 4 * x + 4


def solve(s, area):
    p, q = s - 4, 6 * (area - 4)                         # 15a + 4b = p, 2a + 3b = q
    a, b = Fraction(3 * p - 4 * q, 37), Fraction(15 * q - 2 * p, 37)
    return value(a, b, a) + value(a, b, b) + value(a, b, 4)


def check(s, area):
    found = []
    for i in range(-36, 37):
        for j in range(-36, 37):
            a, b = Fraction(i, 6), Fraction(j, 6)
            f = lambda x: value(a, b, x)
            if (f(4) - f(2)) / 2 + f(3) == s and (f(0) + 4 * f(Fraction(1, 2)) + f(1)) / 6 == area:
                found.append(f(a) + f(b) + f(f(0)))
    return found[0] if len(found) == 1 else None
