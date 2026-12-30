"""ข้อ 22 — 0.30T + 6 = 0.24(T + 100) gives T = 300.

``check`` tries the number of students; e is the 6 new footballers."""
from fractions import Fraction

PARAMS = {'e': 6}
ANSWER = 136
VARIANTS = [{'e': 12}]


def solve(e=6):
    T = (24 - e) / Fraction(6, 100)
    return (T + 100) * Fraction(34, 100)


def check(e=6):
    for T in range(1, 5000):
        if 30 * T + 100 * e == 24 * (T + 100):
            return Fraction(34 * (T + 100), 100)
    return None

