"""ข้อ 14 — 3 ใบ + 4 ดอก = 43 and 5 ใบ + 2 ดอก = 46 give ใบ = 7, ดอก = 5.5, so 1 ใบ + 6 ดอก = 40 ผล.

The answer is the value. ``check`` searches halves."""

from fractions import Fraction

PARAMS = {'e1': (3, 4, 43), 'e2': (5, 2, 46), 'ask': (1, 6)}
ANSWER = 40
VARIANTS = [{'ask': (2, 2)}, {'e1': (3, 4, 38), 'e2': (5, 2, 40)}, {'e1': (3, 4, 40), 'e2': (5, 2, 48), 'ask': (1, 1)}]


def solve(e1=(3, 4, 43), e2=(5, 2, 46), ask=(1, 6)):
    det = e1[0] * e2[1] - e1[1] * e2[0]
    x = Fraction(e1[2] * e2[1] - e1[1] * e2[2], det)
    y = Fraction(e1[0] * e2[2] - e1[2] * e2[0], det)
    v = ask[0] * x + ask[1] * y
    return int(v) if v.denominator == 1 else float(v)


def check(e1=(3, 4, 43), e2=(5, 2, 46), ask=(1, 6)):
    for i in range(0, 400):
        for j in range(0, 400):
            x, y = Fraction(i, 4), Fraction(j, 4)
            if e1[0] * x + e1[1] * y == e1[2] and e2[0] * x + e2[1] * y == e2[2]:
                v = ask[0] * x + ask[1] * y
                return int(v) if v.denominator == 1 else float(v)
    return None
