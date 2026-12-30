"""ข้อ 1 — Two segments and three rays.

``check`` takes the lines away; a lists the numbers of arrows."""
PARAMS = {'a': (0, 1, 2, 2, 2, 1, 0, 2, 1)}
ANSWER = 5
VARIANTS = [{'a': (0, 1, 2, 2, 2, 1, 2, 2, 1)}]


def solve(a=(0, 1, 2, 2, 2, 1, 0, 2, 1)):
    return a.count(0) + a.count(1)


def check(a=(0, 1, 2, 2, 2, 1, 0, 2, 1)):
    return len(a) - sum(x == 2 for x in a)

