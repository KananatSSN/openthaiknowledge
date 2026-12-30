"""ข้อ 26 — The digits miss 99 · 9 = 891 by 3; the last digit is 8 (4851 ways to place the other 2) or 6 (1 way): 4852.

``check`` counts with a table over the digits; s is the sum of the digits."""
from math import comb

PARAMS = {'s': 888}
ANSWER = 4852
VARIANTS = [{'s': 887}]


def solve(s=888):
    miss = 891 - s
    # stars and bars over the 98 other places
    return sum(comb(miss - last + 97, 97) for last in range(1, miss + 1, 2))


def check(s=888):
    ways = {0: 1}
    for place in range(99):
        new = {}
        digits = range(1, 10) if place == 0 else range(0, 10, 2) if place == 98 else range(10)
        for total, w in ways.items():
            for d in digits:
                # what is left must still be reachable
                if total + d + 9 * (98 - place) >= s and total + d <= s:
                    new[total + d] = new.get(total + d, 0) + w
        ways = new
    return ways[s]
