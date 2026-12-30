"""ข้อ 8 — 7:47. The answer is the option number.

``check`` adds the way to the options; o lists the times."""
PARAMS = {'o': [(8, 13), (8, 47), (8, 28), (7, 13), (7, 47)]}
ANSWER = 5
VARIANTS = [{'o': [(8, 47), (8, 28), (7, 13), (7, 47), (8, 13)]}]


def solve(o=[(8, 13), (8, 47), (8, 28), (7, 13), (7, 47)]):
    return [tuple(x) for x in o].index(divmod(9 * 60 + 15 - 88, 60)) + 1


def check(o=[(8, 13), (8, 47), (8, 28), (7, 13), (7, 47)]):
    return next(k for k, (h, m) in enumerate(o, 1) if (h + 1 + (m + 28) // 60, (m + 28) % 60) == (9, 15))

