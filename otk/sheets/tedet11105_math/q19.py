"""ข้อ 19 — 17 pupils came on two days.

``check`` tries the numbers; t is the number for all three days."""
PARAMS = {'t': 7}
ANSWER = 26
VARIANTS = [{'t': 9}]


def solve(t=7):
    two = 27 + 32 + 22 - 50 - 2 * t
    return 50 - two - t


def check(t=7):
    return next(x for x in range(51) for y in range(51) if x + y + t == 50 and x + 2 * y + 3 * t == 27 + 32 + 22)

