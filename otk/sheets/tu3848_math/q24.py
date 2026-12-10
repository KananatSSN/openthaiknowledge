"""ข้อ 24 — a = z + 25 and za = 8; the sum is ½Σ(differences)² + ½(a² + z²) = 12.5 + ½(625 + 16) = 333.

The answer is the value. ``check`` solves for z and adds the squares and products in floats."""

from fractions import Fraction

PARAMS = {'letters': 26, 'prod': 8}
ANSWER = 333
VARIANTS = [{'prod': 10}, {'letters': 10}, {'letters': 5, 'prod': 3}]
TOL = 1e-6


def solve(letters=26, prod=8):
    k = letters - 1
    v = Fraction(k, 2) + Fraction(k * k + 2 * prod, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(letters=26, prod=8):
    import math
    k = letters - 1
    z = (-k + math.sqrt(k * k + 4 * prod)) / 2
    xs = [z + k - i for i in range(letters)]
    v = sum(x * x for x in xs) - sum(a * b for a, b in zip(xs, xs[1:]))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
