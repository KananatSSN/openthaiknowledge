"""ข้อ 4 — 9.0 ÷ 5 = 1.8 l.

``check`` adds the differences from 2 l; f is Friday in tenths of a litre."""
PARAMS = {'f': 15}
ANSWER = 200
VARIANTS = [{'f': 10}]


def solve(f=15):
    return 2000 - (17 + 23 + 15 + 20 + f) * 100 // 5


def check(f=15):
    return sum(20 - x for x in (17, 23, 15, 20, f)) * 100 / 5

