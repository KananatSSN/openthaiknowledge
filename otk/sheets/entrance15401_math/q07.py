"""ข้อ 7 — If √|a| were rational, |a| would be too. 2/4 is not even; 0x + 1 = 0 has no root; complex numbers have no order;
z² − 3z + 4 = 0 has no real root but two complex ones.

``check`` tests each statement on numbers."""
from fractions import Fraction as F
from math import isqrt

PARAMS = {'c': 4}                               # z² − 3z + c = 0 in statement 5
ANSWER = '1'
VARIANTS = [{'c': 2}]


def solve(c=4):
    return '1' if 9 - 4 * c < 0 else '1, 5'


def check(c=4):
    one = all(F(p, q) ** 2 == F(p * p, q * q) for p in range(1, 20) for q in range(1, 20))      # a rational root has a rational square
    evens = [2 * n for n in range(-5, 6)]
    two = all(F(a, b) % 2 == 0 for a in evens for b in evens if b)
    three = all(sum(a * x + b == 0 for x in range(-6, 7)) == 1 for a in (0, 1) for b in (0, 1))
    try:
        four = complex(1, 1) < complex(2, 2)
    except TypeError:
        four = False
    d = 9 - 4 * c
    five = d >= 0 and isqrt(d) ** 2 == d
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four, five), 1) if v)
