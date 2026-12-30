"""ข้อ 19 — 3/5 − 11/25 = 4/25 are 40 litres, so 250.

``check`` tries the sizes; w is the 40."""
PARAMS = {'w': 40}
ANSWER = 250
VARIANTS = [{'w': 60}]


def solve(w=40):
    return w * 25 // 4


def check(w=40):
    return next(v for v in range(25, 10000, 25) if v * 3 // 5 - w == v * 11 // 25)

