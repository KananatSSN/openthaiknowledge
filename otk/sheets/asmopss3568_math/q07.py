"""ข้อ 7 — One miss among the first four shots, then a miss: 4·0.1·0.9³·0.1 = 0.02916.

``check`` goes through the rows of shots."""
from itertools import product

PARAMS = {'n': 5}
ANSWER = 29.16
VARIANTS = [{'n': 4}]


def solve(n=5):
    return 1000 * (n - 1) * 0.1 ** 2 * 0.9 ** (n - 2)


def check(n=5):
    total = 0
    for row in product('hm', repeat=n):
        if row[-1] == 'm' and row.count('m') == 2:
            total += 9 ** row.count('h')
    return total * 1000 / 10 ** n
