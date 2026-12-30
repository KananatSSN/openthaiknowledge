"""ข้อ 16 — 18 are 45 %, so 40 pupils and 22 boys.

``check`` tries the size of the class; g is the 18."""
PARAMS = {'g': 18}
ANSWER = 22
VARIANTS = [{'g': 27}]


def solve(g=18):
    return g * 55 // 45


def check(g=18):
    return next(n - g for n in range(1, 500) if 100 * g == 45 * n)

