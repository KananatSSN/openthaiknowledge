"""ข้อ 26 — 600 − 200 − 220 + 70.

``check`` tries the first run; b is the 70 cm back."""
PARAMS = {'b': 70}
ANSWER = 250
VARIANTS = [{'b': 90}]


def solve(b=70):
    return 600 - 200 - 220 + b


def check(b=70):
    return next(x for x in range(600) if x + 220 - b + 200 == 600)

