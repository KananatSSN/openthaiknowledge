"""ข้อ 17 — the three are one block with 2 orders, and 6 things in a row: 2·6! = 1440.

``n`` is the 8. ``check`` lists the rows."""
from itertools import permutations
from math import factorial

PARAMS = {'n': 8}
ANSWER = 1440
VARIANTS = [{'n': 3}, {'n': 5}, {'n': 6}]


def solve(n):
    return 2 * factorial(n - 2)


def check(n):
    count = 0
    for r in permutations(range(n)):                      # 0 sits between 1 and 2
        k = r.index(0)
        count += 0 < k < n - 1 and r[k - 1] + r[k + 1] == 3 and r[k - 1] * r[k + 1] == 2
    return count
