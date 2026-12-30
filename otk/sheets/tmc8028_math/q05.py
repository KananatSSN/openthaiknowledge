"""ข้อ 5 — With 1 as a side the others would have to be equal; 2, 3, 4 is the smallest triangle: 9.

``check`` goes up with the perimeter; low is the smallest side allowed."""
from itertools import combinations

PARAMS = {'low': 1}
ANSWER = 9
VARIANTS = [{'low': 3}]


def solve(low=1):
    a = max(low, 2)
    return 3 * a + 3


def check(low=1):
    p = 3
    while not any(sum(c) == p and c[0] + c[1] > c[2] for c in combinations(range(low, p), 3)):
        p += 1
    return p

