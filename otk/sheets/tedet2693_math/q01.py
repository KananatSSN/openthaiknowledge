"""ข้อ 1 — 6 minutes for every step of the pattern.

``check`` goes from light to light; n is the number of the light."""
PARAMS = {'n': 15}
ANSWER = 90
VARIANTS = [{'n': 10}]


def solve(n=15):
    return (4 + 2) * n


def check(n=15):
    on = off = 0
    for _ in range(n):
        on, off = on + 4, off + 2
    return on + off

