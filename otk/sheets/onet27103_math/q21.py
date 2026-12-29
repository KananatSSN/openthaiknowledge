"""ข้อ 21 — (125/8)^(2/3) − √(1/16) = 25/4 − 1/4 = 6.

``check`` finds the exact cube root."""
from fractions import Fraction

PARAMS = {'num': 8, 'den': 125, 'inside': (2, 32)}
ANSWER = 6
VARIANTS = [{'den': 27}, {'inside': (2, 8)}, {'num': 27, 'den': 1000, 'inside': (4, 36)}]


def solve(num=8, den=125, inside=(2, 32)):
    return (num / den) ** (-2 / 3) - (inside[0] / inside[1]) ** 0.5


def check(num=8, den=125, inside=(2, 32)):
    p, q = (next(k for k in range(1, 50) if k ** 3 == v) for v in (num, den))
    f = Fraction(*inside)
    root = next(Fraction(a, b) for a in range(1, 20) for b in range(1, 20) if Fraction(a, b) ** 2 == f)
    return Fraction(q, p) ** 2 - root
