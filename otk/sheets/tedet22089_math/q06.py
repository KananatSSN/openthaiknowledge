"""ข้อ 6 — 14 is 70% of 20.

``check`` tries the size of the class; g is the number with glasses."""
PARAMS = {'g': 14}
ANSWER = 20
VARIANTS = [{'g': 21}]


def solve(g=14):
    return g * 100 // 70


def check(g=14):
    return next(n for n in range(1, 999) if 10 * g == 7 * n)

