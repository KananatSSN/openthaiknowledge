"""ข้อ 3 — 15 + 3 + 40.

``check`` counts the pupils; a is the height 15."""
PARAMS = {'a': 15}
ANSWER = 58
VARIANTS = [{'a': 12}]


def solve(a=15):
    return 2 * (a + 3) + 5 + 4 + 7 + 6


def check(a=15):
    bars = (5, 4, a, 7, 6, 3)
    return bars[2] + bars[5] + sum(bars)

