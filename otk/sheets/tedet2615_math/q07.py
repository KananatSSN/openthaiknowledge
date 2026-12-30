"""ข้อ 7 — Eight fours are 32, but there are 24 mangoes. The answer is the option number.

``check`` adds up each way; o lists the number and how often it is taken."""
PARAMS = {'o': ((8, 3), (8, 3), (4, 8), (4, 6), (6, 4))}
ANSWER = 3
VARIANTS = [{'o': ((8, 3), (8, 3), (4, 6), (4, 6), (6, 5))}]


def solve(o=((8, 3), (8, 3), (4, 8), (4, 6), (6, 4))):
    return next(k for k, (a, n) in enumerate(o, 1) if a * n != 3 * 8)


def check(o=((8, 3), (8, 3), (4, 8), (4, 6), (6, 4))):
    totals = [sum([a] * n) for a, n in o]
    mangoes = len([(r, c) for r in range(3) for c in range(8)])
    return [t == mangoes for t in totals].index(False) + 1

