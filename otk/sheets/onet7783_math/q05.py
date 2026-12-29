"""ข้อ 5 — (16 · 4a³b²)^(1/3) = 4ab^(2/3), and dividing by b^(−4/3) gives 4ab².

The answer is (number, power of a, power of b). ``check`` compares values at three points."""
import math
from fractions import Fraction

PARAMS = {'out': 16, 'inside': 16, 'pa': 6, 'pb': 4}
ANSWER = (4, 1, 2)
VARIANTS = [{'out': 2}, {'pa': 12}, {'out': 54, 'pb': 10}]


def solve(out=16, inside=16, pa=6, pb=4):
    number = round((out * math.sqrt(inside)) ** (1 / 3), 9)
    return number, Fraction(pa, 6), Fraction(pb, 6) + Fraction(4, 3)


def check(out=16, inside=16, pa=6, pb=4):
    def value(a, b):
        return (out * math.sqrt(inside * a ** pa * b ** pb)) ** (1 / 3) / (a ** 0 / b) ** (4 / 3)
    one = value(1, 1)
    return round(one, 9), round(math.log(value(3, 1) / one, 3), 9), round(math.log(value(1, 5) / one, 5), 9)
