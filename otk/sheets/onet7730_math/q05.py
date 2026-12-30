"""ข้อ 5 — 100 − 84 = 16 % of 3900 are 624.

``check`` counts the pupils of the other colours; n is the 3900."""
PARAMS = {'n': 3900}
ANSWER = 624
VARIANTS = [{'n': 2500}]


def solve(n=3900):
    return n * 16 // 100


def check(n=3900):
    return n - sum(n * k // 100 for k in (44, 11, 16, 13))

