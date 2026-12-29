"""ข้อ 35 — C(27, 27) + … + C(50, 27) = C(51, 28).

``check`` builds the powers of 1 + u and compares the sum with the options."""
from math import comb

PARAMS = {'power': 54}
ANSWER = '4'
VARIANTS = [{'power': 52}]


def solve(power=54):
    k = power // 2 + 1
    return ', '.join(str(i) for i, o in enumerate(((50, 27), (50, 28), (51, 27), (51, 28)), 1) if o == (51, k))


def check(power=54):
    row, total = [1], 0
    for _ in range(51):
        total += row[power // 2] if power // 2 < len(row) else 0
        row = [1] + [a + b for a, b in zip(row, row[1:])] + [1]
    return ', '.join(str(i) for i, (n, r) in enumerate(((50, 27), (50, 28), (51, 27), (51, 28)), 1) if comb(n, r) == total)
