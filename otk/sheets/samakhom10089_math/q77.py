"""ข้อ 77 — The lines 5x − 12y + 32 = 0 and 5x − 12y − 20 = 0 are 4 apart; the circle with centre (6, 3) and radius 2 touches both.

``check`` counts common points with each line; c is the constant of the second line."""
from fractions import Fraction

PARAMS = {'c': -20}
ANSWER = 'x² + y² − 12x − 6y + 41 = 0'
VARIANTS = [{'c': -72}]
OPTIONS = {'x² + y² − 12x − 6y + 29 = 0': (6, 3, 29), 'x² + y² − 12x − 6y + 41 = 0': (6, 3, 41),
           'x² + y² − 4x + 6y − 3 = 0': (2, -3, -3), 'x² + y² − 4x + 6y + 9 = 0': (2, -3, 9)}


def solve(c=-20):
    good = []
    for name, (h, k, f) in OPTIONS.items():
        r2 = h * h + k * k - f
        if all((5 * h - 12 * k + e) ** 2 == 169 * r2 for e in (32, c)):
            good.append(name)
    return ', '.join(good) or 'ไม่มี'


def check(c=-20):
    slope = (Fraction(8, 3) - 1) / 4
    lines = [(slope, Fraction(8, 3)), (Fraction(5, 12), Fraction(c, 12))]
    good = []
    for name, (h, k, f) in OPTIONS.items():
        discs = []
        for m, q in lines:
            # x² + (mx + q)² − 2hx − 2k(mx + q) + f = 0
            A, B, C = 1 + m * m, 2 * m * q - 2 * h - 2 * k * m, q * q - 2 * k * q + f
            discs.append(B * B - 4 * A * C)
        if discs == [0, 0]:
            good.append(name)
    return ', '.join(good) or 'ไม่มี'
