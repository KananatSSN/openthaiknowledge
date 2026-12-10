"""ข้อ 11 — circumference 88 gives R = 14; the ring is (22/7)(196 − 49) = 462 cm².

The answer is the ring's area with π = 22/7. ``check`` searches R."""

from fractions import Fraction

PARAMS = {'circ': 88, 'd': 14}
ANSWER = 462
VARIANTS = [{'circ': 132}, {'d': 7}, {'circ': 44, 'd': 10}]


def solve(circ=88, d=14):
    R = Fraction(circ, 2) * 7 / 22
    v = Fraction(22, 7) * (R * R - Fraction(d, 2) ** 2)
    return int(v) if v.denominator == 1 else float(v)


def check(circ=88, d=14):
    R = next(Fraction(k, 2) for k in range(1, 10 ** 4) if 2 * Fraction(22, 7) * Fraction(k, 2) == circ)
    v = Fraction(22, 7) * R * R - Fraction(22, 7) * Fraction(d * d, 4)
    return int(v) if v.denominator == 1 else float(v)
