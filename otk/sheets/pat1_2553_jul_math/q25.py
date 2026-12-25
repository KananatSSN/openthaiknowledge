"""ข้อ 25 — 361 is the 181st odd number; 18 rows hold 171, so it is the 10th in row 19.

361 is ``n``. The answer is (place, row). ``check`` writes the rows."""
from math import isqrt

PARAMS = {'n': 361}
ANSWER = (10, 19)
VARIANTS = [{'n': 15}, {'n': 1}, {'n': 2553}]


def solve(n):
    k = (n + 1) // 2
    row = (isqrt(8 * k - 7) + 1) // 2
    return k - row * (row - 1) // 2, row


def check(n):
    first, row = 1, 1
    while True:
        values = range(first, first + 2 * row, 2)
        if n in values:
            return values.index(n) + 1, row
        first, row = first + 2 * row, row + 1
