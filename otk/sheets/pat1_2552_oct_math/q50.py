"""ข้อ 50 — b = (4·37 − 9·14)/(4·23 − 81) = 2 and a = (14 − 18)/4 = −1, so X = 10 gives 19.

``Y`` and ``x`` are the Y row and the 10. ``check`` solves the normal equations."""
from fractions import Fraction

PARAMS = {'Y': (1, 3, 4, 6), 'x': 10}
ANSWER = 19
VARIANTS = [{'x': 0}, {'Y': (2, 4, 6, 6)}, {'Y': (5, 3, 2, 0), 'x': 4}]
X = (1, 2, 3, 3)


def solve(Y, x):
    mx, my = Fraction(sum(X), 4), Fraction(sum(Y), 4)
    b = sum((p - mx) * (q - my) for p, q in zip(X, Y)) / sum((p - mx) ** 2 for p in X)
    return my + b * (x - mx)


def check(Y, x):
    n, sx, sy, sxx, sxy = 4, sum(X), sum(Y), sum(p * p for p in X), sum(p * q for p, q in zip(X, Y))
    d = n * sxx - sx * sx
    return Fraction(sy * sxx - sx * sxy, d) + Fraction(n * sxy - sx * sy, d) * x
