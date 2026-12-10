"""ข้อ 23 — week 1 averages 65/5 = 13 late, week 4 50/5 = 10: 3 fewer.

The answer is the drop in the mean. ``check`` averages each day list."""

from fractions import Fraction

PARAMS = {'w1': (15, 10, 12, 13, 15), 'w4': (10, 8, 12, 7, 13)}
ANSWER = 3
VARIANTS = [{'w4': (10, 10, 10, 10, 10)}, {'w1': (20, 20, 20, 20, 20)}, {'w4': (5, 5, 5, 5, 5)}]


def solve(w1=(15, 10, 12, 13, 15), w4=(10, 8, 12, 7, 13)):
    v = Fraction(sum(w1) - sum(w4), 5)
    return int(v) if v.denominator == 1 else float(v)


def check(w1=(15, 10, 12, 13, 15), w4=(10, 8, 12, 7, 13)):
    v = sum(w1) / len(w1) - sum(w4) / len(w4)
    return int(v) if v == int(v) else v
