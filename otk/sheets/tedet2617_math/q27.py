"""ข้อ 27 — 22 cards for A, C and D, so 6, 8 and 8.

``check`` tries the numbers; t is the 51."""
PARAMS = {'t': 51}
ANSWER = 6
VARIANTS = [{'t': 57}]


def solve(t=51):
    return (t - 17 - 12 - 4) // 3


def check(t=51):
    return next(c for c in range(t) if (c + 2) + 17 + c + (c + 2) + 12 == t)

