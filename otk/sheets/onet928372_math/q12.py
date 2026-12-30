"""ข้อ 12 — 9 · 60.50 = 544.50.

``check`` adds box by box in satang; n is the 9."""
PARAMS = {'n': 9}
ANSWER = 544.5
VARIANTS = [{'n': 7}]


def solve(n=9):
    return n * 60.5


def check(n=9):
    s = 0
    for _ in range(n):
        s += 6050
    return s / 100

