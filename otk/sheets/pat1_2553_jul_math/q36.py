"""ข้อ 36 — the profit is −x³ + 450x² − 60000x − 10000, negative for every x ≥ 0 and largest at x = 0. The key prints "(0)".

The figures are faulty: the 200 that was probably meant is only a local maximum (−2,010,000). The cost per piece 60200 is ``cost``.
``check`` tries every number of dolls."""
import math

PARAMS = {'cost': 60200}
ANSWER = 0
VARIANTS = [{'cost': 30200}, {'cost': 200}, {'cost': 48200}]


def solve(cost):
    profit = lambda x: -x ** 3 + 450 * x * x - (cost - 200) * x - 10000
    d = 22500 - (cost - 200) / 3                          # x = 150 ± √d
    tries = {0}
    if d >= 0:
        top = 150 + math.sqrt(d)
        tries |= {math.floor(top), math.ceil(top)}
    return max(sorted(tries), key=profit)


def check(cost):
    return max(range(2000), key=lambda x: 200 * x - (x ** 3 - 450 * x * x + cost * x + 10000))
