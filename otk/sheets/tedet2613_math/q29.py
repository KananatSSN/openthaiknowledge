"""ข้อ 29 — 26 − 20.

``check`` tries the numbers; h is the 26 humps."""
PARAMS = {'h': 26}
ANSWER = 6
VARIANTS = [{'h': 33}]


def solve(h=26):
    return h - 20


def check(h=26):
    return next(b for b in range(21) if (20 - b) + 2 * b == h)

