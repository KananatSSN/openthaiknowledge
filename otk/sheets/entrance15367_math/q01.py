"""ข้อ 1 — 1 < log₂(x² + 2x) ≤ 3, so 2 < x² + 2x ≤ 8: −4, −3, 1 and 2.

``check`` puts whole numbers in the printed inequality."""
from math import log

PARAMS = {'top': 3}                             # the middle base
ANSWER = 4
VARIANTS = [{'top': 4}, {'top': 5}]


def solve(top=3):
    return sum(2 < x * x + 2 * x <= 2 ** top for x in range(-50, 51))


def check(top=3):
    count = 0
    for x in range(-50, 51):
        v = x * x + 2 * x
        if v > 0 and log(v) > 1e-9 and log(log(v) / log(2)) > 1e-9:
            count += log(log(log(v) / log(2)) / log(top)) / log(4) <= 1e-9
    return count
