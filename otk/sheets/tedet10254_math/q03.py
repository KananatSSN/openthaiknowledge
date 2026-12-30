"""ข้อ 3 — 43 · 28 = 1,204.

``check`` counts up; n is the bound."""
PARAMS = {'n': 1208}
ANSWER = 28
VARIANTS = [{'n': 1204}]


def solve(n=1208):
    return (n - 1) // 43


def check(n=1208):
    x = 0
    while 43 * (x + 1) < n:
        x += 1
    return x

