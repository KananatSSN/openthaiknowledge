"""ข้อ 14 — The triangles ABD and CBD are congruent: 4a = 2b and 6a − 8 = b + 12 give a = 5, b = 10.

``check`` tries the numbers; c is the 12."""
PARAMS = {'c': 12}
ANSWER = 15
VARIANTS = [{'c': 4}]


def solve(c=12):
    a = (c + 8) / 4
    return 3 * a


def check(c=12):
    return next(a / 2 + b / 2 for a in range(1, 200) for b in range(1, 200) if 4 * a == 2 * b and 6 * a - 16 == b + 2 * c)

