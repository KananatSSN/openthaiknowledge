"""ข้อ 21 — 4 ways to the queen and 3 ways on.

``check`` counts all the ways cell by cell; k is the place of the queen in her row."""
PARAMS = {'k': 4}
ANSWER = 12
VARIANTS = [{'k': 2}]


def solve(k=4):
    return k * (6 - k + 1)


def check(k=4):
    def ways(a, b):
        if a[0] > b[0] or a[1] > b[1]:
            return 0
        return 1 if a == b else ways((a[0], a[1] + 1), b) + ways((a[0] + 1, a[1]), b)
    queen = (1, k - 1)
    return ways((0, 0), queen) * ways(queen, (2, 5))

