"""ข้อ 28 — 5 · 18 = 18 · 5.

``check`` tries the numbers; b is the 6."""
PARAMS = {'b': 6}
ANSWER = 18
VARIANTS = [{'b': 9}]


def solve(b=6):
    return 5 * 3 * b // 5


def check(b=6):
    return next(a for a in range(1, 200) if 5 * a % (3 * b) == 0 and 5 * a // (3 * b) == 5)

