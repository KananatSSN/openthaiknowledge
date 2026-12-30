"""ข้อ 1 — They meet every lcm(4, 5, 6) = 60 days: 30 more days of January and 28 of February, so on 2 March. The answer is the pair (day, month).

``check`` goes on day by day; every is how often they come."""
from math import lcm

PARAMS = {'every': (4, 5, 6)}
ANSWER = (2, 3)
VARIANTS = [{'every': (4, 6, 9)}]


def solve(every=(4, 5, 6)):
    d, m = 1 + lcm(*every), 1
    for days in (31, 28, 31, 30):
        if d > days:
            d, m = d - days, m + 1
        else:
            break
    return (d, m)


def check(every=(4, 5, 6)):
    d, m, k = 1, 1, 0
    while True:
        k, d = k + 1, d + 1
        if d > (31, 28, 31, 30, 31)[m - 1]:
            d, m = 1, m + 1
        if all(k % e == 0 for e in every):
            return (d, m)

