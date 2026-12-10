"""ข้อ 1.4 — legs a with a(2 + √2) = 160 give area a²/2 = 160²/(2(6 + 4√2)) = 6400(3 − 2√2).

The answer is the coefficient c in c(3 − 2√2) for rope length P. ``check`` computes the triangle in floats."""

from fractions import Fraction

PARAMS = {'P': 160}
ANSWER = 6400
VARIANTS = [{'P': 80}, {'P': 40}, {'P': 200}]
TOL = 1e-9


def solve(P=160):
    v = Fraction(P * P, 4)
    return int(v) if v.denominator == 1 else float(v)


def check(P=160):
    import math
    a = P / (2 + math.sqrt(2))
    v = (a * a / 2) / (3 - 2 * math.sqrt(2))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
