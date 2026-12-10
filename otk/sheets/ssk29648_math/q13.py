"""ข้อ 1.13 — a = 2¹² + 2⁸ = 2⁸ · 17 and b = 2¹⁴ + 2¹⁰ = 2¹⁰ · 17, so a/b = 1/4.

The answer is a/b. ``check`` uses the integers."""

from fractions import Fraction

PARAMS = {'a': (16, 3, 256), 'b': (4, 7, 1024)}
ANSWER = 0.25
VARIANTS = [{'a': (16, 3, 4096)}, {'b': (4, 8, 4096)}, {'a': (8, 4, 512)}]
TOL = 1e-12


def solve(a=(16, 3, 256), b=(4, 7, 1024)):
    import math
    la = a[0] ** a[1] + a[2]
    lb = b[0] ** b[1] + b[2]
    g = math.gcd(la, lb)
    return float(Fraction(la // g, lb // g))


def check(a=(16, 3, 256), b=(4, 7, 1024)):
    return (a[0] ** a[1] + a[2]) / (b[0] ** b[1] + b[2])
