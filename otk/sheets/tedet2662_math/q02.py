"""ข้อ 2 — 302 + 165.

``check`` takes the numbers away again; b is the 49."""
PARAMS = {'b': 49}
ANSWER = 467
VARIANTS = [{'b': 58}]


def solve(b=49):
    return 253 + b + 165


def check(b=49):
    return next(v for v in range(1000) if v - 165 - b == 253)

