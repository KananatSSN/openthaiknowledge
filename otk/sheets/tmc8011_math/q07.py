"""ข้อ 7 — X must contain I and 5 and may contain any of T, M, C: 2³ = 8 sets.

``check`` lists the subsets; known is the number of letters given on the left side."""
from itertools import combinations

PARAMS = {'known': 3}
ANSWER = 8
VARIANTS = [{'known': 2}]


def solve(known=3):
    return 2 ** known


def check(known=3):
    whole, part = ('I', 'T', 'M', 'C', '5'), set('TMC'[:known])
    return sum(set(X) | part == set(whole) for n in range(6) for X in combinations(whole, n))
