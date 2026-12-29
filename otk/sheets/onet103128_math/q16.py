"""ข้อ 16 — The middle term is ∛27 = 3, and 3/r + 3 + 3r = 13 gives r + 1/r = 10/3.

``check`` finds the three terms among whole numbers."""
from fractions import Fraction

PARAMS = {'total': 13, 'product': 27}
ANSWER = 10 / 3
VARIANTS = [{'total': 14, 'product': 64}, {'total': 31, 'product': 125}]


def solve(total=13, product=27):
    middle = round(product ** (1 / 3))
    return (total - middle) / middle


def check(total=13, product=27):
    for a in range(1, total):
        for b in range(1, total - a):
            c = total - a - b
            if c > 0 and a * b * c == product and b * b == a * c:
                r = Fraction(b, a)
                return float(r + 1 / r)
    raise ValueError('no whole terms')
