"""ข้อ 5 — The mean age is 6 and the squared deviations sum to 26, so the variance of the group is 26/5 = 5.2.

The five students are the whole group (population variance); the sample variance 6.5 is also an option.
``check`` uses the mean of the squares."""
from fractions import Fraction

PARAMS = {'ages': (5, 6, 10, 3, 6)}
ANSWER = 5.2
VARIANTS = [{'ages': (4, 8, 6, 9, 3)}, {'ages': (7, 7, 10, 12)}, {'ages': (1, 5, 9, 2, 2, 5)}]


def solve(ages=(5, 6, 10, 3, 6)):
    mean = Fraction(sum(ages), len(ages))
    return sum((a - mean) ** 2 for a in ages) / len(ages)


def check(ages=(5, 6, 10, 3, 6)):
    n = len(ages)
    return Fraction(sum(a * a for a in ages), n) - Fraction(sum(ages), n) ** 2
