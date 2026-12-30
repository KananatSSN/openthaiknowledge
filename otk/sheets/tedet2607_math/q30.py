"""ข้อ 30 — AF = FM and AG = 4GM: 5 : 3 : 2.

``check`` intersects the lines with coordinates; n is the number of equal parts of AC."""
from fractions import Fraction
from math import gcd, lcm

PARAMS = {'n': 3}
ANSWER = 17
VARIANTS = [{'n': 4}]


def solve(n=3):
    # the point at the fraction t of AC gives AX/XM = 2t/(1 - t)
    f, g = (Fraction(2 * k, n - k) for k in (1, n - 1))
    f, g = f / (1 + f), g / (1 + g)
    parts = (f, g - f, 1 - g)
    m = lcm(*(p.denominator for p in parts))
    a, b, c = (int(p * m) for p in parts)
    k = gcd(a, b, c)
    return (a + 2 * b + 3 * c) // k


def check(n=3):
    def cut(t):                             # A = (0, 1), B = (0, 0), C = (1, 0); X on AM and on the line from B
        d = (t, 1 - t)
        return Fraction(d[0]) / (Fraction(d[1]) / 2 + d[0])
    f, g = cut(Fraction(1, n)), cut(Fraction(n - 1, n))
    small = next(k for k in range(1, 1000) if (k * f).denominator == (k * g).denominator == 1)
    a, b, c = small * f, small * (g - f), small * (1 - g)
    return a + 2 * b + 3 * c
