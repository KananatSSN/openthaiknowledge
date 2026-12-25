"""ข้อ 22 — adding equations: −2y = 2, x − 2z = −5, x + z = 4: (1, −1, 3), and 1 − 2 + 1 = 0.

``rhs`` are the right sides. ``check`` tries whole numbers."""
from fractions import Fraction

PARAMS = {'rhs': (1, 7, -5)}
ANSWER = 0
VARIANTS = [{'rhs': (-1, -1, -1)}, {'rhs': (3, 8, -6)}, {'rhs': (-5, -2, -2)}]


def solve(rhs):
    p, q, r = rhs
    y = Fraction(-(q + r), 2)
    z = (q + 3 * y - (p + r + y)) / 3
    x = q + 3 * y - z
    return 1 / x + 2 / y + 3 / z


def check(rhs):
    R = range(-9, 10)
    out = [Fraction(1, x) + Fraction(2, y) + Fraction(3, z) for x in R for y in R for z in R if x * y * z
           and (2 * x - 2 * y - z, x - 3 * y + z, -x + y - z) == tuple(rhs)]
    return out[0] if len(out) == 1 else None
