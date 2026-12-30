"""ข้อ 22 — 9 · 35 seconds are 5:15.

``check`` lets the clocks run; h is the time on Eve's clock."""
PARAMS = {'h': 17}
ANSWER = 20
VARIANTS = [{'h': 16}]


def solve(h=17):
    t = (h - 8) * (25 + 10)
    return t // 60 + t % 60


def check(h=17):
    molly = bella = 8 * 3600
    for _ in range(8, h):
        molly += 3600 - 25
        bella += 3600 + 10
    m = s = 0
    while molly < bella:
        molly += 1
        s += 1
        if s == 60:
            m, s = m + 1, 0
    return m + s

