"""ข้อ 20 — 5 % of 120 are 6.

``check`` takes the other families away; n is the 120."""
PARAMS = {'n': 120}
ANSWER = 6
VARIANTS = [{'n': 200}]


def solve(n=120):
    return n * 5 // 100


def check(n=120):
    return n - n * 50 // 100 - n * 30 // 100 - n * 15 // 100
