"""ข้อ 27 — 67 choices in all.

``check`` tries the number; n lists the pupils with 1, 2, 3 and 4 colours."""
PARAMS = {'n': (5, 7, 8, 6)}
ANSWER = 22
VARIANTS = [{'n': (5, 9, 8, 6)}]


def solve(n=(5, 7, 8, 6)):
    return sum(k * x for k, x in enumerate(n, 1)) - 12 - 18 - 15


def check(n=(5, 7, 8, 6)):
    choices = [k for k, x in enumerate(n, 1) for _ in range(x)]
    return next(b for b in range(99) if 12 + 18 + 15 + b == sum(choices))

