"""ข้อ 33 — the five ages add to 25 and their squares to 150: mean 5, variance 5.

``check`` builds four ages with these totals."""
from math import sqrt

PARAMS = {'mean': 5.5, 'squares': 141, 'new': 3}
ANSWER = 0.4472135954999579
VARIANTS = [{'new': 8}, {'squares': 131}]


def solve(mean=5.5, squares=141, new=3):
    m = (4 * mean + new) / 5
    return sqrt((squares + new * new) / 5 - m * m) / m


def check(mean=5.5, squares=141, new=3):
    s = sqrt(squares / 4 - mean ** 2)
    ages = [mean - s, mean - s, mean + s, mean + s, new]
    m = sum(ages) / 5
    return sqrt(sum((a - m) ** 2 for a in ages) / 5) / m
