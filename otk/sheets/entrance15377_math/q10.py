"""ข้อ 10 — with u = √x: u² − u = 2 at u = 2 and 6 at u = 3, so x runs from 4 to 9.

``check`` halves for both ends."""
from math import sqrt

PARAMS = {'low': 2, 'high': 6}
ANSWER = 13
VARIANTS = [{'high': 12}, {'low': 6, 'high': 20}]


def solve(low=2, high=6):
    return sum(((1 + sqrt(1 + 4 * v)) / 2) ** 2 for v in (low, high))


def check(low=2, high=6):
    total = 0
    for v in (low, high):
        a, b = 1.0, 1000.0              # x − √x rises from x = 1 on
        for _ in range(100):
            x = (a + b) / 2
            a, b = (x, b) if x - sqrt(x) < v else (a, x)
        total += a
    return round(total, 9)
