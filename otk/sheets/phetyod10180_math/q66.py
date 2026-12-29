"""ข้อ 66 — h(x) = 2 · x/4 = x/2, so h¹⁰⁰(x) = x/2¹⁰⁰.

``check`` applies h step by step."""
from fractions import Fraction

PARAMS = {'n': 100}
ANSWER = 'x/2¹⁰⁰'
VARIANTS = [{'n': 50}]
UP = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')


def solve(n=100):
    return 'x/2' + str(n).translate(UP)


def check(n=100):
    x = Fraction(3)
    for _ in range(n):
        x = 2 * (x / 4)
    ratio = int(3 / x)
    assert ratio == 1 << (ratio.bit_length() - 1)
    return 'x/2' + str(ratio.bit_length() - 1).translate(UP)
