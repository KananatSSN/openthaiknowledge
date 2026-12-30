"""ข้อ 19 — 64 + (x + 3)² = (x + 7)² gives x = 3, so 2x − 1 = 5.

``check`` tries x; b is the 8."""
PARAMS = {'b': 8}
ANSWER = 5
VARIANTS = [{'b': 12}]


def solve(b=8):
    x = (b * b - 40) / 8
    return 2 * x - 1


def check(b=8):
    return next(2 * x - 1 for x in range(1, 200) if b * b + (x + 3) ** 2 == (x + 7) ** 2)

