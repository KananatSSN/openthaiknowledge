"""ข้อ 1 — 2 + 4 + 1 + 2 + 4.

``check`` searches each root; n is the last number 64."""
PARAMS = {'n': 64}
ANSWER = 13
VARIANTS = [{'n': 125}]


def solve(n=64):
    return 2 + 4 + 1 + 2 + round(n ** (1 / 3))


def check(n=64):
    root = lambda v, p: next(k for k in range(100) if k ** p == v)
    return root(4, 2) + root(16, 2) + root(1, 3) + root(8, 3) + root(n, 3)

