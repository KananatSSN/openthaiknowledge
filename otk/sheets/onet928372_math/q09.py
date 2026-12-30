"""ข้อ 9 — 2/8 = 25 %.

``check`` counts parts of 100; n is the 8."""
PARAMS = {'n': 8}
ANSWER = 25
VARIANTS = [{'n': 10}]


def solve(n=8):
    return 200 // n


def check(n=8):
    return next(p for p in range(101) if p * n == 2 * 100)

