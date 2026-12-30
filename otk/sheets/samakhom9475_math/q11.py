"""ข้อ 11 — All four bad bulbs with the first man: C(20, 6); with the second: C(20, 10).

``check`` counts the choices by a table over the bulbs; first is the number the first man takes."""
from math import comb

PARAMS = {'first': 10}
ANSWER = comb(20, 6) + comb(20, 10)
VARIANTS = [{'first': 8}]


def solve(first=10):
    return comb(20, first - 4) + comb(20, first)


def check(first=10):
    # state: (taken by the first man, bad ones among them)
    ways = {(0, 0): 1}
    for k in range(24):
        new = dict(ways)
        for (t, b), w in ways.items():
            key = (t + 1, b + (k < 4))
            new[key] = new.get(key, 0) + w
        ways = new
    return ways[(first, 0)] + ways[(first, 4)]
