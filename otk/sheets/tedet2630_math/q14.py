"""ข้อ 14 — 809 − 7 · 2.

``check`` writes the codes month by month; n is the month 8."""
PARAMS = {'n': 8}
ANSWER = 795
VARIANTS = [{'n': 11}]


def solve(n=8):
    return 809 - 2 * (n - 1)


def check(n=8):
    code = 809
    for _ in range(n - 1):
        code -= 2
    return code

