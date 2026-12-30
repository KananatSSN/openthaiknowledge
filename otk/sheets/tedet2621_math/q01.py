"""ข้อ 1 — One more 8 than 7 · 8.

``check`` tries the numbers; a is the 7."""
PARAMS = {'a': 7}
ANSWER = 8
VARIANTS = [{'a': 5}]


def solve(a=7):
    return a + 1


def check(a=7):
    return next(v for v in range(50) if 8 * v == a * 8 + 8)

