"""ข้อ 12 — the quotients are 7, 7, 70 and 7000: 49 ÷ 0.007 is largest (option 4).

The answer is the option. Numbers are given in thousandths. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'pairs': ((6300, 900), (210, 30), (280, 4), (49000, 7))}
ANSWER = 4
VARIANTS = [{'pairs': ((6300, 900), (280, 4))}, {'pairs': ((1000, 3), (2000, 7))}, {'pairs': ((50, 5), (40, 2), (10, 1))}]


def solve(pairs=((6300, 900), (210, 30), (280, 4), (49000, 7))):
    q = [Fraction(a, b) for a, b in pairs]
    return q.index(max(q)) + 1


def check(pairs=((6300, 900), (210, 30), (280, 4), (49000, 7))):
    q = [a / 1000 / (b / 1000) for a, b in pairs]
    return max(range(len(q)), key=lambda i: q[i]) + 1
