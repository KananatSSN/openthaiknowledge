"""ข้อ 7 — 9(b + 4) + 13b = 366 gives b = 15.

``check`` tries the numbers; s is the 366."""
PARAMS = {'s': 366}
ANSWER = 15
VARIANTS = [{'s': 410}]


def solve(s=366):
    return (s - 36) // 22


def check(s=366):
    return next(b for b in range(100) if 9 * (b + 4) + 13 * b == s)

