"""ข้อ 34 — the marks add to 2,500 and their squares to 125,800: 125,800/50 − 50² = 16.

Room 1 on its own is impossible (53² is more than 50,800/20); only the pooled figures are used.
``check`` keeps the totals as whole numbers."""
from fractions import Fraction as F

PARAMS = {'one': (53, 50800, 20), 'two': (48, 75000, 30)}
ANSWER = '50, 4'
VARIANTS = [{'two': (48, 75450, 30)}, {'one': (53, 51800, 20)}]


def solve(one=(53, 50800, 20), two=(48, 75000, 30)):
    n = one[2] + two[2]
    mean = F(one[0] * one[2] + two[0] * two[2], n)
    return f'{float(mean):g}, {float(F(one[1] + two[1], n) - mean ** 2) ** 0.5:g}'


def check(one=(53, 50800, 20), two=(48, 75000, 30)):
    n = one[2] + two[2]
    total = sum([one[0]] * one[2]) + sum([two[0]] * two[2])
    top = n * (one[1] + two[1]) - total * total         # n² times the variance
    s = next(s for s in range(1, 100) if s * s * n * n == top)
    return f'{total / n:g}, {s}'
