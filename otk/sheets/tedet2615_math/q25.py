"""ข้อ 25 — 300, 210, 201, 120, 111 and 102.

``check`` lists the numbers of each kind of card; c lists the cards."""
from itertools import combinations

PARAMS = {'c': (100, 100, 100, 10, 10, 1, 1, 1)}
ANSWER = 6
VARIANTS = [{'c': (100, 100, 100, 10, 1, 1, 1, 1)}]


def solve(c=(100, 100, 100, 10, 10, 1, 1, 1)):
    return len({sum(t) for t in combinations(c, 3) if sum(t) > 100})


def check(c=(100, 100, 100, 10, 10, 1, 1, 1)):
    return sum(a >= 1 and a <= c.count(100) and b <= c.count(10) and 0 <= 3 - a - b <= c.count(1) and 100 * a + 10 * b + 3 - a - b > 100 for a in range(4) for b in range(4))

