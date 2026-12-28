"""ข้อ 19 — The squared deviations from 3 add to 18, 16, 12, 6 and 2, so set 1 varies most.

``check`` compares sums of squared differences over all pairs, which are n times as large."""
from itertools import combinations

PARAMS = {'sets': ((1, 1, 2, 4, 5, 5), (1, 1, 3, 3, 5, 5), (1, 2, 2, 4, 4, 5),
                   (2, 2, 2, 4, 4, 4), (2, 3, 3, 3, 3, 4))}
ANSWER = 'ข้อมูลชุดที่ 1'
VARIANTS = [{'sets': ((2, 3, 4), (1, 3, 5), (3, 3, 3))}, {'sets': ((0, 6, 6), (4, 4, 4), (1, 1, 10))},
            {'sets': ((1, 9), (2, 8), (0, 10))}]


def solve(sets=PARAMS['sets']):
    spread = [sum(x * x for x in s) / len(s) - (sum(s) / len(s)) ** 2 for s in sets]
    return f'ข้อมูลชุดที่ {spread.index(max(spread)) + 1}'


def check(sets=PARAMS['sets']):
    spread = [sum((a - b) ** 2 for a, b in combinations(s, 2)) / len(s) ** 2 for s in sets]
    return f'ข้อมูลชุดที่ {max(range(len(sets)), key=lambda i: spread[i]) + 1}'
