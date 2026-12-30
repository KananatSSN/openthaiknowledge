"""ข้อ 21 — Natalie has 8/14 left, Elena and Diana one half.

``check`` compares in 28ths; d is the part Natalie drank in 14ths."""
from fractions import Fraction

PARAMS = {'d': 6}
ANSWER = 2
VARIANTS = [{'d': 4}]


def solve(d=6):
    natalie = 1 - Fraction(d, 14)
    return sum(v < natalie for v in (Fraction(9, 14), 1 - Fraction(3, 14), Fraction(1, 2), Fraction(6, 12)))


def check(d=6):
    left = 28 - 2 * d
    others = {'Henry': 2 * 9, 'Owen': 28 - 2 * 3, 'Elena': 28 // 2, 'Diana': 28 * 6 // 12}
    return len([k for k, v in others.items() if v < left])

