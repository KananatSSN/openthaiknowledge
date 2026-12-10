"""ข้อ 32 — (a + 2)/(b + 2) = 2/3 and (a − 3)/(b − 3) = 1/2 give a = 8, b = 13: a + b = 21.

The answer is a + b. ``check`` tries fractions."""

from fractions import Fraction

PARAMS = {'add': 2, 'r1': (2, 3), 'sub': 3, 'r2': (1, 2)}
ANSWER = 21
VARIANTS = [{'add': 1, 'r1': (9, 14)}, {'sub': 2, 'r2': (6, 11)}, {'sub': 5, 'r2': (3, 8)}]


def solve(add=2, r1=(2, 3), sub=3, r2=(1, 2)):
    (p, q), (s, t) = r1, r2
    # q a - p b = p add - q add ; t a - s b = t sub - s sub
    det = Fraction(-q * s + p * t)
    c1, c2 = (p - q) * add, (t - s) * sub
    a = (c1 * (-s) - (-p) * c2) / det
    b = (q * c2 - t * c1) / det
    v = a + b
    return int(v) if v.denominator == 1 else float(v)


def check(add=2, r1=(2, 3), sub=3, r2=(1, 2)):
    for b in range(1, 2000):
        for a in range(1, 2000):
            if Fraction(a + add, b + add) == Fraction(*r1) and b != sub and Fraction(a - sub, b - sub) == Fraction(*r2):
                return a + b
    return None
