"""ข้อ 20 — 112 − 12.

``check`` counts day by day; h is the number of hens."""
PARAMS = {'h': 8}
ANSWER = 100
VARIANTS = [{'h': 9}]


def solve(h=8):
    return h * 14 - 12


def check(h=8):
    eggs = 0
    for _ in range(14):
        eggs += h
    for _ in range(12):
        eggs -= 1
    return eggs

