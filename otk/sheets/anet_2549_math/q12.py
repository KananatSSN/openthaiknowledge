"""ข้อ 12 — 0 < log₃(x + 1) < 2 gives 0 < x < 8: 7 whole numbers.

``b`` is the 3 and −``e`` the −1. ``check`` tests whole numbers in the printed inequality."""
import math

PARAMS = {'b': 3, 'e': 1}
ANSWER = 7
VARIANTS = [{'b': 2}, {'b': 4}, {'b': 2, 'e': 3}]


def solve(b, e):
    return b ** 2 ** e - 2


def check(b, e):
    count = 0
    for x in range(1, 1000):                              # x ≤ 0 has no inner logarithm above 0
        count += math.log(math.log(x + 1) / math.log(b)) / math.log(0.5) > -e + 1e-9
    return count
