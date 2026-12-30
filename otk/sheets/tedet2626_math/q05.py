"""ข้อ 5 — The number is 92.

``check`` tries the numbers; w is the wrong result 121."""
PARAMS = {'w': 121}
ANSWER = 63
VARIANTS = [{'w': 100}]


def solve(w=121):
    return w - 2 * 29


def check(w=121):
    return next(v - 29 for v in range(29, 500) if v + 29 == w)

