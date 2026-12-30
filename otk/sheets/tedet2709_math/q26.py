"""ข้อ 26 — Three of the six turns go to A.

``check`` builds the towers cube by cube; h is the height of the towers."""
from math import comb

PARAMS = {'h': 3}
ANSWER = 20
VARIANTS = [{'h': 2}]


def solve(h=3):
    return comb(2 * h, h)


def check(h=3):
    ways = {(0, 0): 1}
    for _ in range(2 * h):
        new = {}
        for (a, b), n in ways.items():
            for p in ((a + 1, b), (a, b + 1)):
                if max(p) <= h:
                    new[p] = new.get(p, 0) + n
        ways = new
    return ways[h, h]

