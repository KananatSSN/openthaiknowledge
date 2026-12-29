"""ข้อ 21 — The medians are 20, 21.5, 22, 21 and 23, so data set 5 has the largest.

``check`` uses the statistics module."""
import statistics

SETS = ((1, 5, 12, 16, 18, 20, 22, 30, 33, 35, 40), (1, 5, 12, 16, 18, 20, 23, 25, 28, 33, 35, 40),
        (1, 5, 12, 16, 18, 20, 22, 23, 25, 28, 33, 35, 40), (1, 3, 5, 12, 16, 18, 20, 22, 23, 25, 28, 33, 35, 40),
        (1, 3, 5, 12, 16, 18, 20, 23, 23, 25, 28, 30, 33, 35, 40))
PARAMS = {'sets': SETS}
ANSWER = 5
VARIANTS = [{'sets': SETS[:4]}, {'sets': SETS[:2]}, {'sets': (SETS[4], SETS[0], SETS[3])}]


def solve(sets=SETS):
    medians = [(s[(len(s) - 1) // 2] + s[len(s) // 2]) / 2 for s in sets]
    return medians.index(max(medians)) + 1


def check(sets=SETS):
    order = sorted(range(len(sets)), key=lambda i: statistics.median(sets[i]))
    return order[-1] + 1
