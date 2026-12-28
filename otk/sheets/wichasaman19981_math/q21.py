"""ข้อ 21 — Each group of six plays C(6, 2) = 15 matches, so four groups play 60.

``check`` lists the pairs of players from the same group."""
import math
from itertools import combinations

PARAMS = {'groups': 4, 'size': 6}
ANSWER = 60
VARIANTS = [{'groups': 8}, {'size': 5}, {'groups': 3, 'size': 7}]


def solve(groups=4, size=6):
    return groups * math.comb(size, 2)


def check(groups=4, size=6):
    players = [(g, i) for g in range(groups) for i in range(size)]
    return sum(a[0] == b[0] for a, b in combinations(players, 2))
