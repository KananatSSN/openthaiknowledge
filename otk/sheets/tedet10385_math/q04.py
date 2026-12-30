"""ข้อ 4 — 0.1222… = 11/90; −50/33 = −1.515151…; 5/333 = 0.015015…. The answer is the option number.

``check`` works with exact fractions; d is the 99 of A and b the length 3 of the period printed in B (0 stands for the period 51)."""
from fractions import Fraction

PARAMS = {'d': 99, 'b': 3}
ANSWER = 3
VARIANTS = [{'d': 99, 'b': 0}]


def solve(d=99, b=3):
    a = Fraction(12 - 1, 90) == Fraction(11, d)
    b_ok = b == 0
    c = (0, 1, 5)[(35 - 1) % 3] == 1
    return {(True, False, False): 1, (False, True, False): 2, (False, False, True): 3, (True, True, False): 4, (False, True, True): 5}[a, b_ok, c]


def check(d=99, b=3):
    a = Fraction(1, 10) + Fraction(2, 90) == Fraction(11, d)
    printed = 1 + Fraction(515, 999) if b else 1 + Fraction(51, 99)
    b_ok = printed == Fraction(50, 33)
    c = 10 ** 35 * 5 // 333 % 10 == 1
    text = ''.join(k for k, ok in zip('ABC', (a, b_ok, c)) if ok)
    return ('A', 'B', 'C', 'AB', 'BC').index(text) + 1

