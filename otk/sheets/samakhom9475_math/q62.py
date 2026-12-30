"""ข้อ 62 — The mean becomes 51 and the variance stays 994/6 = 165.67: the difference is 114.67.

``check`` adds the years to every age; y is the number of years."""
from statistics import pvariance

PARAMS = {'y': 8}
ANSWER = 344 / 3
VARIANTS = [{'y': 20}]


def solve(y=8):
    return abs(994 / 6 - 43 - y)


def check(y=8):
    ages = [a + y for a in (62, 60, 37, 35, 33, 31)]
    return abs(pvariance(ages) - sum(ages) / 6)
