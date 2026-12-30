"""ข้อ 14 — All positive gives S = 6; two negative numbers give four terms −1 and two terms 1, S = −2: the sum is 4.

``check`` evaluates S for many triples; p is the product abc."""
from fractions import Fraction

PARAMS = {'p': 1}
ANSWER = 4
VARIANTS = [{'p': -1}]


def solve(p=1):
    # a|bc| has the size 1 and the sign of a, and so on
    values = set()
    for s in ((1, 1, 1), (-1, -1, 1), (-1, 1, 1), (-1, -1, -1)):
        if s[0] * s[1] * s[2] == p:
            values.add(sum(s) + s[0] * s[1] + s[1] * s[2] + s[2] * s[0])
    return sum(values)


def check(p=1):
    values = set()
    for i in (-3, -2, -1, 1, 2, 3):
        for j in (-3, -2, -1, 1, 2, 3):
            a, b = Fraction(i), Fraction(j, 2)
            c = p / (a * b)
            values.add(a * abs(b * c) + b * abs(c * a) + c * abs(a * b) + a * b * abs(c) + b * c * abs(a) + c * a * abs(b))
    return int(sum(values))
