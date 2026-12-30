"""ข้อ 3 — 1,200 − 430.

``check`` tries the weight; w is the basket."""
PARAMS = {'w': 430}
ANSWER = 770
VARIANTS = [{'w': 450}]


def solve(w=430):
    return 1200 - w


def check(w=430):
    return next(x for x in range(1201) if w + x == 1000 + 200)

