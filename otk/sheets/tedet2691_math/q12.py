"""ข้อ 12 — 8 · 21.

``check`` counts day by day; h is the number of hens."""
PARAMS = {'h': 8}
ANSWER = 168
VARIANTS = [{'h': 11}]


def solve(h=8):
    return h * 3 * 7


def check(h=8):
    eggs = 0
    for _ in range(21):
        eggs += h
    return eggs

