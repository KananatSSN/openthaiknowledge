"""ข้อ 2 — 30 ÷ 6.

``check`` gives the sacks away; s is the 30 sacks."""
PARAMS = {'s': 30}
ANSWER = 5
VARIANTS = [{'s': 42}]


def solve(s=30):
    return s // 6


def check(s=30):
    homes = 0
    while s >= 6:
        s -= 6
        homes += 1
    return homes if s == 0 else None

