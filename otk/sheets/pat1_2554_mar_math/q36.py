"""ข้อ 36 — P = (2, −2) = (2A + 3B)/5, so A = (−1, 4) and a + b = 3.

``CP`` is the vector (1, 2). ``check`` tries a and b in halves."""
from fractions import Fraction

PARAMS = {'CP': (1, 2)}
ANSWER = 3
VARIANTS = [{'CP': (0, 0)}, {'CP': (3, 1)}, {'CP': (-1, 4)}]


def solve(CP):
    P = (1 + CP[0], -4 + CP[1])
    return sum(Fraction(5 * p - 3 * b, 2) for p, b in zip(P, (4, -6)))


def check(CP):
    def find(c, b, v):
        return next(Fraction(k, 2) for k in range(-200, 201) if Fraction(k, 2) + Fraction(3, 5) * (b - Fraction(k, 2)) - c == v)
    return find(1, 4, CP[0]) + find(-4, -6, CP[1])
