"""ข้อ 5 — A = 25 + 320 ÷ 64 − 70 + 243 = 203 and B = 11.9 ÷ 5.95 = 2: A + B = 205.

The answer is A + B. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'b1': ((15, 2), (22, 5)), 'b2': ((17, 4), (7, 5))}
ANSWER = 205
VARIANTS = [{'b1': ((15, 2), (37, 5))}, {'b2': ((17, 4), (14, 5))}, {'b1': ((1, 2), (1, 2))}]


def solve(b1=((15, 2), (22, 5)), b2=((17, 4), (7, 5))):
    A = 25 + Fraction(320, (2 ** 3) ** 2) - 14 * 5 + 3 ** 5
    B = (Fraction(*b1[0]) + Fraction(*b1[1])) / (Fraction(*b2[0]) * Fraction(*b2[1]))
    v = A + B
    return int(v) if v.denominator == 1 else float(v)


def check(b1=((15, 2), (22, 5)), b2=((17, 4), (7, 5))):
    A = 25 + 320 / 8 / 8 - 70 + 243
    B = (b1[0][0] / b1[0][1] + b1[1][0] / b1[1][1]) / (b2[0][0] / b2[0][1] * b2[1][0] / b2[1][1])
    v = A + B
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
