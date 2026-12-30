"""ข้อ 1 — Q₃ = 85 + 30.

``check`` looks for the quartile with the right distance; r is the 30."""
PARAMS = {'r': 30}
ANSWER = 115
VARIANTS = [{'r': 24}]


def solve(r=30):
    return 85 + r


def check(r=30):
    return next(x for x in range(85, 1000) if x - 85 == r)

