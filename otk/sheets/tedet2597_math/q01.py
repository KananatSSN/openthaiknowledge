"""ข้อ 1 — x = 3, and then a − 1 − 2 = 8.

``check`` tries the integers; r is the 8."""
PARAMS = {'r': 8}
ANSWER = 11
VARIANTS = [{'r': 9}]


def solve(r=8):
    return r + 3


def check(r=8):
    x = next(k for k in range(-50, 51) if 3 * (k - 2) == 5 - 2 * (k - 2))
    return next(a for a in range(-99, 100) if 2 * (a * x - 3) - 3 * (3 * x - 5) == 6 * r)

