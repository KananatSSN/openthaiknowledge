"""ข้อ 9 — 85 bottles.

``check`` adds large and small pictures; p is the price of a bottle."""
PARAMS = {'p': 2}
ANSWER = 170
VARIANTS = [{'p': 3}]


def solve(p=2):
    return p * (24 + 19 + 15 + 27)


def check(p=2):
    return 10 * p * (2 + 1 + 1 + 2) + p * (4 + 9 + 5 + 7)

