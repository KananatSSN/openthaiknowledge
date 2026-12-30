"""ข้อ 4 — 500 once and 300 three times.

``check`` fills step by step; m is the water in the tank."""
PARAMS = {'m': 2600}
ANSWER = 4
VARIANTS = [{'m': 2900}]


def solve(m=2600):
    need = 4000 - m
    return min(a + b for a in range(20) for b in range(20) if 300 * a + 500 * b == need)


def check(m=2600):
    levels, times = {m}, 0
    while 4000 not in levels:
        levels = {x + c for x in levels for c in (300, 500) if x + c <= 4000}
        times += 1
    return times

