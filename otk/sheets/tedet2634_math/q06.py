"""ข้อ 6 — 7 + 26 − 5.

``check`` goes back from the result; a is the 7."""
PARAMS = {'a': 7}
ANSWER = 28
VARIANTS = [{'a': 9}]


def solve(a=7):
    return a + 26 - 5


def check(a=7):
    return next(v for v in range(100) if v + 5 - 26 == a)

