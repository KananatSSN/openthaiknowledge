"""ข้อ 18 — Water and glycerine are 125 together, in the ratio 4 : 1, so 100 of water.

``check`` tries the amounts of glycerine; a is the 375."""
PARAMS = {'a': 375}
ANSWER = 100
VARIANTS = [{'a': 300}]


def solve(a=375):
    return a // 3 * 4 // 5


def check(a=375):
    return next(4 * g for g in range(1, 500) if 3 * (4 * g + g) == a)

