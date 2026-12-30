"""ข้อ 20 — 160 − 130 = 30.

``check`` takes the bars away one by one; n is the 160."""
PARAMS = {'n': 160}
ANSWER = 30
VARIANTS = [{'n': 200}]


def solve(n=160):
    return n - 130


def check(n=160):
    for bar in (40, 35, 30, 25):
        n -= bar
    return n
