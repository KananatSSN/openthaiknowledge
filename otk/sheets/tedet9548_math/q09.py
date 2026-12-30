"""ข้อ 9 — 40 steps of 2 cm.

``check`` puts the centres on the square; n is the number of circles."""
PARAMS = {'n': 40}
ANSWER = 80
VARIANTS = [{'n': 36}]


def solve(n=40):
    return 2 * n


def check(n=40):
    return next(8 * k for k in range(1, 100) if len({(x, y) for x in range(k + 1) for y in range(k + 1) if x in (0, k) or y in (0, k)}) == n)

