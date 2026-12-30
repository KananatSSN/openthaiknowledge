"""ข้อ 7 — 40 − 32 = 8.

``check`` fills the missing bar one by one; n is the 40."""
PARAMS = {'n': 40}
ANSWER = 8
VARIANTS = [{'n': 38}]


def solve(n=40):
    return n - 32


def check(n=40):
    bars = [4, 5, 9, 11, 0, 3]
    while sum(bars) < n:
        bars[4] += 1
    return bars[4]

