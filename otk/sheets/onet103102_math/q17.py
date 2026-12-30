"""ข้อ 17 — 30 % of 4200 are 1260.

``check`` counts hundreds; c is the 4200."""
PARAMS = {'c': 4200}
ANSWER = 1260
VARIANTS = [{'c': 3500}]


def solve(c=4200):
    return c * 30 // 100


def check(c=4200):
    profit = 0
    while c > 0:
        c, profit = c - 100, profit + 30
    return profit

