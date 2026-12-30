"""ข้อ 1 — 519,087,000.

``check`` reads the written number; n is the number."""
PARAMS = {'n': 519087000}
ANSWER = 5
VARIANTS = [{'n': 719087000}]


def solve(n=519087000):
    return n // 10 ** 8 % 10


def check(n=519087000):
    return int(str(n)[-9])

