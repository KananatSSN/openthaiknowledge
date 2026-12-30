"""ข้อ 19 — Five pins a sheet and three at the end.

``check`` pins column by column; n is the number of sheets."""
PARAMS = {'n': 30}
ANSWER = 153
VARIANTS = [{'n': 25}]


def solve(n=30):
    return 5 * n + 3


def check(n=30):
    pins = set()
    for k in range(n):
        pins |= {(2 * k, y) for y in (0, 1, 2)} | {(2 * k + 1, y) for y in (0, 2)} | {(2 * k + 2, y) for y in (0, 1, 2)}
    return len(pins)

