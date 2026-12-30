"""ข้อ 14 — With a − b = 3 and b − c = 5: (c − b) : (c − a) = −5 : −8 = 5 : 8.

The answer is the fraction 5/8; ``check`` puts numbers in; p and q are the 3 and 5."""
from fractions import Fraction

PARAMS = {'p': 3, 'q': 5}
ANSWER = 5 / 8
VARIANTS = [{'p': 3, 'q': 2}]


def solve(p=3, q=5):
    return q / (p + q)


def check(p=3, q=5):
    found = set()
    for c, t in ((0, 1), (7, -2), (-3, 5)):
        b = c + q * t
        a = b + p * t
        found.add(Fraction(c - b, c - a))
    assert len(found) == 1
    return float(found.pop())

