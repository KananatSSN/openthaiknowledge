"""ข้อ 1 — 12/39 of 117 is 36.

``check`` takes 39 parts; n is the 117."""
PARAMS = {'n': 117}
ANSWER = 72
VARIANTS = [{'n': 78}]


def solve(n=117):
    return 2 * (n * 12 // 39)


def check(n=117):
    part = next(p for p in range(1, n) if 39 * p == n)
    return sum([part] * 24)

