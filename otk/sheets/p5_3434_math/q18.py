"""ข้อ 18 — after 2/7 on day 1 and 7/10 of the rest on day 2, 3/10 × 5/7 = 3/14 of the book is left, which is 21 + 3 = 24 pages: 112 pages (option 3).

The answer is the length of the book. ``check`` tries lengths."""

from fractions import Fraction

PARAMS = {'f1': (2, 7), 'f2': (7, 10), 'read': 21, 'left': 3}
ANSWER = 112
VARIANTS = [{'read': 15}, {'f1': (3, 7)}, {'f1': (1, 4), 'f2': (2, 3), 'read': 5, 'left': 3}]


def solve(f1=(2, 7), f2=(7, 10), read=21, left=3):
    rest = (1 - Fraction(*f1)) * (1 - Fraction(*f2))
    v = (read + left) / rest
    return int(v) if v.denominator == 1 else float(v)


def check(f1=(2, 7), f2=(7, 10), read=21, left=3):
    for x in range(1, 100000):
        a = x * Fraction(*f1)
        b = (x - a) * Fraction(*f2)
        if a.denominator == 1 and b.denominator == 1 and x - a - b == read + left:
            return x
    return None
