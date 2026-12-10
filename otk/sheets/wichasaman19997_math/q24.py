"""ข้อ 24 — 15.87% below 30 means 0.3413 between, z = −1; 11.51% above 41 means 0.3849, z = 1.2. So 30 = μ − σ
and 41 = μ + 1.2σ: σ = 5 and μ = 35.

The answer is μ. ``solve`` reads z from the table and solves for σ first; ``check`` writes μ as the
z-weighted mean of the two cut-offs."""

from fractions import Fraction

TABLE = {Fraction(29, 100): Fraction(1141, 10000), Fraction(41, 100): Fraction(1591, 10000),
         Fraction(1): Fraction(3413, 10000), Fraction(6, 5): Fraction(3849, 10000)}
PARAMS = {'x1': 30, 'p1': Fraction(1587, 10000), 'x2': 41, 'p2': Fraction(1151, 10000)}
ANSWER = 35
VARIANTS = [{'x2': 47}, {'p1': Fraction(3859, 10000), 'x1': 32},
            {'x1': 50, 'p1': Fraction(3409, 10000), 'x2': 60, 'p2': Fraction(1587, 10000)}]


def _z(p):                                          # tail p beyond z
    return next(z for z, area in TABLE.items() if area == Fraction(1, 2) - p)


def solve(x1=30, p1=Fraction(1587, 10000), x2=41, p2=Fraction(1151, 10000)):
    z1, z2 = _z(p1), _z(p2)                         # x1 = μ − z1σ, x2 = μ + z2σ
    sigma = (x2 - x1) / (z1 + z2)
    return x1 + z1 * sigma


def check(x1=30, p1=Fraction(1587, 10000), x2=41, p2=Fraction(1151, 10000)):
    inv = {area: z for z, area in TABLE.items()}
    z1, z2 = inv[Fraction(1, 2) - p1], inv[Fraction(1, 2) - p2]
    return (z2 * x1 + z1 * x2) / (z1 + z2)
