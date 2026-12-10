"""ข้อ 24 — π(9² − 7²) = 32π cm².

The answer is the coefficient of π. ``check`` uses diameters."""

from fractions import Fraction

PARAMS = {'dA': 18, 'dB': 14}
ANSWER = 32
VARIANTS = [{'dB': 10}, {'dA': 20}, {'dA': 12, 'dB': 6}]


def solve(dA=18, dB=14):
    v = Fraction(dA, 2) ** 2 - Fraction(dB, 2) ** 2
    return int(v) if v.denominator == 1 else float(v)


def check(dA=18, dB=14):
    v = (dA * dA - dB * dB) / 4
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
