"""ข้อ 126 — C(12, 6) ways to pick the months with 2 people, then 30!/((2!)⁶(3!)⁶) ways to place the friends.

``check`` multiplies the choices month by month; months is the number of months of each kind."""
from math import comb, factorial

PARAMS = {'months': 6}
ANSWER = factorial(30) // (2 ** 6 * 6 ** 6) * comb(12, 6)
VARIANTS = [{'months': 2}]


def solve(months=6):
    return factorial(5 * months) // (2 ** months * 6 ** months) * comb(2 * months, months)


def check(months=6):
    # state: people left and months of each kind left
    ways = {(5 * months, months, months): 1}
    for _ in range(2 * months):
        new = {}
        for (n, two, three), w in ways.items():
            if two:
                key = (n - 2, two - 1, three)
                new[key] = new.get(key, 0) + w * comb(n, 2)
            if three:
                key = (n - 3, two, three - 1)
                new[key] = new.get(key, 0) + w * comb(n, 3)
        ways = new
    return ways[(0, 0, 0)]
