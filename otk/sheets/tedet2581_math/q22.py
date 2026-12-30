"""ข้อ 22 — The three pupils with 8 hours of sleep use the telephone 4, 3 and 2 hours. The answer is the option number.

``check`` tests the statements; h is the mean stated in the fourth one."""
from statistics import correlation, mean

PARAMS = {'h': 3}
ANSWER = 4
VARIANTS = [{'h': 2}]


def solve(h=3):
    return 4 if h == 3 else None


def check(h=3):
    p = ((4.5, 5), (4.5, 4), (5, 4.5), (5, 3), (5.5, 4), (5.5, 2.5), (6, 3.5), (6.5, 4), (6.5, 3), (6.5, 2.5),
         (7, 3), (7, 2), (7.5, 2.5), (7.5, 1.5), (8, 4), (8, 3), (8, 2), (8.5, 2), (8.5, 1), (9, 1))
    said = (sum(y > 4 for x, y in p) == 6, sum(x >= 8 for x, y in p) >= len(p) / 2, mean(x for x, y in p if y < 2) == 8.5,
            mean(y for x, y in p if x == 8) == h, correlation(*zip(*p)) > 0)
    return said.index(True) + 1 if said.count(True) == 1 else None

